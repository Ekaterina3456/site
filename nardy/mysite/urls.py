from os import name

from django.urls import path
from . import views

urlpatterns = [
    path('info/', views.info, name='info'),
    path('events/', views.CalendarView.as_view()),
    path('events/', views.events, name='events'),
    path('photo/', views.MediaFilesView.as_view()),
    path('photo/', views.media, name='photo'),
    path('', views.HomePageView.as_view()),
    path('', views.index,),
    path('federation/', views.FederationView.as_view()),
    # path('', views.MenuView.as_view()),
    path('federation/', views.federation_about, name='federation'),
    path('school/', views.SchoolView.as_view()),
    path('school/', views.school, name='school'),
    path('<int:pk>/', views.HomePageDetail.as_view())
]