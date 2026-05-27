"""Landing URL routes."""

from django.urls import path

from apps.landing.views import LandingContentAPIView, LandingPageView

urlpatterns = [
    path("", LandingPageView.as_view(), name="landing-home"),
    path("api/v1/landing/", LandingContentAPIView.as_view(), name="landing-api"),
]
