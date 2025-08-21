from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_students, name='all_students'),
    path('student/<int:student_id>/', views.student_detail, name='student_detail'),
    path('add/', views.add_student, name='add_student'),
    path('delete/<int:student_id>/', views.delete_student, name='delete_student'),

]
