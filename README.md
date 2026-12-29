# ☎ Navatel Webhook Center

### مرکز تست، مدیریت ارتباطات و اپراتور هوشمند نواتل

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/DRF-3.16-red?style=for-the-badge" alt="DRF">
  <img src="https://img.shields.io/badge/Channels-4.x-4B8BBE?style=for-the-badge" alt="Channels">
  <img src="https://img.shields.io/badge/Ollama-Local_AI-black?style=for-the-badge" alt="Ollama">
  <img src="https://img.shields.io/badge/AI-Persian-green?style=for-the-badge" alt="Persian AI">
</p>

<p align="center">
  <b>A Django-based platform for Navatel telephony integration, real-time call monitoring, WebRTC softphone, and AI-powered Persian voice assistance.</b>
  <br>
  یک پلتفرم مبتنی بر Django برای یکپارچه‌سازی سرویس‌های تلفنی نواتل، مانیتورینگ لحظه‌ای تماس‌ها، تلفن تحت وب WebRTC و اپراتور هوشمند صوتی فارسی.
</p>

---

## 📑 Table of Contents | فهرست مطالب

- [🇮🇷 معرفی پروژه](#-معرفی-پروژه)
- [🇬🇧 About the Project](#-about-the-project)
- [✨ امکانات و قابلیت‌ها](#-امکانات-و-قابلیت‌ها)
- [🧠 معماری هوش مصنوعی](#-معماری-هوش-مصنوعی)
- [🛠️ تکنولوژی‌ها](#️-تکنولوژی‌های-استفادهشده)
- [📁 ساختار پروژه](#-ساختار-پروژه)
- [🚀 نصب و راه‌اندازی](#-نصب-و-راهاندازی)
- [🌐 API و مسیرها](#-مسیرها-و-apiها)
- [🔐 ملاحظات امنیتی](#-ملاحظات-امنیتی)
- [🗺️ وضعیت توسعه](#️-وضعیت-توسعه)
- [🤝 مشارکت](#-مشارکت)
- [👨‍💻 توسعه‌دهنده](#-توسعهدهنده)

---

## 🇮🇷 معرفی پروژه

**Navatel Webhook Center** یک سامانه تحت وب برای تست، مدیریت و توسعه ارتباطات تلفنی مبتنی بر زیرساخت نواتل است.

این پروژه با استفاده از Django و Django Channels توسعه داده شده و بستری برای دریافت رویدادهای تلفنی، نمایش اطلاعات تماس به‌صورت لحظه‌ای، مدیریت بانک دانش و توسعه قابلیت‌های اپراتور هوشمند صوتی فراهم می‌کند.

هدف اصلی پروژه ایجاد یک مرکز یکپارچه برای مدیریت ارتباطات تلفنی و فراهم کردن زیرساخت لازم برای توسعه سرویس‌های هوشمند مبتنی بر هوش مصنوعی است.

## 🇬🇧 About the Project

**Navatel Webhook Center** is a web-based platform for testing, managing, and developing telephony integrations powered by Navatel infrastructure.

Built with Django and Django Channels, it provides webhook event handling, real-time call monitoring, knowledge base management, and AI voice assistant components.

The goal is to create a unified environment for telephony integration and the development of intelligent voice-based services.

---

## ✨ امکانات و قابلیت‌ها | Features

### 🤖 AI Voice | اپراتور هوشمند صوتی

- مدیریت و تنظیمات اپراتور هوشمند
- اتصال به مدل‌های زبانی محلی از طریق Ollama
- تولید پاسخ‌های فارسی با استفاده از بانک دانش
- مدیریت تاریخچه مکالمات
- تبدیل گفتار به متن (STT)
- تبدیل متن به گفتار (TTS)

**English**

- AI voice assistant management.
- Local LLM integration through Ollama.
- Persian response generation using a knowledge base.
- Conversation history management.
- Speech-to-Text (STT).
- Text-to-Speech (TTS).

### 📡 Webhook JSON Monitor | مانیتورینگ وب‌هوک

- دریافت رویدادهای ارسالی از Navatel
- نمایش مستقیم اطلاعات JSON دریافتی
- بررسی ساختار داده‌های ارسالی
- پشتیبانی از رویدادهای Call، Answer و EndCall

**English**

- Receive incoming Navatel webhook events.
- Inspect incoming JSON payloads.
- Monitor webhook data structures.
- Support Call, Answer, and EndCall events.

### 🔴 Live Call Popup | نمایش لحظه‌ای تماس

- دریافت رویداد تماس از طریق WebSocket
- نمایش اطلاعات تماس به‌صورت Popup
- ارسال رویدادها به کاربران متصل
- به‌روزرسانی لحظه‌ای رابط کاربری

**English**

- Real-time call event reception through WebSockets.
- Popup-based call notifications.
- Event broadcasting to connected clients.
- Live interface updates.

### 📚 Knowledge Base | مدیریت بانک دانش

- ثبت اطلاعات و محتوای جدید
- ویرایش و حذف اطلاعات
- جستجو در محتوای ذخیره‌شده
- استفاده از اطلاعات مرتبط در پاسخ‌های هوش مصنوعی

**English**

- Add new knowledge entries.
- Edit and delete stored information.
- Search the knowledge base.
- Provide relevant context to the AI assistant.

### ☎ WebRTC Softphone | تلفن تحت وب

- رابط کاربری تلفن نرم‌افزاری تحت وب
- فراهم کردن محیط تست تماس از مرورگر
- توسعه قابلیت برقراری تماس از طریق WebRTC

**English**

- Browser-based softphone interface.
- WebRTC calling test environment.
- Foundation for browser-based telephony.

---

## 🧠 معماری هوش مصنوعی | AI Architecture

اجزای پردازش صوت و هوش مصنوعی پروژه برای ایجاد یک چرخه مکالمه صوتی طراحی شده‌اند.

The speech processing and AI components are designed around a voice conversation pipeline.

```text
          Incoming Audio
                |
                v
        Speech-to-Text
        Faster-Whisper
                |
                v
       AI Voice Assistant
                |
         +------+------+
         |             |
         v             v
    Knowledge Base  Conversation
         |            History
         +------+------+
                |
                v
           Ollama LLM
            Qwen 2.5
                |
                v
        Persian Response
                |
                v
         Text-to-Speech
         Piper / Persian
                |
                v
            WAV Output
```

### مدل‌های هوش مصنوعی | AI Models

| Model | Description |
|---|---|
| `qwen2.5:3b` | مدل پیش‌فرض / Default LLM |
| `qwen2.5:7b` | مدل جایگزین / Alternative LLM |
| `small` | مدل تشخیص گفتار / Whisper STT Model |

مدل‌های زبانی از طریق Ollama اجرا می‌شوند و پردازش گفتار با Faster-Whisper انجام می‌شود.

Language models run locally through Ollama, while speech recognition is powered by Faster-Whisper.

> **توجه:** اجزای STT، AI و TTS پیاده‌سازی شده‌اند؛ اما اتصال کامل و خودکار این چرخه به صدای زنده تماس SIP نیازمند تکمیل و تست یکپارچه‌سازی است.

> **Note:** STT, AI, and TTS components are implemented, but the complete integration of this pipeline with live SIP call audio still requires further development and validation.

---

## 🛠️ تکنولوژی‌های استفاده‌شده | Tech Stack

| Technology | Purpose | کاربرد |
|---|---|---|
| Python 3.13 | Backend Runtime | زبان برنامه‌نویسی |
| Django 5.2 | Web Framework | فریم‌ورک اصلی |
| Django REST Framework | REST APIs | توسعه API |
| Django Channels | Real-time Communication | ارتباط لحظه‌ای |
| Daphne | ASGI Server | سرور ASGI |
| SQLite | Database | پایگاه داده |
| Ollama | Local AI Runtime | اجرای هوش مصنوعی محلی |
| Qwen 2.5 | Language Model | مدل زبانی |
| Faster-Whisper | Speech Recognition | تشخیص گفتار |
| Piper TTS | Speech Synthesis | تولید گفتار |
| Persian Speech | Persian TTS Integration | یکپارچه‌سازی گفتار فارسی |
| ONNX Runtime | Model Inference | اجرای مدل‌ها |
| Cryptography | Encryption | رمزنگاری |

---

## 📁 ساختار پروژه | Project Structure

```text
Navatel/
│
├── ai_voice/
│   ├── templates/
│   │   └── ai_voice/
│   ├── ai_service.py
│   ├── api_urls.py
│   ├── api_views.py
│   ├── knowledge.py
│   ├── knowledge_panel_views.py
│   ├── knowledge_urls.py
│   ├── knowledge_views.py
│   ├── models.py
│   ├── ollama_client.py
│   ├── security.py
│   ├── serializers.py
│   ├── services.py
│   ├── stt_service.py
│   ├── stt_views.py
│   ├── tts_service.py
│   ├── tts_views.py
│   ├── views.py
│   └── web_urls.py
│
├── calls/
│   ├── templates/
│   │   └── calls/
│   ├── authentication.py
│   ├── consumers.py
│   ├── models.py
│   ├── routing.py
│   ├── urls.py
│   └── views.py
│
├── Navatel/
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── requirements.txt
│
├── ai_knowledge.json
├── manage.py
└── requirements.txt
```

### توضیح پوشه‌ها | Directory Overview

- `ai_voice/` — مدیریت اپراتور هوشمند، AI، بانک دانش، STT و TTS.
- `calls/` — مدیریت وب‌هوک‌ها، رویدادهای تماس و ارتباط WebSocket.
- `Navatel/` — تنظیمات اصلی Django و پیکربندی ASGI.
- `ai_knowledge.json` — فایل اطلاعات بانک دانش.

**English**

- `ai_voice/` — AI assistant, knowledge base, STT, and TTS.
- `calls/` — Webhook handling, call events, and WebSocket communication.
- `Navatel/` — Django project configuration and ASGI setup.
- `ai_knowledge.json` — Knowledge base data file.

---

## 🚀 نصب و راه‌اندازی | Installation

### پیش‌نیازها | Prerequisites

- Python 3.13
- Git
- Ollama
- مدل زبانی Qwen 2.5
- منابع سخت‌افزاری متناسب با مدل‌های AI

### 1. دریافت پروژه | Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git

cd YOUR_REPOSITORY
```

### 2. ساخت محیط مجازی | Create Virtual Environment

```bash
python -m venv .venv
```

فعال‌سازی در ویندوز:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. نصب وابستگی‌ها | Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. نصب مدل هوش مصنوعی | Install AI Model

ابتدا Ollama را نصب و اجرا کنید.

Install and run Ollama first.

```bash
ollama pull qwen2.5:3b
```

مدل جایگزین:

Alternative model:

```bash
ollama pull qwen2.5:7b
```

بررسی مدل‌های نصب‌شده:

List installed models:

```bash
ollama list
```

### 5. تنظیم متغیرهای محیطی | Environment Configuration

قبل از اجرای پروژه، تنظیمات محرمانه را از فایل تنظیمات جدا کرده و از متغیرهای محیطی استفاده کنید.

Configure secret values using environment variables instead of committing credentials to the repository.

موارد موردنیاز:

- Django Secret Key
- Navatel API Key
- Fernet Encryption Key
- Ollama Base URL
- Ollama Model

### 6. اجرای Migration

```bash
python manage.py migrate
```

### 7. ساخت کاربر مدیر | Create Superuser

```bash
python manage.py createsuperuser
```

### 8. اجرای پروژه | Run Development Server

```bash
python manage.py runserver
```

برای اجرای ASGI و تست WebSocket:

For ASGI and WebSocket testing:

```bash
daphne -b 127.0.0.1 -p 8000 Navatel.asgi:application
```

---

## 🌐 مسیرها و APIها | Endpoints

### صفحات وب | Web Interfaces

| URL | Description | توضیحات |
|---|---|---|
| `/` | Main Dashboard | داشبورد اصلی |
| `/json/` | JSON Monitor | مانیتورینگ JSON |
| `/popup/` | Call Popup | نمایش Popup تماس |
| `/softphone/` | WebRTC Softphone | تلفن تحت وب |
| `/ai/` | AI Voice Dashboard | داشبورد هوش مصنوعی |
| `/ai/knowledge/` | Knowledge Panel | مدیریت بانک دانش |
| `/admin/` | Django Admin | مدیریت Django |

### Navatel Webhooks

| Method | Endpoint | Event |
|---|---|---|
| POST | `/api/navatel/Voip/Call` | دریافت رویداد تماس |
| POST | `/api/navatel/Voip/Answer` | پاسخ به تماس |
| POST | `/api/navatel/Voip/EndCall` | پایان تماس |

### AI APIs

| Method | Endpoint | Description / توضیحات |
|---|---|---|
| POST | `/api/ai-voice/chat/` | گفتگوی هوشمند / AI Chat |
| POST | `/api/ai-voice/tts/` | تبدیل متن به گفتار / Text-to-Speech |
| POST | `/api/ai-voice/stt/` | تبدیل گفتار به متن / Speech-to-Text |
| API | `/api/ai-voice/knowledge/` | مدیریت بانک دانش / Knowledge API |

### WebSocket

```text
ws://127.0.0.1:8000/ws/calls/
```

ارتباط WebSocket برای ارسال رویدادهای تماس به کلاینت‌های متصل استفاده می‌شود.

WebSocket is used to broadcast call events to connected clients in real time.

---

## 🔌 نمونه درخواست API | API Example

### AI Chat

```http
POST /api/ai-voice/chat/
Content-Type: application/json
```

```json
{
  "call_id": "test-call-001",
  "message": "سلام، چه خدماتی ارائه می‌دهید؟"
}
```

این API شناسه مکالمه و متن پیام را دریافت می‌کند، تاریخچه مکالمه را مدیریت می‌کند، بانک دانش را جستجو می‌کند و پاسخ تولیدشده توسط هوش مصنوعی را برمی‌گرداند.

This API accepts a conversation ID and message, manages conversation history, searches the knowledge base, and returns an AI-generated response.

---

## 🔐 ملاحظات امنیتی | Security Considerations

قبل از انتشار عمومی یا استفاده در محیط عملیاتی، موارد زیر باید بررسی و پیاده‌سازی شوند:

- انتقال کلیدهای محرمانه به Environment Variables.
- غیرفعال‌سازی `DEBUG` در محیط Production.
- محدودسازی `ALLOWED_HOSTS`.
- فعال‌سازی احراز هویت برای APIهای حساس.
- اعتبارسنجی درخواست‌های Webhook.
- محافظت از ارتباطات WebSocket.
- نگهداری امن کلیدهای رمزنگاری.
- استفاده از Backend مناسب برای Channels مانند Redis در محیط چندپردازه.
- جلوگیری از انتشار دیتابیس، اطلاعات تماس و داده‌های خصوصی.

**English**

Before public deployment or production use:

- Move secrets to environment variables.
- Disable Django DEBUG mode.
- Configure allowed hosts.
- Add authentication to sensitive APIs.
- Validate incoming webhook requests.
- Secure WebSocket connections.
- Protect encryption keys.
- Use a production-ready Channels backend such as Redis when needed.
- Never expose databases or private call records.

---

## 🗺️ وضعیت توسعه | Development Status

این پروژه در حال توسعه است و بخش‌های اصلی آن شامل موارد زیر هستند:

- [x] ساختار اصلی Django
- [x] دریافت رویدادهای Webhook نواتل
- [x] نمایش اطلاعات JSON
- [x] ارتباط WebSocket و ارسال رویدادها
- [x] API گفتگوی هوشمند
- [x] اتصال به Ollama
- [x] مدیریت بانک دانش
- [x] پیاده‌سازی اجزای Speech-to-Text
- [x] پیاده‌سازی اجزای Text-to-Speech
- [x] رابط کاربری Softphone
- [ ] تکمیل اتصال چرخه صوتی AI به تماس زنده SIP
- [ ] تکمیل و ارزیابی امنیت Production
- [ ] تست یکپارچه End-to-End

**English**

The project is under active development.

- [x] Django project foundation
- [x] Navatel webhook reception
- [x] JSON monitoring
- [x] WebSocket event broadcasting
- [x] AI chat API
- [x] Ollama integration
- [x] Knowledge base management
- [x] Speech-to-Text components
- [x] Text-to-Speech components
- [x] Softphone interface
- [ ] Complete live SIP audio and AI integration
- [ ] Production security hardening
- [ ] End-to-end integration testing

---

## 🤝 مشارکت | Contributing

از پیشنهادها، گزارش باگ‌ها و مشارکت در توسعه پروژه استقبال می‌شود.

Contributions, feature suggestions, and bug reports are welcome.

برای مشارکت:

1. پروژه را Fork کنید.
2. یک Branch جدید بسازید.
3. تغییرات خود را اعمال کنید.
4. یک Pull Request ارسال کنید.

---

## 👨‍💻 توسعه‌دهنده | Developer

**Pouya Khalili**

Navatel Webhook Center

---

<p align="center">
  <strong>☎ Navatel Webhook Center</strong>
  <br>
  مرکز تست، مدیریت ارتباطات و اپراتور هوشمند نواتل
  <br><br>
  <i>Built with Python, Django, AI, and Real-Time Communication Technologies.</i>
  <br>
  <i>توسعه‌یافته با پایتون، جنگو، هوش مصنوعی و فناوری‌های ارتباطی بلادرنگ.</i>
</p>
