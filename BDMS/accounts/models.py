from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractBaseUser
from django.contrib.auth.models import PermissionsMixin
from django.contrib.auth.models import BaseUserManager

class UserProfileManager(BaseUserManager):
    def create_user(self, username, email, password=None):

        if not email:
            raise ValueError('User must have an email address!')

        if not username:
            raise ValueError('User must have an username!')

        email = self.normalize_email(email)
        user = self.model(username=username, email=email)

        user.set_password(password)
        user.save(using=self._db)

        return user


    def create_superuser(self, username, email, password):
        user = self.create_user(username=username, email=email, password=password)

        user.is_superuser = True
        user.is_staff = True

        user.save(using=self._db)

        return user



class UserProfile(AbstractBaseUser, PermissionsMixin):

    username = models.CharField(max_length=30, unique=True,null=True, blank=True)
    email = models.EmailField(max_length=255, unique=True)
    full_name = models.CharField(max_length=50, default='',null=True, blank=True)
    user_type = models.CharField(max_length=20,default='',null=True,blank=True) #Blood Bank, Hospital, Donors
    district = models.CharField(max_length=20,default='',null=True, blank=True)
    age = models.IntegerField(default=0,null=True, blank=True)
    sex = models.CharField(max_length=10,default='',null=True, blank=True)
    blood_group = models.CharField(max_length=5,default='',null=True, blank=True)
    phone = models.CharField(max_length=20,default=0,null=True, blank=True)
    address = models.CharField(max_length=200,default=0,null=True,blank=True)
    last_date_of_blood_donation = models.DateField(null=True,blank=True)
    amount_of_A_positive_blood = models.IntegerField(default=0,null=True,blank=True)
    amount_of_A_negative_blood = models.IntegerField(default=0,null=True,blank=True)
    amount_of_B_positive_blood = models.IntegerField(default=0,null=True,blank=True)
    amount_of_B_negative_blood = models.IntegerField(default=0,null=True,blank=True)
    amount_of_AB_positive_blood = models.IntegerField(default=0,null=True,blank=True)
    amount_of_AB_negative_blood = models.IntegerField(default=0,null=True,blank=True)
    amount_of_O_positive_blood = models.IntegerField(default=0,null=True,blank=True)
    amount_of_O_negative_blood = models.IntegerField(default=0,null=True,blank=True)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserProfileManager()


    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', ]


    def get_full_name(self):
        return self.username

    def get_short_name(self):
        return self.username

    def __str__(self):
        return self.username





