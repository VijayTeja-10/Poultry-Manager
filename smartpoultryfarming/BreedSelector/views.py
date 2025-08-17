from django.shortcuts import render
from django.http import HttpResponse
from .models import AiModel
# Create your views here.
def appview(request):
    return render(request,'breed.html')
def display(request):
    Model=AiModel(
        request.GET['purpose'],
        request.GET['climate'],
        request.GET['location'],
        request.GET['space'],
        request.GET['other']
    )
    x=Model.process()

    return render(request,'breed.html',{'response':x.replace("\n", "<br>")})

