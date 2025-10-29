from django.contrib import admin
from configapp.models import Category, Product, Order_details, Orders, Suppliers

admin.site.register([Category, Product, Order_details, Orders, Suppliers])