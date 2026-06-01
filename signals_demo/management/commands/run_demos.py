import threading
import time

from django.core.management.base import BaseCommand
from django.db import transaction

from signals_demo.models import MyModel


class Command(BaseCommand):
    help = 'Run demonstrations for Django signal properties and custom Rectangle class'

    def handle(self, *args, **options):
        self._test_signal_synchronicity()
        self._test_signal_threading()
        self._test_signal_transaction()
        self._test_rectangle_class()

    def _test_signal_synchronicity(self):
        self.stdout.write('\n' + '=' * 60)
        self.stdout.write('1. Testing Signal Synchronicity')
        self.stdout.write('=' * 60)

        start = time.time()
        print(f"[Main] Triggering save at {time.strftime('%H:%M:%S')}")

        obj = MyModel(name='Sync Test')
        obj._demo_q1 = True
        obj.save()

        elapsed = time.time() - start
        print(f"[Main] Save returned at {time.strftime('%H:%M:%S')} (took {elapsed:.2f}s)")

        if elapsed >= 1.0:
            self.stdout.write(self.style.SUCCESS(
                'SUCCESS: Caller blocked during execution. Signals are synchronous.\n'))
        else:
            self.stdout.write(self.style.ERROR(
                'ERROR: Save completed too quickly.\n'))

    def _test_signal_threading(self):
        self.stdout.write('\n' + '=' * 60)
        self.stdout.write('2. Testing Signal Threading')
        self.stdout.write('=' * 60)

        caller_thread = threading.get_ident()
        print(f"[Main] Caller thread: {caller_thread}")

        obj = MyModel(name='Thread Test')
        obj._demo_q2 = True
        obj.save()

        receiver_thread = getattr(obj, '_receiver_thread_id', None)
        print(f"[Main] Signal handler thread: {receiver_thread}")

        if caller_thread == receiver_thread:
            self.stdout.write(self.style.SUCCESS(
                'SUCCESS: Thread IDs match. Signals run in the same thread.\n'))
        else:
            self.stdout.write(self.style.ERROR(
                f'ERROR: Thread mismatch (Caller: {caller_thread}, Receiver: {receiver_thread})\n'))

    def _test_signal_transaction(self):
        self.stdout.write('\n' + '=' * 60)
        self.stdout.write('3. Testing Signal Transactions')
        self.stdout.write('=' * 60)

        count_before = MyModel.objects.count()
        print(f"[Main] Database count before save: {count_before}")

        try:
            with transaction.atomic():
                obj = MyModel(name='Transaction Test')
                obj._demo_q3_raise = True
                obj.save()
        except Exception as e:
            print(f"[Main] Caught expected exception: {e}")

        count_after = MyModel.objects.count()
        print(f"[Main] Database count after save: {count_after}")

        if count_after == count_before:
            self.stdout.write(self.style.SUCCESS(
                'SUCCESS: Database changes rolled back. Signals share the caller transaction.\n'))
        else:
            self.stdout.write(self.style.ERROR(
                'ERROR: Object committed to database despite exception.\n'))

    def _test_rectangle_class(self):
        self.stdout.write('\n' + '=' * 60)
        self.stdout.write('4. Testing Custom Rectangle Class Iteration')
        self.stdout.write('=' * 60)

        from signals_demo.rectangle import Rectangle

        rect = Rectangle(length=5, width=3)
        self.stdout.write('Created Rectangle(length=5, width=3)')
        self.stdout.write('Iterating over instance:')
        for item in rect:
            self.stdout.write(f'  {item}')
        self.stdout.write(self.style.SUCCESS('SUCCESS: Custom iteration works correctly.\n'))

