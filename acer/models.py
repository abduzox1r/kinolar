from django.db import models

class Kino(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=50)
    time = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    invented_date = models.DateField()
    image = models.ImageField(upload_to='kinolar/')

    def __str__(self):
        return self.name