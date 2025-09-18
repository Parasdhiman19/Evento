from rest_framework import serializers
from .models import User , EmailOtp
from django.utils import timezone
from .utils import send_otp_to_email
from rest_framework.validators import UniqueValidator
import re
import random

# Handels the work of user creation and otp verifiactiaon 
class UserSignupSerializer(serializers.ModelSerializer):
  # email = serializers.EmailField(  validators=[UniqueValidator(queryset=User.objects.all())] )
  password2 = serializers.CharField(write_only = True , required = True)
  otp = serializers.IntegerField(required = True)

  class Meta :
    model  = User
    fields = ["username" , "email" , "password" , "password2" ,"otp"]
    extra_kwargs = {
      "password" : {"write_only" : True},
      "email"    : {"required": True}, 
    }

  def validate(self , data ):
     
      try :
         otp = data["otp"]
      except KeyError :
        raise serializers.ValidationError("OTP not found , request a new one. ")
      try:
       password = data["password"] 
      except KeyError :
        raise serializers.ValidationError("No password found")
      try :
        username = data["username"] 
      except KeyError :
        raise serializers.ValidationError("Username Not found")
      
      try:
       OtpUser = EmailOtp.objects.get(email = data["email"])
      except EmailOtp.DoesNotExist:
        raise serializers.ValidationError("OTP not found, request a new one.")
      
      # Username validations
      RESERVED_USERNAMES = ["admin", "root", "support"]
      
      if len(username) < 3:
        raise serializers.ValidationError("Username must be at least 3 characters long.")
      if len(username) > 30:
        raise serializers.ValidationError("Username cannot be longer than 30 characters.")

      if username.lower() in RESERVED_USERNAMES:
        raise serializers.ValidationError("This username is not allowed.")

      if not re.match(r'^[a-zA-Z0-9._]+$', username):
        raise serializers.ValidationError(
       "Username can only contain letters, numbers, dots and underscores."
      )
      if " " in username:
        raise serializers.ValidationError("Username cannot contain spaces.")
      
      # Password and Password2 validations
      if data["password"] != data["password2"]:
        raise serializers.ValidationError("Passwords don't match.")
      if not re.search(r"[A-Z]", password):
        raise serializers.ValidationError("Password must contain at least one uppercase letter.")
      if not re.search(r"[a-z]", password):
        raise serializers.ValidationError("Password must contain at least one lowercase letter.")
      if not re.search(r"[0-9]", password):
        raise serializers.ValidationError("Password must contain at least one digit.")
      if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        raise serializers.ValidationError("Password must contain at least one special character.")
        
      # Checking if otp is expired or not time 5 min
      if OtpUser.is_expired():
        raise serializers.ValidationError("OTP expired request a new one")
      
      # Checking if user attempted more then 3 times
      if not OtpUser.can_attempt():
        raise serializers.ValidationError("failed many time ask a new otp")
      
      # Checking if otp is correct or not
      if otp != OtpUser.otp :
        OtpUser.attempts +=1
        OtpUser.save()
        raise serializers.ValidationError("Invalid otp")
    
      return data
        

  # Creating User if every thing is okhay 
  def create(self , validated_data):
      OtpUser = EmailOtp.objects.get(email = validated_data["email"])
      OtpUser.delete()
      validated_data.pop("otp")
      validated_data.pop("password2")
      password = validated_data.pop('password')
      user = User(**validated_data )
      user.set_password(password)
      user.save()
      return user
      
    

# class UserOtpSerializer handel the work of the otp sending and checking if user already exist 
class UserOtpSerializer(serializers.ModelSerializer):

  class Meta:
    model = EmailOtp
    fields = ['email']
    extra_kwargs = {
            'email': {'required': True}, 
    }


  # Checking if the email is different or not 
  def validate(self, attrs):
    if User.objects.filter(email = attrs["email"]).exists():
      raise serializers.ValidationError("Email already exists Login!")
    return attrs
    
  # Creating or updating otp
  def create(self, validated_data):
     email = validated_data["email"]
     otp = random.randint(100000, 999999)
     OtpUser, _ = EmailOtp.objects.update_or_create(email=email , defaults={"otp": otp, "created_at": timezone.now(), "attempts": 0})
     send_otp_to_email(email , otp)
     return OtpUser
    