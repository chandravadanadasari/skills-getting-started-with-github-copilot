"""
Comprehensive test suite for FastAPI Mergington High School API.

All tests follow the AAA (Arrange-Act-Assert) pattern:
- ARRANGE: Set up test data and preconditions
- ACT: Execute the code being tested  
- ASSERT: Verify the results and state changes
"""

import pytest


class TestRootRedirect:
    """Tests for GET / endpoint"""
    
    def test_root_redirects_to_static_index(self, client):
        """
        ARRANGE: No setup needed
        ACT: Make GET request to root path
        ASSERT: Verify redirect to /static/index.html with status 307
        """
        response = client.get("/", follow_redirects=False)
        
        assert response.status_code == 307
        assert response.headers["location"] == "/static/index.html"


class TestGetActivities:
    """Tests for GET /activities endpoint"""
    
    def test_get_activities_returns_all_activities(self, client):
        """
        ARRANGE: No additional setup needed, activities are seeded in fixture
        ACT: Make GET request to /activities
        ASSERT: Verify all 9 activities are returned with status 200
        """
        response = client.get("/activities")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 9
        assert "Chess Club" in data
        assert "Programming Class" in data
        assert "Gym Class" in data
        assert "Basketball Team" in data
        assert "Swimming Club" in data
        assert "Drama Club" in data
        assert "Art Workshop" in data
        assert "Robotics Club" in data
        assert "Science Olympiad" in data
    
    def test_get_activities_returns_correct_structure(self, client):
        """
        ARRANGE: No additional setup needed
        ACT: Make GET request to /activities
        ASSERT: Verify each activity has required fields (description, schedule, max_participants, participants)
        """
        response = client.get("/activities")
        
        assert response.status_code == 200
        data = response.json()
        
        for activity_name, activity in data.items():
            assert "description" in activity, f"Missing 'description' for {activity_name}"
            assert "schedule" in activity, f"Missing 'schedule' for {activity_name}"
            assert "max_participants" in activity, f"Missing 'max_participants' for {activity_name}"
            assert "participants" in activity, f"Missing 'participants' for {activity_name}"
            assert isinstance(activity["participants"], list), f"'participants' should be a list for {activity_name}"
    
    def test_get_activities_participants_populated(self, client):
        """
        ARRANGE: No additional setup needed, activities have pre-populated participants
        ACT: Make GET request to /activities
        ASSERT: Verify activities have existing participants as expected
        """
        response = client.get("/activities")
        
        assert response.status_code == 200
        data = response.json()
        
        # Verify a few activities have their pre-populated participants
        assert "michael@mergington.edu" in data["Chess Club"]["participants"]
        assert "emma@mergington.edu" in data["Programming Class"]["participants"]
        assert "john@mergington.edu" in data["Gym Class"]["participants"]


class TestActivitySignup:
    """Tests for POST /activities/{activity_name}/signup endpoint"""
    
    def test_signup_new_participant_success(self, client):
        """
        ARRANGE: Prepare a valid activity name and new email not yet signed up
        ACT: Make POST request to signup endpoint with valid activity and email
        ASSERT: Verify status 200 and participant is added to activity
        """
        # ARRANGE
        email = "newstudent@mergington.edu"
        activity_name = "Chess Club"
        
        # ACT
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 200
        assert email in response.json()["message"]
        assert activity_name in response.json()["message"]
        
        # Verify participant was actually added to the activity
        activities_response = client.get("/activities")
        assert email in activities_response.json()[activity_name]["participants"]
    
    def test_signup_invalid_activity_not_found(self, client):
        """
        ARRANGE: Prepare an email and invalid activity name
        ACT: Make POST request with non-existent activity name
        ASSERT: Verify 404 status and "Activity not found" error message
        """
        # ARRANGE
        email = "student@mergington.edu"
        invalid_activity = "Nonexistent Club"
        
        # ACT
        response = client.post(
            f"/activities/{invalid_activity}/signup",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 404
        assert "Activity not found" in response.json()["detail"]
    
    def test_signup_duplicate_email_rejected(self, client):
        """
        ARRANGE: Use an email already signed up for an activity
        ACT: Try to sign them up again for the same activity
        ASSERT: Verify 400 status and duplicate signup error message
        """
        # ARRANGE
        email = "michael@mergington.edu"  # Already in Chess Club
        activity_name = "Chess Club"
        
        # ACT
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 400
        assert "already signed up" in response.json()["detail"]
    
    def test_signup_same_email_different_activities(self, client):
        """
        ARRANGE: Use an email from one activity to sign up for a different activity
        ACT: Sign up that email for a different activity
        ASSERT: Verify 200 status and participant is added to the new activity
        """
        # ARRANGE
        email = "michael@mergington.edu"  # Already in Chess Club
        new_activity = "Programming Class"
        
        # ACT
        response = client.post(
            f"/activities/{new_activity}/signup",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 200
        
        # Verify email was added to Programming Class
        activities_response = client.get("/activities")
        assert email in activities_response.json()[new_activity]["participants"]


class TestActivityUnregister:
    """Tests for DELETE /activities/{activity_name}/unregister endpoint"""
    
    def test_unregister_existing_participant_success(self, client):
        """
        ARRANGE: Use an email currently signed up for an activity
        ACT: Make DELETE request to unregister them
        ASSERT: Verify status 200 and participant removed from activity
        """
        # ARRANGE
        email = "michael@mergington.edu"  # Already in Chess Club
        activity_name = "Chess Club"
        
        # ACT
        response = client.delete(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 200
        assert email in response.json()["message"]
        assert activity_name in response.json()["message"]
        
        # Verify participant was actually removed from the activity
        activities_response = client.get("/activities")
        assert email not in activities_response.json()[activity_name]["participants"]
    
    def test_unregister_invalid_activity_not_found(self, client):
        """
        ARRANGE: Prepare an email and invalid activity name
        ACT: Make DELETE request with non-existent activity name
        ASSERT: Verify 404 status and "Activity not found" error message
        """
        # ARRANGE
        email = "student@mergington.edu"
        invalid_activity = "Nonexistent Club"
        
        # ACT
        response = client.delete(
            f"/activities/{invalid_activity}/unregister",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 404
        assert "Activity not found" in response.json()["detail"]
    
    def test_unregister_email_not_registered(self, client):
        """
        ARRANGE: Use an email that is not signed up for a given activity
        ACT: Try to unregister them from that activity
        ASSERT: Verify 400 status and "not registered" error message
        """
        # ARRANGE
        email = "newstudent@mergington.edu"  # Not previously signed up
        activity_name = "Chess Club"
        
        # ACT
        response = client.delete(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        # ASSERT
        assert response.status_code == 400
        assert "not registered" in response.json()["detail"]
    
    def test_unregister_then_signup_again(self, client):
        """
        ARRANGE: Use an email to unregister, then sign up with same email
        ACT: Unregister, then re-register the participant
        ASSERT: Verify first operation removes them, second adds them back
        """
        # ARRANGE
        email = "michael@mergington.edu"  # Already in Chess Club
        activity_name = "Chess Club"
        
        # ACT - First unregister
        response_delete = client.delete(
            f"/activities/{activity_name}/unregister",
            params={"email": email}
        )
        
        # Verify unregistered
        assert response_delete.status_code == 200
        activities_after_delete = client.get("/activities").json()
        assert email not in activities_after_delete[activity_name]["participants"]
        
        # ACT - Then re-register
        response_signup = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # ASSERT both operations succeeded
        assert response_signup.status_code == 200
        activities_after_signup = client.get("/activities").json()
        assert email in activities_after_signup[activity_name]["participants"]


class TestIntegrationScenarios:
    """Integration tests for realistic usage scenarios"""
    
    def test_multiple_participants_signup_for_activity(self, client):
        """
        ARRANGE: Multiple new emails to sign up for the same activity
        ACT: Sign up multiple participants sequentially
        ASSERT: All are successfully added and appear in activity
        """
        # ARRANGE
        activity_name = "Art Workshop"
        new_emails = [
            "alice@mergington.edu",
            "bob@mergington.edu",
            "charlie@mergington.edu"
        ]
        
        # ACT - Sign up all new participants
        for email in new_emails:
            response = client.post(
                f"/activities/{activity_name}/signup",
                params={"email": email}
            )
            assert response.status_code == 200
        
        # ASSERT - All are in the activity
        activities = client.get("/activities").json()
        for email in new_emails:
            assert email in activities[activity_name]["participants"]
    
    def test_participant_joins_and_leaves_multiple_activities(self, client):
        """
        ARRANGE: One participant to join multiple activities then leave them
        ACT: Join activities, then unregister from them
        ASSERT: Participant appears/disappears from each activity correctly
        """
        # ARRANGE
        email = "versatile@mergington.edu"
        activities_to_join = ["Chess Club", "Programming Class", "Drama Club"]
        
        # ACT - Join multiple activities
        for activity_name in activities_to_join:
            response = client.post(
                f"/activities/{activity_name}/signup",
                params={"email": email}
            )
            assert response.status_code == 200
        
        # ASSERT - In all activities
        activities = client.get("/activities").json()
        for activity_name in activities_to_join:
            assert email in activities[activity_name]["participants"]
        
        # ACT - Leave first activity
        response = client.delete(
            f"/activities/{activities_to_join[0]}/unregister",
            params={"email": email}
        )
        assert response.status_code == 200
        
        # ASSERT - Not in first activity, but still in others
        activities = client.get("/activities").json()
        assert email not in activities[activities_to_join[0]]["participants"]
        assert email in activities[activities_to_join[1]]["participants"]
        assert email in activities[activities_to_join[2]]["participants"]
