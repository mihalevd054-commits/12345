from django.contrib import admin
from .models import Category, Publisher, Game, Customer, Order, OrderItem

admin.site.register(Category)
admin.site.register(Publisher)
admin.site.register(Game)
admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(OrderItem)