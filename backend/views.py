"""
    Call back functinos called by corresponding urls within urls.py
"""

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

JOB_STATUS = [""]

@csrf_exempt
@require_http_methods(["POST"])
def post_csv_file(request):
    csv_file = request.FILES.get("file")
    if not csv_file:
        return JsonResponse({"message": "No CSV file provided"}, status=400)
    # TODO: persist upload, create Job record, dispatch Celery parse task
    job_id = 0
    return JsonResponse({"message": "CSV upload received", "job_id": job_id}, status=202)


@csrf_exempt
@require_http_methods(["POST"])
def post_excel_file(request):
    excel_file = request.FILES.get("file")
    if not excel_file:
        return JsonResponse({"error": "No Excel file provided"}, status=400)
    # TODO: persist upload, create Job record, dispatch Celery parse task
    job_id = 0
    return JsonResponse({"message": "Excel upload received", "job_id": job_id}, status=202)


@require_http_methods(["GET"])
def get_job_status(request, job_id):
    # TODO: look up Job by job_id and return its status
    return JsonResponse({"job_id": job_id, "status": None})


@require_http_methods(["GET"])
def get_job_result(request, job_id):
    # TODO: look up Job by job_id and return its parsed result
    return JsonResponse({"job_id": job_id, "result": None})
