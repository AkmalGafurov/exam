from django.shortcuts import render,get_object_or_404
from .models import Subject,Course,Modul,Topic,Teacher
from django.http import JsonResponse


def index(request):
    subjects = Subject.objects.all()
    courses = Course.objects.all()
    teachers = Teacher.objects.all()  
    context = {
        'subjects': subjects,
        'courses': courses,
        'teachers': teachers,
        }
    return render(request, 'app/index.html',context)
   
def about(request):
    subjects = Subject.objects.all()
    teachers = Teacher.objects.all()   
    context = {
        'subjects': subjects,
        'teachers': teachers
        }
    return render(request, 'app/about.html',context)

def course(request):
    subjects = Subject.objects.all()
    courses = Course.objects.all()
    teachers = Teacher.objects.all()   
    context = {
        'subjects': subjects,
        'courses': courses,
        'teachers': teachers
        }
    return render(request, 'app/course.html',context)

def contact(request):
    subjects = Subject.objects.all()
    teachers = Teacher.objects.all()   
    context = {
        'subjects': subjects,
        'teachers': teachers
        }
    return render(request, 'app/contact.html',context)



def teacher(request):
    teachers = Teacher.objects.all()  
    subjects = Subject.objects.all()  
    context = {
        'teachers': teachers,
        'subjects': subjects
    }
    return render(request, 'app/teacher.html', context)





def detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    
    related_courses = Course.objects.filter(
        subject=course.subject
    ).exclude(id=course.id).order_by('-price')[:4]
    
    moduls = course.moduls.all().order_by('order')
    
    context = {
        'course': course,
        'moduls': moduls,
        'related_courses': related_courses
    }
    return render(request, 'app/detail.html', context)



def subject_detail(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    courses = subject.courses.all()  
    context = {
        'subject': subject,
        'courses': courses
    }
    return render(request, 'app/subject_detail.html', context)

def modul_list(request, course_id):
    course = get_object_or_404(Course, id=course_id)  
    moduls = course.moduls.all().order_by('order')  
    
    context = {
        'course': course,
        'moduls': moduls
    }
    return render(request, 'app/modul_list.html', context)



def modul_detail(request, modul_id):
    modul = get_object_or_404(Modul, id=modul_id)
    topics = modul.topics.all().order_by('order')
    context = {
        'modul': modul,
        'topics': topics
    }
    return render(request, 'app/modul_detail.html',context)


def topic_detail(request, topic_id):
    topic = get_object_or_404(Topic, id=topic_id)
    context = {
        'topic': topic
    }
    return render(request, 'app/topic_detail.html', context)
