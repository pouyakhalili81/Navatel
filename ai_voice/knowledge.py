
import json
import re
from pathlib import Path

from django.conf import settings


KNOWLEDGE_FILE = Path(settings.BASE_DIR) / "ai_knowledge.json"


def normalize_text(text):
    text = str(text or "")

    text = text.replace("ي", "ی")
    text = text.replace("ك", "ک")
    text = text.replace("ة", "ه")

    text = re.sub(r"[ًٌٍَُِّْـ]", "", text)

    return text.lower().strip()


def tokenize(text):
    return set(
        re.findall(
            r"[\w]+",
            normalize_text(text),
            flags=re.UNICODE
        )
    )


def load_knowledge():
    if not KNOWLEDGE_FILE.exists():
        return []

    try:
        with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def save_knowledge(documents):
    KNOWLEDGE_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(KNOWLEDGE_FILE, "w", encoding="utf-8") as file:
        json.dump(
            documents,
            file,
            ensure_ascii=False,
            indent=4
        )


def add_document(title, content, tags=None):
    documents = load_knowledge()

    existing_ids = [
        int(item.get("id", 0))
        for item in documents
        if str(item.get("id", "")).isdigit()
    ]

    new_id = max(existing_ids, default=0) + 1

    document = {
        "id": new_id,
        "title": title.strip(),
        "content": content.strip(),
        "tags": tags or []
    }

    documents.append(document)
    save_knowledge(documents)

    return document


def update_document(doc_id, title=None, content=None, tags=None):
    documents = load_knowledge()

    for document in documents:
        if str(document.get("id")) == str(doc_id):

            if title is not None:
                document["title"] = title.strip()

            if content is not None:
                document["content"] = content.strip()

            if tags is not None:
                document["tags"] = tags

            save_knowledge(documents)
            return document

    return None


def delete_document(doc_id):
    documents = load_knowledge()

    updated_documents = [
        item for item in documents
        if str(item.get("id")) != str(doc_id)
    ]

    if len(updated_documents) == len(documents):
        return False

    save_knowledge(updated_documents)

    return True


def search_knowledge(question, limit=5):
    documents = load_knowledge()

    question_words = tokenize(question)

    results = []

    for document in documents:
        searchable_text = (
            document.get("title", "") + " " +
            document.get("content", "") + " " +
            " ".join(document.get("tags", []))
        )

        document_words = tokenize(searchable_text)

        matched_words = question_words.intersection(
            document_words
        )

        score = len(matched_words)

        if score > 0:
            results.append({
                "document": document,
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return [
        item["document"]
        for item in results[:limit]
    ]
