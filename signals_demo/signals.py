import threading
import time

from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import MyModel


@receiver(post_save, sender=MyModel, dispatch_uid="q1_sync_receiver")
def q1_sync_receiver(sender, instance, created, **kwargs):
    if getattr(instance, '_demo_q1', False):
        print(f"  [Receiver 1] Started processing at {time.strftime('%H:%M:%S')}")
        time.sleep(1)
        print(f"  [Receiver 1] Finished processing at {time.strftime('%H:%M:%S')}")


@receiver(post_save, sender=MyModel, dispatch_uid="q2_thread_receiver")
def q2_thread_receiver(sender, instance, created, **kwargs):
    if getattr(instance, '_demo_q2', False):
        instance._receiver_thread_id = threading.get_ident()
        print(f"  [Receiver 2] Executing in thread: {threading.get_ident()}")


@receiver(post_save, sender=MyModel, dispatch_uid="q3_transaction_receiver")
def q3_transaction_receiver(sender, instance, created, **kwargs):
    if getattr(instance, '_demo_q3_raise', False):
        print("  [Receiver 3] Raising exception to test transaction rollback")
        raise Exception("Triggered database rollback from signal handler")

