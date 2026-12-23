from django.shortcuts import render

# Create your views here.

def show_info(req):
    return render (req, "course.html")

def testing_vars(req):
    return render (req, "test.html")

