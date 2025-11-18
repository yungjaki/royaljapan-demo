from django.http import JsonResponse
import os
import json

# Path to frontend package.json
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKAGE_JSON = os.path.join(BASE_DIR, "../frontend/package.json")

def healthz(request):
    try:
        with open(PACKAGE_JSON, "r") as f:
            version = json.load(f).get("version", "unknown")
    except Exception:
        version = "unknown"

    return JsonResponse({
        "status": "ok",
        "version": version
    })
