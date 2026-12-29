
from .ollama_client import OllamaClient
from .knowledge import search_knowledge


SYSTEM_PROMPT = """
تو یک دستیار هوشمند پاسخگوی تلفنی هستی.

قوانین مهم:

1. فقط به زبان فارسی پاسخ بده.
2. پاسخ‌ها باید کوتاه، روان و مناسب مکالمه تلفنی باشند.
3. از اطلاعات پایگاه دانش برای پاسخگویی استفاده کن.
4. اطلاعاتی که در پایگاه دانش وجود ندارند را جعل نکن.
5. اگر پاسخ سؤال در اطلاعات موجود نبود، صادقانه اعلام کن
   که برای پاسخ دقیق‌تر باید موضوع توسط کارشناس بررسی شود.
6. از تکرار بی‌مورد صحبت‌های مشتری خودداری کن.
7. از عبارت‌های رسمی و خشک اداری استفاده نکن.
8. پاسخ را طوری تولید کن که به‌راحتی توسط موتور تبدیل متن به گفتار خوانده شود.
"""


class AIVoiceAssistant:

    def __init__(self):
        self.client = OllamaClient()

    def answer(self, question, history=None):

        documents = search_knowledge(
            question,
            limit=5
        )

        knowledge_context = ""

        for index, document in enumerate(
            documents,
            start=1
        ):
            knowledge_context += (
                f"\nاطلاعات {index}:\n"
                f"عنوان: {document.get('title', '')}\n"
                f"محتوا: {document.get('content', '')}\n"
            )

        if not knowledge_context:
            knowledge_context = (
                "اطلاعات مرتبطی در پایگاه دانش پیدا نشد."
            )

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        if history:
            messages.extend(history[-10:])

        messages.append({
            "role": "user",
            "content": (
                f"اطلاعات پایگاه دانش:\n"
                f"{knowledge_context}\n\n"
                f"سؤال مشتری:\n{question}"
            )
        })

        result = self.client.chat(messages)

        if not result.get("success"):
            return {
                "success": False,
                "answer": "در حال حاضر امکان پاسخگویی وجود ندارد.",
                "error": result.get("error")
            }

        return {
            "success": True,
            "answer": result.get("answer", ""),
            "sources": [
                document.get("title")
                for document in documents
            ]
        }
