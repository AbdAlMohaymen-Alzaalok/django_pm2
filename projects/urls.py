from django.urls import path
from . import views
urlpatterns = [
path('',views.ListProjects.as_view(),name='list'),
path('create/',views.CreateProject.as_view(),name='create_project'),
path('update/<int:pk>/',views.UpdateProject.as_view(),name='update_project'),
path('delete/<int:pk>/',views.DeleteProject.as_view(),name='delete_project'),
path('create/task/',views.CreateTask.as_view(),name='create_task'),
path('update/task/<int:pk>/',views.UpdateTask.as_view(),name='update_task'),
path('delete/task/<int:pk>/',views.DeleteTask.as_view(),name='delete_task'),
]
