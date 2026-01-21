from django.db import models
from django.conf import settings
# Create your models here.


class Timetable(models.Model):
    date = models.DateField(null=True)
    time = models.TimeField(null=True)
    ticket_price = models.PositiveIntegerField(null=True)

    cinema = models.ForeignKey("cms.Cinema", on_delete=models.CASCADE)
    hall = models.ForeignKey("cms.Hall", on_delete=models.CASCADE)
    movie = models.ForeignKey("cms.Movie", on_delete=models.CASCADE, null=True)


class Booking(models.Model):
    row = models.PositiveSmallIntegerField(null=True)
    column = models.PositiveSmallIntegerField(null=True)
    booking_price = models.PositiveSmallIntegerField(null=True, default=3)
    is_free = models.BooleanField(default=True)
    book_or_buy = models.CharField(max_length=4, choices=[("book", "Book"), ("buy", "Buy")], null=True)

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    timetable = models.ForeignKey(Timetable, on_delete=models.CASCADE)