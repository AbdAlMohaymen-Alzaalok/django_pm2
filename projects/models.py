from django.db import models
from django.conf.global_settings import AUTH_USER_MODEL

class Statues(models.IntegerChoices):
    pending=1,'Pending'
    completed=2,'Completed'
    postponed=3,'Postponed'
    canceled=4,'Canceled'

class Category(models.Model):
    name=models.CharField(max_length=10)

    def __str__(self):
        return self.name

class Project(models.Model):
    title=models.CharField(max_length=50)
    description=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    category=models.ForeignKey(Category,on_delete=models.PROTECT)
    statues=models.IntegerField(choices=Statues.choices,default=Statues.pending)
    user=models.ForeignKey(AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return self.title

class Task(models.Model):
    description=models.TextField()
    is_completed=models.BooleanField(default=False)
    project=models.ForeignKey(Project,on_delete=models.CASCADE)