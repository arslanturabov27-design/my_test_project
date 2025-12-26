from django.urls import path
from .views import TeacherList, CourseCreate, LessonEdit, StudentDelete, EnrollmentDetail

urlpatterns = [
    path('teachers/', TeacherList.as_view()),
    path('course/create/', CourseCreate.as_view()),
    path('lesson/<int:pk>/', LessonEdit.as_view()),
    path('student/<int:pk>/', StudentDelete.as_view()),
    path('enrollment/<int:pk>/', EnrollmentDetail.as_view()),
]
