from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

def login_view(request):

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # ROLE REDIRECT SYSTEM
            if user.role == "TEACHER":
                return redirect('/dashboard/teacher/')
            elif user.role == "STUDENT":
                return redirect('/dashboard/student/')
            elif user.role == "SCHOOL_ADMIN":
                return redirect('/dashboard/school-admin/')
            else:
                return redirect('/admin/')

        return render(request, 'authentication/login.html', {
            'error': 'Invalid credentials'
        })

    return render(request, 'authentication/login.html')


def logout_view(request):
    logout(request)
    return redirect('/')