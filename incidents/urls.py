from django.urls import path
from . import views

urlpatterns = [
# Homepage route
path('', views.home, name='home'),
]