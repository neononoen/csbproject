import logging
from django.contrib.auth.signals import user_login_failed, user_logged_in
from django.core.cache import cache
from django.dispatch import receiver

logger = logging.getLogger('security')

@receiver(user_login_failed)
def track_failed_attempts(sender, credentials, request, **kwargs):
    username = credentials.get('username')
    if not username:
        return

    cache_key= f'failed_login:{username}'
    attempts = cache.get(cache_key, 0) + 1
    cache.set(cache_key, attempts, 300)

    if attempts >= 3:
        logger.warning('Multiple failed login attempts by %s', username)

@receiver(user_logged_in)
def reset_failed_attempts(sender, request, user, **kwargs):
    cache_key = f'failed_login:{user.get_username().strip().lower()}'
    cache.delete(cache_key)
