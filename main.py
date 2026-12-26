import os, tempfile, subprocess
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
app=FastAPI(title="C Drama Recap Editor API")
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_credentials=False,allow_methods=["*"],allow_headers=["*"])
def client():
    key=os.getenv("OPENAI_API_KEY")
    if not key: raise HTTPException(503,"Server admin must configure OPENAI_API_KEY in backend .env")
    return OpenAI(api_key=key)

@app.get("/api/health")
def health():
    return {"ok":True,"service":"C Drama Recap Editor API"}

@app.post("/api/process")
async def process(video:UploadFile=File(...),language:str=Form("auto"),style:str=Form("စိတ်ဝင်စားဖွယ် ဇာတ်လမ်းအကျဉ်းချုပ်"),length:str=Form("ပုံမှန်"),instructions:str=Form("")):
    c=client()
    suffix=Path(video.filename or "clip.mp4").suffix or ".mp4"
    max_mb=int(os.getenv("MAX_UPLOAD_MB","500"))
    with tempfile.TemporaryDirectory() as td:
        src=Path(td)/("input"+suffix); audio=Path(td)/"audio.mp3"
        data=await video.read()
        if len(data)>max_mb*1024*1024: raise HTTPException(413,f"Video exceeds {max_mb} MB limit")
        src.write_bytes(data)
        try:
            subprocess.run(["ffmpeg","-y","-i",str(src),"-vn","-ac","1","-ar","16000","-b:a","64k",str(audio)],check=True,capture_output=True)
        except FileNotFoundError: raise HTTPException(503,"FFmpeg is not installed on the server")
        except subprocess.CalledProcessError: raise HTTPException(400,"Could not extract audio from uploaded video")
        try:
            with open(audio,"rb") as f:
                tr=c.audio.transcriptions.create(model=os.getenv("OPENAI_TRANSCRIBE_MODEL","gpt-4o-mini-transcribe"),file=f)
            transcript=tr.text
            prompt=f"""You are a careful C-drama recap writer. Source language: {language}. Create a concise but engaging Myanmar Burmese recap script. Preserve character names and plot facts. Do not invent events. Style: {style}. Length: {length}. Extra instructions: {instructions}. Output Burmese narration only."""
            result=c.chat.completions.create(model=os.getenv("OPENAI_TEXT_MODEL","gpt-4o-mini"),messages=[{"role":"system","content":prompt},{"role":"user","content":"Transcript:\n"+transcript}],temperature=0.5)
            recap=result.choices[0].message.content or ""
            return {"transcript":transcript,"recap":recap,"translation":recap}
        except Exception as e: raise HTTPException(502,"AI processing failed: "+str(e))

@app.post("/api/tts")
async def tts(payload:dict):
    text=payload.get("text","").strip()
    if not text: raise HTTPException(400,"Text is required")
    if len(text)>12000: raise HTTPException(413,"Text is too long; split into shorter narration sections")
    c=client()
    try:
        speech=c.audio.speech.create(model=os.getenv("OPENAI_TTS_MODEL","gpt-4o-mini-tts"),voice=payload.get("voice","alloy"),input=text,speed=max(0.5,min(1.5,float(payload.get("speed",1))))
        return Response(content=speech.content,media_type="audio/mpeg",headers={"Content-Disposition":"inline; filename=recap.mp3"})
    except Exception as e: raise HTTPException(502,"TTS failed: "+str(e))
