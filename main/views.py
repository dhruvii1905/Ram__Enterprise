from django.shortcuts import render, redirect
from django.conf import settings
import requests
from .forms import ContactForm

def home(request):
    return render(request, "main/home.html")

def contact(request):
    success = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        recaptcha_response = request.POST.get("g-recaptcha-response")
        data = {
            "secret": settings.RECAPTCHA_SECRET_KEY,
            "response": recaptcha_response,
        }
        r = requests.post("https://www.google.com/recaptcha/api/siteverify", data=data)
        result = r.json()

        if form.is_valid() and result.get("success"):
            form.save()
            success = True
    else:
        form = ContactForm()
    return render(request, "main/contact.html", {"form": form, "success": success, "site_key": settings.RECAPTCHA_SITE_KEY})
