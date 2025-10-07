from django.db import models

class Contact(models.Model):
        full_name = models.CharField(max_length=120)
        email = models.EmailField()
        phone_number = models.CharField(max_length=60)
        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return self.full_name