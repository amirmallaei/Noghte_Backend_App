from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager, AbstractUser
from django.utils.translation import gettext_lazy as _
from django.core import validators
import uuid

# Create your models here.
class UserManager(BaseUserManager):
    def create_user(self, phone_number, password=None, **extra_fields):
        if not phone_number:
            raise ValueError("Phone number is required")
        
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        extra_fields["is_active"] = False
        user = self.model(phone_number = phone_number, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone_number, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")
        return self.create_user(phone_number, password=password, **extra_fields)
    

class User(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    first_name = models.CharField(verbose_name=_("First Name"),max_length=50, blank=True)
    last_name = models.CharField(verbose_name=_("Last Name"), max_length=50, blank=True)
    phone_number = models.BigIntegerField(
        verbose_name=_("Phone No."),
        unique=True,
        validators=[
            validators.RegexValidator(
                regex=r"^989\d{9}$",
                message="Enter a valid phone number.eq 989....."
            )
        ],
        error_messages={
            "unique": "A user with this phone number already exists."
    })
    email = models.EmailField(verbose_name=_("Email"), unique=True, blank=True, null=True)

    is_staff = models.BooleanField(verbose_name=_("is Staff"), default=False, 
                                   help_text="Whether User can Login into Admin panel")
    
    is_active = models.BooleanField(verbose_name=_("is Active"),default=True, 
                                    help_text="Whether User can login or not")
    
    date_joined = models.DateTimeField(verbose_name=_("Date Joined"), 
                                       auto_created=True, null=True, blank=True)

    def __str__(self):
        return str(self.phone_number)

    USERNAME_FIELD = "phone_number"

    objects = UserManager()


class UserProfile(models.Model):
    GENDER_CHOICES = (
        (1, "Male"),
        (2, "Female"),
        (3, "Prefer Not to Say"),
    )
    ROLE_CHOICES = (
        (1, "User"),
        (2, "Operator"),
        (3, "Manager"),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    role = models.PositiveSmallIntegerField(choices=ROLE_CHOICES, default=1)
    avatar = models.ImageField(upload_to="images/avatars/", blank=True, null=True)
    gender = models.PositiveSmallIntegerField(choices=GENDER_CHOICES, default=3)
    birthday = models.DateField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)