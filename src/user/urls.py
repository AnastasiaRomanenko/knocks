from django.urls import path

from . import views

app_name = 'users'
urlpatterns = [
    path("<int:user_id>/", views.account, name="account"),
]