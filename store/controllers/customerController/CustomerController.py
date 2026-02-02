
from django.shortcuts import render, redirect
from django.contrib import messages
from store.models.customer.customer import Customer
from store.models.order.cart import Cart
from store.models.order.cartitem import CartItem
from store.models.book.book import Book
from store.models.customer.user import User
from datetime import date
from store.models.customer.rating import Rating
from store.models.book.user_book import UserBookActivity
from store.controllers.customerController.RecommendController import RecommendController
from django.db.models import Avg


class CustomerController:

    

    def view_cart(request):
        user_id = request.session.get('user_id')
        if not user_id:
            return redirect('/user/login/')

        user = User.objects.get(id2=user_id)

        cart = Cart.objects.filter(user=user, is_active=True).first()
        if not cart:
            cart = Cart.objects.create(
                user=user,
                created_at=date.today(),
                external_id=f'cart-{user_id}-{int(date.today().strftime("%Y%m%d"))}',
                is_active=True,
            )

        cart_items = (
            CartItem.objects
            .filter(cart=cart)
            .select_related('book', 'book__category')
            .prefetch_related('book__images', 'book__book_authors__author')
        )

        cart_item_count = sum((ci.quantity or 0) for ci in cart_items)
        cart_total = sum((ci.total_price or 0) for ci in cart_items)

        return render(request, 'carts/view_cart.html', {
            'cart_items': cart_items,
            'cart_item_count': cart_item_count,
            'cart_total': cart_total,
        })

    def add_to_cart(request):
        if request.method == 'POST':
            user_id = request.session.get('user_id')
            if not user_id:
                return redirect('/user/login/')

            user = User.objects.get(id2=user_id)

            book_id = request.POST.get('book_id')
            book = Book.objects.get(id2=book_id)

            # 1️⃣ Lấy hoặc tạo cart đang active
            cart = Cart.objects.filter(user=user, is_active=True).first()
            if not cart:
                cart = Cart.objects.create(
                    user=user,
                    created_at=date.today(),
                    external_id=f'cart-{user_id}-{int(date.today().strftime("%Y%m%d"))}',
                    is_active=True,
                )

            # 2️⃣ Nếu sách đã có trong giỏ → tăng quantity
            cart_item, created = CartItem.objects.get_or_create(
                cart=cart,
                book=book,
                defaults={'quantity': 1}
            )

            if not created:
                cart_item.quantity += 1
                cart_item.save()
            # Add add_cart activity
            from store.models.book.user_book import UserBookActivity
            activity, created = UserBookActivity.objects.get_or_create(
                user=user,
                book=book,
                activity_type=UserBookActivity.CART,
                defaults={"count": 1},
            )
            if not created:
                activity.count = (activity.count or 0) + 1
                activity.save(update_fields=["count"])
            # reload_model_cf()
        return redirect('/book/')

    def add_rating(request):
        if request.method == 'POST':
            user_id = request.session.get('user_id')
            if not user_id:
                return redirect('/user/login/')

            user = User.objects.get(id2=user_id)

            book_id = request.POST.get('book_id')
            book = Book.objects.get(id2=book_id)
            score = int(request.POST.get('score'))

            # Tạo đánh giá mới
            from store.models.customer.rating import Rating
            rating, created = Rating.objects.get_or_create(
                user=user,
                book=book,
                defaults={'score': score}
            )

            if not created:
                rating.score = score
                rating.save()
                messages.success(request, 'Cập nhật đánh giá thành công')
            else:
                messages.success(request, 'Đánh giá thành công')
        return redirect(f'/book/detail/{book_id}/')
