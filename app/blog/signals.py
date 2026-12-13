from django.core.cache import cache
from django.db import transaction
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

from .models import Post
from .constants import POST_LIST_CACHE_KEY


@receiver([post_save, post_delete], sender=Post)
def invalidate_post_list_cache(sender, using, **kwargs):
    transaction.on_commit(
        lambda: cache.delete(POST_LIST_CACHE_KEY),
        using=using,
    )