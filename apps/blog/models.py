from django.conf import settings
from django.db.models import (
    CASCADE,
    SET_NULL,
    CharField,
    DateTimeField,
    ForeignKey,
    ManyToManyField,
    Model,
    SlugField,
    TextChoices,
    TextField,
)

CATEGORY_NAME_MAX_LEN = 100
TAG_NAME_MAX_LEN = 50
POST_TITLE_MAX_LEN = 200
STATUS_MAX_LEN = 20


class Category(Model):
    name = CharField(max_length=CATEGORY_NAME_MAX_LEN, unique=True)
    slug = SlugField(unique=True)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self) -> str:
        return self.name


class Tag(Model):
    name = CharField(max_length=TAG_NAME_MAX_LEN, unique=True)
    slug = SlugField(unique=True)

    def __str__(self) -> str:
        return self.name


class Post(Model):
    class Status(TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"

    author = ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=CASCADE)
    title = CharField(max_length=POST_TITLE_MAX_LEN)
    slug = SlugField(unique=True)
    body = TextField()
    category = ForeignKey(to=Category, on_delete=SET_NULL, null=True, blank=True)
    tags = ManyToManyField(to=Tag, blank=True)
    status = CharField(max_length=STATUS_MAX_LEN, choices=Status, default=Status.DRAFT)
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.title


class Comment(Model):
    post = ForeignKey(to=Post, on_delete=CASCADE)
    author = ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=CASCADE)
    body = TextField()
    created_at = DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Comment {self.pk} on post {self.post_id}"
