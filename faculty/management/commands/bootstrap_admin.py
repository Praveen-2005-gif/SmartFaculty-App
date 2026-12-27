import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = 'Create the initial admin user from temporary deployment environment variables.'

    def handle(self, *args, **options):
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME', '').strip()
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', '')
        email = os.environ.get('DJANGO_SUPERUSER_EMAIL', '').strip()

        if not username and not password:
            self.stdout.write('No initial admin credentials configured; skipping.')
            return
        if not username or not password:
            raise CommandError('Set both DJANGO_SUPERUSER_USERNAME and DJANGO_SUPERUSER_PASSWORD.')

        user_model = get_user_model()
        if user_model.objects.filter(**{user_model.USERNAME_FIELD: username}).exists():
            self.stdout.write(f'Admin user {username!r} already exists; skipping.')
            return

        user_model.objects.create_superuser(**{
            user_model.USERNAME_FIELD: username,
            'email': email,
            'password': password,
        })
        self.stdout.write(self.style.SUCCESS(f'Created initial admin user {username!r}.'))
