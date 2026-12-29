from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", include("calls.urls")),

    path("api/ai-voice/", include("ai_voice.api_urls")),

    path("ai/", include("ai_voice.web_urls")),
]