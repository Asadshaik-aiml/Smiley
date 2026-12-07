from django.urls import path
from . import views

urlpatterns = [
    path('', views.smiley, name='smiley'),
]