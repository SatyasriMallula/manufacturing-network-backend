from django.contrib import admin
from .models import RFQ, RFQRecipient

admin.site.register(RFQ)
admin.site.register(RFQRecipient)
