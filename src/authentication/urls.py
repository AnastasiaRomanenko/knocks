from django.urls import path

from src.authentication import views
from src.main.views import main
app_name = "authentication"
urlpatterns = [
    path("", main, name="main_page"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register, name="register"),
]