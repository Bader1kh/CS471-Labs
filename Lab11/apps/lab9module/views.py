from django.db.models import Avg, Count, Max, Min, Q, Sum
from django.shortcuts import render

from .models import Book, Publisher


def task1(request):
    books = list(Book.objects.select_related('publisher'))
    total_quantity = Book.objects.aggregate(total=Sum('quantity'))['total'] or 0

    for book in books:
        book.availability_percentage = (
            book.quantity * 100 / total_quantity
            if total_quantity else 0
        )

    return render(request, 'lab9module/task1.html', {'books': books})


def task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book__quantity')
    )
    return render(request, 'lab9module/publishers.html', {
        'publishers': publishers,
        'task': 'stock',
    })


def task3(request):
    publishers = Publisher.objects.annotate(
        oldest_pubdate=Min('book__pubdate')
    )
    return render(request, 'lab9module/publishers.html', {
        'publishers': publishers,
        'task': 'oldest',
    })


def task4(request):
    publishers = Publisher.objects.annotate(
        average_price=Avg('book__price'),
        minimum_price=Min('book__price'),
        maximum_price=Max('book__price'),
    )
    return render(request, 'lab9module/publishers.html', {
        'publishers': publishers,
        'task': 'prices',
    })


def task5(request):
    # "Highly rated" is treated as rating 4 or higher.
    publishers = Publisher.objects.annotate(
        highly_rated_count=Count(
            'book',
            filter=Q(book__rating__gte=4),
        ),
        highly_rated_quantity=Sum(
            'book__quantity',
            filter=Q(book__rating__gte=4),
        ),
    )
    return render(request, 'lab9module/publishers.html', {
        'publishers': publishers,
        'task': 'ratings',
    })


def task6(request):
    publishers = Publisher.objects.annotate(
        matching_count=Count(
            'book',
            filter=Q(
                book__price__gt=50,
                book__quantity__gte=1,
                book__quantity__lt=5,
            ),
        )
    )
    return render(request, 'lab9module/publishers.html', {
        'publishers': publishers,
        'task': 'matching',
    })