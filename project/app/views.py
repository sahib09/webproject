from django.shortcuts import render,redirect
from .forms import regform
from .models import register
from django.contrib.auth.decorators import login_required
# Create your views here.
def base(request):
    orm = register.objects.filter(first_Name__startswith ='v')
    return render(request,'base.html',context={'orm':orm})

def about(request):
    return render(request,'about.html', {'ab':'/about'})

def reg(request):
    form =regform()
    if request.method == "POST":
        form = regform(request.POST)
        if form.is_valid():
            form.save(commit='True')
            msg = 'Thank you for your feedback'

            return render(request,'thankyou.html',context={'msg':msg})

    return render(request,'register.html',{'form':form})

def show(request):

    emp = register.objects.all()
    return render(request ,'pricing.html',context={'emp':emp})

def thankyou(request):
    return render(request,'thankyou.html')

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


def update(request, id):
    obj = register.objects.get(id=id)
    if request.method =='POST':
        form = regform(request.POST, instance= obj)
        if form.is_valid():
            form.save(commit=True)
            return redirect('/')
    return render(request, 'update.html', {'obj': obj})

