import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from src.app import app


class ActivityApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_duplicate_signup_returns_bad_request(self):
        activities = {
            "Chess Club": {
                "participants": ["student@mergington.edu"]
            }
        }
        with patch("src.app.activities", activities):
            response = self.client.post(
                "/activities/Chess Club/signup",
                params={"email": "student@mergington.edu"},
            )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["detail"], "Student is already signed up")
        self.assertEqual(
            activities["Chess Club"]["participants"], ["student@mergington.edu"]
        )

    def test_new_sample_activities_are_available(self):
        response = self.client.get("/activities")

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            {
                "Basketball Team",
                "Swimming Club",
                "Art Studio",
                "Drama Club",
                "Debate Team",
                "Science Club",
            }.issubset(response.json())
        )


if __name__ == "__main__":
    unittest.main()
