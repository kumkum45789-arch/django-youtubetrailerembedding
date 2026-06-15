from django.shortcuts import render, get_object_or_404
from .models import Movie


def home(request):

    movies = Movie.objects.all()

    context = {
        'movies': movies
    }

    return render(request, 'movies/home.html', context)


def movie_detail(request, pk):

    movie = get_object_or_404(Movie, pk=pk)

    video_id = movie.get_youtube_video_id()

    context = {
        'movie': movie,
        'video_id': video_id
    }

    return render(request, 'movies/movie_detail.html', context)