from django.contrib import admin
from .models import *
# Register your models here.
@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    search_fields = ['name']


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_filter = ['state']
    search_fields = ['name']


@admin.register(CourtComplex)
class CourtComplexAdmin(admin.ModelAdmin):
    list_filter = ['district__state']
    search_fields = ['name']


@admin.register(Court)
class CourtAdmin(admin.ModelAdmin):
    list_filter = ['complex__district__state']
    search_fields = ['name']


@admin.register(CauseListEntry)
class CauseListEntryAdmin(admin.ModelAdmin):
    list_display = ('case_number', 'court', 'date')
    list_filter = ('date', 'court__complex__district__state')
    search_fields = ('case_number', 'petitioner', 'respondent')


@admin.register(SiteConfig)
class SiteConfigAdmin(admin.ModelAdmin):
    list_display = ('key', 'value')


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = (
        'court_name',
        'case_type',
        'filing_number',
        'registration_number',
        'case_category',
    )
    list_filter = ('case_category',)
    search_fields = ('court_name', 'case_type', 'filing_number', 'registration_number', 'cnr_number')



# @admin.register(Case)
# class CaseAdmin(admin.ModelAdmin):
#     list_display = (
#         'court_name',
#         'case_type',
#         'filing_number',
#         'registration_number',
#         'case_type_category'
#     )
#     list_filter = ('case_type_category',)
#     search_fields = ('court_name', 'case_type', 'filing_number', 'registration_number', 'cnr_number')

