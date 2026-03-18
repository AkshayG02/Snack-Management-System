from django.contrib import admin
from .models import Category, Snack, Order
# Register your models here.

admin.site.register(Category)
admin.site.register(Snack)
admin.site.register(Order)