
from django.shortcuts import render, redirect
from .models import Student


def home(request):
    students = Student.objects.all().order_by('-created_at')

    return render(request, 'students/index.html', {
        'students': students
    })


def about(request):
    return render(request, 'students/about.html')


def contact(request):
    return render(request, 'students/contact.html')


def courses(request):
    return render(request, 'students/courses.html')


def add_student(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        course = request.POST.get('course')

        if Student.objects.filter(email=email).exists():
            return render(request, 'students/add_student.html', {
                'error_message': 'This email is already registered.'
            })

        Student.objects.create(
            name=name,
            email=email,
            course=course
        )

        return render(request, 'students/add_student.html', {
            'success_message': 'Student added successfully!'
        })

    return render(request, 'students/add_student.html')
