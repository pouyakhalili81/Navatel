from django.shortcuts import render

from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status

from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync


def home(request):

    return render(
        request,
        "calls/index.html"
    )


def popup(request):

    return render(
        request,
        "calls/popup.html"
    )


def softphone(request):

    return render(
        request,
        "calls/softphone.html"
    )


class WebhookView(GenericAPIView):

    authentication_classes = []

    def post(self, request, *args, **kwargs):

        print("REQUEST DATA:")
        print(request.data)

        print("CONTENT TYPE:")
        print(request.content_type)

        data = request.data

        event = kwargs.get("event")

        channel_layer = get_channel_layer()

        async_to_sync(
            channel_layer.group_send
        )(
            "calls",
            {
                "type": "call.event",
                "event": event,
                "data": data,
            },
        )

        return Response(
            {
                "ok": True,
                "event": event,
                "received": data,
            },
            status=status.HTTP_200_OK,
        )
def json_monitor(request):

    return render(
        request,
        "calls/json.html"
    )