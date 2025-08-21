from django.shortcuts import get_object_or_404,render,redirect
from .models import Category,Product
from django.http import HttpResponse
from .forms import RegistrationForms,LoginForm
from django.contrib.auth import login,logout




# Create your views here.
def index(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    context = {
        'clothes':products,
        'categores':categories,
    }
    return render(request,'home.html',context)

def base(request):
    categories = Category.objects.all()
    context = {
        'categories':categories,
    }
    return render(request,'base.html',context)


def category(request,category_id):
    categories = Category.objects.all()
    category = get_object_or_404(Category,id=category_id)
    products = Product.objects.filter(category=category_id)
    # print(categories)
    # print('==========================================')
    # print(category)
    # print(product)
    # return HttpResponse(category.id,product)
    context = {
        'products':products,
        'categories':categories,
        'category':category
    }
    return render(request,'category.html',context)

def regis(request):
    if request.method=='POST':
        forms = RegistrationForms(request.POST)
        if forms.is_valid():
            user = forms.save()
            login(request,user)
            return redirect('home')
    else:
        forms = RegistrationForms()
    context = {
            'forms':forms
        }
    return render(request,'registration.html',context)


def log_in(request):
    if request.method=='POST':
        forms = LoginForm(request,request.POST)
        if forms.is_valid():#
            user = forms.get_user()
            login(request,user)
            return redirect('home')
    else:
        forms = LoginForm()
    context = {
        'forms':forms
    }
    return render(request,'login.html',context)


def log_out(request):
    logout(request)
    return redirect('home')
