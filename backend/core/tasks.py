from celery import shared_task
import logging

logger = logging.getLogger(__name__)

@shared_task
def send_reminder(reminder_id, lead_id, reminder_text):
    logger.info(f"Reminder #{reminder_id} for lead #{lead_id}: {reminder_text}")
    print(f"Reminder #{reminder_id} for lead #{lead_id}: {reminder_text}")
