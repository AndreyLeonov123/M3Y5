from django.contrib import admin
from .models import Subject, Teacher, SchoolClass, Student, Schedule, Grade

admin.site.register([Subject, Teacher, SchoolClass, Student, Schedule, Grade])
