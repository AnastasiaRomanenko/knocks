from django.db import transaction
from django.shortcuts import render, redirect
from src.cms.models import SeoBlock, PageContact, ContactsPageSeo
from src.cms.forms import PageContactFormSet, ContactsPageSeoForm, SEOForm


def update(request):
    contact_page = PageContact.objects.all()
    contact_page_seo = ContactsPageSeo.objects.get(id=1)
    print(contact_page)
    seo = SeoBlock.objects.get(id=contact_page_seo.seo.id)

    if request.method == "POST":
        form_seo =SEOForm(request.POST, request.FILES, instance=seo, prefix="seo")
        formset = PageContactFormSet(request.POST, request.FILES, queryset=contact_page)
        form = ContactsPageSeoForm(request.POST, request.FILES, instance=contact_page_seo, prefix="contact_seo")

        if formset.is_valid() and form_seo.is_valid() and form.is_valid():
            with transaction.atomic():
                form.save()
                form_seo.save()
                formset.save()

        return redirect('cms:pages')

    else:
        form_seo = SEOForm(instance=seo, prefix="seo")
        formset = PageContactFormSet(queryset=contact_page)
        form = ContactsPageSeoForm(instance=contact_page_seo, prefix="contact_seo")

    return render(
        request,
        "cms/pages/contact_page.html",
        {"formset": formset, "form_seo": form_seo, "form": form},
    )