# Member 5 - API, Frontend, AI, and Integration Test Checks
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def test_api_controllers_exist():
    expected_controllers = [
        "AIRecommendationController.cs",
        "AssistanceRequestController.cs",
        "AuthController.cs",
        "CrisisEventController.cs",
        "DonationController.cs",
        "OrganisationController.cs",
        "ResourceController.cs",
        "ShelterController.cs",
        "VolunteerController.cs",
    ]
    controllers_dir = BASE_DIR / "Controllers"
    for controller in expected_controllers:
        assert (controllers_dir / controller).exists(), f"Missing controller: {controller}"
    print("[PASS] All 9 API controllers verified.")


def test_frontend_and_api_docs_exist():
    assert (BASE_DIR / "frontend" / "index.html").exists(), "Missing frontend/index.html"
    assert (BASE_DIR / "HumanitarianAPI.http").exists(), "Missing HumanitarianAPI.http"
    print("[PASS] Frontend portal and API test request file verified.")


def test_ai_and_integration_models_exist():
    required_models = [
        "AIRecommendation.cs",
        "CrisisEvent.cs",
        "AssistanceRequest.cs",
        "Resource.cs",
        "User.cs",
    ]
    models_dir = BASE_DIR / "Models"
    for model in required_models:
        assert (models_dir / model).exists(), f"Missing model: {model}"
    print("[PASS] AI and core integration models verified.")


if __name__ == "__main__":
    test_api_controllers_exist()
    test_frontend_and_api_docs_exist()
    test_ai_and_integration_models_exist()
    print("All Member 5 API, Frontend, AI, and Integration checks passed.")