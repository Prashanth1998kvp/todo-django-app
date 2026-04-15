from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('loginn/', views.loginn, name='loginn'),
    path('signup/', views.signup, name='signup'),
    path('calendar/', views.calendar_page, name='calendar_page'),
    path('api/tasks/', views.task_events, name='task_events'),
    path('todo/<str:date>/', views.todo, name='todo'),
    path('todo/', views.todo_redirect),
    path('delete_todo/<int:srno>/', views.delete_todo, name='delete_todo'),
    path('complete_todo/<int:srno>/', views.complete_todo, name='complete_todo'),
    path('edit_todo/<int:srno>/', views.edit_todo, name='edit_todo'),
    path('signout/', views.signout, name='signout'),
]