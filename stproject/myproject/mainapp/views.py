from django.shortcuts import render,redirect
from django.http import HttpResponse   
from .models import UserInfo
from django.contrib import messages

# Create your views here.
def index(request):
     return render(request,'index.html')
def form(request):
     return render(request,'form.html')
def form(request):
     if request.method=='POST':
          name=request.POST.get('name')
          fname=request.POST.get('fname')
          email=request.POST.get('email')
          contact=request.POST.get('contact')
          address=request.POST.get('address')
          password=request.POST.get('password')
          reg=UserInfo(name=name,fname=fname,email=email,contact=contact,address=address,password=password)
          reg.save()
          messages.success(request,'user registered successfully')
          return redirect('index')
     
     return render(request,'form.html')
     
def viewdata(request):
     users=UserInfo.objects.all()
     return render(request,'viewdata.html',{'users':users}) 
def deletedata(request,id):
     user=UserInfo.objects.get(id=id)
     user.delete()
     return redirect('viewdata')
     
def editdata(request,id):
     user=UserInfo.objects.get(id=id)
     if request.method=='POST':
          user.name=request.POST.get('name')
          user.fname=request.POST.get('fname')
          user.email=request.POST.get('email')
          user.contact=request.POST.get('contact')
          user.address=request.POST.get('address')
          user.password=request.POST.get('password')
          user.save()
          return redirect('viewdata')
     
     return render(request,'editdata.html',{'user':user})
     
     

                                
                                
                    
     