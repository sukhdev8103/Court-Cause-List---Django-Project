from django.db import models

# Create your models here.
class State(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=10, blank=True)
    def __str__(self):
        return self.name


class District(models.Model):
    state = models.ForeignKey(State, related_name='districts', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    def __str__(self):
        return f"{self.name} ({self.state})"


class CourtComplex(models.Model):
    district = models.ForeignKey(District, related_name='complexes', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    def __str__(self):
        return f"{self.name} - {self.district}"


class Court(models.Model):
    complex = models.ForeignKey(CourtComplex, related_name='courts', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    def __str__(self):
        return self.name


class CauseListEntry(models.Model):
    court = models.ForeignKey(Court, related_name='causelists', on_delete=models.CASCADE)
    case_number = models.CharField(max_length=100)
    petitioner = models.CharField(max_length=255, blank=True)
    respondent = models.CharField(max_length=255, blank=True)
    bench = models.CharField(max_length=255, blank=True)
    date = models.DateField()
    notes = models.TextField(blank=True)


class Meta:
    ordering = ['date', 'case_number']


    def __str__(self):
        return f"{self.case_number} — {self.court} ({self.date})"


# Optional: model for site-level dynamic config
class SiteConfig(models.Model):
    key = models.SlugField(unique=True)
    value = models.TextField(blank=True)
    def __str__(self):
        return self.key

from django.db import models

STATE_CHOICES = [
    ('AP', 'Andhra Pradesh'), ('AR', 'Arunachal Pradesh'), ('AS', 'Assam'),
    ('BR', 'Bihar'), ('CG', 'Chhattisgarh'), ('GA', 'Goa'), ('GJ', 'Gujarat'),
    ('HR', 'Haryana'), ('HP', 'Himachal Pradesh'), ('JH', 'Jharkhand'),
    ('KA', 'Karnataka'), ('KL', 'Kerala'), ('MP', 'Madhya Pradesh'),
    ('MH', 'Maharashtra'), ('MN', 'Manipur'), ('ML', 'Meghalaya'),
    ('MZ', 'Mizoram'), ('NL', 'Nagaland'), ('OD', 'Odisha'), ('PB', 'Punjab'),
    ('RJ', 'Rajasthan'), ('SK', 'Sikkim'), ('TN', 'Tamil Nadu'),
    ('TS', 'Telangana'), ('TR', 'Tripura'), ('UP', 'Uttar Pradesh'),
    ('UK', 'Uttarakhand'), ('WB', 'West Bengal'),
    ('AN', 'Andaman and Nicobar Islands'), ('CH', 'Chandigarh'),
    ('DN', 'Dadra and Nagar Haveli and Daman and Diu'),
    ('DL', 'Delhi'), ('JK', 'Jammu and Kashmir'), ('LA', 'Ladakh'),
    ('LD', 'Lakshadweep'), ('PY', 'Puducherry'),
]

CASE_TYPE_CHOICES = [
    ('Criminal', 'Criminal Case'),
    ('Civil', 'Civil Case'),
]


class Case(models.Model):
    CASE_CATEGORY_CHOICES = [
        ('Civil', 'Civil'),
        ('Criminal', 'Criminal'),
    ]
    
    case_category = models.CharField(max_length=20, choices=[('Civil', 'Civil'), ('Criminal', 'Criminal')])
    court_name = models.CharField(max_length=200,blank=True)
    case_type = models.CharField(max_length=100 ,blank=True)
    filing_number = models.CharField(max_length=50,blank=True)
    filing_date = models.DateField(null=True, blank=True)
    registration_number = models.CharField(max_length=50,blank=True)
    registration_date = models.DateField(null=True, blank=True)
    cnr_number = models.CharField(max_length=100, unique=True,blank=True)
    first_hearing_date = models.DateField(null=True, blank=True)
    next_hearing_date = models.DateField(null=True, blank=True)
    case_number=models.CharField(blank=True)
    case_stage = models.CharField(max_length=100,blank=True)
    court_number_and_judge = models.CharField(max_length=200,blank=True)
    petitioner_and_advocate = models.TextField(blank=True)

    def __str__(self):
        return f"{self.case_type} - {self.cnr_number}"
