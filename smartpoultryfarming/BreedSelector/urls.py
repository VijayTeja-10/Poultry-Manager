from django.urls import path
from . import views
urlpatterns = [
    path('',views.appview,name='BreedSelector'),
    path('display/',views.display,name='display'),
]