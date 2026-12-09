from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# Create your views here.


@api_view(["POST"])
def register_api_view(request):
    username = request.data["username"]
    password = request.data["password"]
    password2 = request.data["password2"]
    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"})

    if password != password2:
        return Response({"error": "Passwords are not same"})

    User.objects.create_user(username=username,password=password)
    return Response({"message": "Registration successfuly"})


@api_view(["POST"])
def login_api_view(request):
    username = request.data["username"]
    password = request.data["password"]
    user = authenticate(request,username=username,password=password)
    if user is not None:
        login(request, user)
        return Response({"message": "Login successfully"})

    return Response({"error": "Error in username or password"})


@api_view(["POST"])
def logout_api_views(request):
    logout(request)
    return Response({"message": "Logout succesfuly"})