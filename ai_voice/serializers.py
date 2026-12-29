
from rest_framework import serializers

from .models import (
    SIPAccount,
    AIAgent,
    SIPAgentBinding,
    Call,
    ConversationTurn,
)


class SIPAccountSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        required=False,
        allow_blank=False
    )

    class Meta:
        model = SIPAccount
        fields = "__all__"
        read_only_fields = (
            "encrypted_password",
            "registration_status",
            "last_registration_at",
            "last_error",
            "created_at",
            "updated_at",
        )

    def create(self, validated_data):
        password = validated_data.pop("password", None)

        account = SIPAccount.objects.create(**validated_data)

        if password:
            account.set_password(password)
            account.save(update_fields=["encrypted_password"])

        return account

    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)

        for key, value in validated_data.items():
            setattr(instance, key, value)

        if password:
            instance.set_password(password)

        instance.save()
        return instance


class AIAgentSerializer(serializers.ModelSerializer):

    class Meta:
        model = AIAgent
        fields = "__all__"


class SIPAgentBindingSerializer(serializers.ModelSerializer):

    class Meta:
        model = SIPAgentBinding
        fields = "__all__"


class ConversationTurnSerializer(serializers.ModelSerializer):

    class Meta:
        model = ConversationTurn
        fields = "__all__"


class CallSerializer(serializers.ModelSerializer):

    turns = ConversationTurnSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Call
        fields = "__all__"
