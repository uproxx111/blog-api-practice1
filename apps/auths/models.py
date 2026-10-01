from typing import Any

from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.db.models import BooleanField, CharField, EmailField

EMAIL_MAX_LEN = 254
NAME_MAX_LEN = 50


class UserManager(BaseUserManager["User"]):
    """Creates users that log in with an email."""

    def create_user(
        self,
        email: str,
        first_name: str,
        last_name: str,
        password: str | None = None,
        **extra_fields: Any,
    ) -> "User":
        """Create a user. The email is lower-cased and the password is hashed."""
        if not email:
            raise ValueError("Email is required")
        user = self.model(
            email=self.normalize_email(email).lower(),
            first_name=first_name,
            last_name=last_name,
            **extra_fields,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(
        self,
        email: str,
        first_name: str,
        last_name: str,
        password: str | None = None,
        **extra_fields: Any,
    ) -> "User":
        """Create a user who can use the admin and has all permissions."""
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, first_name, last_name, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """A blog user. The email is the login."""

    email = EmailField(max_length=EMAIL_MAX_LEN, unique=True)
    first_name = CharField(max_length=NAME_MAX_LEN)
    last_name = CharField(max_length=NAME_MAX_LEN)
    is_active = BooleanField(default=True)
    is_staff = BooleanField(default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]

    objects = UserManager()

    class Meta:
        verbose_name = "user"
        verbose_name_plural = "users"

    def __str__(self) -> str:
        return self.email
