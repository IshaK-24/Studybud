from django.db import models
from django.contrib.auth.models import User
    #user model (https://docs.djangoproject.com/en/6.1/ref/contrib/auth/)

# Create your models here.

#Create topics
class Topic(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name    


#create a table for room
class Room(models.Model):
    host = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    topic = models.ForeignKey(Topic, on_delete=models.SET_NULL, null=True)
    name = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True) #CAN BE BLANK
    #participants =
    updated = models.DateTimeField(auto_now=True) #auto_now takes snapshot on every step
    created = models.DateTimeField(auto_now_add=True) #auto_now_add takes snapshot when we save the instance


    def __str__(self):
        return self.name



class Message(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE) #ONE TO MANY (If a room get's deleted all the msgs to that particular room will also get deleted)
    body = models.TextField()
    updated = models.DateTimeField(auto_now=True) #auto_now takes snapshot on every step
    created = models.DateTimeField(auto_now_add=True) #auto_now_add takes snapshot when we save the instance

    def __str__(self):
        return self.body[0:50]    