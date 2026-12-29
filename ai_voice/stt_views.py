import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import time
from .stt_service import transcribe_audio


@csrf_exempt
@require_POST
def stt_api(request):
    try:
        audio = request.FILES.get("audio")

        if not audio:
            return JsonResponse({
                "success": False,
                "error": "فایل صوتی ارسال نشده است."
            }, status=400)

        if audio.size > 10 * 1024 * 1024:
            return JsonResponse({
                "success": False,
                "error": "حجم فایل نباید بیشتر از ۱۰ مگابایت باشد."
            }, status=400)

        extension = "." + audio.name.split(".")[-1].lower()

        result = transcribe_audio(
            audio.read(),
            extension
        )

        return JsonResponse(result)

    except Exception as e:
        return JsonResponse({
            "success": False,
            "error": str(e)
        }, status=500)