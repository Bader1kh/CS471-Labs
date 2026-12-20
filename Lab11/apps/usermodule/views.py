from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm, Student2Form, StudentPhotoForm
from .models import Student, Student2, StudentPhoto



def student_list(request):
    students = Student.objects.select_related('address')
    return render(request, 'usermodule/lab11_list.html', {
        'students': students,
        'kind': 'students',
    })


def student_add(request):
    form = StudentForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'usermodule/lab11_form.html', {
        'form': form,
        'heading': 'Add Student',
    })


def student_edit(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'usermodule/lab11_form.html', {
        'form': form,
        'heading': 'Edit Student',
    })


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'usermodule/lab11_delete.html', {
        'item': student,
    })


# Task 2: Multiple addresses for each student

def student2_list(request):
    students = Student2.objects.prefetch_related('addresses')
    return render(request, 'usermodule/lab11_list.html', {
        'students': students,
        'kind': 'students2',
    })


def student2_add(request):
    form = Student2Form(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('student2_list')

    return render(request, 'usermodule/lab11_form.html', {
        'form': form,
        'heading': 'Add Student with Addresses',
    })


def student2_edit(request, id):
    student = get_object_or_404(Student2, id=id)
    form = Student2Form(request.POST or None, instance=student)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('student2_list')

    return render(request, 'usermodule/lab11_form.html', {
        'form': form,
        'heading': 'Edit Student Addresses',
    })


def student2_delete(request, id):
    student = get_object_or_404(Student2, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student2_list')

    return render(request, 'usermodule/lab11_delete.html', {
        'item': student,
    })


# Task 3: Upload and manage images

def photo_list(request):
    photos = StudentPhoto.objects.all()
    return render(request, 'usermodule/lab11_photos.html', {
        'photos': photos,
    })


def photo_add(request):
    form = StudentPhotoForm(
        request.POST or None,
        request.FILES or None,
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('photo_list')

    return render(request, 'usermodule/lab11_form.html', {
        'form': form,
        'heading': 'Upload Photo',
        'file_upload': True,
    })


def photo_edit(request, id):
    photo = get_object_or_404(StudentPhoto, id=id)
    form = StudentPhotoForm(
        request.POST or None,
        request.FILES or None,
        instance=photo,
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('photo_list')

    return render(request, 'usermodule/lab11_form.html', {
        'form': form,
        'heading': 'Edit Photo',
        'file_upload': True,
    })


def photo_delete(request, id):
    photo = get_object_or_404(StudentPhoto, id=id)

    if request.method == 'POST':
        photo.delete()
        return redirect('photo_list')

    return render(request, 'usermodule/lab11_delete.html', {
        'item': photo,
    })