from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Student
from .forms import StudentForm
from .forms import StudentFormSet
from django.db.models import Q

def all_students(request):
    students = Student.objects.all()
    return render(request, 'student/all_students.html', {'students': students})

def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    return render(request, 'student/student_detail.html', {'student': student})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('all_students')
    else:
        form = StudentForm()
    return render(request, 'student/add_student.html', {'form': form})

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('all_students')

def student_list(request):
    query = request.GET.get('q')  # Get the search query
    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(name__icontains=query) | Q(id__icontains=query)
        )

    return render(request, 'all_students.html', {
        'students': students,
        'query': query,
    })
def student_list(request):
    query = request.GET.get('q')
    students = Student.objects.all()

    if query:
        students = students.filter(Q(name__icontains=query) | Q(id__icontains=query))
