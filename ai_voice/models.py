
import uuid

from django.db import models
from django.utils import timezone


class SIPAccount(models.Model):

    TRANSPORT_CHOICES = [
        ("udp", "UDP"),
        ("tcp", "TCP"),
        ("tls", "TLS"),
    ]

    STATUS_CHOICES = [
        ("unknown", "Unknown"),
        ("registered", "Registered"),
        ("unregistered", "Unregistered"),
        ("error", "Error"),
    ]

    name = models.CharField(max_length=100)

    server = models.CharField(max_length=255)
    port = models.PositiveIntegerField(default=5060)

    username = models.CharField(max_length=150)
    auth_username = models.CharField(
        max_length=150,
        blank=True
    )

    encrypted_password = models.TextField(blank=True)

    transport = models.CharField(
        max_length=10,
        choices=TRANSPORT_CHOICES,
        default="udp"
    )

    context = models.CharField(
        max_length=100,
        default="ai-inbound"
    )

    enabled = models.BooleanField(default=True)

    registration_status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="unknown"
    )

    last_registration_at = models.DateTimeField(
        null=True,
        blank=True
    )

    last_error = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.username}"

    def set_password(self, raw_password):
        from .security import encrypt_secret
        self.encrypted_password = encrypt_secret(raw_password)

    def get_password(self):
        from .security import decrypt_secret
        return decrypt_secret(self.encrypted_password)


class AIAgent(models.Model):

    STT_CHOICES = [
        ("openai", "OpenAI"),
        ("local", "Local"),
    ]

    LLM_CHOICES = [
        ("openai", "OpenAI"),
        ("local", "Local"),
    ]

    TTS_CHOICES = [
        ("openai", "OpenAI"),
        ("local", "Local"),
    ]

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    system_prompt = models.TextField(
        default="شما یک اپراتور تلفنی فارسی زبان و مودب هستید."
    )

    greeting = models.TextField(
        default="سلام، وقت بخیر. چطور می‌توانم کمکتان کنم؟"
    )

    language = models.CharField(
        max_length=10,
        default="fa"
    )

    stt_provider = models.CharField(
        max_length=20,
        choices=STT_CHOICES,
        default="openai"
    )

    llm_provider = models.CharField(
        max_length=20,
        choices=LLM_CHOICES,
        default="openai"
    )

    tts_provider = models.CharField(
        max_length=20,
        choices=TTS_CHOICES,
        default="openai"
    )

    llm_model = models.CharField(
        max_length=100,
        default="gpt-4.1-mini"
    )

    tts_voice = models.CharField(
        max_length=100,
        default="marin"
    )

    enabled = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class SIPAgentBinding(models.Model):
    """
    اتصال یک اکانت SIP به اپراتور هوشمند
    """

    sip_account = models.OneToOneField(
        SIPAccount,
        on_delete=models.CASCADE,
        related_name="agent_binding"
    )

    agent = models.ForeignKey(
        AIAgent,
        on_delete=models.PROTECT,
        related_name="sip_bindings"
    )

    max_concurrent_calls = models.PositiveIntegerField(default=5)

    enabled = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.sip_account} -> {self.agent}"


class Call(models.Model):

    STATUS_CHOICES = [
        ("ringing", "Ringing"),
        ("answered", "Answered"),
        ("processing", "Processing"),
        ("completed", "Completed"),
        ("failed", "Failed"),
        ("transferred", "Transferred"),
    ]

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    sip_account = models.ForeignKey(
        SIPAccount,
        on_delete=models.SET_NULL,
        null=True,
        related_name="calls"
    )

    agent = models.ForeignKey(
        AIAgent,
        on_delete=models.SET_NULL,
        null=True,
        related_name="calls"
    )

    asterisk_channel_id = models.CharField(
        max_length=255,
        blank=True,
        db_index=True
    )

    linked_id = models.CharField(
        max_length=255,
        blank=True,
        db_index=True
    )

    caller_number = models.CharField(max_length=100, blank=True)

    destination_number = models.CharField(max_length=100, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="ringing",
        db_index=True
    )

    started_at = models.DateTimeField(default=timezone.now)

    answered_at = models.DateTimeField(null=True, blank=True)

    ended_at = models.DateTimeField(null=True, blank=True)

    duration_seconds = models.PositiveIntegerField(default=0)

    recording_path = models.CharField(max_length=500, blank=True)

    error_message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def finish(self, status="completed"):
        self.ended_at = timezone.now()

        if self.answered_at:
            self.duration_seconds = int(
                (self.ended_at - self.answered_at).total_seconds()
            )

        self.status = status

        self.save(
            update_fields=[
                "ended_at",
                "duration_seconds",
                "status"
            ]
        )

    def __str__(self):
        return f"{self.caller_number} - {self.status}"


class ConversationTurn(models.Model):

    ROLE_CHOICES = [
        ("user", "Caller"),
        ("assistant", "AI"),
        ("system", "System"),
    ]

    call = models.ForeignKey(
        Call,
        on_delete=models.CASCADE,
        related_name="turns"
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.call_id} - {self.role}"
