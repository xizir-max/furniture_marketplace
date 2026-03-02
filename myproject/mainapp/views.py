from django.shortcuts import render
from .models import *

def index(request):
    template = 'mainapp/index.html'
    context = {}
    return render(request, template, context)

def about(request):
    template = 'mainapp/about.html'
    context = {}
    return render(request, template, context)

def blog(request):
    template = 'mainapp/blog.html'
    context = {}
    return render(request, template, context)

def cart(request):
    template = 'mainapp/cart.html'
    context = {}
    return render(request, template, context)

def checkout(request):
    template = 'mainapp/checkout'
    context = {}
    return render(request, template, context)

def contact(request):
    template = 'mainapp/contact.html'
    context = {}
    return render(request, template, context)

def services(request):
    template = 'mainapp/services.html'
    context = {}
    return render(request, template, context)

def shop(request):
    template = 'mainapp/shop.html'
    context = {
        'products': Product.objects.all()
    }
    return render(request, template, context)

def thank_you(request):
    template = 'mainapp/thank_you.html'
    context = {}
    return render(request, template, context)
