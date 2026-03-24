from django.urls import path
from .views import *
urlpatterns=[
    path('',index,name='index'),
    path('about/',about,name='about'),
    path('contact/',contact,name='contact'),
    path('glasses/',glasses,name='glasses'),
    path('shop/',shop,name='shop'),
    path('detail/',detail,name='detail'),
    path('login/',login_view,name='login'),
    path('logout/',logout_view,name='logout'),
    path("forgot-password/", forgot_password, name="forgot_password"),
    path("new-password/", new_password, name="new_password"),
    path("change_password",change_password,name="change_password"),
    path("signup/", sign_up, name="signup"),
    path("profile/", edit_profile, name="edit_profile"),
 ]