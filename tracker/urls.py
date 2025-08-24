from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("add/", views.index, name="add_expense"),  # posts to same view
    path("table/", views.table, name="table"),
    path("delete/<int:pk>/", views.delete_expense, name="delete_expense"),
    path("edit/<int:pk>/", views.edit_expense, name="edit_expense"),
]
