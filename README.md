 <div align="center">

# ☎ NAVATEL
### WEBHOOK & AI TELEPHONY PLATFORM

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=23&duration=2500&pause=800&color=00F5FF&center=true&vCenter=true&width=700&lines=INTELLIGENT+TELEPHONY+INFRASTRUCTURE;REAL-TIME+COMMUNICATION+SYSTEM;AI-POWERED+PERSIAN+VOICE+ASSISTANT;BUILT+WITH+DJANGO+%26+PYTHON" />

<br/>

[![Python](https://img.shields.io/badge/Python-3.13-00F5FF?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-5.2-8A2BE2?style=for-the-badge&logo=django&logoColor=white)](https://djangoproject.com)
[![DRF](https://img.shields.io/badge/REST_API-3.16-FF00CC?style=for-the-badge)](https://www.django-rest-framework.org/)
[![Channels](https://img.shields.io/badge/Channels-4.x-00F5FF?style=for-the-badge)](https://channels.readthedocs.io/)
[![AI](https://img.shields.io/badge/LOCAL_AI-OLLAMA-8A2BE2?style=for-the-badge)](https://ollama.com)

<br/>

**A next-generation telephony integration platform combining real-time communication, intelligent voice processing, and AI-powered automation.**

<br/>

[🇮🇷 فارسی](#-معرفی-پروژه) • [Features](#-core-features) • [Architecture](#-system-architecture) • [Installation](#-installation) • [API](#-api-endpoints)

<br/>

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:050816,50:101B38,100:30105C&height=3&section=header" width="100%"/>

</div>

# ⚡ PROJECT OVERVIEW

**Navatel Webhook Center** is an intelligent telephony platform designed to connect telecommunication infrastructure with modern AI technologies.

Built using Django, Django REST Framework, Django Channels, and local AI models, Navatel provides a unified environment for handling call events, monitoring communication, managing knowledge, and developing Persian-speaking voice assistants.

### 🇮🇷 معرفی پروژه

نواتل یک پلتفرم یکپارچه برای مدیریت ارتباطات تلفنی، دریافت رویدادهای تماس، مانیتورینگ بلادرنگ و توسعه اپراتور هوشمند مبتنی بر هوش مصنوعی است.

این سیستم با ترکیب زیرساخت Django، ارتباطات WebSocket و مدل‌های هوش مصنوعی محلی، بستری برای توسعه نسل جدید سرویس‌های ارتباطی فراهم می‌کند.

---

# 🚀 CORE FEATURES

<div align="center">

| MODULE | CAPABILITY | STATUS |
|:---:|:---|:---:|
| ☎️ TELEPHONY | Navatel Webhook Integration | Active |
| 📡 REAL-TIME | WebSocket Call Monitoring | Active |
| 🖥️ SOFTPHONE | Browser-based Interface | Implemented |
| 🧠 AI ENGINE | Local LLM Integration | Implemented |
| 🇮🇷 PERSIAN AI | Persian Knowledge-based Responses | Implemented |
| 🎙️ STT | Speech Recognition | Implemented |
| 🔊 TTS | Speech Synthesis | Implemented |
| 📚 KNOWLEDGE | Knowledge Base Management | Implemented |

</div>

## 🧠 AI VOICE ENGINE

A modular AI voice assistant built around local language models.

- Ollama-powered language processing
- Qwen 2.5 model integration
- Persian conversational responses
- Context-aware knowledge retrieval
- Conversation history management
- Speech-to-Text processing
- Text-to-Speech generation

## 📡 REAL-TIME CALL MONITORING

- Incoming Navatel webhook processing
- JSON event inspection
- Call / Answer / EndCall event handling
- WebSocket event broadcasting
- Real-time call popup notifications

## ☎️ WEBRTC SOFTPHONE

- Browser-based softphone interface
- WebRTC calling environment
- Telephony integration foundation

## 📚 INTELLIGENT KNOWLEDGE BASE

- Create and manage knowledge entries
- Search stored information
- Edit and delete knowledge
- Retrieve relevant context for AI responses

---

# 🏗️ SYSTEM ARCHITECTURE

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:00F5FF,100:8A2BE2&height=2" width="100%"/>

</div>

```mermaid
flowchart TD

    A["☎ NAVATEL TELEPHONY"] --> B["WEBHOOK ENGINE"]

    B --> C["DJANGO BACKEND"]

    C --> D["CALL EVENT PROCESSOR"]

    D --> E["WEBSOCKET LAYER"]

    E --> F["LIVE CALL DASHBOARD"]

    C --> G["AI VOICE ENGINE"]

    G --> H["SPEECH TO TEXT"]

    H --> I["KNOWLEDGE RETRIEVAL"]

    I --> J["OLLAMA / QWEN 2.5"]

    J --> K["PERSIAN AI RESPONSE"]

    K --> L["TEXT TO SPEECH"]

    L --> M["VOICE OUTPUT"]
```

## 🎙️ AI PROCESSING PIPELINE

```text
       INCOMING AUDIO
             |
             ▼
       FASTER-WHISPER
          (STT)
             |
             ▼
       AI VOICE ENGINE
             |
       ┌─────┴─────┐
       ▼           ▼
   KNOWLEDGE    CONVERSATION
     BASE         HISTORY
       └─────┬─────┘
             ▼
        OLLAMA LLM
         QWEN 2.5
             |
             ▼
      PERSIAN RESPONSE
             |
             ▼
        PIPER TTS
             |
             ▼
        WAV OUTPUT
```

> **Integration Note:** STT, AI, and TTS components are implemented. Full automated integration with live SIP call audio remains under development.

---

# 🛠️ TECHNOLOGY STACK

<div align="center">

<img src="https://skillicons.dev/icons?i=python,django,sqlite,git,github,vscode&theme=dark" />

<br/><br/>

| TECHNOLOGY | PURPOSE |
|:---|:---|
| Python 3.13 | Core Runtime |
| Django 5.2 | Backend Framework |
| Django REST Framework | REST API |
| Django Channels | Real-time Communication |
| Daphne | ASGI Server |
| SQLite | Database |
| Ollama | Local AI Runtime |
| Qwen 2.5 | Language Model |
| Faster-Whisper | Speech Recognition |
| Piper TTS | Speech Synthesis |
| ONNX Runtime | Model Inference |
| Cryptography | Encryption |

</div>

---

# 📂 PROJECT STRUCTURE

```text
Navatel/
│
├── Navatel/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── ai_voice/
│   ├── ai_service.py
│   ├── ollama_client.py
│   ├── knowledge.py
│   ├── knowledge_views.py
│   ├── knowledge_panel_views.py
│   ├── stt_service.py
│   ├── tts_service.py
│   ├── security.py
│   ├── serializers.py
│   ├── services.py
│   └── templates/
│
├── calls/
│   ├── authentication.py
│   ├── consumers.py
│   ├── routing.py
│   ├── models.py
│   ├── views.py
│   └── templates/
│
├── ai_knowledge.json
├── manage.py
└── requirements.txt
```

---

# 🌐 API ENDPOINTS

### ☎️ TELEPHONY WEBHOOKS

| METHOD | ENDPOINT |
|:---:|:---|
| POST | `/api/navatel/Voip/Call` |
| POST | `/api/navatel/Voip/Answer` |
| POST | `/api/navatel/Voip/EndCall` |

### 🤖 AI VOICE API

| METHOD | ENDPOINT |
|:---:|:---|
| POST | `/api/ai-voice/chat/` |
| POST | `/api/ai-voice/tts/` |
| POST | `/api/ai-voice/stt/` |
| API | `/api/ai-voice/knowledge/` |

### 🖥️ WEB INTERFACES

| ROUTE | MODULE |
|:---|:---|
| `/` | Main Dashboard |
| `/json/` | JSON Monitor |
| `/popup/` | Live Call Popup |
| `/softphone/` | WebRTC Softphone |
| `/ai/` | AI Voice Dashboard |
| `/ai/knowledge/` | Knowledge Panel |
| `/admin/` | Admin Panel |

### 🔌 WEBSOCKET

```text
ws://127.0.0.1:8000/ws/calls/
```

---

# ⚙️ INSTALLATION

### 01 — Clone Repository

```bash
git clone https://github.com/pouyakhalili81/Navatel.git

cd Navatel
```

### 02 — Create Virtual Environment

```bash
python -m venv .venv
```

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 03 — Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 04 — Setup Local AI

Install Ollama, then:

```bash
ollama pull qwen2.5:3b
```

Optional alternative:

```bash
ollama pull qwen2.5:7b
```

### 05 — Database Migration

```bash
python manage.py migrate
```

### 06 — Create Admin Account

```bash
python manage.py createsuperuser
```

### 07 — Launch Application

```bash
python manage.py runserver
```

For ASGI / WebSocket testing:

```bash
daphne -b 127.0.0.1 -p 8000 Navatel.asgi:application
```

---

# 🔐 SECURITY & RELIABILITY

Security considerations before production deployment:

- Environment-based secret management
- Production DEBUG configuration
- Secure webhook validation
- API authentication and authorization
- WebSocket access protection
- Encryption key protection
- Production-ready Channels backend
- Protection of private call records

---

# 🗺️ DEVELOPMENT ROADMAP

- [x] Django backend foundation
- [x] Navatel webhook integration
- [x] JSON event monitoring
- [x] Real-time WebSocket communication
- [x] Call event broadcasting
- [x] AI Chat API
- [x] Ollama integration
- [x] Knowledge Base management
- [x] Speech-to-Text components
- [x] Text-to-Speech components
- [x] Softphone interface
- [ ] Full live SIP audio / AI integration
- [ ] Production security hardening
- [ ] End-to-End integration testing

---

# 👨‍💻 DEVELOPER

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=rect&color=0:080B1B,50:172554,100:4C1D95&height=130&section=header&text=POUYA%20KHALILI&fontSize=35&fontColor=00F5FF&animation=fadeIn&fontAlignY=55" width="100%"/>

### SOFTWARE DEVELOPER · BACKEND ENGINEER · PRODUCT BUILDER

<a href="https://github.com/pouyakhalili81">
<img src="https://img.shields.io/badge/GitHub-pouyakhalili81-00F5FF?style=for-the-badge&logo=github&logoColor=white"/>
</a>

<br/><br/>

**Building intelligent systems. Connecting technologies. Creating experiences.**

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00F5FF,50:302B63,100:8A2BE2&height=120&section=footer" width="100%"/>

### ☎ NAVATEL WEBHOOK CENTER

**ENGINEERED WITH PYTHON · DJANGO · AI**

<sub>Intelligent Communication Infrastructure — Built by Pouya Khalili</sub>

</div>
