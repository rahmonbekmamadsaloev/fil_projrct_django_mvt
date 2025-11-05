from django.urls import path
from .views import *

urlpatterns = [
  
    path ('all_movie',views_list_movie, name='all_movie'),
    path ('info_film',views_list_movie1, name='info_film'),
    path('register/',register ,name='register'),
    path('login/',login_view, name='login'),
    path('logout_view',logout_view,name="logout_view"),
]
