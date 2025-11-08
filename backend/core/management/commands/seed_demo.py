from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = "Create demo users: manager/manager123 and agent/agent123"

    def handle(self, *args, **options):
        User = get_user_model()
        if not User.objects.filter(username="manager").exists():
            u = User.objects.create(username="manager", email="manager@example.com", role="manager")
            u.set_password("manager123")
            u.save()
            self.stdout.write(self.style.SUCCESS("Created manager user (manager/manager123)"))
        else:
            self.stdout.write("Manager user already exists")

        if not User.objects.filter(username="agent").exists():
            u = User.objects.create(username="agent", email="agent@example.com", role="agent")
            u.set_password("agent123")
            u.save()
            self.stdout.write(self.style.SUCCESS("Created agent user (agent/agent123)"))
        else:
            self.stdout.write("Agent user already exists")
