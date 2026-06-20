from django.db import models

class Student(models.Model):
    # شماره مسلسل خودکار از ۱
    row_number = models.IntegerField(unique=True, null=True, blank=True)
    
    # کد دانشجویی دستی (حداکثر ۱۰ کاراکتر)
    student_id = models.CharField(max_length=10, unique=True)
    
    name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    father_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    major = models.CharField(max_length=50)
    semester = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.name} {self.last_name or ''}"