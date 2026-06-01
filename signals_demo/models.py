from django.db import models


class MyModel(models.Model):
    """Simple model used to demonstrate Django signals behaviour."""
    name = models.CharField(max_length=100)

    class Meta:
        app_label = 'signals_demo'

    def __str__(self):
        return self.name
