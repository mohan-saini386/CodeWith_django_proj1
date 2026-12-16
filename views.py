from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

# def test( request, x):
#     return HttpResponse(f" Hello  {x} ")

def dy( request , y):
    return HttpResponse( f" hiiiii {y} ")

def index1( request ):
    return HttpResponse( "Hello, this is a index1 view. ")

def index2( request ):
    return HttpResponse( "Hello, this is a index2 view. ")

def index3( request ):
    return HttpResponse( "Hello, this is a index3 view. ")

def index4( request ):
    return HttpResponse( "Hello, this is a index4 view. ")