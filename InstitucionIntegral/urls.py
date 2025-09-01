from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.pagina_publica, name='pagina_publica'),
    path('login/', views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='pagina_publica'), name='logout'),
    path('dashboard/', views.dashboard_administrativo, name='dashboard_administrativo'),
    path('director/', views.dashboard_director, name='dashboard_director'),
    path('profesor/', views.dashboard_profesor, name='dashboard_profesor'),
    path('estudiante/', views.dashboard_estudiante, name='dashboard_estudiante'),
]
