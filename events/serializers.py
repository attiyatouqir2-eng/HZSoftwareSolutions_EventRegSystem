from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Event, Registration

# ---------------- USER SERIALIZER ----------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]

# ---------------- EVENT SERIALIZER ----------------
class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = "__all__"

# ---------------- REGISTRATION SERIALIZERS ----------------
class RegistrationCreateSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    event = serializers.PrimaryKeyRelatedField(queryset=Event.objects.all())

    class Meta:
        model = Registration
        fields = ['id', 'user', 'event', 'registered_at']
        read_only_fields = ['id', 'user', 'registered_at']

    def validate(self, attrs):
        user = self.context['request'].user
        event = attrs['event']

        if Registration.objects.filter(user=user, event=event).exists():
            raise serializers.ValidationError("You are already registered for this event")

        if event.capacity and Registration.objects.filter(event=event).count() >= event.capacity:
            raise serializers.ValidationError("Event capacity is full.")

        return attrs


class RegistrationListSerializer(serializers.ModelSerializer):
    event = EventSerializer(read_only=True)

    class Meta:
        model = Registration
        fields = ['id', 'user', 'event', 'registered_at']
        read_only_fields = ['id', 'user', 'event', 'registered_at']