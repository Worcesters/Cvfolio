"""Landing CBV views (template shell + JSON API)."""

from typing import Any

from django.views.generic import TemplateView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.landing.selectors import get_landing_page_content
from apps.landing.serializers import LandingPageSerializer


class LandingPageView(TemplateView):
    """Serve the AngularJS single-page shell."""

    template_name = "landing/index.html"


class LandingContentAPIView(APIView):
    """
    MRO: APIView

    Returns marketing content for the AngularJS client.
    """

    def get(self, request: Request) -> Response:
        data: dict[str, Any] = get_landing_page_content()
        serializer = LandingPageSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data)
