from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login, name="login"),
    path("logout/", views.logout, name="logout"),
    path("user_creation/", views.createReceptionist, name="user_creation"),
    path("manage_users/", views.manageUsers, name="manage_users"),
    path("register/", views.register, name="register"),
]
