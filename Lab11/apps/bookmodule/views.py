from django.shortcuts import render
from .models import Book
from django.db.models import Q, Count, Sum, Avg, Max, Min
from apps.usermodule.models import Address, Student
from django.shortcuts import get_object_or_404, redirect
from .forms import BookForm



def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")

def aboutus(request):
    return render(request, "bookmodule/aboutus.html")


def html5_links(request):
    return render(request, 'bookmodule/html5/links.html')


def html5_formatting(request):
    return render(request, 'bookmodule/html5/formatting.html')


def html5_listing(request):
    return render(request, 'bookmodule/html5/listing.html')


def html5_tables(request):
    return render(request, 'bookmodule/html5/tables.html')


def __getBooksList():

    book1 = {
        'id': 12344321,
        'title': 'Continuous Delivery',
        'author': 'J.Humble and D. Farley'
    }

    book2 = {
        'id': 56788765,
        'title': 'Reversing: Secrets of Reverse Engineering',
        'author': 'E. Eilam'
    }

    book3 = {
        'id': 43211234,
        'title': 'The Hundred-Page Machine Learning Book',
        'author': 'Andriy Burkov'
    }

    return [book1, book2, book3]


def search(request):

    if request.method == "POST":

        string = request.POST.get('keyword', '').lower()

        isTitle = request.POST.get('option1')

        isAuthor = request.POST.get('option2')

        books = __getBooksList()

        newBooks = []

        for item in books:

            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(
            request,
            'bookmodule/bookList.html',
            {'books': newBooks}
        )

    return render(request, 'bookmodule/search.html')



def simple_query(request):
    books = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': books})


def complex_query(request):
    books = (
        Book.objects.filter(author__isnull=False)
        .filter(title__icontains='and')
        .filter(edition__gte=2)
        .exclude(price__lte=100)[:10]
    )
    if books:
        return render(request, 'bookmodule/bookList.html', {'books': books})
    return render(request, 'bookmodule/index.html')



def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/bookList.html', {'books': books})


def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) &
        (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})


def lab8_task3(request):
    books = Book.objects.filter(
        Q(edition__lte=3) &
        ~(Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})


def lab8_task4(request):
    books = Book.objects.order_by('title')
    return render(request, 'bookmodule/bookList.html', {'books': books})


def lab8_task5(request):
    result = Book.objects.aggregate(
        count=Count('id'),
        total=Sum('price'),
        average=Avg('price'),
        maximum=Max('price'),
        minimum=Min('price'),
    )
    return render(request, 'bookmodule/lab8_stats.html', {'result': result})


def lab8_task7(request):
    cities = Address.objects.annotate(student_count=Count('student'))
    return render(request, 'bookmodule/lab8_cities.html', {'cities': cities})





# Part 1: HTML forms without Django ModelForm

def lab10_part1_list(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_list.html', {
        'books': books, 'part': 'lab9_part1'
    })


def lab10_part1_add(request):
    if request.method == 'POST':
        Book.objects.create(
            title=request.POST.get('title', ''),
            author=request.POST.get('author', ''),
            price=float(request.POST.get('price') or 0),
            edition=int(request.POST.get('edition') or 1),
        )
        return redirect('lab10_part1_list')

    return render(request, 'bookmodule/lab10_manual_form.html', {
        'book': None, 'heading': 'Add Book', 'part': 'lab9_part1'
    })


def lab10_part1_edit(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.title = request.POST.get('title', '')
        book.author = request.POST.get('author', '')
        book.price = float(request.POST.get('price') or 0)
        book.edition = int(request.POST.get('edition') or 1)
        book.save()
        return redirect('lab10_part1_list')

    return render(request, 'bookmodule/lab10_manual_form.html', {
        'book': book, 'heading': 'Edit Book', 'part': 'lab9_part1'
    })


def lab10_part1_delete(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()
        return redirect('lab10_part1_list')

    return render(request, 'bookmodule/lab10_confirm.html', {
        'book': book, 'part': 'lab9_part1'
    })


# Part 2: Django ModelForm with validation

def lab10_part2_list(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_list.html', {
        'books': books, 'part': 'lab9_part2'
    })


def lab10_part2_add(request):
    form = BookForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('lab10_part2_list')

    return render(request, 'bookmodule/lab10_django_form.html', {
        'form': form, 'heading': 'Add Book', 'part': 'lab9_part2'
    })


def lab10_part2_edit(request, id):
    book = get_object_or_404(Book, id=id)
    form = BookForm(request.POST or None, instance=book)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('lab10_part2_list')

    return render(request, 'bookmodule/lab10_django_form.html', {
        'form': form, 'heading': 'Edit Book', 'part': 'lab9_part2'
    })


def lab10_part2_delete(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()
        return redirect('lab10_part2_list')

    return render(request, 'bookmodule/lab10_confirm.html', {
        'book': book, 'part': 'lab9_part2'
    })