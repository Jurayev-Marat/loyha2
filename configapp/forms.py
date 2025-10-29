from django import forms
from configapp.models import Category, Suppliers, Order_details, Product  # TO'G'RILANDI

class CategoryForm(forms.Form):
    category_name = forms.CharField(max_length=100, label='Category',
                                    widget=forms.TextInput(attrs={"class":"form-control"}))
    description = forms.CharField(label='Description', required=False,
                                  widget=forms.Textarea(attrs={"class":"form-control","rows":5}))

class ProductForm(forms.Form):
    product_name = forms.CharField(max_length=100, label='Product_name', widget=forms.TextInput(attrs={"class":"form-control"}))
    unit_price = forms.DecimalField(label='Product_price', widget=forms.NumberInput(attrs={"class":"form-control"}))
    category = forms.ModelChoiceField(empty_label='Category', label='Category', queryset=Category.objects.all(),
                                      widget=forms.Select(attrs={"class":"form-control"}))
    suppliers = forms.ModelChoiceField(empty_label='Suppliers', label='Suppliers', queryset=Suppliers.objects.all(),
                                       widget=forms.Select(attrs={"class":"form-control"}))
    photo = forms.ImageField()

class SuppliersForm(forms.Form):
    company_name = forms.CharField(max_length=100, label='Company Name', widget=forms.TextInput(attrs={"class":"form-control"}))
    contact_name = forms.CharField(max_length=100, label='Contact Name', widget=forms.TextInput(attrs={"class":"form-control"}))
    contact_title = forms.CharField(max_length=100, label='Contact Title', widget=forms.TextInput(attrs={"class":"form-control"}))
    address = forms.CharField(max_length=250, label='Address', widget=forms.Textarea(attrs={"class":"form-control"}))
    city = forms.CharField(max_length=180, label='City', widget=forms.TextInput(attrs={"class":"form-control"}))
    region = forms.CharField(max_length=100, label='Region', widget=forms.TextInput(attrs={"class":"form-control"}))
    country = forms.CharField(max_length=100, label='Country', widget=forms.TextInput(attrs={"class":"form-control"}))
    phone = forms.CharField(max_length=14, label='Phone', widget=forms.TextInput(attrs={"class":"form-control"}))

class Order_detailsForm(forms.Form):
    product = forms.ModelChoiceField(empty_label='Product', label='Product', queryset=Product.objects.all(),
                                     widget=forms.Select(attrs={"class":"form-control"}))
    unit_price = forms.DecimalField(label='Unit Price', widget=forms.NumberInput(attrs={"class":"form-control"}))
    quantity = forms.IntegerField(label='Quantity', widget=forms.NumberInput(attrs={"class":"form-control"}))  # TO'G'RILANDI

class OrdersForm(forms.Form):
    order_date = forms.DateTimeField(label='Order Date', widget=forms.DateTimeInput(attrs={"class":"form-control"}))
    required_date = forms.DateTimeField(label='Required Date', widget=forms.DateTimeInput(attrs={"class":"form-control"}))  # TO'G'RILANDI
    order_dtls = forms.ModelChoiceField(empty_label='Order Details', label='Order Details', queryset=Order_details.objects.all(),
                                        widget=forms.Select(attrs={"class":"form-control"}))