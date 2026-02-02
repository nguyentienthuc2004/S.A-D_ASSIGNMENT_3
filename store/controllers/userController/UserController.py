from django.shortcuts import render, redirect
from django.contrib import messages
from store.models.core.role import Role
from store.models.customer.customer import Customer
from store.models.customer.user import User
from store.models.book.book import Book
from store.models.core.user_role import UserRole
from store.models.customer.rating import Rating
from store.models.book.user_book import UserBookActivity
from store.controllers.customerController.RecommendController import RecommendController
from django.db.models import Avg


class UserController:
    # Create your views here.
    def home(request):
      user_id = request.session.get('user_id')
      print("User id in session:", user_id)
      if not user_id:
          return render(request, 'home.html', {
          'recommended_books': []
      })
      user = User.objects.get(id2=user_id)
      ratings = Rating.objects.filter(user=user).count()
      activity = UserBookActivity.objects.filter(user=user).count()
      print("Ratings count:", ratings)
      print("Activity count:", activity)
      # Nếu khách hàng chưa có đánh giá hoặc hoạt động,
      # chọn 10 sách có điểm trung bình cao nhất từ bảng Rating
      if ratings == 0 and activity == 0:
          recommended_books = (
              Book.objects
              .annotate(avg_rating=Avg('ratings__score'))
              .order_by('-avg_rating')[:10]
          )
      else:
          # Nếu đã có lịch sử, dùng gợi ý collaborative filtering có sẵn
          recommended_books = RecommendController.recommend_books_mf(user_id)
          print("Recommended books:", recommended_books)
      return render(request, 'home.html', {
          'recommended_books': recommended_books
      })
    def register(request):
      if request.method == 'POST':
          # Lấy dữ liệu từ form
          name = request.POST.get('name')
          email = request.POST.get('email')
          password = request.POST.get('password')

          # Validate đơn giản
          if not name or not email or not password:
              messages.error(request, 'Vui lòng nhập đầy đủ thông tin.')
              return render(request, 'users/register.html')

          # Kiểm tra email đã tồn tại chưa
          if User.objects.filter(email=email).exists():
              messages.error(request, 'Email đã tồn tại.')
              return render(request, 'users/register.html')

          user = User.objects.create(
              name=name,
              email=email,
              password=password,
          )
          UserRole.objects.create(
              user=user,
              role=Role.objects.get(name='CUSTOMER'),
          )
          messages.success(request, 'Đăng ký thành công. Vui lòng đăng nhập.')

      return render(request, 'users/register.html')

    def login(request):
      if request.method == 'POST':
          email = request.POST.get('email')
          password = request.POST.get('password')

          # Kiểm tra thông tin đăng nhập
          try:
              user = User.objects.get(email=email, password=password)
              user_role = UserRole.objects.get(user=user)
              request.session['user_id'] = user.id2
              request.session['user_name'] = user.name
              request.session['user_role'] = user_role.role.name
              if user:
              # Lưu thông tin khách hàng vào session
                return redirect('home')
              messages.success(request, 'Đăng nhập thành công.')
              # Chuyển hướng đến trang chủ hoặc trang mong muốn
          except User.DoesNotExist:
              messages.error(request, 'Email hoặc mật khẩu không đúng.')
              return render(request, 'users/login.html')
      return render(request, 'users/login.html')
    def logout(request):
      if 'user_id' in request.session:
          del request.session['user_id']
          del request.session['user_name']
      return redirect('/user/login/')