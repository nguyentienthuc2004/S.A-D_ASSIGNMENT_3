import pickle
import os
from django.conf import settings
from store.models.customer.customer import Customer
from store.models.book.book import Book
from store.models.book.user_book import UserBookActivity

from store.models.customer.rating import Rating
from django.shortcuts import render
import numpy as np
import pickle
from store.models.customer.user import User

class RecommendController:
    def __init__(self):
        pass
    def recommend_books_content_based(book_id):
        # Đường dẫn tới file model (tương đối từ BASE_DIR)
        model_path = 'store/recommendModel/recommendation_content_based_model.pkl'
        with open(model_path, 'rb') as f:
            model = pickle.load(f)

        similarity = model["similarity"]  # ma trận similarity (numpy array)
        books = model["books"]            # DataFrame chứa thông tin sách, có cột id (id trong DB)

        # Tìm index (vị trí hàng) của sách hiện tại trong DataFrame theo id trong DB
        matches = books.index[books["book_id"] == book_id].tolist()
        if not matches:
            # Sách không thuộc tập huấn luyện → không có gợi ý, tránh IndexError
            return Book.objects.none()

        book_idx = matches[0]

        # Lấy vector similarity theo index trong DataFrame
        result = sorted(
            list(enumerate(similarity[book_idx])),
            key=lambda x: x[1],
            reverse=True,
        )

        # Lấy top 4 sách tương tự (bỏ phần tử đầu là chính nó)
        top_indices = [idx for idx, _ in result[1:6]]

        # Lấy id trong DB từ DataFrame bằng vị trí hàng
        book_ids = [int(books.iloc[idx].book_id) for idx in top_indices]
        return Book.objects.filter(id2__in=book_ids)
    
    # def recommend_books_item_based(book_id):
    #     model_path = 'store/recommendation_item_based_model.pkl'

    #     with open(model_path, 'rb') as f:
    #         model = pickle.load(f)

    #     similarity = model["similarity"]
    #     book_ids = model["book_ids"]

    #     # 1️⃣ tìm index của book_id
    #     if book_id not in book_ids:
    #         return Book.objects.none()

    #     book_idx = book_ids.index(book_id)

    #     scores = sorted(list(enumerate(similarity[book_idx])), key=lambda x: x[1], reverse=True)

    #     # 4️⃣ lấy top 4 sách tương tự (bỏ chính nó)
    #     top_indices = [idx for idx, _ in scores[1:8]]

    #     # 5️⃣ map index → book_id
    #     recommended_book_ids = [book_ids[idx] for idx in top_indices]

    #     # 6️⃣ query DB
    #     return Book.objects.filter(id__in=recommended_book_ids)


    def recommend_books_mf(user_id):
        model_path = 'store/recommendModel/mf_model.pkl'
        user = User.objects.get(id2=user_id)
        with open(model_path, 'rb') as f:
            model = pickle.load(f)

        user_factors = model["P"]
        item_factors = model["Q"]
        user2idx = model["user2idx"]
        item2idx = model["item2idx"]
        if user_id not in user2idx:
            return Book.objects.none()
        scores = []
        rated_items = set(
            Rating.objects.filter(user=user).values_list('book_id', flat=True)
        )
        print("Rated items:", rated_items)
        for item_id, idx in item2idx.items():
            if item_id in rated_items:
                continue
            score = np.dot(user_factors[user2idx[user_id]], item_factors[idx])
            scores.append((item_id, score))

        scores.sort(key=lambda x: x[1], reverse=True)
        print("Top recommended scores:", scores[:6])
        books= Book.objects.filter(id2__in=[item_id for item_id, _ in scores[:6]])
        print("Recommended Book IDs:", [book.id2 for book in books])
        return books


        