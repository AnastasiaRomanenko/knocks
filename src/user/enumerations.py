from django.db import models
from django.utils.translation import gettext_lazy as _

class Language(models.TextChoices):
    UKRAINIAN = "UK", _("Ukrainian")
    RUSSIAN = "RU", _("Russian")

class Sex(models.TextChoices):
    MALE = "M", _("Male")
    FEMALE = "F", _("Female")

