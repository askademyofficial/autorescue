from django.db import models
from accounts.models import User


class MechanicShop(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    longitude = models.FloatField()
    latitude = models.FloatField()
    address = models.TextField()

    def __str__(self):
        return self.name



class Vehicle(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    make = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    reg_number = models.CharField(max_length=20)
    year = models.PositiveIntegerField()

    def __str__(self):
        return self.reg_number


class RepairRequest(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
        ('completed', 'Completed'),
    )

    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    mechanic = models.ForeignKey(MechanicShop,on_delete=models.CASCADE)
    vehicle = models.ForeignKey(Vehicle,on_delete=models.CASCADE)
    fault_description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request {self.id}"