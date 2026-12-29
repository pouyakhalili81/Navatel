
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

from .models import (
    SIPAccount,
    AIAgent,
    SIPAgentBinding,
    Call,
)

from .serializers import (
    SIPAccountSerializer,
    AIAgentSerializer,
    SIPAgentBindingSerializer,
    CallSerializer,
)

from .services import (
    finish_call,
)


class SIPAccountViewSet(viewsets.ModelViewSet):

    queryset = SIPAccount.objects.all().order_by("-created_at")
    serializer_class = SIPAccountSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=["post"])
    def enable(self, request, pk=None):
        account = self.get_object()

        account.enabled = True
        account.save(update_fields=["enabled"])

        return Response({
            "message": "SIP account enabled"
        })

    @action(detail=True, methods=["post"])
    def disable(self, request, pk=None):
        account = self.get_object()

        account.enabled = False
        account.save(update_fields=["enabled"])

        return Response({
            "message": "SIP account disabled"
        })


class AIAgentViewSet(viewsets.ModelViewSet):

    queryset = AIAgent.objects.all()
    serializer_class = AIAgentSerializer
    permission_classes = [IsAuthenticated]


class SIPAgentBindingViewSet(viewsets.ModelViewSet):

    queryset = SIPAgentBinding.objects.select_related(
        "sip_account",
        "agent"
    )

    serializer_class = SIPAgentBindingSerializer
    permission_classes = [IsAuthenticated]


class CallViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Call.objects.select_related(
        "sip_account",
        "agent"
    ).prefetch_related("turns").order_by("-started_at")

    serializer_class = CallSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"])
    def active(self, request):
        calls = self.get_queryset().filter(
            status__in=[
                "ringing",
                "answered",
                "processing"
            ]
        )

        serializer = self.get_serializer(calls, many=True)

        return Response(serializer.data)

    @action(detail=True, methods=["post"])
    def close(self, request, pk=None):
        call = self.get_object()

        if call.status in ["completed", "failed"]:
            return Response(
                {"error": "Call already finished"},
                status=status.HTTP_400_BAD_REQUEST
            )

        finish_call(call.id)

        return Response({
            "message": "Call marked as completed"
        })

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods

from .models import SIPAccount, AIAgent, SIPAgentBinding, Call


@require_http_methods(["GET", "POST"])
def ai_dashboard(request):

    if request.method == "POST":

        action = request.POST.get("action")

        try:

            # ثبت حساب SIP
            if action == "create_sip":

                name = request.POST.get("name", "").strip()
                server = request.POST.get("server", "").strip()
                username = request.POST.get("username", "").strip()
                auth_username = request.POST.get("auth_username", "").strip()
                password = request.POST.get("password", "")
                port = int(request.POST.get("port", 5060))
                transport = request.POST.get("transport", "udp")

                if not auth_username:
                    auth_username = username

                account = SIPAccount.objects.create(
                    name=name,
                    server=server,
                    port=port,
                    username=username,
                    auth_username=auth_username,
                    transport=transport,
                    enabled=True,
                )

                account.set_password(password)
                account.save()

                messages.success(
                    request,
                    "حساب SIP با موفقیت ذخیره شد."
                )

            # ساخت اپراتور هوشمند
            elif action == "create_agent":

                AIAgent.objects.create(
                    name=request.POST.get("name", "").strip(),
                    description=request.POST.get("description", ""),
                    greeting=request.POST.get("greeting", ""),
                    system_prompt=request.POST.get("system_prompt", ""),
                    language="fa",
                    stt_provider="openai",
                    llm_provider="openai",
                    tts_provider="openai",
                    llm_model=request.POST.get(
                        "llm_model", "gpt-4.1-mini"
                    ),
                    tts_voice=request.POST.get(
                        "tts_voice", "marin"
                    ),
                    enabled=True,
                )

                messages.success(
                    request,
                    "اپراتور هوشمند با موفقیت ساخته شد."
                )

            # اتصال حساب SIP به اپراتور
            elif action == "create_binding":

                account = get_object_or_404(
                    SIPAccount,
                    id=request.POST.get("sip_account")
                )

                agent = get_object_or_404(
                    AIAgent,
                    id=request.POST.get("agent")
                )

                max_calls = int(
                    request.POST.get("max_concurrent_calls", 5)
                )

                if max_calls < 1:
                    raise ValueError(
                        "تعداد تماس همزمان باید حداقل ۱ باشد."
                    )

                SIPAgentBinding.objects.update_or_create(
                    sip_account=account,
                    defaults={
                        "agent": agent,
                        "max_concurrent_calls": max_calls,
                        "enabled": True,
                    }
                )

                messages.success(
                    request,
                    "حساب SIP به اپراتور متصل شد."
                )

            else:
                messages.error(request, "درخواست نامعتبر است.")

        except Exception as e:

            messages.error(
                request,
                f"خطا در ثبت اطلاعات: {str(e)}"
            )

        return redirect("ai_dashboard")

    # اطلاعات مورد نیاز صفحه
    sip_accounts = SIPAccount.objects.all().order_by("-id")

    agents = AIAgent.objects.all().order_by("-id")

    bindings = SIPAgentBinding.objects.select_related(
        "sip_account",
        "agent"
    ).all()

    recent_calls = Call.objects.select_related(
        "agent",
        "sip_account"
    ).order_by("-started_at")[:10]

    context = {
        "sip_accounts": sip_accounts,
        "agents": agents,
        "bindings": bindings,
        "recent_calls": recent_calls,
    }

    return render(
        request,
        "ai_voice/dashboard.html",
        context
    )

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods

from .models import SIPAccount, AIAgent, SIPAgentBinding, Call


@require_http_methods(["GET", "POST"])
def ai_dashboard(request):

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "create_sip":
            account = SIPAccount(
                name=request.POST.get("name"),
                server=request.POST.get("server"),
                port=request.POST.get("port") or 5060,
                username=request.POST.get("username"),
                auth_username=request.POST.get("auth_username"),
                transport=request.POST.get("transport") or "udp",
                context=request.POST.get("context") or "ai-inbound",
            )
            account.set_password(request.POST.get("password"))
            account.save()

        elif action == "create_agent":
            AIAgent.objects.create(
                name=request.POST.get("name"),
                description=request.POST.get("description", ""),
                system_prompt=request.POST.get("system_prompt", ""),
                greeting=request.POST.get("greeting", ""),
            )

        elif action == "create_binding":
            SIPAgentBinding.objects.create(
                sip_account_id=request.POST.get("sip_account"),
                agent_id=request.POST.get("agent"),
                max_concurrent_calls=request.POST.get("max_concurrent_calls") or 5,
            )

    context = {
        "sip_accounts": SIPAccount.objects.all(),
        "agents": AIAgent.objects.all(),
        "bindings": SIPAgentBinding.objects.select_related(
            "sip_account", "agent"
        ),
        "recent_calls": Call.objects.select_related(
            "sip_account", "agent"
        ).order_by("-created_at")[:20],
    }

    return render(request, "ai_voice/dashboard.html", context)
