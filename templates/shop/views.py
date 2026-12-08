from django.shortcuts import get_object_or_404, render

from .models import Product


def index(request):
    products = Product.objects.all()
    return render(request, "shop/index.html", {"products": products})


def product_detail(request, pk):
    # Берем товар по его ID (pk) или выдаем ошибку 404, если его нет
    product = get_object_or_404(Product, pk=pk)
    return render(request, "shop/product_detail.html", {"product": product})
