from django import forms

from .models import *
from django.forms import modelformset_factory
from .common_forms import PreviewFileInput, PreviewSecondaryFileInput, PreviewBannerInput, Toggle
from ..user.models import User


class ImageForm(forms.ModelForm):
    image = forms.ImageField(
        required=False,
        widget=forms.FileInput(),
        label='Размер: (1200x800)')

    class Meta:
        model = Image
        fields = ['image']
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control d-none'})
        }


ImageFormSet = modelformset_factory(Image, ImageForm, can_delete=True, extra=0)


class SEOForm(forms.ModelForm):
    class Meta:
        model = SeoBlock
        fields = ['url', 'title', 'keywords', 'description']
        widgets = {
            'url': forms.URLInput(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'keywords': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
        }


class NewsPromotionForm(forms.ModelForm):
    title_ru = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    title_uk = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    description_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    description_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )

    class Meta:
        model = NewsPromotions
        fields = ['title_ru', 'title_uk', 'description_ru', 'description_uk',
                  'main_picture', 'url', 'release_date', 'status']
        widgets = {
            'main_picture': PreviewFileInput(attrs={'class': 'form-control'}),
            'url': forms.URLInput(attrs={'class': 'form-control'}),
            'release_date': forms.DateInput(attrs={'class': 'form-control'}),
            'status': Toggle(),
        }


class MovieForm(forms.ModelForm):
    title_ru = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    title_uk = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    description_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    description_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )

    class Meta:
        model = Movie
        fields = ['title_ru', 'description_ru', 'title_uk', 'description_uk', 'main_picture', 'url_trailer', 'is_2d', 'is_3d', 'is_imax', 'release_date']
        widgets = {
            'main_picture': PreviewFileInput(attrs={'class': 'form-control'}),
            'url_trailer': forms.URLInput(attrs={'class': 'form-control'}),
            'is_2d': Toggle(),
            'is_3d': Toggle(),
            'is_imax': Toggle(),
            'release_date': forms.DateInput(attrs={'class': 'form-control'}),
        }


class CinemaForm(forms.ModelForm):
    title_ru = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    title_uk = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    description_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    description_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    conditions_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    conditions_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    class Meta:
        model = Cinema
        fields = ['title_ru', 'title_uk', 'description_ru', 'description_uk', 'conditions_ru', 'conditions_uk',
                  'logo', 'top_banner']
        widgets = {
            'logo': PreviewFileInput(attrs={'class': 'form-control'}),
            'top_banner': PreviewSecondaryFileInput(attrs={'class': 'form-control'}),
        }


class HallForm(forms.ModelForm):
    description_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    description_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )

    class Meta:
        model = Hall
        fields = ['number', 'description_ru', 'description_uk', 'schema', 'top_banner']
        widgets = {
            'number': forms.NumberInput(attrs={'class': 'form-control', 'min': 1,'max': 99}),
            'schema': PreviewFileInput(attrs={'class': 'form-control'}),
            'top_banner': PreviewSecondaryFileInput(attrs={'class': 'form-control'}),
        }

class MainPageForm(forms.ModelForm):
    seo_text_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    seo_text_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )

    class Meta:
        model = MainPage
        fields = ['phone_number1', 'phone_number2', 'seo_text_ru', 'seo_text_uk', 'status']
        widgets = {
            'phone_number1': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number2': forms.TextInput(attrs={'class': 'form-control'}),
            'status': Toggle(),
        }

class PageForm(forms.ModelForm):
    title_ru = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    title_uk = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    description_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    description_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    class Meta:
        model = Page
        fields = ['title_ru', 'description_ru', 'title_uk', 'description_uk', 'main_picture', 'status']
        widgets = {
            'main_picture': PreviewFileInput(attrs={'class': 'form-control'}),
            'status': Toggle(),
        }

class PageContactForm(forms.ModelForm):
    cinema_title_ru = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    cinema_title_uk = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    address_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    address_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    class Meta:
        model = PageContact
        fields = ['cinema_title_ru', 'address_ru', 'cinema_title_uk', 'address_uk', 'latitude', 'longitude', 'logo', 'status']
        widgets = {
            'latitude': forms.NumberInput(attrs={'class': 'form-control'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control'}),
            'logo': PreviewFileInput(attrs={'class': 'form-control'}),
            'status': Toggle(),
        }


PageContactFormSet = modelformset_factory(PageContact, PageContactForm, can_delete=True, extra=0)


class ContactsPageSeoForm(forms.ModelForm):
    class Meta:
        model = ContactsPageSeo
        fields = ['status']
        widgets = {
            'status': Toggle(),
        }

class BannerForm(forms.ModelForm):
    class Meta:
        model = Banner
        fields = ['speed', 'is_active']
        widgets = {
            'speed': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 10}),
            'is_active': Toggle(),
        }

class ContentForm(forms.ModelForm):
    text_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 1})
    )
    text_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 1})
    )
    class Meta:
        model = Content
        fields = ['url', 'text_ru', 'text_uk', 'image']
        widgets = {
            'url': forms.URLInput(attrs={'class': 'form-control'}),
            'image': PreviewBannerInput(attrs={'class': 'form-control'}),
        }


ContentFormSet = modelformset_factory(Content, ContentForm, can_delete=True, extra=0)


class BackgroundBannerForm(forms.ModelForm):
    class Meta:
        model = BackgroundBanner
        fields = ['display_type', 'image', 'color']
        widgets = {
            'display_type': forms.RadioSelect(attrs={'class': 'form-check-input'}),
            'image': PreviewFileInput(attrs={'class': 'form-control'}),
            'color': forms.TextInput(attrs={'class': 'form-control', 'type': 'color'}),
        }


class UserForm(forms.ModelForm):
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        required=False  # allow editing user without changing password
    )
    repeat_password = forms.CharField(
        label="Repeat password",
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        required=False  # allow editing user without changing password
    )

    class Meta:
        model = User
        fields = [
            'first_name', 'last_name', 'nickname', 'email', 'address',
            'card_number', 'language', 'sex', 'phone_number',
            'date_of_birth', 'city',
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'nickname': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'card_number': forms.TextInput(attrs={'class': 'form-control'}),
            'language': forms.Select(attrs={'class': 'form-control'}),
            'sex': forms.Select(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        repeat = cleaned_data.get("repeat_password")

        # Only validate if the user is updating the password
        if password or repeat:
            if password != repeat:
                raise forms.ValidationError("Passwords do not match!")

        return cleaned_data


class EmailTemplateForm(forms.ModelForm):
    name_ru = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    name_uk = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    subject_ru = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    subject_uk = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5})
    )
    html_file_ru = forms.CharField(
        required=False,
        widget=forms.FileInput(attrs={'class': 'form-control', 'rows': 5})
    )
    html_file_uk = forms.CharField(
        required=False,
        widget=forms.FileInput(attrs={'class': 'form-control', 'rows': 5})
    )
    class Meta:
        model = EmailTemplate
        fields = ['name_ru', 'subject_ru', 'html_file_ru', 'name_uk', 'subject_uk', 'html_file_uk']

