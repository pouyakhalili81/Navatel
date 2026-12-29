
from django.contrib import admin

from .models import (
    SIPAccount,
    AIAgent,
    SIPAgentBinding,
    Call,
    ConversationTurn,
)


@admin.register(SIPAccount)
class SIPAccountAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "server",
        "username",
        "transport",
        "registration_status",
        "enabled",
    )

    list_filter = (
        "transport",
        "registration_status",
        "enabled",
    )

    search_fields = (
        "name",
        "server",
        "username",
    )

    readonly_fields = (
        "registration_status",
        "last_registration_at",
        "last_error",
        "created_at",
        "updated_at",
    )


@admin.register(AIAgent)
class AIAgentAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "language",
        "stt_provider",
        "llm_provider",
        "tts_provider",
        "enabled",
    )

    list_filter = (
        "language",
        "enabled",
    )

    search_fields = ("name",)


@admin.register(SIPAgentBinding)
class SIPAgentBindingAdmin(admin.ModelAdmin):

    list_display = (
        "sip_account",
        "agent",
        "max_concurrent_calls",
        "enabled",
    )


class ConversationTurnInline(admin.TabularInline):

    model = ConversationTurn
    extra = 0
    readonly_fields = ("role", "text", "created_at")


@admin.register(Call)
class CallAdmin(admin.ModelAdmin):

    list_display = (
        "caller_number",
        "destination_number",
        "sip_account",
        "agent",
        "status",
        "started_at",
        "duration_seconds",
    )

    list_filter = (
        "status",
        "started_at",
    )

    search_fields = (
        "caller_number",
        "destination_number",
        "linked_id",
    )

    readonly_fields = (
        "id",
        "started_at",
        "answered_at",
        "ended_at",
        "duration_seconds",
    )

    inlines = [ConversationTurnInline]
