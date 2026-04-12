from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Game, Category, Publisher
from django.contrib.auth import login
from .forms import CustomUserCreationForm
# Вспомогательный миксин — только для администратора (можно заменить на проверку staff)
class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_staff
    def handle_no_permission(self):
        return redirect('home')

# ---- Главная страница (список игр) ----
class GameListView(ListView):
    model = Game
    template_name = 'shop/game_list.html'
    context_object_name = 'games'
    paginate_by = 12

    def get_queryset(self):
        qs = super().get_queryset().select_related('category', 'publisher')
        cat_slug = self.kwargs.get('category_slug')
        if cat_slug:
            category = get_object_or_404(Category, slug=cat_slug)
            qs = qs.filter(category=category)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        if 'category_slug' in self.kwargs:
            context['current_category'] = get_object_or_404(Category, slug=self.kwargs['category_slug'])
        return context

# ---- Детальная страница игры ----
class GameDetailView(DetailView):
    model = Game
    template_name = 'shop/game_detail.html'
    context_object_name = 'game'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

# ---- Добавление игры (только админ) ----
class GameCreateView(AdminRequiredMixin, CreateView):
    model = Game
    template_name = 'shop/game_form.html'
    fields = ['name', 'slug', 'description', 'price', 'stock', 'image', 'category', 'publisher']
    success_url = reverse_lazy('home')

# ---- Редактирование игры ----
class GameUpdateView(AdminRequiredMixin, UpdateView):
    model = Game
    template_name = 'shop/game_form.html'
    fields = ['name', 'slug', 'description', 'price', 'stock', 'image', 'category', 'publisher']
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def get_success_url(self):
        return reverse_lazy('game_detail', kwargs={'slug': self.object.slug})

# ---- Список категорий ----
class CategoryListView(ListView):
    model = Category
    template_name = 'shop/category_list.html'
    context_object_name = 'categories'

# ---- Список игр по категории (используем тот же GameListView) ----
# маршрут будет /category/<slug:category_slug>/

# ---- Список издателей ----
class PublisherListView(ListView):
    model = Publisher
    template_name = 'shop/publisher_list.html'
    context_object_name = 'publishers'

# ---- Игры издателя ----
class PublisherGamesView(ListView):
    model = Game
    template_name = 'shop/publisher_games.html'
    context_object_name = 'games'
    paginate_by = 12

    def get_queryset(self):
        self.publisher = get_object_or_404(Publisher, pk=self.kwargs['pk'])
        return Game.objects.filter(publisher=self.publisher)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['publisher'] = self.publisher
        return context
    
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})