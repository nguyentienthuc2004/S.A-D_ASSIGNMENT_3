import os
from typing import TypedDict, List

from langgraph.graph import StateGraph, END
from langchain_core.documents import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
import unicodedata
import re
# Groq SDK (OFFICIAL)
from groq import Groq
import pickle
# Ollama embeddings
from langchain_community.embeddings import OllamaEmbeddings
from typing import TypedDict, List
from langchain_core.documents import Document
from rapidfuzz import fuzz

from store.controllers.chatbotController.ConversationMemory import ConversationMemory

import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class AgentState(TypedDict):
    question: str
    intent: str
    documents: List[Document]
    answer: str
    needs_retrieval: bool

class ChatbotController:
    def __init__(self):
        # ======================
        # LLM
        # ======================
        self.llm = Groq(
            api_key=GROQ_API_KEY
        )

        # ======================
        # EMBEDDINGS (PHẢI GIỐNG LÚC BUILD FAISS)
        # ======================
        self.embeddings = OllamaEmbeddings(
            model="nomic-embed-text"
        )

        # ======================
        # LOAD DOCUMENTS
        # ======================
        with open(
            r"C:\Users\admin\Desktop\SAAD\Assignment2\bookstore\store\controllers\chatbotController\documents.pkl",
            "rb"
        ) as f:
            self.documents = pickle.load(f)

        # ======================
        # LOAD FAISS VECTORSTORE
        # ======================
        self.vectorstore = FAISS.load_local(
            r"C:\Users\admin\Desktop\SAAD\Assignment2\bookstore\store\controllers\chatbotController\faiss_book_store",
            self.embeddings,
            allow_dangerous_deserialization=True
        )

    def decide_retrieval(self, state: AgentState) -> AgentState:
        """
        Decide whether the query needs book retrieval (FAISS search)
        """
        question = state["question"].lower()

        book_keywords = [
            "sách",
            "book",
            "tác giả",
            "giá",
            "bao nhiêu",
            "dưới",
            "trên",
            "còn hàng",
            "tồn kho",
            "thiếu nhi",
            "văn hóa",
            "xã hội",
            "tiểu thuyết",
            "giới thiệu",
            "có cuốn",
            "liệt kê",
            "tìm",
        ]

        needs_retrieval = any(keyword in question for keyword in book_keywords)

        return {
            **state,
            "needs_retrieval": needs_retrieval
        }

    def normalize(self, text: str) -> str:
        text = text.lower()
        text = unicodedata.normalize("NFD", text)
        text = "".join(c for c in text if unicodedata.category(c) != "Mn")
        return re.sub(r"\s+", " ", text).strip()

    def normalize_text(self, text: str) -> str:
        text = text.lower()
        text = re.sub(
            r"[^\w\sàáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễ"
            r"ìíịỉĩòóọỏõôồốộổỗơờớợởỡ"
            r"ùúụủũưừứựửữỳýỵỷỹđ]",
            "",
            text
        )
        return text

    def contains_word(self, text: str, phrase: str) -> bool:
        # match theo từ / cụm từ độc lập
        return re.search(rf"\b{re.escape(phrase)}\b", text) is not None


    def detect_intent(self,question: str) -> str:
      q = self.normalize_text(question)

      # 1️⃣ Intent mạnh – ƯU TIÊN TRƯỚC
      if "giá" in q or "bao nhiêu" in q:
          return "BOOK_PRICE"

      if any(k in q for k in ["số lượng", "tồn kho", "bao nhiêu cuốn"]):
          return "BOOK_STOCK"

      if any(k in q for k in ["có không", "còn không", "còn hàng"]):
          return "BOOK_AVAILABILITY"

      # 2️⃣ Intent yếu hơn
      if "sách" in q:
          return "BOOK_INFO"

      # 3️⃣ Greet – ĐỂ CUỐI
      greet_keywords = ["xin chào", "chào", "hello", "alo"]
      if any(self.contains_word(q, k) for k in greet_keywords):
          return "GREET"

      return "OUT_OF_SCOPE"
    

    def retrieve_documents(self,state):
      q = self.normalize(state["question"])

      best_docs = []
      for d in self.documents:
          title = self.normalize(d.metadata["title"])
          score = fuzz.partial_ratio(title, q)

          if score >= 85:   # ngưỡng rất an toàn cho title
              best_docs.append(d)

      if best_docs:
          return {**state, "documents": best_docs}

      # fallback semantic
      docs = self.vectorstore.similarity_search(state["question"], k=3)
      return {**state, "documents": docs}
    def build_answer_logic(self, intent, documents):
        if not documents:
            return "Hiện tại tôi không tìm thấy sách này trong hệ thống."

        doc = documents[0]
        meta = doc.metadata

        if intent == "BOOK_PRICE":
            return f"Sách **{meta['title']}** có giá {meta['price']:,} VNĐ."

        if intent == "BOOK_STOCK":
            return f"Số lượng tồn kho của sách **{meta['title']}** là {meta['stock']}."

        if intent == "BOOK_AVAILABILITY":
            if meta["stock"] > 0:
                return f"Sách **{meta['title']}** hiện đang còn hàng."
            else:
                return f"Sách **{meta['title']}** hiện đã hết hàng."

        return None
    def generate_answer(self,state):
      intent = state["intent"]
      question = state["question"]
      documents = state.get("documents", [])

      # 1️⃣ logic trước
      logic_answer = self.build_answer_logic(intent, documents)
      if logic_answer:
          return {**state, "answer": logic_answer}

      # 2️⃣ dùng LLM cho mô tả
      if not documents:
          return {
              **state,
              "answer": "Xin lỗi, tôi chỉ hỗ trợ các câu hỏi liên quan đến sách."
          }

      context = ""
      for d in documents:
          meta = d.metadata
          context += (
              f"Tên sách: {meta['title']}\n"
              f"Tác giả: {meta['authors']}\n"
              f"Giá: {meta['price']}\n"
              f"Tồn kho: {meta['stock']}\n"
              f"Mô tả: {d.page_content}\n\n"
          )

      prompt = f"""
      Bạn là chatbot tư vấn sách.
      Chỉ dùng dữ liệu bên dưới. Không bịa.

      DỮ LIỆU:
      {context}

      CÂU HỎI:
      {question}

      TRẢ LỜI:
      """

      response = self.llm.chat.completions.create(
          model="llama-3.1-8b-instant",
          messages=[{"role": "user", "content": prompt}],
          temperature=0.1,
          max_tokens=200
      )

      return {
          **state,
          "answer": response.choices[0].message.content.strip()
      }
    def should_retrieve(self, state: AgentState) -> str:
        """
        Determine the next step based on retrieval decision
        """
        if state["needs_retrieval"]:
            return "retrieve"
        else:
            return "generate"
    def rewrite_question(self, question):
        prompt = f"""
        Bạn là một hệ thống chuẩn hoá câu hỏi cho truy vấn dữ liệu sách.

        Yêu cầu:
        - Chỉ viết lại câu hỏi ngắn gọn loại bỏ các kí tự đặc biệt
        - Không trả lời
        - Không giải thích
        - Giữ nguyên ý nghĩa
        - Dùng tiếng Việt rõ ràng, đầy đủ chủ ngữ

        Câu hỏi gốc:
        "{question}"
        """

        response = self.llm.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,
            max_tokens=100
        )

        return response.choices[0].message.content.strip()

    def _apply_memory_to_question(self, question: str, intent: str, memory: ConversationMemory) -> str:
        last_title = memory.get_last_book_title()
        if not last_title:
            return question

        q_norm = self.normalize_text(question)
        title_norm = self.normalize_text(last_title)

        # If question already contains (part of) the title, do nothing
        if title_norm and title_norm in q_norm:
            return question

        ref_phrases = [
            'quyen do', 'cuon do', 'sach do',
            'quyen nay', 'cuon nay', 'sach nay',
            'quyen truoc', 'cuon truoc', 'sach truoc',
            'quyen vua roi', 'cuon vua roi', 'sach vua roi',
            'no', 'cuon kia', 'quyen kia', 'sach kia'
        ]

        is_followup = any(p in q_norm for p in ref_phrases)

        # Also treat very short intent-queries as follow-up if we have last_title
        if not is_followup and intent in ['BOOK_PRICE', 'BOOK_STOCK', 'BOOK_AVAILABILITY', 'BOOK_INFO']:
            token_count = len(q_norm.split())
            if token_count <= 5:
                is_followup = True

        if not is_followup:
            return question

        if intent == 'BOOK_PRICE':
            return f"Giá của sách {last_title} là bao nhiêu?"
        if intent == 'BOOK_STOCK':
            return f"Số lượng tồn kho của sách {last_title} là bao nhiêu?"
        if intent == 'BOOK_AVAILABILITY':
            return f"Sách {last_title} còn hàng không?"
        if intent == 'BOOK_INFO':
            return f"Thông tin về sách {last_title}. {question}"
        return f"Sách {last_title}. {question}"

    def ask_question(self, question: str, memory: ConversationMemory | None = None):
        # 1️⃣ detect intent trên CÂU GỐC
        intent = self.detect_intent(question)

        # 2️⃣ xử lý greeting NGAY
        if intent == "GREET":
            return {
                "question": question,
                "answer": "Chào bạn! Tôi có thể giúp gì cho bạn hôm nay?",
                "needs_retrieval": False
            }

        # 3️⃣ ngoài phạm vi
        if intent == "OUT_OF_SCOPE":
            return {
                "question": question,
                "answer": "Xin lỗi, tôi hiện chỉ hỗ trợ tư vấn về sách.",
                "needs_retrieval": False
            }

        # 4️⃣ Resolve follow-up references using memory ("quyển đó", "cuốn trước"...)
        if memory is not None:
            question = self._apply_memory_to_question(question, intent, memory)

        # 5️⃣ CHỈ LÚC NÀY mới rewrite
        rewritten = self.rewrite_question(question)

        state = {
            "question": rewritten,
            "intent": intent,
            "documents": []
        }

        state = self.retrieve_documents(state)
        state = self.generate_answer(state)

        # Update memory with last matched book
        if memory is not None:
            docs = state.get('documents') or []
            if docs:
                meta = getattr(docs[0], 'metadata', {}) or {}
                title = meta.get('title')
                if title:
                    memory.set_last_book_title(str(title))
                    memory.set_last_book_meta(meta)

        return state





