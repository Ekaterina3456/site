from django.utils import timezone
from django.shortcuts import render
from django.views.generic.base import View
from .models import HomePage, PostFederation, Calendar, School, MediaFiles

def index(request):
    return render(request, 'my_site/index.html')

def federation_about(request):
    return render(request, 'my_site/federation.html')

def info(request):
    return render(request, 'my_site/info.html')

def events(request):
    return render(request, 'my_site/events.html')

def media(request):
    return render(request, 'my_site/media.html')

def school(request):
    return render (request, 'my_site/school.html')

class HomePageView(View):
    """Данный класс позволяет выводить записи на странице сайта"""
    def get(self, request):
        posts = HomePage.objects.all()
        return render(request, 'my_site/index.html', {'post_list': posts})
    """Функция render() - объединяет шаблон со словарём и возвращает 
    объект с отображаемым текстом и содержимым"""

class HomePageDetail(View):
    """Класс для отображения записи на отдельной странице"""
    def get(self, request, pk):
        post = HomePage.objects.get(id=pk)
        return render(request, 'my_site/home_detail.html',{'home_post': post})

class FederationView(View):
    """Данный класс позволяет выводить записи на странице сайта"""
    def get(self, request):
        posts = PostFederation.objects.all()
        return render(request, 'my_site/federation.html', {'post_list2': posts})



class CalendarView(View):
    """Данный класс позволяет выводить записи на странице сайта"""
    def get(self, request):
        event = Calendar.objects.all()
        return render(request, 'my_site/events.html', {'calendar_list': event})

class SchoolView(View):
    """Данный класс позволяет выводить записи на странице сайта"""
    def get(self, request):
        school = School.objects.all()
        return render(request, 'my_site/school.html', {'school_list': school})

class MediaFilesView(View):
    """Данный класс позволяет выводить записи на странице сайта"""
    def get(self, request):
        photo = MediaFiles.objects.all()
        return render(request, 'my_site/media.html', {'media_list': photo})