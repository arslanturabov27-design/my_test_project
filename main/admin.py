from django.contrib import admin

# Register your models here.

from .models import Teacher, Course, Lesson, Student, Enrollment

admin.site.register(Teacher)
admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Student)
admin.site.register(Enrollment)
