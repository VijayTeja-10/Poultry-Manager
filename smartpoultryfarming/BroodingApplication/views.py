from django.shortcuts import render
from django.http import HttpResponse
from .models import AiModel
# Create your views here.
def appview(request):
    return render(request,'brood.html')
def display(request):
    Model=AiModel(
        request.GET['environmentaldata'],
        request.GET['Typeofbreed'],
        request.GET['Typeoffeed'],
        request.GET['Health'],
        request.GET['other']
    )
    x=Model.process().replace('**','<br>')\
                    .replace('*','')
    
    return render(request,'brood.html',{'response':x})
