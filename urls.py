"""
URL configuration for my_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

# from polls.views import index1, index2, index3,index4
            #   and 
from polls import views
from course import views as course_view


urlpatterns = [
    path('admin/', admin.site.urls),
    # # path("<x>", views.test ),
    # path("user/<y>", views.dy),
    # path("", views.index1),
    # path("index1/", views.index1),
    # path("index2/", views.index2),
    # path("index3/", views.index3),
    # path("index4/", views.index4),

     
    # path ("" , views.home, name="home"),
    # path ("about/", views.about, name="about"),
    # path('contact/', views.contact, name='contact'),


    path ("", views.Home, name="Home"),
    path ("about/", views.about, name="about"),
    path ("contact/", views.contact, name="contact"),
    path("course/", course_view.show_info, name="show_info"),
    path ("test/", course_view.testing_vars, name="testing_vars" )




    
]
