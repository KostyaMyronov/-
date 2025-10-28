from django.db import models

class Worker(models.Model):
    name = models.CharField(max_length=20, blank=False)
    password = models.CharField(max_length=20, blank=False)
    role = models.CharField(max_length=20, blank=False)

    def __str__(self):
        return self.name

class Cook(models.Model):
    name = models.CharField(max_length=20, blank=False)

    def __str__(self):
        return self.name