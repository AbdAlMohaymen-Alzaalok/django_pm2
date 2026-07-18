from django.contrib import admin
from . import models
from django.db.models import Count

@admin.register(models.Category)
class AdminCategory(admin.ModelAdmin):
    list_per_page = 3

@admin.register(models.Project)
class AdminProject(admin.ModelAdmin):
    list_display = ['title','created_at','user','statues','category','task_count']
    list_per_page = 3
    list_select_related = ['user','category']
    list_editable = ['statues','category']

    def task_count(self,obj):
        return obj.task_count

    def get_queryset(self, request):
        query=super().get_queryset(request)
        query=query.annotate(task_count=Count('task'))
        return query

@admin.register(models.Task)
class AdminTask(admin.ModelAdmin):
    list_per_page = 3
    list_display = ['description','is_completed','project']
    list_editable = ['is_completed']