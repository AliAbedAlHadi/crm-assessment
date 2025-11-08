from rest_framework import serializers
from .models import User, Lead, Contact, Note, Reminder, Correspondence, AuditLog
from django.contrib.auth.password_validation import validate_password

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "role"]

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("username", "email", "password", "role")

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class AdminCreateUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("username", "email", "password", "role")

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class AuditLogSerializer(serializers.ModelSerializer):
    changed_by_username = serializers.ReadOnlyField(source="changed_by.username")

    class Meta:
        model = AuditLog
        fields = ("id", "entity_type", "entity_id", "changed_by", "changed_by_username", "changes", "changed_at")

class LeadSerializer(serializers.ModelSerializer):
    owner_username = serializers.ReadOnlyField(source="owner.username")

    class Meta:
        model = Lead
        fields = ["id", "name", "status", "owner", "owner_username", "created_at", "updated_at"]

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ["id", "lead", "name", "email", "phone", "created_at", "updated_at"]

class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["id", "lead", "content", "created_by", "created_at"]
        read_only_fields = ("created_by",)

class ReminderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reminder
        fields = ["id", "lead", "reminder_text", "remind_at", "created_by"]
        read_only_fields = ("created_by",)

class CorrespondenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Correspondence
        fields = ["id", "contact", "type", "summary", "date", "created_by"]
        read_only_fields = ("created_by",)
