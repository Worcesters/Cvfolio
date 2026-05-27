"""Tests for landing selectors."""

import pytest

from apps.landing.selectors import get_landing_page_content


@pytest.mark.django_db
def test_landing_content_cv_profile() -> None:
    data = get_landing_page_content()
    assert "Jérémy DIDIER" in data["brand"]["name"]
    assert data["hero"]["eyebrow"] == "Technology of our future."
    assert len(data["howItWorks"]["steps"]) == 3
    assert len(data["integrations"]["items"]) == 12
    assert data["testimonials"]["items"][0]["company"] == "Hitpart"


@pytest.mark.django_db
def test_media_paths_are_local_static() -> None:
    data = get_landing_page_content()
    assert data["hero"]["videoUrl"].startswith("/static/videos/")
    assert data["howItWorks"]["treeImageUrl"].startswith("/static/images/")
    assert data["integrations"]["bannerImageUrl"].startswith("/static/images/")
    assert data["security"]["features"][0]["image"].startswith("/static/images/")
    assert data["security"]["highlightValue"] == "0"
    data = get_landing_page_content()
    assert data["pricing"]["plans"][0]["ctaHref"].startswith("mailto:")
