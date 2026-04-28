from django.shortcuts import render
from .models import Address, Student
from django.db.models import Count

def lab8_task7(request):
    cities = Address.objects.annotate(student_count=Count('student'))
    return render(request, 'usermodule/task7.html', {'cities': cities})
