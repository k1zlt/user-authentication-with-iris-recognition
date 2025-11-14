from fastapi import APIRouter, HTTPException, status
from app.schemas.user import (
    IrisEnrollmentRequest,
    IrisEnrollmentResponse,
    IrisAuthenticationRequest,
    IrisAuthenticationResponse
)
from app.services.iris_auth_service import IrisAuthService
from app.services.auth import create_access_token
from datetime import timedelta
from app.config.settings import settings


router = APIRouter(prefix="/iris", tags=["iris-authentication"])


@router.post("/enroll", response_model=IrisEnrollmentResponse)
async def enroll_iris(request: IrisEnrollmentRequest):
    """
    Enroll a user's iris template.
    
    This endpoint captures the iris pattern using IriShield USB MK 2120U
    and stores it in the database for future authentication.
    
    Args:
        request: Enrollment request containing username
        
    Returns:
        Enrollment response with success status and message
    """
    try:
        success, message = await IrisAuthService.enroll_user_iris(request.username)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=message
            )
        
        return IrisEnrollmentResponse(
            message=message,
            username=request.username,
            success=True
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Enrollment failed: {str(e)}"
        )


@router.post("/authenticate", response_model=IrisAuthenticationResponse)
async def authenticate_iris(request: IrisAuthenticationRequest = None):
    """
    Authenticate a user using iris recognition.
    
    This endpoint captures the iris pattern using IriShield USB MK 2120U,
    matches it against all enrolled templates, and returns an access token
    if a match is found.
    
    Returns:
        Authentication response with success status, username, and access token
    """
    try:
        success, username, message = await IrisAuthService.authenticate_user_iris()
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=message
            )
        
        # Create access token for authenticated user
        access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
        access_token = create_access_token(
            data={"sub": username},
            expires_delta=access_token_expires
        )
        
        return IrisAuthenticationResponse(
            message=message,
            username=username,
            success=True,
            access_token=access_token,
            token_type="bearer"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Authentication failed: {str(e)}"
        )


@router.post("/verify/{username}")
async def verify_iris(username: str):
    """
    Verify a specific user's identity using iris recognition.
    
    This endpoint captures the iris pattern and verifies it against
    the stored template for the specified user.
    
    Args:
        username: Username to verify
        
    Returns:
        Verification result with match score
    """
    try:
        success, match_score, message = await IrisAuthService.verify_user_iris(username)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=message
            )
        
        return {
            "success": True,
            "username": username,
            "match_score": match_score,
            "message": message
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Verification failed: {str(e)}"
        )
