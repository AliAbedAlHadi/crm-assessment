import random
from datetime import timedelta, date

from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth import get_user_model

from core.models import Lead, Contact, Note, Reminder, Correspondence


FIRST_NAMES = [
    "Olivia", "Liam", "Noah", "Emma", "Ava", "Sophia", "Mia", "Isabella",
    "Amelia", "Harper", "Mason", "Ethan", "Logan", "Lucas", "Benjamin",
]
LAST_NAMES = [
    "Johnson", "Smith", "Williams", "Brown", "Jones", "Garcia", "Miller",
    "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez",
]
STATUSES = ["new", "contacted", "qualified", "lost"]
NOTE_SNIPPETS = [
    "Left a voicemail and awaiting response.",
    "Sent intro email with product overview.",
    "Scheduled a follow-up call next week.",
    "Prospect requested pricing details.",
    "Met at conference; interested in demo.",
    "Forwarded case studies and testimonials.",
]
CORR_TYPES = ["email", "call", "meeting"]
COMPANIES = [
    "Acme Corp", "Globex", "Initech", "Umbrella", "Soylent", "Vehement", "Stark Industries",
    "Wayne Enterprises", "Hooli", "Wonka Industries",
]
DOMAINS = ["example.com", "corp.io", "business.net", "company.org"]


def rand_name():
    return random.choice(FIRST_NAMES), random.choice(LAST_NAMES)


def rand_email(first, last):
    return f"{first.lower()}.{last.lower()}@{random.choice(DOMAINS)}"


def rand_phone():
    return f"+1-{random.randint(200, 999)}-{random.randint(200, 999)}-{random.randint(1000, 9999)}"


class Command(BaseCommand):
    help = "Seed more demo data"

    def add_arguments(self, parser):
        parser.add_argument("--leads", type=int, default=10, help="Number of leads to create")

    def handle(self, *args, **kwargs):
        User = get_user_model()
        users = list(User.objects.all())
        if not users:
            self.stdout.write(self.style.WARNING("No users found; create users before seeding"))
            return

        num_leads = kwargs.get("leads", 10)
        self.stdout.write(f"Creating {num_leads} leads with related data...")

        created_leads = []
        for i in range(num_leads):
            owner = random.choice(users)
            company = random.choice(COMPANIES)
            lead = Lead.objects.create(
                name=f"{company} #{random.randint(100,999)}",
                status=random.choice(STATUSES),
                owner=owner,
            )
            created_leads.append(lead)

        total_contacts = total_notes = total_reminders = total_corr = 0

        for lead in created_leads:
            # Contacts 2–3 per lead
            num_contacts = random.randint(2, 3)
            contacts = []
            for _ in range(num_contacts):
                fn, ln = rand_name()
                c = Contact.objects.create(
                    lead=lead,
                    name=f"{fn} {ln}",
                    email=rand_email(fn, ln),
                    phone=rand_phone(),
                )
                contacts.append(c)
            total_contacts += len(contacts)

            # Notes 2 per lead
            for _ in range(2):
                Note.objects.create(
                    lead=lead,
                    content=random.choice(NOTE_SNIPPETS),
                    created_by=lead.owner,
                )
            total_notes += 2

            # Reminders 1–2 per lead
            r_count = random.randint(1, 2)
            for _ in range(r_count):
                remind_in_days = random.randint(1, 21)
                remind_at = timezone.now() + timedelta(days=remind_in_days, hours=random.randint(0, 23))
                Reminder.objects.create(
                    lead=lead,
                    reminder_text=f"Follow up on {lead.name}",
                    remind_at=remind_at,
                    created_by=lead.owner,
                )
            total_reminders += r_count

            # Correspondence 1–2 per contact
            for c in contacts:
                c_count = random.randint(1, 2)
                for _ in range(c_count):
                    Correspondence.objects.create(
                        contact=c,
                        type=random.choice(CORR_TYPES),
                        summary=random.choice(NOTE_SNIPPETS),
                        date=date.today() - timedelta(days=random.randint(0, 14)),
                        created_by=lead.owner,
                    )
                total_corr += c_count

        self.stdout.write(self.style.SUCCESS(
            f"More demo data seeded successfully: leads={len(created_leads)}, contacts={total_contacts}, notes={total_notes}, reminders={total_reminders}, correspondence={total_corr}"
        ))
