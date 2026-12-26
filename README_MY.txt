C DRAMA RECAP EDITOR — REAL APP STARTER
======================================

ဒီ Project က Website/PWA + Android APK အတွက် တကယ့် App တည်ဆောက်ရန် Starter ဖြစ်ပါတယ်။
လက်ရှိ ZIP ကို ဖြည်ပြီး index.html ဖွင့်ရုံနဲ့ AI အလုပ်လုပ်မည်မဟုတ်သေးပါ။ AI ကို အလုပ်လုပ်စေရန် Backend Server တင်ပြီး API key ကို Server ထဲမှာ ထည့်ရပါမယ်။

ပါဝင်ပြီးသား
- Responsive Website UI (Android/PC)
- PWA manifest + service worker (Installable Website အခြေခံ)
- Video ရွေးပြီး Preview ကြည့်ခြင်း
- AI processing ကို Backend API သို့ပို့ရန် ချိတ်ဆက်ထားသော UI
- Transcript / recap / translation / TTS API အခြေခံ
- Voice, speed, volume, original-audio settings
- Subtitle style, blur/filter, thumbnail controls အခြေခံ
- Capacitor configuration (Android APK project အဖြစ် ပြောင်းရန်)

အမှန်တကယ်အသုံးပြုရန် လိုအပ်သေးသည်
1. Python 3.10+ နှင့် FFmpeg ထည့်သွင်းရန်
2. Backend folder ထဲမှာ .env ဖိုင်ဖန်တီးပြီး OPENAI_API_KEY ထည့်ရန်
3. Backend server ကို HTTPS hosting ပေါ်တင်ရန်
4. Website မှာ API Server URL ထည့်ရန်
5. Android APK ထုတ်ရန် Android Studio + JDK လိုအပ်သည်။

Backend စတင်ရန် (ကွန်ပျူတာလိုအပ်)
  cd backend
  python -m venv .venv
  pip install -r requirements.txt
  cp .env.example .env
  # .env ထဲတွင် OPENAI_API_KEY ထည့်ပါ
  uvicorn main:app --host 0.0.0.0 --port 8000

FFmpeg လိုအပ်သည်။ Server ပေါ်တွင် ffmpeg command ရနိုင်ရမည်။
API key ကို index.html ထဲ မထည့်ပါနှင့်။ Server .env ထဲမှာသာ ထားပါ။

Android APK:
  npm install
  npx cap add android
  npx cap sync android
  npx cap open android
Android Studio မှ Build > Build APK(s)

သတိ:
- ဒီ Starter သည် production-ready app မဟုတ်သေးပါ။
- မြန်မာ TTS အသံအရည်အသွေး/ဘာသာစကားပံ့ပိုးမှုကို ရွေးထားသော TTS provider ဖြင့် စမ်းသပ်အတည်ပြုရမည်။
- Full timeline video compositing, blur tracking, subtitle burn-in နှင့် MP4 export engine ကို နောက်ထပ်ချိတ်ဆက်ရန်လိုသည်။
- တခြားသူပိုင် Drama footage ကို အသုံးပြုရာတွင် မူပိုင်ခွင့်နှင့် platform စည်းမျဉ်းများကို လိုက်နာပါ။
