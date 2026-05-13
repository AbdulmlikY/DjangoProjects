from django.db import models
from django.utils import timezone

# Original Book model (Lab 7, 8, 10)
class Book(models.Model): 
    title = models.CharField(max_length=50) 
    author = models.CharField(max_length=50) 
    price = models.FloatField(default=0.0) 
    edition = models.SmallIntegerField(default=1)

    def __str__(self):
        return self.title

# Lab 9 models
class Publisher(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=300)

    def __str__(self):
        return self.name

class Author(models.Model):
    name = models.CharField(max_length=200)
    DOB = models.DateField(null=True)

    def __str__(self):
        return self.name

class LibraryBook(models.Model):
    title = models.CharField(max_length=100)
    price = models.FloatField(default=0.0)
    quantity = models.IntegerField(default=1)
    pubdate = models.DateTimeField(default=timezone.now)
    rating = models.SmallIntegerField(default=1)
    publisher = models.ForeignKey(Publisher, null=True, on_delete=models.SET_NULL)
    authors = models.ManyToManyField(Author)

    def __str__(self):
        return self.title