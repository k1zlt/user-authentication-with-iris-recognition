from typing import Optional, Dict, Any
from datetime import datetime
from bson import ObjectId
from app.config.database import db
from app.models.user import UserModel
from app.schemas.user import UserCreate, UserResponse
from app.services.auth import get_password_hash


class UserService:
    """Service for user operations."""
    
    @staticmethod
    async def create_user(user_data: UserCreate) -> Dict[str, Any]:
        """
        Create a new user.
        
        Args:
            user_data: User creation data
            
        Returns:
            Created user document
        """
        collection = db.get_collection("users")
        
        # Check if user already exists
        existing_user = await collection.find_one({
            "$or": [
                {"username": user_data.username},
                {"email": user_data.email}
            ]
        })
        
        if existing_user:
            raise ValueError("Username or email already exists")
        
        # Create user document
        user_dict = {
            "username": user_data.username,
            "email": user_data.email,
            "full_name": user_data.full_name,
            "hashed_password": get_password_hash(user_data.password),
            "is_active": True,
            "created_at": datetime.utcnow(),
            "iris_template": None,
            "has_iris_template": False
        }
        
        result = await collection.insert_one(user_dict)
        user_dict["_id"] = str(result.inserted_id)
        
        return user_dict
    
    @staticmethod
    async def get_user_by_username(username: str) -> Optional[Dict[str, Any]]:
        """
        Get user by username.
        
        Args:
            username: Username to search for
            
        Returns:
            User document or None if not found
        """
        collection = db.get_collection("users")
        user = await collection.find_one({"username": username})
        
        if user:
            user["_id"] = str(user["_id"])
        
        return user
    
    @staticmethod
    async def get_user_by_id(user_id: str) -> Optional[Dict[str, Any]]:
        """
        Get user by ID.
        
        Args:
            user_id: User ID to search for
            
        Returns:
            User document or None if not found
        """
        collection = db.get_collection("users")
        
        try:
            user = await collection.find_one({"_id": ObjectId(user_id)})
            if user:
                user["_id"] = str(user["_id"])
            return user
        except:
            return None
    
    @staticmethod
    async def update_user_iris_template(username: str, template: bytes) -> bool:
        """
        Update user's iris template.
        
        Args:
            username: Username
            template: Iris template data
            
        Returns:
            True if update successful, False otherwise
        """
        collection = db.get_collection("users")
        
        result = await collection.update_one(
            {"username": username},
            {
                "$set": {
                    "iris_template": template,
                    "has_iris_template": True,
                    "iris_updated_at": datetime.utcnow()
                }
            }
        )
        
        return result.modified_count > 0
    
    @staticmethod
    async def get_all_users_with_iris() -> list:
        """
        Get all users who have iris templates enrolled.
        
        Returns:
            List of user documents with iris templates
        """
        collection = db.get_collection("users")
        
        cursor = collection.find({"has_iris_template": True})
        users = await cursor.to_list(length=None)
        
        for user in users:
            user["_id"] = str(user["_id"])
        
        return users
    
    @staticmethod
    async def delete_user(username: str) -> bool:
        """
        Delete a user.
        
        Args:
            username: Username to delete
            
        Returns:
            True if deletion successful, False otherwise
        """
        collection = db.get_collection("users")
        
        result = await collection.delete_one({"username": username})
        return result.deleted_count > 0
