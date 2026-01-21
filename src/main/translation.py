from modeltranslation.translator import register, TranslationOptions
from .models import *


@register(Booking)
class BookingTranslationOptions(TranslationOptions):
    fields = ('book_or_buy',)