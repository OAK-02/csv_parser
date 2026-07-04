"""
    URL schemes 
    Mapping between {"utl/patterns", views (python callback functions)}
"""

from django.urls import path
from . import views

urlpatterns = [
    path("/upload/csv", views.post_csv_file),
    path("/upload/excel", views.post_excel_file),
    path("/jobs/<int:job_id>", views.get_job_status),
    path("/result/retrieve/<int:job_id>", views.get_job_result),
]