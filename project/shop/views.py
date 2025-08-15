from django.shortcuts import render,redirect
from .forms import product_form
from .models import product
from django.contrib.auth.decorators import login_required
# Create your views here.
def base(request):
    orm = product.objects.all()
    return render(request,'base1.html',context={'orm':orm})

def about(request):
    return render(request,'about.html', {'ab':'/about'})

def product_reg(request):
    form =product_form()
    if request.method == "POST":
        form = product_form(request.POST)
        if form.is_valid():
            form.save(commit='True')
            msg1 = 'You just add one Product '

            return render(request,'thankyou.html',context={'msg':msg1})

    return render(request,'product_reg.html',{'form':form})

def show(request):

    emp = register.objects.all()
    return render(request ,'pricing.html',context={'emp':emp})

def thankyou1(request):
    return render(request,'thankyou1.html')
@login_required()
def show1(request):

    emp = register.objects.all()#query set
    return render(request ,'pricing.html',context={'emp1':emp})

      #'''def update_view(request, id):
        #    #emp = register.objects.get(id=id)
            #if request.method == 'POST':
                #form = regform(request.POST, instance=emp)
                #if form.is_valid():
                    #form.save(commit=True)
                #return redirect('/pricing/')
            #return render(request,'update.html', {'emp':emp})'''

def delete_view(request,id):
    Employee = register.objects.get(id=id)
    Employee.delete()
    return redirect('/pricing/')



def update(request,id):
    obj = register.objects.get(id=id)
    if request.method =='POST':
        form = regform(request.POST,instance= obj)
        if form.is_valid():
            form.save(commit=True)
            return redirect('/')
    return render(request,'update.html',{'obj':obj})


def show_product(request):

    emp = product.objects.all()
    return render(request ,'pricing.html',context={'emp':emp})