
# from django.db import transaction
# from django.db.models.signals import pre_save, post_save, pre_delete
# from django.dispatch import receiver
# from django.contrib.auth import get_user_model
# from django.utils.timezone import now
# from .models import AuditLog
# from auditlog.middleware import get_current_user
# from datetime import datetime, date
# from django.db.models.fields.files import ImageFieldFile


# def serialize_value(value):
#     if value is None:
#         return None

#     if hasattr(value, '_meta'):
#         return str(value.pk) 

#     if isinstance(value, (datetime, date)):
#         return value.isoformat()

#     elif isinstance(value, ImageFieldFile):
#         try:
#             return value.url
#         except ValueError:
#             return str(value) if value else None

#     return value


# @receiver(pre_save)
# def audit_pre_save(sender, instance, **kwargs):

#     if sender == AuditLog:
#         return

#     try:
#         old_instance = sender.objects.get(pk=instance.pk)
#         old_data = {field.name: serialize_value(getattr(old_instance, field.name)) for field in instance._meta.fields}
#     except sender.DoesNotExist:
#         old_data = None

#     instance._old_data = old_data


# @receiver(post_save)
# def audit_post_save(sender, instance, created, **kwargs):
#     if sender == AuditLog:
#         return

#     user = get_current_user()
#     old_data = getattr(instance, '_old_data', None)
#     new_data = {field.name: serialize_value(getattr(instance, field.name)) for field in instance._meta.fields}
#     action = 'CREATE' if created else 'UPDATE'

#     def create_audit_log():
#         AuditLog.objects.create(
#             user=user,
#             action=action,
#             model_name=sender.__name__,
#             object_id=str(instance.pk),
#             old_data=old_data,
#             new_data=new_data,
#             timestamp=now()
#         )

#     transaction.on_commit(create_audit_log)


# @receiver(pre_delete)
# def audit_pre_delete(sender, instance, **kwargs):
#     if sender == AuditLog:
#         return

#     user = get_current_user()
#     old_data = {field.name: serialize_value(getattr(instance, field.name)) for field in instance._meta.fields}

#     def create_audit_log():
#         AuditLog.objects.create(
#             user=user,
#             action='DELETE',
#             model_name=sender.__name__,
#             object_id=str(instance.pk),
#             old_data=old_data,
#             new_data=None,
#             timestamp=now()
#         )

# from django.db.models.signals import post_save, post_delete
# from django.dispatch import receiver
# from .models import AuditLog
# from .utils import send_audit_log_to_kafka

# @receiver(post_save, sender=AuditLog)
# def audit_log_post_save(sender, instance, created, **kwargs):
#     send_audit_log_to_kafka(instance)

# @receiver(post_delete, sender=AuditLog)
# def audit_log_post_delete(sender, instance, **kwargs):
#     send_audit_log_to_kafka(instance)

from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
from django.forms.models import model_to_dict
from django.db import transaction
from .models import AuditLog
from .kafka_producer import publish_audit_log  # your kafka publishing function
from .middleware import get_current_user  

@receiver(post_save)
def audit_log_save(sender, instance, created, **kwargs):
    if sender == AuditLog:
        return  # avoid recursion

    user = get_current_user()  # Implement this or set None if unavailable

    action = 'CREATE' if created else 'UPDATE'
    old_data = None  # For updates, you can implement pre-save snapshot if desired
    new_data = model_to_dict(instance)

    audit_entry = AuditLog.objects.create(
        user=user,
        action=action,
        model_name=sender.__name__,
        object_id=str(instance.pk),
        old_data=old_data,
        new_data=new_data
    )

    # Publish after DB commit to avoid locking issues
    transaction.on_commit(lambda: publish_audit_log({
        'user': user.username if user else None,
        'action': action,
        'model_name': sender.__name__,
        'object_id': str(instance.pk),
        'timestamp': str(audit_entry.timestamp),
        'old_data': old_data,
        'new_data': new_data,
    }))


@receiver(pre_delete)
def audit_log_delete(sender, instance, **kwargs):
    if sender == AuditLog:
        return  # avoid recursion

    user = get_current_user()

    old_data = model_to_dict(instance)

    audit_entry = AuditLog.objects.create(
        user=user,
        action='DELETE',
        model_name=sender.__name__,
        object_id=str(instance.pk),
        old_data=old_data,
        new_data=None
    )

    transaction.on_commit(lambda: publish_audit_log({
        'user': user.username if user else None,
        'action': 'DELETE',
        'model_name': sender.__name__,
        'object_id': str(instance.pk),
        'timestamp': str(audit_entry.timestamp),
        'old_data': old_data,
        'new_data': None,
    }))
