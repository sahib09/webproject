from django.db import models

# Create your models here.
class register(models.Model):
    first_Name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=30)
    email_id = models.EmailField()
    mobile_no = models.IntegerField()


'''class post(models.Model):
    post =models.ForeignKey(register,on_delete=models.CASCADE())
    test = models.OneToOneField()'''

#python manage.py makemigrations
#python manage.py makemigrations
#
