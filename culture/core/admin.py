from django.contrib import admin
from users.models import User
from billboards.models import *
admin.site.register(User)
admin.site.register(Event)
