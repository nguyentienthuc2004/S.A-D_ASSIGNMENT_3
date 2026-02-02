from datetime import date

from django.contrib import messages
from django.db import transaction
from django.db.models import F
from django.shortcuts import render, redirect

from store.models import Supplier
from store.models.book.book import Book
from store.models.customer.user import User
from store.models.staff.import_invoice import ImportInvoice
from store.models.staff.invoice_item import InvoiceItem
class StaffController:
  def get_list_suppliers(request):
    suppliers = Supplier.objects.all()
    return render(request, 'staff/list_suppliers.html', {
        'suppliers': suppliers
    })
  def get_supplier_id(request, id):
    supplier = Supplier.objects.select_related('address').get(id=id)

    draft_key = f'import_draft_supplier_{supplier.id}'
    draft = request.session.get(draft_key) or {}
    if not isinstance(draft, dict):
      draft = {}

    if request.method == 'POST':
      user_id = request.session.get('user_id')
      user_role = request.session.get('user_role')
      if not user_id:
        messages.error(request, 'Vui lòng đăng nhập để nhập sách.')
        return redirect('/user/login/')
      if user_role not in ('ADMIN', 'STAFF'):
        messages.error(request, 'Bạn không có quyền nhập sách.')
        return redirect('/')

      action = (request.POST.get('action') or '').strip()

      if action == 'clear_draft':
        request.session[draft_key] = {}
        request.session.modified = True
        messages.success(request, 'Đã xóa hóa đơn tạm.')
        return redirect(request.path)

      if action == 'remove_item':
        book_id = (request.POST.get('book_id') or '').strip()
        if book_id in draft:
          draft.pop(book_id, None)
          request.session[draft_key] = draft
          request.session.modified = True
          messages.success(request, 'Đã xóa sách khỏi hóa đơn tạm.')
        return redirect(request.path)

      if action == 'add_item':
        book_id = (request.POST.get('book_id') or '').strip()
        quantity_raw = (request.POST.get('quantity') or '').strip()
        unit_price_raw = (request.POST.get('unit_price') or '').strip()

        try:
          book_id_int = int(book_id)
          quantity = int(quantity_raw)
          unit_price = int(unit_price_raw)
        except Exception:
          messages.error(request, 'Dữ liệu nhập không hợp lệ. Vui lòng kiểm tra lại.')
          return redirect(request.path)

        if quantity <= 0 or unit_price <= 0:
          messages.error(request, 'Số lượng và đơn giá phải lớn hơn 0.')
          return redirect(request.path)

        try:
          book = Book.objects.get(id2=book_id_int)
        except Book.DoesNotExist:
          messages.error(request, 'Không tìm thấy sách cần nhập.')
          return redirect(request.path)

        key = str(book.id2)
        existing = draft.get(key) if isinstance(draft.get(key), dict) else None
        if existing:
          prev_qty = int(existing.get('quantity') or 0)
          draft[key] = {
            'quantity': prev_qty + quantity,
            'unit_price': unit_price,
          }
        else:
          draft[key] = {
            'quantity': quantity,
            'unit_price': unit_price,
          }

        request.session[draft_key] = draft
        request.session.modified = True
        messages.success(request, f'Đã thêm vào hóa đơn tạm: "{book.title or "(không tên)"}" (+{quantity}).')
        return redirect(request.path)

      if action == 'confirm_invoice':
        if not draft:
          messages.error(request, 'Hóa đơn tạm đang trống. Vui lòng thêm sách trước khi xác nhận.')
          return redirect(request.path)

        try:
          user = User.objects.get(id2=user_id)
        except User.DoesNotExist:
          messages.error(request, 'Tài khoản không tồn tại. Vui lòng đăng nhập lại.')
          return redirect('/user/login/')

        book_ids = []
        for k in draft.keys():
          try:
            book_ids.append(int(k))
          except Exception:
            pass

        books_by_id = {b.id2: b for b in Book.objects.filter(id2__in=book_ids)}

        total_amount = 0.0
        items = []
        for k, v in draft.items():
          try:
            book_id_int = int(k)
            quantity = int((v or {}).get('quantity') or 0)
            unit_price = int((v or {}).get('unit_price') or 0)
          except Exception:
            continue
          if quantity <= 0 or unit_price <= 0:
            continue
          book = books_by_id.get(book_id_int)
          if not book:
            continue
          line_total = float(quantity * unit_price)
          total_amount += line_total
          items.append((book, quantity, unit_price))

        if not items:
          messages.error(request, 'Hóa đơn tạm không hợp lệ. Vui lòng thêm sách lại.')
          return redirect(request.path)

        try:
          with transaction.atomic():
            invoice = ImportInvoice.objects.create(
              user=user,
              supplier=supplier,
              total_amount=total_amount,
              created_at=date.today(),
            )

            for book, quantity, unit_price in items:
              InvoiceItem.objects.create(
                book=book,
                import_invoice=invoice,
                quantity=quantity,
                price=unit_price,
              )
              Book.objects.filter(id2=book.id2).update(stock=F('stock') + quantity)

            request.session[draft_key] = {}
            request.session.modified = True
        except Exception:
          messages.error(request, 'Xác nhận hóa đơn thất bại. Vui lòng thử lại.')
          return redirect(request.path)

        messages.success(request, f'Đã tạo hóa đơn nhập (#{invoice.id}) với {len(items)} dòng.')
        return redirect(request.path)

      messages.error(request, 'Thao tác không hợp lệ.')
      return redirect(request.path)

    books = (
      Book.objects
      .select_related('category')
      .all()
      .order_by('id2')
    )

    draft_items = []
    draft_total = 0.0
    if draft:
      draft_book_ids = []
      for k in draft.keys():
        try:
          draft_book_ids.append(int(k))
        except Exception:
          pass
      draft_books = (
        Book.objects
        .filter(id2__in=draft_book_ids)
        .select_related('category')
      )
      books_by_id = {b.id2: b for b in draft_books}

      for k, v in draft.items():
        try:
          book_id_int = int(k)
          quantity = int((v or {}).get('quantity') or 0)
          unit_price = int((v or {}).get('unit_price') or 0)
        except Exception:
          continue
        if quantity <= 0 or unit_price <= 0:
          continue
        book = books_by_id.get(book_id_int)
        if not book:
          continue
        line_total = float(quantity * unit_price)
        draft_total += line_total
        draft_items.append({
          'book': book,
          'book_id': book.id2,
          'quantity': quantity,
          'unit_price': unit_price,
          'line_total': line_total,
        })

      draft_items.sort(key=lambda x: x['book_id'])

    return render(request, 'staff/supplier_detail.html', {
        'supplier': supplier,
      'books': books,
      'draft_items': draft_items,
      'draft_total': draft_total,
    })