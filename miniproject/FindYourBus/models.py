from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from datetime import date

def validate_future_date(value):
    if value < date.today():
        raise ValidationError("Date must be today or a future date")


# Create your models here.
class usersprofile(models.Model):
    bususer = models.OneToOneField(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=30)
    age = models.IntegerField()
    proimg = models.ImageField(upload_to='usersprofile',null=True,blank=True)


class Bus(models.Model):
    name = models.CharField(max_length=200)
    from_place = models.CharField(max_length=200)
    to_place = models.CharField(max_length=200)
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    travel_date = models.DateField(validators=[validate_future_date])
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.name} - {self.from_place} to {self.to_place}"