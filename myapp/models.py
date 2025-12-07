from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class User_Profile(models.Model):
    USER = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    phone = models.CharField(max_length=255)


class Authority(models.Model):
    USER = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    phone = models.CharField(max_length=255)
    place = models.CharField(max_length=255)
    department = models.CharField(max_length=255)
    status = models.CharField(max_length=255,default='pending')




class Complaints(models.Model):
    USER_PROFILE = models.ForeignKey(User_Profile, on_delete=models.CASCADE)
    complaint = models.CharField(max_length=255)
    reply = models.CharField(max_length=255)
    date = models.DateField()
    time = models.TimeField()


class Accident_Report(models.Model):
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    latitude = models.CharField(max_length=255)
    longitude = models.CharField(max_length=255)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=255)


# class Traffic_sign_details(models.Model):
#    image = models.FileField(upload_to='Traffic_sign_details/', null=True, blank=True)
#     details = models.CharField(max_length=255)
#     date = models.CharField(max_length=255)



# class Pothole_detection(models.Model):
#     USER = models.OneToOneField(User, on_delete=models.CASCADE)
#     image = models.FileField(upload_to='Pothole_detection/', null=True, blank=True)
#     latitude = models.CharField(max_length=255)
#     longitude = models.CharField(max_length=255)
#     date = models.CharField(max_length=255)











