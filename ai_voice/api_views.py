
import json
import re

from django.core.cache import cache
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .ai_service import AIVoiceAssistant


CACHE_TIMEOUT = 60 * 60 * 12  # 12 hours


def get_conversation_key(call_id):
    safe_id = re.sub(r"[^a-zA-Z0-9_-]", "", call_id)
    return f"ai_voice_conversation_{safe_id}"


@csrf_exempt
@require_POST
def chat_api(request):

    try:
        data = json.loads(request.body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({
            "success": False,
            "error": "Invalid JSON"
        }, status=400)

    call_id = str(data.get("call_id", "")).strip()
    question = str(data.get("message", "")).strip()

    if not call_id:
        return JsonResponse({
            "success": False,
            "error": "call_id is required"
        }, status=400)

    if len(call_id) > 128:
        return JsonResponse({
            "success": False,
            "error": "Invalid call_id"
        }, status=400)

    if not question:
        return JsonResponse({
            "success": False,
            "error": "message is required"
        }, status=400)

    if len(question) > 4000:
        return JsonResponse({
            "success": False,
            "error": "Message is too long"
        }, status=400)

    conversation_key = get_conversation_key(call_id)

    # پاک کردن حافظه تماس در صورت درخواست
    if data.get("reset") is True:
        cache.delete(conversation_key)

        return JsonResponse({
            "success": True,
            "message": "Conversation reset"
        })

    history = cache.get(conversation_key, [])

    assistant = AIVoiceAssistant()

    result = assistant.answer(
        question=question,
        history=history
    )

    if not result.get("success"):
        return JsonResponse({
            "success": False,
            "error": result.get("error"),
            "answer": result.get("answer")
        }, status=503)

    # ذخیره مکالمه
    history.append({
        "role": "user",
        "content": question
    })

    history.append({
        "role": "assistant",
        "content": result["answer"]
    })

    # فقط 10 پیام آخر نگهداری شود
    history = history[-10:]

    cache.set(
        conversation_key,
        history,
        CACHE_TIMEOUT
    )

    return JsonResponse({
        "success": True,
        "call_id": call_id,
        "answer": result["answer"],
        "sources": result.get("sources", []),
        "history_count": len(history)
    }, json_dumps_params={
        "ensure_ascii": False
    })
