from django.shortcuts import render
from rest_framework import generics


# Create your views here.
from .models import Game
from .serializers import GameSerializer

class ListGame(generics.ListCreateAPIView):
	queryset = Game.objects.all()
	serializer_class = GameSerializer

class DetailGame(generics.RetrieveUpdateDestroyAPIView):
	queryset = Game.objects.all()
	serializer_class = GameSerializer

