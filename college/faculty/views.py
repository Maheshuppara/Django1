from unicodedata import name

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

def faculty_home(request):
    return render(request, "faculty/home.html")

def faculty(request):
    return JsonResponse({
        "message": "Welcome to faculty App"
    })

def faculty_details(request):
    return HttpResponse("Faculty Details Page")

def faculty_profile(request):
    return HttpResponse("Faculty Profile Page")

def faculty_name(request, id):
    return HttpResponse(f"faculty Name : {name}")