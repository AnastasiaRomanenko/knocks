from modeltranslation.translator import register, TranslationOptions
from .models import *


@register(Cinema)
class CinemaTranslationOptions(TranslationOptions):
    fields = ('title', 'description', 'conditions')


@register(Movie)
class MovieTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(NewsPromotions)
class NewsPromotionsTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(Hall)
class HallTranslationOptions(TranslationOptions):
    fields = ('description',)


@register(Content)
class ContentTranslationOptions(TranslationOptions):
    fields = ('text',)


@register(MainPage)
class MainPageTranslationOptions(TranslationOptions):
    fields = ('seo_text',)


@register(Page)
class PageTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(PageContact)
class PageContactTranslationOptions(TranslationOptions):
    fields = ('cinema_title', 'address')

@register(EmailTemplate)
class EmailTranslationOptions(TranslationOptions):
    fields = ('name', 'subject', 'html_file')
