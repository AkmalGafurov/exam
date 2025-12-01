from django.urls import path
from . import views

from .views import index, about,course,contact,teacher,detail,subject_detail,modul_list, modul_detail, topic_detail
app_name = 'app'

urlpatterns = [
    path('', index, name='home'), 
    path('about/', about, name='about'),
    path('course/', course, name='course'),
    path('contact/', contact, name='contact'),
    path('teacher/', teacher, name='teacher'),
    path('detail/<int:course_id>', detail, name='detail'),
    path('subject/<int:subject_id>/', subject_detail, name='subject_detail'),
    path("course/<int:course_id>/", modul_list, name="course_detail"),
    path("modul/<int:modul_id>/", modul_detail, name="modul_detail"),
    path("topic/<int:topic_id>/", topic_detail, name="topic_detail"),
    path('modul/<int:modul_id>/', views.modul_detail, name='modul_detail'),
]