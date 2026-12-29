
import json

from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .tts_service import generate_speech


@csrf_exempt
@require_POST
def tts_api(request):

    try:
        data = json.loads(request.body)

        text = data.get("text", "").strip()

        if not text:
            return JsonResponse({
                "success": False,
                "error": "متن برای تبدیل به صدا ارسال نشده است."
            }, status=400)

        if len(text) > 2000:
            return JsonResponse({
                "success": False,
                "error": "حداکثر طول متن ۲۰۰۰ کاراکتر است."
            }, status=400)

        audio_data = generate_speech(text)

        response = HttpResponse(
            audio_data,
            content_type="audio/wav"
        )

        response["Content-Disposition"] = (
            'inline; filename="response.wav"'
        )

        return response

    except Exception as e:
        return JsonResponse({
            "success": False,
            "error": str(e)
        }, status=500)
