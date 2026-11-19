from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, MaxLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.
class User(AbstractUser):
    
    pass
class Doctor(User):
    license_number = models.CharField(max_length=6,unique=True, validators=[MinLengthValidator(6), MaxLengthValidator(6)])
    phone = models.CharField(max_length=8,validotrs =[RegexValidator(regex=r'^\d{8}$', message='Phone number must be 8 digits')])
    Created_at = models.DateTimeField(auto_now_add=True,validotrs =[RegexValidator(regex=r'^\d{8}$', message='Phone number must be 8 digits')])
    updated_at = models.DateTimeField(auto_now=True)

    Specialties =models.ManyToManyField('Specialty', related_name='doctors')
number_validator = RegexValidator(regex=r'^\d{8}$', message='number must be 8 digits')
def validate_birth_date(value):
    if valus>= timezone.localdate():
        raise ValidationError('Birth date must be in the past.')
class Patient(User):
    national_id = models.CharField(max_length=8,unique=True,validators=[number_validator])
    phone = models.CharField(max_length=8,validators=[number_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    Created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
class Specialty(models.Model):
    name = models.CharField(max_length=100)
    Created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    


       

    
    
