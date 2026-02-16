from django.shortcuts import render
from .models import Student
from django.contrib.auth.hashers import check_password
from django.shortcuts import redirect


# Create your views here.


def student_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username)

        try:
            student = Student.objects.get(username=username)
            # Check hashed password
            if check_password(password, student.password):
                request.session['student_id'] = student.id
                request.session['student_name'] = student.name
                return redirect('dashboard')

        except:
            return render(request, 'login/index.html', {"error": "Not Found"})

    return render(request, 'login/index.html')


def student_dashboard(request):
    name=request.session.get('student_name')
    return render(request, 'login/dashboard.html')


def student_logout(request):
    pass
