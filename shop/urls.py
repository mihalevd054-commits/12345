from django.urls import path
from django.contrib.auth.views import LoginView
from . import views
from .forms import CustomLoginForm   # импортируем форму входа

urlpatterns = [
    path('', views.GameListView.as_view(), name='home'),
    path('games/add/', views.GameCreateView.as_view(), name='game_create'),
    path('games/<slug:slug>/', views.GameDetailView.as_view(), name='game_detail'),
    path('games/<slug:slug>/edit/', views.GameUpdateView.as_view(), name='game_update'),
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('category/<slug:category_slug>/', views.GameListView.as_view(), name='category_games'),
    path('publishers/', views.PublisherListView.as_view(), name='publisher_list'),
    path('publishers/<int:pk>/', views.PublisherGamesView.as_view(), name='publisher_games'),
    path('register/', views.register, name='register'),
    # Используем нашу форму для входа
    path('login/', LoginView.as_view(authentication_form=CustomLoginForm), name='login'),
]