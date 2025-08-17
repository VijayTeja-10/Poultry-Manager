from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def plan(request):
    return render(request,'scale poultry.html')