from rest_framework import serializers
from .models import Movie_info



class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie_info
        fields = '__all__'
class MovieSerializerCustomize(serializers.ModelSerializer):
    class Meta:
        model = Movie_info
        fields = ['title']