# from django.urls import path
# from . import views

# urlpatterns = [
#     path('<str:room_name>/', views.room, name='room'),
# ]
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views



urlpatterns = [
    path('index', views.index, name='index'),  # trailing slash!
   path('register/', views.register_view, name='register'),
    # path('login/', views.login_view, name='login'),
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('index/', views.index, name='index'),  # trailing slash!
    path('room/<str:room_name>/', views.room, name='room'),
    # path("room/", views.room, name="room"),  # Th
]

