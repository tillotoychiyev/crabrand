from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator

from django.http import HttpRequest, HttpResponse

from .models import Car, Category, Comment, BookMark
from .forms import CarForm, CommentForm

def home(request: HttpRequest):

    categories = Category.objects.all()

    if request.user.is_authenticated:
        if request.GET.get('cars'):
            cars = []
            bookmarks = BookMark.objects.filter(user=request.user)
            for bookmark in bookmarks:
                car = bookmark.car
                car.like = True
                cars.append(car)
        else:
            cars = Car.objects.all()
            for car in cars:
                res = car.bookmarks.filter(user=request.user).exists()
                if res:
                    car.like = True
    else:

        cars = Car.objects.all()
    paginator = Paginator(cars, 2)
    page = paginator.page(request.GET.get('page', 1))
    context = {
        'page':page,
        'categories':categories,
        'title': 'INOMARKA AVTOSALON'
    }
    return render(request, 'main/index.html', context)

def car_by_category(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(id=category_id)
    cars = Car.objects.filter(category=category)
    context = {
        'cars':cars,
        'categories':categories,
        'title':category.name
    }
    return render(request, 'main/index.html', context)

def car_detail(request, car_id: int):
    categories = Category.objects.all()
    car = get_object_or_404(Car, id=car_id)
    comments = Comment.objects.filter(car=car)
    context = {
        'categories':categories,
        'car':car,
        'title':car.name,
        'form':CommentForm(),
        'comments':comments
    }
    return render(request, 'main/detail.html', context)

def add_car(request: HttpRequest):
    if request.user.is_staff:
        if request.method == 'POST':
            form = CarForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                car = form.save()
                messages.success(request, "Avtomobil muvoffaqiyatli qo'shildi!!!")
                return redirect('detail', car_id=car.id)
        else:
            form = CarForm()
        context = {
            'form':form
        }
        return render(request, 'main/add_car.html', context)
    else:
        return redirect('home')

def update_car(request, pk: int):
    if request.user.is_staff:
        car = get_object_or_404(Car, id=pk)
        if request.method == 'POST':
            form = CarForm(data=request.POST, files=request.FILES, instance=car)
            if form.is_valid():
                form.save()
                return redirect('detail', car_id=car.id)
        form = CarForm(instance=car)
        context = {
            'form': form
        }
        return render(request, 'main/add_car.html', context)
    else:
        return redirect('home')

def delete_car(request, pk: int):
    if request.user.is_staff:
        car = get_object_or_404(Car, id=pk)
        if request.method == 'POST':
            car.delete()
            messages.success(request, "Avtomobil muvaffaqiyatli o'chirildi!!!")
            return redirect('home')
        context = {
            'car':car
        }
        messages.error(request, "Siz aynan shu avtomobilni o'chirmoqchimisz ?")
        return render(request, 'main/confirm_delete.html', context)
    else:
        return redirect('home')

def about(request: HttpRequest):
    return render(request, 'main/about.html')

# -------------- start comment --------------------

def created_comment(request, car_id):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = CommentForm(data=request.POST)
            if form.is_valid():
                car = get_object_or_404(Car, id=car_id)
                comment = form.save(commit=False)
                comment.car = car
                comment.user = request.user
                comment.save()
        return redirect('detail', car_id=car_id)
    else:
        return redirect('home')

@login_required(login_url='home')
def update_comment(request: HttpRequest, comment_id: int):
    comment = car = get_object_or_404(Comment, id=comment_id)
    if comment.user == request.user:
        if request.method == 'POST':
            form = CommentForm(data=request.POST, instance=comment)
            if form.is_valid():
                form.save(commit=False)
                comment.edited = True
                comment.save()
                return redirect('detail', car_id=comment.car.id)
        else:
            form = CommentForm(instance=comment)
        context = {
                'form':form
            }
        return render(request, 'main/update_comment.html', context)
    else:
        return redirect('detail', car_id=comment.car.id)

@login_required(login_url='home')
def delete_comment(request: HttpRequest, comment_id: int, car_id:int):
    comment = car = get_object_or_404(Comment, id=comment_id)
    if comment.user == request.user or request.user.is_superuser:
        comment.delete()
    return redirect('detail', car_id=car_id)


# -------------- start bookmark --------------------

@login_required(login_url='home')
def add_bookmark(request, car_id:int):
    car = get_object_or_404(Car, pk=car_id)
    bookmark, created = BookMark.objects.get_or_create(car=car, user=request.user)
    if not created:
        bookmark.delete()
    current_page = request.META.get('HTTP_REFERER', 'home')
    return redirect(current_page)

# -------------- end bookmark --------------------

