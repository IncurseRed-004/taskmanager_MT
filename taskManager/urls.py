from django.urls import path
from django.contrib.auth import views as auth_views
from taskManager import views

urlpatterns = [
    path('', views.allTasks, name='alltasks'),
    path('alltasks/', views.allTasks, name='alltasks'),
    path('addTask/', views.addTask, name='addTask'),
    path('taskDetails/<int:pk>/', views.taskDetails, name='taskDetails'),
    path('updateTask/<int:pk>/', views.updateTask, name='updateTask'),
    path('deleteTask/<int:pk>/', views.deleteTask, name='deleteTask'),
    path('toggleTask/<int:pk>/', views.toggleTask, name='toggleTask'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]