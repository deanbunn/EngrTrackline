from django.db import models
from django.utils import timezone


class Book(models.Model):
    title = models.CharField("title of the book",max_length=200)
    author = models.CharField("who wrote the book",max_length=200,null=True)
    page_count = models.IntegerField("how many pages",default=0)

    def __str__(self):
        return self.title


class Reading_Leg(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    leg = models.TextField()
    pages = models.IntegerField(default=0)
    logged = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Reading log entry on {self.logged.strftime('%Y-%m-%d %H:%M')}"
    




    




