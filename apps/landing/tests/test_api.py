"""Tests for landing API."""

import pytest
from django.urls import reverse
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_landing_api_returns_200() -> None:
    client = APIClient()
    response = client.get(reverse("landing-api"))
    assert response.status_code == 200
    assert "hero" in response.json()
