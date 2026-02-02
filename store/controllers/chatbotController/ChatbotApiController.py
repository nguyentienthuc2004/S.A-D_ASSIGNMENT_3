import json
from typing import Optional

from django.http import JsonResponse, HttpRequest
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_POST

from store.controllers.chatbotController.ChatbotController import ChatbotController
from store.controllers.chatbotController.ConversationMemory import ConversationMemory


_bot_singleton: Optional[ChatbotController] = None

def _get_bot() -> ChatbotController:
    global _bot_singleton
    if _bot_singleton is None:
        _bot_singleton = ChatbotController()
    return _bot_singleton


class ChatbotApiController:
    @require_POST
    @csrf_protect
    def ask(request: HttpRequest):
        """POST /chatbot/ask/  body: {"question": "..."}  => {"answer": "..."}"""
        try:
            if request.content_type and "application/json" in request.content_type:
                payload = json.loads(request.body.decode("utf-8") or "{}")
            else:
                payload = request.POST

            question = (payload.get("question") or payload.get("message") or "").strip()
            if not question:
                return JsonResponse({"answer": "Bạn vui lòng nhập câu hỏi."}, status=400)

            bot = _get_bot()
            memory = ConversationMemory.from_request(request)
            state = bot.ask_question(question, memory=memory)
            answer = (state or {}).get("answer") or "Xin lỗi, mình chưa có câu trả lời phù hợp."
            print("Chatbot answer:", answer)
            return JsonResponse({"answer": answer})
        except Exception as e:
            # Avoid leaking stack traces to client
            print("Error in ChatbotApiController.ask:", str(e))
            return JsonResponse({"answer": "Xin lỗi, hệ thống chat đang bận. Bạn thử lại sau nhé."}, status=500)
