
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ai_dashboard
from .views import (
    SIPAccountViewSet,
    AIAgentViewSet,
    SIPAgentBindingViewSet,
    CallViewSet,
)

router = DefaultRouter()

router.register(
    "sip-accounts",
    SIPAccountViewSet,
    basename="sip-account"
)

router.register(
    "agents",
    AIAgentViewSet,
    basename="ai-agent"
)

router.register(
    "bindings",
    SIPAgentBindingViewSet,
    basename="sip-binding"
)

router.register(
    "calls",
    CallViewSet,
    basename="ai-call"
)

urlpatterns = [
    path("", include(router.urls)),
    path("", ai_dashboard, name="ai_dashboard"),
]
