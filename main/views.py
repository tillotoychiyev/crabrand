from django.shortcuts import render, redirect

from django.http import HttpRequest, HttpResponse

from .models import Car, Category, Comment
from .forms import CarForm, CommentForm

def home(request: HttpRequest):
    categories = Category.objects.all()
    cars = Car.objects.all()

    context = {
        'cars':cars,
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
    car = Car.objects.get(id=car_id)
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
        car = Car.objects.get(pk=pk)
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
        car = Car.objects.get(pk=pk)
        if request.method == 'POST':
            car.delete()
            return redirect('home')
        context = {
            'car':car
        }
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
                car = Car.objects.get(pk=car_id)
                comment = form.save(commit=False)
                comment.car = car
                comment.user = request.user
                comment.save()
        return redirect('detail', car_id=car_id)
    else:
        return redirect('home')


# -------------- end comment --------------------

