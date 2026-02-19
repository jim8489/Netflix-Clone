from django.contrib import admin

# Register your models here.
from netapp.models import *
    
admin.site.register(CustomUser),
admin.site.register(Profile),
admin.site.register(Movie),
admin.site.register(Video),

