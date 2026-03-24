from .models import Product
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import  redirect
from django.shortcuts import render
from django.contrib.auth.models import User
from .forms import ForgotPasswordForm
from .forms import ChangePasswordForm
from .forms import SignUpForm
from django.contrib.auth.decorators import login_required
from .models import Profile




def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request,'contact.html',{'form' : form})






def index(request):
    product=Product.objects.all()
    return render(request,'index.html',{'product':product })


@login_required
def edit_profile(request):
    try:
        # Try to get the profile for the logged-in user
        profile = request.user.profile
    except Profile.DoesNotExist:
        # If profile does not exist, create one
        profile = Profile.objects.create(user=request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return render(request, "profile.html", {"form": form, "success": "Profile updated!"})
    else:
        form = ProfileForm(instance=profile)
    return render(request, "profile.html", {"form": form})



def sign_up(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            # Create the user securely
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"]
            )
            # Automatically create a Profile for the new user
            Profile.objects.create(user=user)
            return redirect("login")  # redirect to login page after sign up
    else:
        form = SignUpForm()

    return render(request, "signup.html", {"form": form})



def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def glasses(request):
    product = Product.objects.all()
    return render(request, 'glasses.html', {'product': product})
def shop(request):
    return render(request,'shop.html')
def detail(request):
    return render(request,'detail.html',{"service":service})
def login_view(request):
    if request.method=='POST':
        form=AuthenticationForm(data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect('index')
    else:
       form=AuthenticationForm()
    return render(request,'login_view.html', {"form":form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    return render(request,'logout_view.html')





def forgot_password(request):
    if request.method == "POST":
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            try:
                User.objects.get(username=username)
                request.session["reset_user"] = username
                return redirect("new_password")
            except User.DoesNotExist:
                return render(request, "forgot_password.html", {
                    "form": form,
                    "error": "User not found"
                })
    else:
        form = ForgotPasswordForm()
    return render(request, "forgot_password.html", {"form": form})

     
def new_password(request):
    if request.method == "POST":
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")
        if new_password == confirm_password:
            username = request.session.get("reset_user")
            user = User.objects.get(username=username)
            user.set_password(new_password)
            user.save()
            return render(request, "new_password.html", {
                "success": "Password changed successfully"
            })
        else:
            return render(request, "new_password.html", {
                "error": "Passwords do not match"
            })
    return render(request, "new_password.html")

def change_password(request):
    message = ""
    if request.method == "POST":
        form = ChangePasswordForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            old_p = form.cleaned_data["old_password"]
            new_p = form.cleaned_data["new_password"]
            conf_p = form.cleaned_data["confirm_password"]

            user = authenticate(username=username, password=old_p)

            if user is None:
                message = "Error: Old password or username is incorrect."
            elif new_p != conf_p:
                message = "Error: New passwords do not match."
            else:
                user.set_password(new_p)
                user.save()
                message = "Success: Password changed successfully!"
    else:
        form = ChangePasswordForm()

    return render(request, "change_password.html", {"form": form, "message": message})