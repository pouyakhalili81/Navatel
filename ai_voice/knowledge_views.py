
import json

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required

from .knowledge import (
    load_knowledge,
    add_document,
    update_document,
    delete_document,
    search_knowledge
)


def staff_required(request):
    return request.user.is_authenticated and request.user.is_staff


def read_json(request):
    try:
        return json.loads(request.body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None


@login_required
@require_http_methods(["GET", "POST"])
def knowledge_list(request):

    if not staff_required(request):
        return JsonResponse({
            "success": False,
            "error": "Permission denied"
        }, status=403)

    if request.method == "GET":

        query = request.GET.get("q", "").strip()

        if query:
            documents = search_knowledge(query, limit=100)
        else:
            documents = load_knowledge()

        return JsonResponse({
            "success": True,
            "count": len(documents),
            "documents": documents
        }, json_dumps_params={
            "ensure_ascii": False
        })

    data = read_json(request)

    if not isinstance(data, dict):
        return JsonResponse({
            "success": False,
            "error": "Invalid JSON"
        }, status=400)

    title = str(data.get("title", "")).strip()
    content = str(data.get("content", "")).strip()
    tags = data.get("tags", [])

    if not title or not content:
        return JsonResponse({
            "success": False,
            "error": "Title and content are required"
        }, status=400)

    if not isinstance(tags, list) or not all(
        isinstance(tag, str) for tag in tags
    ):
        return JsonResponse({
            "success": False,
            "error": "Tags must be a list of strings"
        }, status=400)

    document = add_document(
        title=title,
        content=content,
        tags=tags
    )

    return JsonResponse({
        "success": True,
        "document": document
    }, status=201, json_dumps_params={
        "ensure_ascii": False
    })


@login_required
@require_http_methods(["PUT", "DELETE"])
def knowledge_detail(request, doc_id):

    if not staff_required(request):
        return JsonResponse({
            "success": False,
            "error": "Permission denied"
        }, status=403)

    if request.method == "DELETE":

        deleted = delete_document(doc_id)

        if not deleted:
            return JsonResponse({
                "success": False,
                "error": "Document not found"
            }, status=404)

        return JsonResponse({
            "success": True,
            "message": "Document deleted"
        })

    data = read_json(request)

    if not isinstance(data, dict):
        return JsonResponse({
            "success": False,
            "error": "Invalid JSON"
        }, status=400)

    title = data.get("title")
    content = data.get("content")
    tags = data.get("tags")

    if title is not None and (
        not isinstance(title, str) or not title.strip()
    ):
        return JsonResponse({
            "success": False,
            "error": "Invalid title"
        }, status=400)

    if content is not None and (
        not isinstance(content, str) or not content.strip()
    ):
        return JsonResponse({
            "success": False,
            "error": "Invalid content"
        }, status=400)

    if tags is not None and (
        not isinstance(tags, list) or
        not all(isinstance(tag, str) for tag in tags)
    ):
        return JsonResponse({
            "success": False,
            "error": "Tags must be a list of strings"
        }, status=400)

    document = update_document(
        doc_id=doc_id,
        title=title,
        content=content,
        tags=tags
    )

    if document is None:
        return JsonResponse({
            "success": False,
            "error": "Document not found"
        }, status=404)

    return JsonResponse({
        "success": True,
        "document": document
    }, json_dumps_params={
        "ensure_ascii": False
    })
