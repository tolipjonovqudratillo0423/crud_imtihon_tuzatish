from django.shortcuts import render,redirect
from .models import *

from django.http import HttpResponse
# Create your views here.
def home(request):
    context = {
        "data" : Ads.objects.all()
    }
    return render(request,'index.html',context=context)
def delete (request):
    pass
def edit(request,id):
    old = {
        "old" : Ads.objects.filter(id=request.GET.get("id")).first()
    }

    if request.method == "POST":
        try:
            data = Ads.objects.get(id=id)
            data.title = request.POST.get("title")
            data.content = request.POST.get("content")
            data.author = request.POST.get("author")
            data.image = request.FILES.get("image")
            data.is_published = request.POST.get("is_published")
            data.save()
            return redirect("home")
        except:
            return HttpResponse("Ad topilmadi")
        
    return render(request,"edit.html",context=old)