from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from django.conf import settings


class APIKeyAuthentication(BaseAuthentication):

    def authenticate(self, request):

        api_key = request.headers.get("ApiKey")

        if not api_key:
            raise AuthenticationFailed(
                "ApiKey is required."
            )

        if api_key != settings.NOVATEL_API_KEY:
            raise AuthenticationFailed(
                "Invalid ApiKey."
            )

        return (None, None)