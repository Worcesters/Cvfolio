"""DRF serializers for landing API."""

from rest_framework import serializers


class LandingPageSerializer(serializers.Serializer):
    """Validates landing page payload shape (read-only aggregate)."""

    meta = serializers.DictField()
    brand = serializers.DictField()
    navigation = serializers.DictField()
    hero = serializers.DictField()
    features = serializers.DictField()
    howItWorks = serializers.DictField()
    infrastructure = serializers.DictField()
    metrics = serializers.DictField()
    integrations = serializers.DictField()
    security = serializers.DictField()
    developers = serializers.DictField()
    testimonials = serializers.DictField()
    pricing = serializers.DictField()
    cta = serializers.DictField()
    footer = serializers.DictField()
