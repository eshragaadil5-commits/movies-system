from django.shortcuts import render
from .models import Movie_info
from .serializers import MovieSerializer, MovieSerializerCustomize
from rest_framework import generics 




class MovieListView(generics.ListAPIView):
    queryset = Movie_info.objects.all()
    serializer_class = MovieSerializerCustomize



class MovieCreateView(generics.ListCreateAPIView):
    queryset = Movie_info.objects.all() 
    serializer_class = MovieSerializer

class MovieRetrieveView(generics.RetrieveAPIView):
    queryset = Movie_info.objects.all()
    serializer_class = MovieSerializer 

class MovieUpdateView(generics.UpdateAPIView):
    queryset = Movie_info.objects.all()
    serializer_class = MovieSerializer

class MovieDeleteView(generics.DestroyAPIView):
    queryset = Movie_info.objects.all()
    serializer_class = MovieSerializer