from django.shortcuts import render, redirect
from configapp.models import Category, Product, Suppliers, Order_details, Orders  # TO'G'RILANDI
from configapp.forms import CategoryForm, ProductForm, SuppliersForm, Order_detailsForm, OrdersForm  # TO'G'RILANDI

def index(request):
    cat = Category.objects.all()
    pro = Product.objects.all()
    content = {
        "cat": cat,
        "pro": pro,
    }
    return render(request, 'index.html', content)

def category(request, pk):
    pro = Product.objects.filter(category=pk)
    category = Category.objects.all()
    content = {
        "pro": pro,
        "category": category
    }
    return render(request, 'category.html', content)

def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            Category.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = CategoryForm()
    return render(request, 'add_category.html', {'form': form})

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            Product.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = ProductForm()
    return render(request, "add_product.html", {"form": form})

def add_suppliers(request):
    if request.method == 'POST':
        form = SuppliersForm(request.POST)
        if form.is_valid():
            Suppliers.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = SuppliersForm()
    return render(request, "add_suppliers.html", {"form": form})

def add_order_details(request):
    if request.method == 'POST':
        form = Order_detailsForm(request.POST)
        if form.is_valid():
            Order_details.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = Order_detailsForm()
    return render(request, "add_order_details.html", {"form": form})

def add_orders(request):
    if request.method == 'POST':
        form = OrdersForm(request.POST)
        if form.is_valid():
            Orders.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = OrdersForm()
    return render(request, "add_orders.html", {"form": form})  # TO'G'RILANDI