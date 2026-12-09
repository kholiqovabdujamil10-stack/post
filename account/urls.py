from django.urls import path
from .views import *

urlpatterns = [
    path('register-api-view/', register_api_view),
    path('login-api-view/', login_api_view),
    path('logout-api-views/', logout_api_views),
    
]
