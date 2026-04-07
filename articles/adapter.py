# articles/adapter.py
from allauth.account.adapter import DefaultAccountAdapter
from django.urls import reverse

class MyCustomAdapter(DefaultAccountAdapter):
    def get_signup_redirect_url(self, request):
        return reverse('onboarding')