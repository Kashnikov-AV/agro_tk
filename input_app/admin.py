from django.contrib import admin
from .models import *


# Register your models here.
class TkAdmin(admin.ModelAdmin):
    model = Tk
    list_display = ('pk', 'name')
admin.site.register(Tk, TkAdmin)


class BlockAdmin(admin.ModelAdmin):
    model = Block
    list_display = ('key', 'tk', 'pk')
admin.site.register(Block, BlockAdmin)


class ValveAdmin(admin.ModelAdmin):
    model = Valve
    list_display = ('block', 'key', 'pk')
admin.site.register(Valve, ValveAdmin)


class RecordAdmin(admin.ModelAdmin):
    model = Record
    list_display = ('pk',)
admin.site.register(Record, RecordAdmin)