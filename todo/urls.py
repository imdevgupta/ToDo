from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    # URLs for Tasks
    path("addTask/", views.addTask, name="add_task"),
    path("markasdone/<int:pk>", views.mark_as_done, name="mark_as_done"),
    path("deletetask/<int:pk>", views.deleteTask, name="delete_task"),
    path("edittask/<int:pk>", views.edit_task, name="edit_task"),
    # URLs on Completed Task
    path("mark_as_undone/<int:pk>", views.mark_as_undone, name="mark_as_undone"),
]
