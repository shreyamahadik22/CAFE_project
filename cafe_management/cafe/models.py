from django.db import models


class Cafe(models.Model):
    name = models.CharField(max_length=100)
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    location = models.CharField(max_length=255)

    class Meta:
        verbose_name = 'Cafe'
        verbose_name_plural = 'Cafe Details'

    def __str__(self):
        return self.name
