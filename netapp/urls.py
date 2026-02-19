from django.urls import path
from netapp.views import *

app_name='netapp'

urlpatterns = [
    path("", Home.as_view(), name="Home"),
    path("profiles/", ProfileList.as_view(), name="profile_list"),
    path("profiles/create", ProfileCreate.as_view(), name="profile_create"),
    path("watch/<str:profile_id>/", MovieList.as_view(), name="movie_list"),
    path('genre/<str:genre>/', Genre.as_view(), name='genre'),
    path('search/', Search.as_view(), name='search'),
    path("watch/detail/<str:movie_id>/", MovieDetail.as_view(), name="movie_detail"),
    path("watch/play/<str:movie_id>/", PlayMovie.as_view(), name="play_movie"),



]
