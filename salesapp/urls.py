# (PART IV) Create this new file in your 'salesapp' folder

from django.urls import path
from . import views

urlpatterns = [
    # / → Homepage
    path('', views.homepage_view, name='home'),
    # /login/ → Login Page
    path('login/', views.login_view, name='login'),
    # /about/ → About Us Page
    path('about/', views.about_view, name='about'),
    # /contact/ → Contact Us Page
    path('contact/', views.contact_view, name='contact'),
]