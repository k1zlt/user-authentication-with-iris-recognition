from typing import Optional, Tuple
from app.services.iris_device import IrisDevice, IrisDeviceError
from app.services.user_service import UserService
from app.config.settings import settings


class IrisAuthService:
    """Service for iris-based authentication operations."""
    
    @staticmethod
    async def enroll_user_iris(username: str) -> Tuple[bool, str]:
        """
        Enroll a user's iris template.
        
        Args:
            username: Username to enroll
            
        Returns:
            Tuple of (success, message)
        """
        # Check if user exists
        user = await UserService.get_user_by_username(username)
        if not user:
            return False, "User not found"
        
        try:
            # Connect to iris device and capture template
            with IrisDevice(timeout=settings.iris_device_timeout) as device:
                print(f"Enrolling iris template for user: {username}")
                iris_template = device.capture_and_extract()
                
                # Store template in database
                success = await UserService.update_user_iris_template(username, iris_template)
                
                if success:
                    return True, f"Iris template enrolled successfully for user: {username}"
                else:
                    return False, "Failed to store iris template in database"
                    
        except IrisDeviceError as e:
            return False, f"Iris device error: {str(e)}"
        except Exception as e:
            return False, f"Enrollment failed: {str(e)}"
    
    @staticmethod
    async def authenticate_user_iris() -> Tuple[bool, Optional[str], str]:
        """
        Authenticate a user using iris recognition.
        
        Returns:
            Tuple of (success, username, message)
        """
        try:
            # Connect to iris device and capture template
            with IrisDevice(timeout=settings.iris_device_timeout) as device:
                print("Capturing iris for authentication...")
                captured_template = device.capture_and_extract()
                
                # Get all users with iris templates
                users = await UserService.get_all_users_with_iris()
                
                if not users:
                    return False, None, "No users with enrolled iris templates found"
                
                # Try to match with each user's template
                best_match_score = 0.0
                matched_user = None
                
                for user in users:
                    stored_template = user.get("iris_template")
                    if not stored_template:
                        continue
                    
                    # Match templates
                    is_match, match_score = device.match_templates(
                        captured_template, 
                        stored_template
                    )
                    
                    print(f"User: {user['username']}, Match score: {match_score:.2f}")
                    
                    if is_match and match_score > best_match_score:
                        best_match_score = match_score
                        matched_user = user
                
                if matched_user:
                    username = matched_user["username"]
                    return True, username, f"Authentication successful. Match score: {best_match_score:.2f}"
                else:
                    return False, None, "Iris authentication failed. No matching template found."
                    
        except IrisDeviceError as e:
            return False, None, f"Iris device error: {str(e)}"
        except Exception as e:
            return False, None, f"Authentication failed: {str(e)}"
    
    @staticmethod
    async def verify_user_iris(username: str) -> Tuple[bool, float, str]:
        """
        Verify a specific user's identity using iris recognition.
        
        Args:
            username: Username to verify
            
        Returns:
            Tuple of (success, match_score, message)
        """
        # Check if user exists and has iris template
        user = await UserService.get_user_by_username(username)
        if not user:
            return False, 0.0, "User not found"
        
        if not user.get("has_iris_template"):
            return False, 0.0, "User does not have enrolled iris template"
        
        try:
            # Connect to iris device and capture template
            with IrisDevice(timeout=settings.iris_device_timeout) as device:
                print(f"Verifying iris for user: {username}")
                captured_template = device.capture_and_extract()
                
                # Match with stored template
                stored_template = user.get("iris_template")
                is_match, match_score = device.match_templates(
                    captured_template,
                    stored_template
                )
                
                if is_match:
                    return True, match_score, f"Iris verification successful. Match score: {match_score:.2f}"
                else:
                    return False, match_score, f"Iris verification failed. Match score: {match_score:.2f}"
                    
        except IrisDeviceError as e:
            return False, 0.0, f"Iris device error: {str(e)}"
        except Exception as e:
            return False, 0.0, f"Verification failed: {str(e)}"
