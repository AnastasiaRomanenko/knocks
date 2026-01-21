# views.py
from django.shortcuts import render, redirect
from django.db import transaction
from src.cms.models import Banner, BackgroundBanner, Content
from src.cms.forms import BannerForm, ContentFormSet, BackgroundBannerForm


def banners(request):
    # Get or create the 3 banner instances
    top_banner, _ = Banner.objects.get_or_create(
        banner_type='top',
        defaults={'speed': 5}
    )

    background_banner_obj, _ = Banner.objects.get_or_create(
        banner_type='background',
        defaults={'speed': 5}
    )

    news_banner, _ = Banner.objects.get_or_create(
        banner_type='news_promotions',
        defaults={'speed': 5}
    )

    top_queryset = Content.objects.filter(banner=top_banner)
    news_queryset = Content.objects.filter(banner=news_banner)

    # Get or create background banner settings
    bg_banner, _ = BackgroundBanner.objects.get_or_create(banner=background_banner_obj)

    if request.method == "POST":
        # Forms for each banner
        top_form = BannerForm(request.POST, request.FILES, instance=top_banner, prefix='top')
        top_formset = ContentFormSet(request.POST, request.FILES,
                                     queryset=top_queryset, prefix='top_content')

        bg_form = BackgroundBannerForm(request.POST, request.FILES,
                                       instance=bg_banner, prefix='bg_settings')

        news_form = BannerForm(request.POST, request.FILES, instance=news_banner, prefix='news')
        news_formset = ContentFormSet(request.POST, request.FILES,
                                      queryset=news_queryset, prefix='news_content')

        # Validate all forms

        if (top_form.is_valid() and top_formset.is_valid()
                and news_form.is_valid() and news_formset.is_valid()
                and bg_form.is_valid()):

            with transaction.atomic():
                top_form.save()
                for form in top_formset:
                    if form.cleaned_data:
                        print(form.cleaned_data)
                        if form.cleaned_data.get("DELETE") and form.instance.pk:
                            form.instance.delete()
                        else:
                            obj = form.save(commit=False)
                            if form.cleaned_data.get("image"):
                                 obj.banner = top_banner
                            elif form.cleaned_data.get("url"):
                                obj.url = form.cleaned_data.get("url")
                            elif form.cleaned_data.get("text"):
                                obj.text = form.cleaned_data.get("text")

                            obj.banner = top_banner
                            obj.save()

                top_formset.save()

                news_form.save()
                for form in news_formset:
                    if form.cleaned_data:
                        print(form.cleaned_data)
                        if form.cleaned_data.get("DELETE") and form.instance.pk:
                            form.instance.delete()
                        else:
                            obj = form.save(commit=False)
                            if form.cleaned_data.get("image"):
                                 obj.banner = top_banner
                            elif form.cleaned_data.get("url"):
                                obj.url = form.cleaned_data.get("url")

                            obj.banner = news_banner
                            obj.save()
                news_formset.save()

                bg_instance = bg_form.save(commit=False)

                display_type = bg_form.cleaned_data.get("display_type")

                if display_type == "color":
                    bg_instance.color = bg_form.cleaned_data.get("color")
                    bg_instance.image = None

                elif display_type == "image":
                    bg_instance.image = bg_form.cleaned_data.get("image")
                    bg_instance.color = None

                bg_instance.banner = background_banner_obj
                bg_instance.save()
                return redirect('cms:statistics')
    else:
        top_form = BannerForm(instance=top_banner, prefix='top')
        top_formset = ContentFormSet(queryset=top_queryset, prefix='top_content')

        bg_banner_form = BannerForm(instance=background_banner_obj, prefix='bg')
        bg_form = BackgroundBannerForm(instance=bg_banner, prefix='bg_settings')

        news_form = BannerForm(instance=news_banner, prefix='news')
        news_formset = ContentFormSet(queryset=news_queryset, prefix='news_content')

    return render(request, 'cms/banners/form.html', {
        'top_form': top_form,
        'top_formset': top_formset,
        'bg_form': bg_form,
        'news_form': news_form,
        'news_formset': news_formset,
    })