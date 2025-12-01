from django.db import models

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Subject(BaseModel):
    title = models.CharField(max_length=255, unique=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name_plural = 'Subjects'

class Course(BaseModel):
    title = models.CharField(max_length=255)
    duration_time = models.DurationField()
    description = models.TextField()
    students_count = models.PositiveSmallIntegerField(default=0, null=True, blank=True)
    price = models.DecimalField(max_digits=14,decimal_places=2)
    image = models.ImageField(upload_to='courses/', null=True,blank=True)
    subject = models.ForeignKey(Subject,on_delete=models.SET_NULL,
                                 related_name='courses',
                                 null=True,blank=True)
    
    
    def __str__(self):
        return self.title


class Modul(BaseModel):
    title = models.CharField(max_length=255)
    order = models.PositiveSmallIntegerField(default=1)  
    course = models.ForeignKey(Course, on_delete=models.CASCADE,
                               related_name='moduls')

    def __str__(self):
        return f"{self.course.title} → {self.title}"

class Topic(BaseModel):
    modul = models.ForeignKey(Modul, on_delete=models.CASCADE, related_name='topics')
    title = models.CharField(max_length=255)
    order = models.PositiveSmallIntegerField(default=1)
    content = models.TextField(null=True, blank=True)
    video = models.URLField(null=True, blank=True)
    file = models.FileField(upload_to='topics/files/', null=True, blank=True)

    def __str__(self):
        return f"{self.modul.title} → {self.title}"
    

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='teachers/', null=True, blank=True)
    bio = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    course = models.ForeignKey('Course', on_delete=models.SET_NULL, null=True, blank=True)

    def str(self):
        return self.name
    

    
