from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1>Ms Dhoni<h1>')
def vicecaptain(reqest):
    return HttpResponse('<h2> Suresh Raina</h2>')