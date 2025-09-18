from django.contrib import admin
from .models import Book
  

@admin.register(Book)
class postAdmin(admin.ModelAdmin):
    list_display=["title" ,"author","published_date"]
    



# Register your models here.
