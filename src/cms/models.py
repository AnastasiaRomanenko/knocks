from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
# Create your models here.
from embed_video.fields import EmbedVideoField


class SeoBlock(models.Model):
    url = models.URLField(unique=True, null=True)
    title = models.CharField(max_length=50)
    keywords = models.TextField(max_length=500, null=True)
    description = models.TextField(max_length=500, null=True)


class Gallery(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)


class Image(models.Model):
    image = models.ImageField(upload_to="gallery/")

    gallery = models.ForeignKey(Gallery, on_delete=models.CASCADE)


class Cinema(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=500, null=True)
    conditions = models.TextField(max_length=500, null=True)
    logo = models.ImageField(upload_to="cinemas/logos/", null=True)
    top_banner = models.ImageField(upload_to="cinemas/banners/", null=True)

    gallery = models.ForeignKey(Gallery, on_delete=models.SET_NULL, null=True)
    seo = models.OneToOneField(SeoBlock, on_delete=models.SET_NULL, null=True)


class Movie(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=500, null=True)
    main_picture = models.ImageField(upload_to="movies/")
    url_trailer = EmbedVideoField()

    is_2d = models.BooleanField(default=True)
    is_3d = models.BooleanField(default=False)
    is_imax = models.BooleanField(default=False)
    release_date = models.DateField(null=True)

    gallery = models.ForeignKey(Gallery, on_delete=models.SET_NULL, null=True)
    seo = models.OneToOneField(SeoBlock, on_delete=models.SET_NULL, null=True)


class NewsPromotions(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=500, null=True)
    main_picture = models.ImageField(upload_to="news/")
    url = models.URLField(unique=True, null=True)
    status = models.BooleanField(default=False)
    news_or_promotion = models.CharField(max_length=10, choices=[("news", "News"), ("promotions", "Promotions")], null=True)

    release_date = models.DateField(null=True)
    seo = models.OneToOneField(SeoBlock, on_delete=models.SET_NULL, null=True)
    gallery = models.ForeignKey(Gallery, on_delete=models.SET_NULL, null=True)


class Hall(models.Model):
    number = models.PositiveIntegerField()
    description = models.TextField(max_length=500, null=True)
    schema = models.ImageField(upload_to="halls/schemas/")
    top_banner = models.ImageField(upload_to="halls/banners/")
    creation_date = models.DateField(auto_now_add=True)

    gallery = models.ForeignKey(Gallery, on_delete=models.SET_NULL, null=True)
    cinema = models.ForeignKey(Cinema, on_delete=models.CASCADE)
    seo = models.OneToOneField(SeoBlock, on_delete=models.SET_NULL, null=True)


class MainPage(models.Model):
    phone_number1 = PhoneNumberField(blank=True, null=True, unique=True)
    phone_number2 = PhoneNumberField(blank=True, null=True, unique=True)
    seo_text = models.TextField(max_length=500, null=True)
    creation_date = models.DateField(auto_now_add=True)
    status = models.BooleanField(default=True)

    seo = models.OneToOneField(SeoBlock, on_delete=models.SET_NULL, null=True)


class Page(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=500, null=True)
    main_picture = models.ImageField(upload_to="pages/")
    creation_date = models.DateField(auto_now_add=True)
    status = models.BooleanField(default=True)

    gallery = models.ForeignKey(Gallery, on_delete=models.SET_NULL, null=True)
    seo = models.OneToOneField(SeoBlock, on_delete=models.SET_NULL, null=True)


class PageContact(models.Model):
    cinema_title = models.CharField(max_length=50)
    address = models.TextField(max_length=500, null=True)
    latitude = models.FloatField(null=True)
    longitude = models.FloatField(null=True)
    logo = models.ImageField(upload_to="contacts/")
    status = models.BooleanField(default=True)


class ContactsPageSeo(models.Model):
    seo = models.OneToOneField(SeoBlock, on_delete=models.CASCADE)
    creation_date = models.DateField(auto_now_add=True)
    status = models.BooleanField(default=True)


class Banner(models.Model):
    BANNER_TYPES = [
        ('top', 'На главной верх'),
        ('background', 'Сквозной банер на заднем фоне'),
        ('news_promotions', 'На главной Новости Акции'),
    ]

    banner_type = models.CharField(max_length=20, choices=BANNER_TYPES, unique=True, null=True)
    speed = models.PositiveSmallIntegerField(default=5)  # Rotation speed in seconds
    is_active = models.BooleanField(default=True)



class Content(models.Model):
    banner = models.ForeignKey(Banner, on_delete=models.CASCADE, related_name='contents')
    url = models.URLField(blank=True)
    text = models.CharField(max_length=50, blank=True, null=True)
    image = models.ImageField(upload_to="content/")


class BackgroundBanner(models.Model):
    banner = models.OneToOneField(Banner, on_delete=models.CASCADE, limit_choices_to={'banner_type': 'background'}, related_name='background_banner')
    image = models.ImageField(upload_to="banners/backgrounds/", null=True, blank=True)
    color = models.CharField(max_length=7, blank=True, null=True, help_text="Hex color like #FF5733", default="#FFFFFF")

    DISPLAY_CHOICES = [
        ('image', 'Картинка'),
        ('color', 'Фон'),
    ]
    display_type = models.CharField(max_length=10, choices=DISPLAY_CHOICES, default='image')


class EmailTemplate(models.Model):
    name = models.CharField(max_length=200, null=True, blank=True)
    subject = models.CharField(max_length=200, null=True, blank=True)
    html_file = models.FileField(upload_to='email_templates/')
    uploaded_at = models.DateTimeField(auto_now_add=True)