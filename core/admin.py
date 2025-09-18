from django.contrib import admin
from . models import EmailOtp , User

# Register your models here.

# otp model that store otp and email 
admin.site.register(EmailOtp)

# user model 
admin.site.register(User)

