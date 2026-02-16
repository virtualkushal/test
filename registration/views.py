from django.shortcuts import redirect, render
from django.contrib.auth.hashers import make_password

from registration.forms import RegistrationForm
from .models import Registration


def registration_form(request):
    """Handle registration form display and submission"""
    if request.method == 'POST':
        form = RegistrationForm(request.POST, request.FILES)

        if form.is_valid():
            data=form.cleaned_data
            hashed_password = make_password(data['password'])

            registration=Registration(
                name=data['name'],
                email=data['email'],
                password=hashed_password
            )
            registration.save()
            print("Form is valid")
            return redirect('registration:form')
    else:
        form = RegistrationForm()

    return render(request, 'registration/form.html', {'form': form})