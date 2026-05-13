from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db.models import Q, Count, Sum, Avg, Max, Min, ExpressionWrapper, FloatField, F
from .models import Book, Publisher, Author, LibraryBook
from .forms import BookForm

def index(request): 
    return render(request, "bookmodule/index.html") 
def list_books(request): 
    return render(request, 'bookmodule/list_books.html') 
def viewbook(request, bookId): 
    return render(request, 'bookmodule/one_book.html') 
def aboutus(request): 
    return render(request, 'bookmodule/aboutus.html')
def links(request):
    return render(request, "bookmodule/links.html")
def formatting(request):
    return render(request, "bookmodule/formatting.html")
def listing(request):
    return render(request, "bookmodule/listing.html")
def tables(request):
    return render(request, "bookmodule/tables.html")

def __getBooksList(): 
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'} 
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'} 
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'} 
    return [book1, book2, book3]
def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        # now filter
        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): contained = True
            if not contained and isAuthor and string in item['author'].lower(): contained = True
            if contained: newBooks.append(item)
        return render(request, 'bookmodule/bookList.html', {'books':newBooks})
    return render(request, "bookmodule/search.html")

def simple_query(request): 
    mybooks=Book.objects.filter(title__icontains='and') # <- multiple objects 
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})

def complex_query(request): 
    mybooks=Book.objects.filter(author__isnull = 
    False).filter(title__icontains='and').filter(edition__gte = 2).exclude(price__lte = 100)[:10] 
    if len(mybooks)>=1: 
        return render(request, 'bookmodule/bookList.html', {'books':mybooks}) 
    else: 
        return render(request, 'bookmodule/index.html')
    
def lab8_task1(request):
    mybooks = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def lab8_task2(request):
    mybooks = Book.objects.filter(
        Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})
def lab8_task3(request):
    mybooks = Book.objects.filter(
        #العلامه يعني النقاعد انفي  عكس التاسك الي قبله
        ~Q(edition__gt=3) & ~(Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})
def lab8_task4(request):
    #here i orderd by alphabitcal simple one
    mybooks = Book.objects.order_by('title')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def lab8_task5(request):
    data = Book.objects.aggregate(
        total_books=Count('id'),#count books
        total_price=Sum('price'),#sum price of books all of thme
        avg_price=Avg('price'),#avg
        max_price=Max('price'),
        min_price=Min('price'),
    )
    return render(request, 'bookmodule/task5.html', {'data': data})


# Lab 9 views - using LibraryBook instead of Book
def lab9_task1(request):
    total = LibraryBook.objects.aggregate(total=Sum('quantity'))['total'] or 1
    books = LibraryBook.objects.annotate(
        percentage=ExpressionWrapper(
            F('quantity') * 100.0 / total,
            output_field=FloatField()
        )
    )
    return render(request, 'bookmodule/lab9_task1.html', {'books': books, 'total': total})

def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('librarybook__quantity')
    )
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})

def lab9_task3(request):
    publishers = Publisher.objects.annotate(
        oldest_pubdate=Min('librarybook__pubdate')
    )
    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('librarybook__price'),
        min_price=Min('librarybook__price'),
        max_price=Max('librarybook__price')
    )
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})

def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('librarybook', filter=Q(librarybook__rating__gte=4))
    )
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})

def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        book_count=Count(
            'librarybook',
            filter=Q(librarybook__price__gt=50) & Q(librarybook__quantity__lt=5) & Q(librarybook__quantity__gte=1)
        )
    )
    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})


def lab10_p1_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_p1_listbooks.html', {'books': books})

def lab10_p1_addbook(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        edition = request.POST.get('edition')
        Book.objects.create(title=title, author=author, price=price, edition=edition)
        return redirect('/books/lab9_part1/listbooks')
    return render(request, 'bookmodule/lab10_p1_addbook.html')

def lab10_p1_editbook(request, id):
    book = Book.objects.get(id=id)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = request.POST.get('price')
        book.edition = request.POST.get('edition')
        book.save()
        return redirect('/books/lab9_part1/listbooks')
    return render(request, 'bookmodule/lab10_p1_editbook.html', {'book': book})
def lab10_p1_deletebook(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/books/lab9_part1/listbooks')
#=================================================================================================================
#=================================================================================================================
#=================================================================================================================
#=================================================================================================================
#=================================================================================================================
def lab10_p2_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab10_p2_listbooks.html', {'books': books})

def lab10_p2_addbook(request):
    form = BookForm()
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/books/lab9_part2/listbooks')
    return render(request, 'bookmodule/lab10_p2_addbook.html', {'form': form})

def lab10_p2_editbook(request, id):
    book = Book.objects.get(id=id)
    form = BookForm(instance=book)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('/books/lab9_part2/listbooks')
    return render(request, 'bookmodule/lab10_p2_editbook.html', {'form': form, 'book': book})

def lab10_p2_deletebook(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/books/lab9_part2/listbooks')