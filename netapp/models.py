from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

MOVIE_CHOICES = (
    ('seasonal', 'Seasonal'),
    ('single', 'Single')
)
AGE_CHOICES = (
    ('ALL', 'ALL'),
    ('Kids', 'Kids')
)
GENRE_CHOICES = (
    ('action', 'Action'),
    ('comedy', 'Comedy'),
    ('drama', 'Drama'),
    ('horror', 'Horror'),
    ('romance', 'Romanec'), 
    ('science_fiction', 'Science Fiction'),
    ('fantasy', 'Fntasy')
)
# Create your models here.
class CustomUser(AbstractUser):
     profiles = models.ManyToManyField('Profile', blank=True)
    
class Profile(models.Model):
    name = models.CharField(max_length=100)
    age_limit = models.CharField(choices=AGE_CHOICES, max_length=10)
    uuid = models.UUIDField(default=uuid.uuid4)
    
    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=1000)
    genre=models.CharField(choices=GENRE_CHOICES, max_length=100, null=True)
    length = models.PositiveIntegerField(null=True)
    description = models.TextField(blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    uuid = models.UUIDField(default=uuid.uuid4)
    type = models.CharField(choices=MOVIE_CHOICES, max_length=10)
    video = models.ManyToManyField('Video')
    image_cover = models.ImageField(upload_to='covers', null= True)
    image = models.ImageField(upload_to='covers')
    movie_views = models.IntegerField(default=0)
    age_limit = models.CharField(choices=AGE_CHOICES, max_length=10)
    
    def __str__(self):
        return self.title
    
class Video(models.Model):
    title = models.CharField(max_length=1000)
    file = models.FileField(upload_to='movies')

    def __str__(self):
        return self.title