from django.urls import path
from . import views
urlpatterns = [
    path("doc-view/", views.doc_view, name="doc_view"),
    path("reception/", views.reception, name="reception"),
    path('', views.redir, name="redirecting")
]