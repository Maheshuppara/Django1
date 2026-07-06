from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

def student_home(request):
    return render(request, "student/home.html")

def student(request):
    return JsonResponse({
        "message": "Welcome to Student App"
    })

def student_details(request):
    return HttpResponse("Student Details Page")

def student_profile(request):
    return HttpResponse("Student Profile Page")

def student_id(request, id):
    return HttpResponse(f"Student ID : {id}")