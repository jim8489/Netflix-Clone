from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.forms import ModelForm
import imp
from . forms import ProfileForm
from netapp.models import *
# Create your views here.

class Home(View):
    def get(self, request, *arg, **kwargs):
        if request.user.is_authenticated:
            return redirect("netapp:profile_list")
        return render(request, 'netapp/index.html')

method_decorator(login_required, name='dispatch')

class ProfileList(View):
    def get(self, request, *arg, **kwargs):
        profiles = request.user.profiles.all()
        
        context = {
            'profiles': profiles,
        }
        return render(request, "netapp/profilelist.html", context)


method_decorator(login_required, name='dispatch')
class ProfileCreate(View):
    def get(self, request, *arg, **kwargs):
        form = ProfileForm()        
        context = {
            'form': form,
        }
        return render(request, "netapp/profilecreate.html", context)
    def post(self, request, *arg, **kwargs):
        form = ProfileForm(request.POST or None)  
        if form.is_valid():
            profile = Profile.objects.create(**form.cleaned_data)
            if profile:
                request.user.profiles.add(profile)
                return redirect('netapp:profile_list')
                       
        context = {
            'form': form,
        }
        return render(request, "netapp/profilecreate.html", context)
    
method_decorator(login_required, name='dispatch')
class MovieList(View):
    def get(self, request, profile_id, *arg, **kwargs):
        try:
            profile = Profile.objects.get(uuid=profile_id)
            movies = Movie.objects.filter(age_limit=profile.age_limit)
            if profile not in request.user.profiles.all():
                return redirect('netapp:profile_list')
            
            context={
                'movies': movies
            }
            return render(request,"netapp/movielist.html",context)
        
        except Profile.DoesNotExist:
            return redirect('netapp:profile_list')

class Genre(View):
    def get(self, request, genre, *args, **kwargs):
        try:
            movies = Movie.objects.filter(genre=genre)
            
            context = {
                'movies': movies,
                'genre': genre, 
            }
            return render(request, "netapp/genre.html", context)

        except Movie.DoesNotExist:
            # Redirect to profile list if no movies are found
            return redirect('netapp:profile_list')
        
method_decorator(login_required, name='dispatch')
class MovieDetail(View):
    def get(self, request, movie_id, *arg, **kwargs):
        try:
            movie = Movie.objects.get(uuid=movie_id)
            context={
                'movie': movie
            }
            return render(request,"netapp/moviedetail.html",context)
        
        except Profile.DoesNotExist:
            return redirect('netapp:profile_list')
            
method_decorator(login_required, name='dispatch')
class PlayMovie(View):
    def get(self, request, movie_id, *arg, **kwargs):
        try:
            movie = Movie.objects.get(uuid=movie_id)
            movie = movie.video.values()
            context={
                'movie': list(movie)
            }
            return render(request,"netapp/playmovie.html",context)
        
        except Profile.DoesNotExist:
            return redirect('netapp:profile_list')

@method_decorator(login_required, name='dispatch')
class Search(View):
    def get(self, request, *args, **kwargs):
        try:
            query = request.GET.get("q")           
            movies = Movie.objects.filter(
                    title__icontains=query)

            context = {
                'movies': movies,
                'query': query,
            }

            return render(request, 'netapp/search.html', context)

        except Profile.DoesNotExist:
            return redirect('netapp:profile_list')
