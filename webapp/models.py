from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class signup(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=200)
    Confirmpassword = models.CharField(max_length=200)



    def __str__(self):
        return self.name
   

class PostAJob(models.Model):
    jobdetail = models.CharField(max_length=100)
    location = models.CharField(max_length=600)
    minsalari = models.CharField(max_length=100)
    maxsalari = models.CharField(max_length=100)
    description = models.TextField()
    company = models.CharField(max_length=200)
    companywebsite = models.CharField(max_length=300)


    def __str__(self):
        return self.jobdetail



class ApplyJob(models.Model):  
    name = models.CharField(max_length=100)
    email = models.EmailField()
    mobilenumber = models.CharField(max_length=200)
    location = models.CharField(max_length=600)
    jobrole = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    technology = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)
    exceptsalari = models.CharField(max_length=100)


    def __str__(self):
            return self.name



class UserProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    phone = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=200, blank=True)
    job_type = models.CharField(max_length=100, blank=True)
    about_me = models.TextField(blank=True)
    education = models.TextField(blank=True)
    skills = models.TextField(blank=True)
    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username


