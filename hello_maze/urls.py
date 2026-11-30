from django.urls import path
from . import views

urlpatterns = [
    path('new/<int:w>/<int:h>/', views.new_maze, name='hello_maze_new'),
    path('solve/', views.solve, name='hello_maze_solve')

]
