from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Student

@login_required
def student_dashboard(request):
    # ۱. دریافت عبارت جستجو شده از سمت کاربر (اگر وجود داشته باشد)
    search_query = request.GET.get('search', '')

    # ۲. فیلتر کردن هوشمند دیتابیس
    if search_query:
        # اگر کاربر چیزی تایپ کرده باشد، بر اساس نام، تخلص، ID یا شماره تماس جستجو انجام می‌شود
        students = Student.objects.filter(
            Q(name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(student_id__icontains=search_query) |
            Q(phone__icontains=search_query)
        ).order_by('row_number')
    else:
        # اگر کادر جستجو خالی باشد، همه دانشجویان را نشان بده
        students = Student.objects.all().order_by('row_number')
    
    # بخش عملیات افزودن دانشجوی جدید (بدون تغییر)
    if request.method == 'POST':
        if 'add_student' in request.POST:
            name = request.POST.get('name')
            last_name = request.POST.get('last_name')
            father_name = request.POST.get('father_name')
            phone = request.POST.get('phone')
            major = request.POST.get('major')
            semester = request.POST.get('semester') or 1
            student_id = request.POST.get('student_id') 
            
            next_row = Student.objects.count() + 1

            Student.objects.create(
                name=name,
                last_name=last_name,
                father_name=father_name,
                student_id=student_id,
                row_number=next_row,
                phone=phone,
                major=major,
                semester=semester
            )
            return redirect('dashboard')

    # ارسال مقدار جستجو شده به قالب (تمپلیت) برای اینکه داخل کادر باقی بماند
    return render(request, 'dashboard.html', {'students': students, 'search_query': search_query})


@login_required
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.last_name = request.POST.get('last_name')
        student.father_name = request.POST.get('father_name')
        student.student_id = request.POST.get('student_id')
        student.phone = request.POST.get('phone')
        student.major = request.POST.get('major')
        student.semester = request.POST.get('semester') or 1
        student.save()
        return redirect('dashboard')
    return render(request, 'edit_student.html', {'student': student})


@login_required
def delete_student(request, student_id):
    if request.method == 'POST':
        student = get_object_or_404(Student, id=student_id)
        student.delete()
        
        # بازسازی شماره‌های مسلسل بعد از حذف
        all_students = Student.objects.all().order_by('id')
        for index, current_student in enumerate(all_students, start=1):
            current_student.row_number = index
            current_student.save()
        
        return redirect('dashboard')