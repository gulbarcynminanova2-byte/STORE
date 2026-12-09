from django.shortcuts import render
from .models import Product, ProductCategory


def index(request):
    categories = ProductCategory.objects.all()
    products = Product.objects.all()

    context = {
        'categories': categories,
        'products': products,
    }

    return render(request, 'products/index.html', context)


def products(request):
    categories = ProductCategory.objects.all()
    products = Product.objects.all()

    category_id = request.GET.get('category')

    if category_id:
        products = products.filter(category_id=category_id)

    context = {
        'categories': categories,
        'products': products,
    }

    return render(request, 'products/products.html', context)