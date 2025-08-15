from django.shortcuts import render,redirect

from .forms import SignUpform

# Create your views here.
def Login_form(request):
    form = SignUpform()
    if request.method == "POST":
        form = SignUpform(request.POST)
        if form.is_valid():

            form.save()


    return render(request,'signup.html',{'form':form})