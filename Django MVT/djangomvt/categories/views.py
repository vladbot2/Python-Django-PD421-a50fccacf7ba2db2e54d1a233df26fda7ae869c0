from django.shortcuts import render, redirect, get_object_or_404
from django.utils.text import slugify
from unidecode import unidecode
from .models import Category


def show_categories(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})


def add_category(request):
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        is_active = request.POST.get("is_active") == "on"
        image = request.FILES.get("image")

        slug = slugify(unidecode(name))

        Category.objects.create(
            name=name,
            slug=slug,
            description=description,
            is_active=is_active,
            image=image
        )
        return redirect('categories:show_categories')

    return render(request, 'add_category.html')


def edit_category(request, id):
    category = get_object_or_404(Category, id=id)

    if request.method == "POST":
        category.name = request.POST.get("name")
        category.description = request.POST.get("description")
        category.is_active = request.POST.get("is_active") == "on"

        category.slug = slugify(unidecode(category.name))

        if request.FILES.get("image"):
            category.image = request.FILES.get("image")

        category.save()
        return redirect('categories:show_categories')

    return render(request, 'add_category.html', {'category': category})


def delete_category(request, id):
    category = get_object_or_404(Category, id=id)
    category.delete()
    return redirect('categories:show_categories')
