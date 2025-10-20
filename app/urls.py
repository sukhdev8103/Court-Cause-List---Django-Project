from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/districts/<int:state_id>/', views.districts_api, name='api-districts'),
    path('api/complexes/<int:district_id>/', views.complexes_api, name='api-complexes'),
    path('api/courts/<int:complex_id>/', views.courts_api, name='api-courts'),
    path('results/', views.results_view, name='results'),
    path('', views.case_list, name='case_list'),
    path('download_pdf/', views.download_pdf, name='download_pdf'),
    path('case/<int:case_id>/pdf/', views.generate_case_pdf, name='generate_case_pdf'),
]