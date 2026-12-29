from django.urls import path, include
from . import api_views
from . import tts_views
from . import stt_views


urlpatterns = [
    path("chat/", api_views.chat_api, name="ai_voice_chat"),

    path(
        "knowledge/",
        include("ai_voice.knowledge_urls")
    ),
    path("tts/", tts_views.tts_api, name="ai_voice_tts"),
    path("stt/", stt_views.stt_api, name="ai_voice_stt"),
]