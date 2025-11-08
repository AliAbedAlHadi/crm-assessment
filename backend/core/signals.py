from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import Lead, Contact, AuditLog


def diff_instance(old, new, fields):
    changes = {}
    for f in fields:
        old_val = getattr(old, f, None)
        new_val = getattr(new, f, None)
        if old_val != new_val:
            changes[f] = {"from": old_val, "to": new_val}
    return changes

@receiver(pre_save, sender=Lead)
def audit_lead(sender, instance, **kwargs):
    if not instance.pk:
        return
    try:
        old = sender.objects.get(pk=instance.pk)
    except sender.DoesNotExist:
        return
    changes = diff_instance(old, instance, ["name", "status", "owner_id"])
    if changes:
        AuditLog.objects.create(entity_type="lead", entity_id=instance.pk, changed_by=getattr(instance, "_changed_by", None), changes=changes)

@receiver(pre_save, sender=Contact)
def audit_contact(sender, instance, **kwargs):
    if not instance.pk:
        return
    try:
        old = sender.objects.get(pk=instance.pk)
    except sender.DoesNotExist:
        return
    changes = diff_instance(old, instance, ["name", "email", "phone", "lead_id"])
    if changes:
        AuditLog.objects.create(entity_type="contact", entity_id=instance.pk, changed_by=getattr(instance, "_changed_by", None), changes=changes)
