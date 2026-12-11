from django.contrib import admin
from .models import Category, Workout, Exercise
# Register your models here.
admin.site.register(Category)
admin.site.register(Workout)
admin.site.register(Exercise)