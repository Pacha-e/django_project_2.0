from django.shortcuts import render, redirect
from django.views.generic import TemplateView
from django.views import View
from django import forms
from django.http import HttpResponseRedirect


# ===== STATIC PAGES =====
class HomePageView(TemplateView):
    template_name = "pages/home.html"


class AboutPageView(TemplateView):
    template_name = "pages/about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "title": "About us - Online Store",
            "subtitle": "About us",
            "description": "This is an Online Store project built with Django.",
            "author": "Developed by: Emmanuel Hernández",
        })
        return context


class ContactPageView(TemplateView):
    template_name = "pages/contact.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "title": "Contact - Online Store",
            "email": "hihb.emmanuel@gmail.com",
            "address": "Sabaneta, Antioquia, Colombia",
            "phone": "+57 311 227 3342",
        })
        return context


# ===== PRODUCT DATA =====
class Product:
    products = [
        {"id": "1", "name": "TV", "description": "Best TV", "price": 250.00},
        {"id": "2", "name": "iPhone", "description": "Best iPhone", "price": 999.00},
        {"id": "3", "name": "Chromecast", "description": "Best Chromecast", "price": 49.99},
        {"id": "4", "name": "Glasses", "description": "Best Glasses", "price": 150.00},
    ]


# ===== PRODUCT VIEWS =====
class ProductIndexView(View):
    template_name = "pages/products/index.html"

    def get(self, request):
        viewData = {
            "title": "Products - Online Store",
            "subtitle": "List of products",
            "products": Product.products,
        }
        return render(request, self.template_name, viewData)


class ProductShowView(View):
    template_name = "pages/products/show.html"

    def get(self, request, id):
        try:
            product = Product.products[int(id) - 1]
        except (IndexError, ValueError):
            return HttpResponseRedirect('/')
        
        viewData = {
            "title": product["name"] + " - Online Store",
            "subtitle": product["name"] + " - Product information",
            "product": product,
        }
        return render(request, self.template_name, viewData)


# ===== FORM =====
class ProductForm(forms.Form):
    name = forms.CharField(required=True)
    price = forms.FloatField(required=True)

    def clean_price(self):
        price = self.cleaned_data.get("price")
        if price is not None and price <= 0:
            raise forms.ValidationError("Price must be greater than zero.")
        return price


# ===== CREATE PRODUCT =====
class ProductCreateView(View):
    template_name = "pages/products/create.html"

    def get(self, request):
        form = ProductForm()
        viewData = {
            "title": "Create product",
            "form": form,
        }
        return render(request, self.template_name, viewData)

    def post(self, request):
        form = ProductForm(request.POST)
        if form.is_valid():
            new_product = {
                "id": str(len(Product.products) + 1),
                "name": form.cleaned_data["name"],
                "description": "New product",
                "price": form.cleaned_data["price"],
            }
            Product.products.append(new_product)
            return redirect("success")
        
        viewData = {
            "title": "Create product",
            "form": form,
        }
        return render(request, self.template_name, viewData)


# ===== SUCCESS PAGE =====
class ProductSuccessView(TemplateView):
    template_name = "pages/products/success.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "title": "Product Created",
            "message": "Product created successfully!",
        })
        return context
