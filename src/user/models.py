from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

from phonenumber_field.modelfields import PhoneNumberField

from .enumerations import Language, Sex
from .managers import UserManager

# Create your models here.


class User(AbstractUser):
    username = None
    nickname = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(_("email address"), unique=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    card_number = models.CharField(max_length=16, blank=True, null=True)
    language = models.CharField(
        max_length=2,
        choices=Language,
        default=Language.UKRAINIAN,
    )
    sex = models.CharField(
        max_length=1,
        choices=Sex,
        blank=True,
        null=True
    )
    phone_number = PhoneNumberField(blank=True, null=True, unique=True)
    date_of_birth = models.DateField(blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)

    is_active = models.BooleanField(default=False)
    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email