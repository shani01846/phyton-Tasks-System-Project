"""
URL configuration for finalProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from TasksSystem import views
urlpatterns = [
    path('', views.register, name="profile"),
    path('register/', views.register, name="register"),
    path('profile/', views.user_profile, name='profile'),  # דף פרופיל
    path('createTeam/', views.create_team, name='create_team'),
    path('tasks/', views.task_list, name='task_list'),  # רשימת משימות
    path('tasks/create/', views.create_task, name='create_task'),  # יצירת משימה
    path('tasks/edit/<int:task_id>/', views.edit_task, name='edit_task'),  # עריכת משימה
    path('tasks/delete/<int:task_id>/', views.delete_task, name='delete_task'),  # מחיקת משימה
    path('tasks/assign/<int:task_id>/', views.assign_task, name='assign_task'),  # הקצאת משימה

]
