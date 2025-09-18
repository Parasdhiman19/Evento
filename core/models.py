from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
import datetime


# Create your models here.

#Model for storing all users 
class User(AbstractUser):
    subscription_activate = models.BooleanField(default=False)
    def can_create_event(self):
        return self.subscription_activate

    def __str__(self):
        return self.username
    
    
#Model for Storing temprary email and otp
class EmailOtp(models.Model):
    email = models.EmailField(max_length=254)
    otp = models.IntegerField()
    created_at = models.DateTimeField(default=timezone.now)
    attempts = models.IntegerField(default=0)

    def can_attempt(self):
        return self.attempts < 3
    
    def is_expired(self):
        return self.created_at < timezone.now() - datetime.timedelta(minutes=5)
    



# Model for events 
class Event(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()
    creator = models.ForeignKey(User , on_delete=models.CASCADE , related_name= "events")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    event_start_time = models.DateField()
    event_end_time = models.DateTimeField()
    total_tickets = models.IntegerField()
    
# Model for ticket type like normal delux or etc
class Ticket_type(models.Model):
    event = models.ForeignKey(Event , on_delete=models.CASCADE , related_name='ticket_types')
    name = models.CharField(max_length=50)
    description = models.TextField()
    tickets = models.IntegerField()
    price = models.IntegerField

class Ticket(models.Model):
    buyer_name = models.ForeignKey(User , on_delete=models.CASCADE , related_name= "ticket_owned")
    event = models.ForeignKey(Event , on_delete=models.CASCADE ,related_name="ticket_sold")
    ticket_type = models.ForeignKey(Ticket_type , on_delete=models.CASCADE ,related_name="ticket_types")





