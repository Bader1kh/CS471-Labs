from django.urls import path
from . import views

urlpatterns = [
    path('lab11/students/', views.student_list, name='student_list'),
    path('lab11/students/add/', views.student_add, name='student_add'),
    path('lab11/students/<int:id>/edit/', views.student_edit, name='student_edit'),
    path('lab11/students/<int:id>/delete/', views.student_delete, name='student_delete'),

    path('lab11/students2/', views.student2_list, name='student2_list'),
    path('lab11/students2/add/', views.student2_add, name='student2_add'),
    path('lab11/students2/<int:id>/edit/', views.student2_edit, name='student2_edit'),
    path('lab11/students2/<int:id>/delete/', views.student2_delete, name='student2_delete'),

    path('lab11/photos/', views.photo_list, name='photo_list'),
    path('lab11/photos/add/', views.photo_add, name='photo_add'),
    path('lab11/photos/<int:id>/edit/', views.photo_edit, name='photo_edit'),
    path('lab11/photos/<int:id>/delete/', views.photo_delete, name='photo_delete'),
]