from django.db import models

# Create your models here.
class UserInfo(models.Model):
    name=models.CharField(max_length=50)
    fname=models.CharField(max_length=50)
    contact=models.CharField(max_length=50)
    email=models.EmailField(max_length=100)
    password=models.CharField(max_length=100)
    address=models.TextField(max_length=200)
    create_at=models.DateTimeField(auto_now_add=True)
