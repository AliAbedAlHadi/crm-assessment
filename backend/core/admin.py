from django.contrib import admin
from .models import User, Lead, Contact, Note, Reminder, Correspondence, AuditLog

admin.site.register(User)
admin.site.register(Lead)
admin.site.register(Contact)
admin.site.register(Note)
admin.site.register(Reminder)
admin.site.register(Correspondence)
admin.site.register(AuditLog)
