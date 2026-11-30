# Member 5 - API Endpoint & HTTP Request Verification Tests
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent.parent
HTTP_FILE = BASE_DIR / "HumanitarianAPI.http"
CONTROLLERS_DIR = BASE_DIR / "Controllers"


def test_http_file_has_requests():
    assert HTTP_FILE.exists(), "HumanitarianAPI.http file is missing"
    content = HTTP_FILE.read_text(encoding="utf-8")
    assert len(content.strip()) > 0, "HumanitarianAPI.http file is empty"
    http_methods = re.findall(r"^(GET|POST|PUT|PATCH|DELETE)\s+", content, re.MULTILINE)
    assert len(http_methods) > 0, "No HTTP requests found in HumanitarianAPI.http"
    print(f"[PASS] Found {len(http_methods)} HTTP requests in HumanitarianAPI.http: {http_methods}")


def test_controllers_have_http_attributes():
    controller_files = sorted(CONTROLLERS_DIR.glob("*Controller.cs"))
    assert len(controller_files) >= 9, f"Expected at least 9 controllers, found {len(controller_files)}"

    for ctrl in controller_files:
        text = ctrl.read_text(encoding="utf-8")
        has_route = "[Route" in text or "MapGet" in text or "MapPost" in text or "Http" in text
        assert has_route, f"No route/HTTP attributes found in {ctrl.name}"

    print(f"[PASS] Verified routes/endpoints across {len(controller_files)} controllers.")


if __name__ == "__main__":
    test_http_file_has_requests()
    test_controllers_have_http_attributes()
    print("All Member 5 API verification checks passed.")