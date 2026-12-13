from django.apps import AppConfig


class MessageboardConfig(AppConfig):
    name = 'messageboard'

    def ready(self):
        import messageboard.signals