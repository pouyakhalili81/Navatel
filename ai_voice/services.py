
from django.db import transaction
from django.utils import timezone

from .models import (
    Call,
    ConversationTurn,
    SIPAccount,
    AIAgent,
)


@transaction.atomic
def create_call(
    sip_account_id,
    caller_number="",
    destination_number="",
    channel_id="",
    linked_id="",
):
    account = SIPAccount.objects.select_for_update().get(
        id=sip_account_id,
        enabled=True
    )

    binding = account.agent_binding

    if not binding.enabled or not binding.agent.enabled:
        raise ValueError("AI Agent is disabled")

    active_calls = Call.objects.filter(
        sip_account=account,
        status__in=["ringing", "answered", "processing"]
    ).count()

    if active_calls >= binding.max_concurrent_calls:
        raise ValueError("Maximum concurrent calls reached")

    call = Call.objects.create(
        sip_account=account,
        agent=binding.agent,
        caller_number=caller_number,
        destination_number=destination_number,
        asterisk_channel_id=channel_id,
        linked_id=linked_id,
        status="ringing",
    )

    return call


def mark_call_answered(call_id):
    call = Call.objects.get(id=call_id)

    call.status = "answered"
    call.answered_at = timezone.now()

    call.save(
        update_fields=["status", "answered_at"]
    )

    return call


def mark_call_processing(call_id):
    Call.objects.filter(
        id=call_id,
        status="answered"
    ).update(status="processing")


def save_turn(call_id, role, text):
    if role not in ["user", "assistant", "system"]:
        raise ValueError("Invalid conversation role")

    return ConversationTurn.objects.create(
        call_id=call_id,
        role=role,
        text=text
    )



def finish_call(call_id, failed=False, error=""):
    call = Call.objects.get(id=call_id)

    call.error_message = error
    call.save(update_fields=["error_message"])

    call.finish(
        status="failed" if failed else "completed"
    )

    return call

