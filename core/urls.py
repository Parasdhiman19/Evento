from django.urls import path ,re_path
from django.views.generic import TemplateView , RedirectView
from . import views

urlpatterns = [
    path('home/' , views.home , name='home'),
    path('signup/', views.SignupAPIView.as_view() , name="signup") , # Path for api signup
    path("profile/", views.profile , name="profile"),
    path('', RedirectView.as_view(url='/home', permanent=False)),
    re_path(r"^(?!api|static|login|logout|signup|profile|admin|page).*", TemplateView.as_view(template_name="home.html")), # single page app work
    path('Email_verification/' , views.EmailVerificationApiView.as_view() , name="email_verification"),  # Path for eamil verification using opt
    path("logout/", views.logout_view , name="logout") , # Path for login out from the home page
    path("login/", views.LoginAPIView.as_view() , name="login"),
    path("create_event/", views.create_event , name="create_event"),
    path('page/' , views.main , name = 'main'),

]
