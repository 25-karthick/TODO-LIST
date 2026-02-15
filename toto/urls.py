from django.urls import path
from . import views


urlpatterns= [
    path('add/', views.addTask, name='addTask'),
    path('mark_as_done/<int:pk>/' ,views.completed, name='mark_as_done'),
    path('mark_as_undone/<int:pk>/' ,views.notcompleted, name='mark_as_undone'),
    path('edittask/<int:pk>/' , views.editTask ,name='EditTask'),
    path('delete_task/<int:pk>/', views.deletetask , name='DeleteTask'),
]