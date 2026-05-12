from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1>Rohit Sharma is Mummbai Indians Captain</h1>')
def vicecaptain(request):
    return HttpResponse('<h2>Surya Kumar yadav Is vice captai of mumbai indians</h2>')
