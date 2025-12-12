from django.contrib import admin

# Register your models here.
from .models import Book
from .models import Reading_Leg

admin.site.register(Book)
admin.site.register(Reading_Leg)

