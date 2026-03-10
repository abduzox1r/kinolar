from django.urls import path
from .views import home_page, kinolar_detail

urlpatterns = [
    path('', home_page, name='home'),
    path('kino/<int:pk>/', kinolar_detail, name='kino_detail'),
]