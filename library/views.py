from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from .models import Book, Reader

# Перевірка: чи користувач НЕ є просто читачем (має доступ до списку читачів)
def is_librarian(user):
    return user.is_superuser or not user.groups.filter(name='Readers').exists()


@login_required
def book_list_view(request):
    mode = request.GET.get('mode', 'all')
    
    if mode == 'available':
        # Книги у наявності (поле reader порожнє)
        books = Book.objects.filter(reader__isnull=True)
    else:
        # Усі книги
        books = Book.objects.all()
        
    return render(request, 'library/books.html', {'books': books, 'mode': mode})


@login_required
@user_passes_test(is_librarian, login_url='book_list') # Читачів з групи Readers сюди не пустить
def reader_list_view(request):
    readers = Reader.objects.all()
    return render(request, 'library/readers.html', {'readers': readers})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('book_list')
    else:
        form = AuthenticationForm()
    return render(request, 'library/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')