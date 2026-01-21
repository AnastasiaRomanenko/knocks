from django.shortcuts import render, redirect
from src.cms.models import MainPage, Page, ContactsPageSeo


def pages(request):
    main_page = MainPage.objects.get(id=1)
    primarily_pages = Page.objects.order_by('id')[:5]
    secondary_pages = Page.objects.order_by('id')[5:]
    contact_page_seo = ContactsPageSeo.objects.get(id=1)
    return render(request, 'cms/pages/list.html',
                  {'main_page': main_page,
                   'pages': primarily_pages,
                   'secondary_pages': secondary_pages,
                   'contact_page_seo': contact_page_seo,})