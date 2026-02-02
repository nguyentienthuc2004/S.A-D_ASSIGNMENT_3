import random
from datetime import date

from django.contrib import messages
from django.db import transaction
from django.shortcuts import redirect, render

from store.models.customer.user import User
from store.models.order.cart import Cart
from store.models.order.cartitem import CartItem
from store.models.order.order import Order
from store.models.order.order_item import OrderItem
from store.models.order.order_status import OrderStatus
from store.models.order.payment import Payment
from store.models.order.payment_transaction import PaymentTransaction
from store.models.order.shipping import ShippingMethod
from store.models.order.shipping_provider import ShippingProvider
from store.models.order.shipping_status import ShippingStatus
from store.models.book.user_book import UserBookActivity
class OrderController:
    def pay(request):
        user_id = request.session.get('user_id')
        if not user_id:
            return redirect('/user/login/')

        user = User.objects.get(id2=user_id)
        cart = Cart.objects.filter(user=user, is_active=True).first()

        cart_items_qs = (
            CartItem.objects
            .filter(cart=cart) if cart else CartItem.objects.none()
        )
        cart_items_qs = cart_items_qs.select_related('book', 'book__category').prefetch_related(
            'book__images',
            'book__book_authors__author',
        )
        cart_items = list(cart_items_qs)
        subtotal = sum((item.total_price or 0) for item in cart_items)

        # ===== GET: hiển thị giao diện =====
        shipping_providers = ShippingProvider.objects.all()
        shipping_methods = ShippingMethod.objects.all()
        payments = Payment.objects.filter(status='ACTIVE')

        # ===== POST: xử lý thanh toán =====
        if request.method == 'POST':
            provider_id = request.POST.get('shipping_provider_id')
            shipping_method_id = request.POST.get('shipping_method_id')
            payment_id = request.POST.get('payment_id')

            if not cart or not cart_items:
                messages.error(request, 'Giỏ hàng trống, không thể thanh toán.')
                return redirect('/customer/view_cart')

            if not provider_id or not shipping_method_id or not payment_id:
                messages.error(request, 'Vui lòng chọn đơn vị vận chuyển, phương thức giao hàng và phương thức thanh toán.')
                return redirect('/order/pay')

            shipping_provider = ShippingProvider.objects.get(id=provider_id)
            shipping_method = ShippingMethod.objects.get(id2=shipping_method_id)
            payment = Payment.objects.get(id=payment_id)

            total_price = float(subtotal) + float(shipping_method.fee or 0)

            try:
                # Tạo đơn + items + status + transaction theo 1 transaction để tránh lỗi dữ liệu
                with transaction.atomic():
                    # 1) Check & trừ stock
                    for item in cart_items:
                        book = item.book
                        qty = item.quantity or 0
                        if qty <= 0:
                            continue
                        if (book.stock or 0) < qty:
                            raise ValueError(f'Không đủ tồn kho cho sách: {book.title}')
                        book.stock = (book.stock or 0) - qty
                        book.save(update_fields=['stock'])

                    # 2) PaymentTransaction
                    txn_code = float(random.randint(10**11, 10**12 - 1))
                    payment_txn = PaymentTransaction.objects.create(
                        transaction_code=txn_code,
                        amount=total_price,
                        created_at=date.today(),
                    )

                    # 3) Order
                    order = Order.objects.create(
                        shipping_provider=shipping_provider,
                        payment_transaction=payment_txn,
                        user=user,
                        payment=payment,
                        shipping_method=shipping_method,
                        total_price=total_price,
                    )

                    # 4) OrderItems
                    order_items = []
                    for item in cart_items:
                        qty = item.quantity or 0
                        if qty <= 0:
                            continue
                        order_items.append(
                            OrderItem(
                                order=order,
                                book=item.book,
                                quantity=qty,
                                price=float(item.book.price or 0),
                            )
                        )
                    if order_items:
                        OrderItem.objects.bulk_create(order_items)

                    # 4.5) UserActivity: PAY
                    for item in cart_items:
                        qty = item.quantity or 0
                        if qty <= 0:
                            continue
                        activity, created = UserBookActivity.objects.get_or_create(
                            user=user,
                            book=item.book,
                            activity_type=UserBookActivity.PAY,
                            defaults={"count": qty},
                        )
                        if not created:
                            activity.count = (activity.count or 0) + qty
                            activity.save(update_fields=["count"])

                    # 5) Status
                    ShippingStatus.objects.create(order=order, status='PENDING')
                    OrderStatus.objects.create(order=order, name='CREATED', description='Đơn hàng đã được tạo')

                    # 6) Xóa cart items + deactivate cart
                    CartItem.objects.filter(cart=cart).delete()
                    cart.is_active = False
                    cart.save(update_fields=['is_active'])

                request.session['order_id'] = order.id
                request.session['last_order_id'] = order.id
                messages.success(request, 'Thanh toán thành công!')
                return redirect('/order/success')
            except ValueError as e:
                messages.error(request, str(e))
                return redirect('/order/pay')
            except Exception:
                messages.error(request, 'Thanh toán thất bại. Vui lòng thử lại.')
                return redirect('/order/pay')

        context = {
            'cart_items': cart_items,
            'subtotal': subtotal,
            'shipping_providers': shipping_providers,
            'shipping_methods': shipping_methods,
            'payments': payments,
        }
        return render(request, 'carts/pay.html', context)
    def success(request):
        order_id = request.session.get('order_id')
        if not order_id:
            return redirect('/')

        order = (
            Order.objects
            .select_related('user', 'payment', 'shipping_provider', 'shipping_method', 'payment_transaction')
            .get(id=order_id)
        )

        order_items = (
            order.items
            .select_related('book', 'book__category')
            .prefetch_related('book__images', 'book__book_authors__author')
            .all()
        )

        latest_order_status = order.statuses.order_by('-id').first()
        latest_shipping_status = order.shipping_statuses.order_by('-id').first()

        context = {
            'order': order,
            'order_items': order_items,
            'latest_order_status': latest_order_status,
            'latest_shipping_status': latest_shipping_status,
        }

        # Xóa session để tránh reload lại success
        del request.session['order_id']

        return render(request, 'carts/order_success.html', context)

    def detail(request):
        user_id = request.session.get('user_id')
        if not user_id:
            return redirect('/user/login/')

        user = User.objects.get(id2=user_id)

        # Ưu tiên đơn vừa đặt (lưu trong session), fallback: đơn mới nhất của user
        last_order_id = request.session.get('last_order_id')
        order_qs = Order.objects.select_related(
            'user',
            'payment',
            'shipping_provider',
            'shipping_method',
            'payment_transaction',
        ).filter(user=user)

        if last_order_id:
            order = order_qs.filter(id=last_order_id).first()
        else:
            order = None

        if not order:
            order = order_qs.order_by('-id').first()

        if not order:
            messages.info(request, 'Bạn chưa có đơn hàng nào.')
            return redirect('/book/')

        order_items = (
            order.items
            .select_related('book', 'book__category')
            .prefetch_related('book__images', 'book__book_authors__author')
            .all()
        )

        latest_order_status = order.statuses.order_by('-id').first()
        latest_shipping_status = order.shipping_statuses.order_by('-id').first()

        return render(request, 'orders/order_detail.html', {
            'order': order,
            'order_items': order_items,
            'latest_order_status': latest_order_status,
            'latest_shipping_status': latest_shipping_status,
        })