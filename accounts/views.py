from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import SignupForm,LoginForm,ForgotPasswordForm, ProfileForm


def signup_view(request):

    if request.method == "POST":

        form = SignupForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )

            login(request, user)

            return redirect("profile")

    else:
        form = SignupForm()

    return render(
        request,
        'accounts/signup.html',
        {'form': form}
    )
def login_view(request):

    error = None

    if request.method == "POST":

        form = LoginForm(request.POST)

        if form.is_valid():

            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:

                login(request, user)

                return redirect('profile')

            else:
                error = "Invalid Username or Password"

    else:
        form = LoginForm()

    return render(
        request,
        'accounts/login.html',
        {
            'form': form,
            'error': error
        }
    )


@login_required
def logout_view(request):

    logout(request)

    return redirect('login')


def forgot_password_view(request):

    message = None

    if request.method == "POST":

        form = ForgotPasswordForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data['email']

            # Email sending logic can be added later

            message = "Password reset link sent successfully."

    else:
        form = ForgotPasswordForm()

    return render(
        request,
        'accounts/forgot_password.html',
        {
            'form': form,
            'message': message
        }
    )


from .models import Profile

@login_required
def profile_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect("profile")

    else:

        form = ProfileForm(instance=profile)

    return render(
        request,
        "accounts/profile.html",
        {
            "form": form,
            "profile": profile
        }
    )

# Create your views here.
