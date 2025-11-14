"""
Example usage script demonstrating the Iris Authentication System API.

This script shows how to interact with the API endpoints.
Make sure to start the server first: python main.py
"""

import requests
import json


# API base URL
BASE_URL = "http://localhost:8000"


def print_response(title, response):
    """Print formatted API response."""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")


def main():
    """Demonstrate API usage."""
    
    print("\n🔹 Iris Authentication System - API Demo")
    print("="*60)
    
    # 1. Check API health
    print("\n1️⃣  Checking API health...")
    response = requests.get(f"{BASE_URL}/health")
    print_response("Health Check", response)
    
    # 2. Register a new user
    print("\n2️⃣  Registering a new user...")
    user_data = {
        "username": "alice",
        "email": "alice@example.com",
        "password": "SecurePassword123!",
        "full_name": "Alice Johnson"
    }
    response = requests.post(f"{BASE_URL}/users/register", json=user_data)
    print_response("User Registration", response)
    
    # 3. Login user (traditional password-based)
    print("\n3️⃣  User login (password-based)...")
    login_data = {
        "username": "alice"
    }
    response = requests.post(f"{BASE_URL}/users/login", json=login_data)
    print_response("User Login", response)
    
    if response.status_code == 200:
        access_token = response.json().get("access_token")
        print(f"\n✅ Access Token: {access_token[:50]}...")
    
    # 4. Get user information
    print("\n4️⃣  Getting user information...")
    response = requests.get(f"{BASE_URL}/users/alice")
    print_response("User Information", response)
    
    # 5. Enroll user's iris template
    print("\n5️⃣  Enrolling iris template...")
    print("📸 Please position your eye in front of the iris scanner...")
    enroll_data = {
        "username": "alice"
    }
    response = requests.post(f"{BASE_URL}/iris/enroll", json=enroll_data)
    print_response("Iris Enrollment", response)
    
    # 6. Authenticate using iris
    print("\n6️⃣  Authenticating using iris...")
    print("📸 Please position your eye in front of the iris scanner...")
    response = requests.post(f"{BASE_URL}/iris/authenticate", json={})
    print_response("Iris Authentication", response)
    
    if response.status_code == 200:
        auth_data = response.json()
        print(f"\n✅ Authenticated as: {auth_data.get('username')}")
        print(f"✅ Access Token: {auth_data.get('access_token', '')[:50]}...")
    
    # 7. Verify specific user's iris
    print("\n7️⃣  Verifying user's iris...")
    print("📸 Please position your eye in front of the iris scanner...")
    response = requests.post(f"{BASE_URL}/iris/verify/alice")
    print_response("Iris Verification", response)
    
    print("\n" + "="*60)
    print("✅ Demo completed!")
    print("="*60)
    print("\n📚 For more details, visit: http://localhost:8000/docs")


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Cannot connect to the API server.")
        print("Please make sure the server is running:")
        print("  python main.py")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
