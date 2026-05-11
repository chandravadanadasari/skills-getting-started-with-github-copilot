"""
Pytest configuration and shared fixtures for the FastAPI tests.

Fixtures provide:
- client: TestClient for making HTTP requests to the app
- Sample activity data and state isolation
"""

import pytest
from fastapi.testclient import TestClient
from src.app import app, activities


@pytest.fixture
def client():
    """
    Provides a TestClient for making HTTP requests to the FastAPI app.
    
    Resets the activities data before each test to ensure test isolation
    and prevent state leakage between tests.
    """
    # Reset activities to a known state before each test
    activities.clear()
    activities.update({
        "Chess Club": {
            "description": "Learn strategies and compete in chess tournaments",
            "schedule": "Fridays, 3:30 PM - 5:00 PM",
            "max_participants": 12,
            "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
        },
        "Programming Class": {
            "description": "Learn programming fundamentals and build software projects",
            "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
            "max_participants": 20,
            "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
        },
        "Gym Class": {
            "description": "Physical education and sports activities",
            "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
            "max_participants": 30,
            "participants": ["john@mergington.edu", "olivia@mergington.edu"]
        },
        "Basketball Team": {
            "description": "Team practices and inter-school basketball games",
            "schedule": "Mondays and Thursdays, 4:00 PM - 5:30 PM",
            "max_participants": 15,
            "participants": ["lieva@mergington.edu", "carlos@mergington.edu"]
        },
        "Swimming Club": {
            "description": "Swim training and meets at the community pool",
            "schedule": "Wednesdays and Saturdays, 4:00 PM - 6:00 PM",
            "max_participants": 20,
            "participants": ["nina@mergington.edu", "sam@mergington.edu"]
        },
        "Drama Club": {
            "description": "Acting workshops and stage productions",
            "schedule": "Tuesdays and Fridays, 5:00 PM - 6:30 PM",
            "max_participants": 18,
            "participants": ["isabelle@mergington.edu", "mason@mergington.edu"]
        },
        "Art Workshop": {
            "description": "Drawing, painting, and creative art projects",
            "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
            "max_participants": 16,
            "participants": ["harper@mergington.edu", "leo@mergington.edu"]
        },
        "Robotics Club": {
            "description": "Design and build robots for competitions",
            "schedule": "Mondays and Thursdays, 4:30 PM - 6:00 PM",
            "max_participants": 14,
            "participants": ["ava@mergington.edu", "noah@mergington.edu"]
        },
        "Science Olympiad": {
            "description": "Prepare for science competitions with team events",
            "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
            "max_participants": 24,
            "participants": ["mia@mergington.edu", "ethan@mergington.edu"]
        }
    })
    
    return TestClient(app)
