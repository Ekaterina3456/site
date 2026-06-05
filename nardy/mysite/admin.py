from django.contrib import admin
from .models import HomePage, PostFederation, Calendar, School, MediaFiles, HomePage


@admin.register(HomePage)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title',)

@admin.register(PostFederation)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title',)

@admin.register(Calendar)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title',)

@admin.register(School)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title',)

@admin.register(MediaFiles)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title',)