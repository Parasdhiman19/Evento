from django.shortcuts import render , redirect
from rest_framework.views import APIView 
from .serializers import UserOtpSerializer , UserSignupSerializer
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import login , logout , authenticate
from django.contrib.auth.decorators import login_required 
from django.views.decorators.cache import never_cache
import json
from django.http import JsonResponse
# Create your views here.
@never_cache
@login_required
def home(req):
  name = req.user.username
  return render(req ,'home.html' , {"name" : name})


# Signup Api Class
class SignupAPIView(APIView):
  def post(self , req):
    serializer = UserSignupSerializer(data = req.data)
    if serializer.is_valid():
      user =serializer.save()
      login(req , user , backend='core.backends.EmailBackend')
      return Response({"message":"User created"} , status=status.HTTP_201_CREATED)
    return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
  def get(self , req):

    # checking if the user is logged in or not if not signup.html will be rendered
    if req.user.is_authenticated :
      return render(req , 'home.html')
    
    return render(req , 'signup.html')
  



# Email verifiaction Api class
class EmailVerificationApiView(APIView):
  def post(self , req):
    serializer = UserOtpSerializer(data = req.data)
    if serializer.is_valid():
      try :
        serializer.save()
        return Response({"message":"OTP Sent to email"}, status=status.HTTP_200_OK)
      except Exception as e :
          return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    return  Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
  

    
      
# Logout_view
def logout_view(req):
  logout(req)
  return redirect('login')
  

      
# Login_view
class LoginAPIView(APIView):
  def post(self , req):
    data = json.loads(req.body)
    email = data["email"]
    password = data["password"]
    user = authenticate(req , username = email , password = password)
    if user is not None:
      login(req , user , backend="core.backends.EmailBackend")
      return Response({"message":"user is now logged in " } , status= status.HTTP_200_OK )
    else :
      return Response({"message":"No user found signup " } ,status= status.HTTP_400_BAD_REQUEST  )
  def get(self , req):
    if req.user.is_authenticated :
     return Response({"message":"User already logged in" }, status= status.HTTP_200_OK  )
    return render(req , 'login.html')



# Creating a event
def create_event(req):
  if req.method == "GET":
    return render(req , 'create.html')


# Profile view 
def profile(req):
  if req.method == "GET":
    name = req.user.username
    print(req)
    return render(req , "profile.html" , {"name" : name})
  

def main(req):
  page_name = req.GET.get('name')
  print(page_name)
  if page_name in ['main', 'about', 'create']:
    return render(req , f'{page_name}.html')
  