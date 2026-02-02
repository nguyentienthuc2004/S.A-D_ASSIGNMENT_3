from django.shortcuts import render
from django.db.models import Avg, Q
from store.controllers.customerController.RecommendController import RecommendController
from store.models.book.book import Book
from store.models.customer.rating import Rating
from store.models.customer.customer import Customer
from store.models.book.user_book import UserBookActivity
from django.shortcuts import redirect
from store.models.customer.user import User
class BookController:
    
    def get_list_books(request):
        keyword = request.GET.get('q', '').strip()
        books = (
            Book.objects.all()
            .select_related('category')
            .prefetch_related('images', 'book_authors__author')
        )
        if keyword:
            books = books.filter(
                Q(title__icontains=keyword)
                | Q(book_authors__author__name__icontains=keyword)
            ).distinct()
        return render(request, 'books/list_books.html', {
            'books': books,
            'keyword': keyword
        })

    def get_book_id(request, id):
        book = (
            Book.objects
            .select_related('category')
            .prefetch_related('images', 'book_authors__author')
            .get(id2=id)
        )

        # Tính điểm trung bình của sách
        rating_stats = Rating.objects.filter(
            book=book).aggregate(avg_score=Avg('score'))
        avg_rating = rating_stats['avg_score']

        # Lấy điểm đánh giá của khách hàng đang đăng nhập (nếu có)
        user_id = request.session.get('user_id')
        user = None
        user_rating = None
        if user_id:
            user = User.objects.get(id2=user_id)
            user_rating_obj = Rating.objects.filter(book=book, user=user).first()
            if user_rating_obj:
                user_rating = user_rating_obj.score
        total_ratings = Rating.objects.filter(book=book).count()

        # Add view activity
        if user_id and user is not None:
            activity, created = UserBookActivity.objects.get_or_create(
                user=user,
                book=book,
                activity_type=UserBookActivity.VIEW,
                defaults={"count": 1},
            )
            if not created:
                activity.count = (activity.count or 0) + 1
                activity.save(update_fields=["count"])
        # recommendations (content-based)
        recommended_books = (
            RecommendController.recommend_books_content_based(id)
            .select_related('category')
            .prefetch_related('images', 'book_authors__author')
        )
        # load_model
        return render(request, 'books/book_detail.html', {
            'book': book,
            'avg_rating': avg_rating,
            'user_rating': user_rating,
            'total_ratings': total_ratings,
            'recommended_books': recommended_books,
        })
