from django.contrib import admin
from .models import User, Tracteur, DemandeLabour, Panne, TraceGPS

admin.site.register(User)
admin.site.register(Tracteur)
admin.site.register(DemandeLabour)
admin.site.register(Panne)
admin.site.register(TraceGPS)
