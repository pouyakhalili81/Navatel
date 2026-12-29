from django.urls import path

from calls.views import (
    WebhookView,
    home,
    popup,
    softphone,
    json_monitor
)


urlpatterns = [

    path(
        "",
        home,
        name="home"
    ),

    path(
        "json/",
        json_monitor,
        name="json-monitor"
    ),

    path(
        "popup/",
        popup,
        name="popup"
    ),

    path(
        "softphone/",
        softphone,
        name="softphone"
    ),

    path(
        "api/navatel/Voip/Call",
        WebhookView.as_view(),
        {
            "event": "call"
        },
        name="navatel-call-webhook"
    ),

    path(
        "api/navatel/Voip/Answer",
        WebhookView.as_view(),
        {
            "event": "answer"
        },
        name="navatel-answer-webhook"
    ),

    path(
        "api/navatel/Voip/EndCall",
        WebhookView.as_view(),
        {
            "event": "endcall"
        },
        name="navatel-endcall-webhook"
    ),

]