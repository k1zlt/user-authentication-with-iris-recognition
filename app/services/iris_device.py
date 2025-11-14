"""
Iris device service for IriShield USB MK 2120U.

This module provides an interface to interact with the IriShield USB MK 2120U device.
Note: The actual device SDK is not included in this implementation.
For production use, you need to install the IriShield SDK from the manufacturer.

Expected SDK functions (to be implemented with actual device):
- Initialize device connection
- Capture iris image
- Extract iris template
- Match iris templates
- Close device connection
"""

import numpy as np
from typing import Optional, Tuple
import hashlib
import time


class IrisDeviceError(Exception):
    """Custom exception for iris device errors."""
    pass


class IrisDevice:
    """
    Interface for IriShield USB MK 2120U device.
    
    This is a mock implementation. In production, replace with actual SDK calls.
    """
    
    def __init__(self, timeout: int = 10):
        """
        Initialize iris device.
        
        Args:
            timeout: Device operation timeout in seconds
        """
        self.timeout = timeout
        self.is_connected = False
        self.device_handle = None
    
    def connect(self) -> bool:
        """
        Connect to the iris device.
        
        Returns:
            True if connection successful, False otherwise
            
        Note:
            In production, use actual SDK initialization:
            # import IriShieldSDK
            # self.device_handle = IriShieldSDK.Initialize()
        """
        try:
            # Mock connection - replace with actual SDK call
            print("Attempting to connect to IriShield USB MK 2120U...")
            time.sleep(0.5)  # Simulate connection delay
            
            # In production:
            # self.device_handle = IriShieldSDK.Initialize()
            # if not self.device_handle:
            #     raise IrisDeviceError("Failed to initialize device")
            
            self.is_connected = True
            print("Successfully connected to iris device")
            return True
            
        except Exception as e:
            raise IrisDeviceError(f"Failed to connect to iris device: {str(e)}")
    
    def disconnect(self) -> bool:
        """
        Disconnect from the iris device.
        
        Returns:
            True if disconnection successful, False otherwise
        """
        try:
            if self.is_connected:
                # In production:
                # IriShieldSDK.Terminate(self.device_handle)
                
                self.is_connected = False
                self.device_handle = None
                print("Disconnected from iris device")
            return True
            
        except Exception as e:
            raise IrisDeviceError(f"Failed to disconnect from iris device: {str(e)}")
    
    def capture_iris(self) -> Optional[np.ndarray]:
        """
        Capture iris image from the device.
        
        Returns:
            Iris image as numpy array or None if capture failed
            
        Note:
            In production, use actual SDK capture:
            # image_data = IriShieldSDK.CaptureIris(self.device_handle, self.timeout)
        """
        if not self.is_connected:
            raise IrisDeviceError("Device not connected")
        
        try:
            print("Capturing iris image... Please position your eye in front of the scanner.")
            time.sleep(1)  # Simulate capture delay
            
            # Mock iris image - replace with actual SDK call
            # In production:
            # image_data = IriShieldSDK.CaptureIris(self.device_handle, self.timeout)
            # return np.frombuffer(image_data, dtype=np.uint8)
            
            # Generate mock iris image (640x480 grayscale)
            mock_image = np.random.randint(0, 256, (480, 640), dtype=np.uint8)
            print("Iris image captured successfully")
            return mock_image
            
        except Exception as e:
            raise IrisDeviceError(f"Failed to capture iris image: {str(e)}")
    
    def extract_template(self, iris_image: np.ndarray) -> bytes:
        """
        Extract iris template from captured image.
        
        Args:
            iris_image: Iris image as numpy array
            
        Returns:
            Iris template as bytes
            
        Note:
            In production, use actual SDK template extraction:
            # template = IriShieldSDK.ExtractTemplate(self.device_handle, iris_image)
        """
        if not self.is_connected:
            raise IrisDeviceError("Device not connected")
        
        try:
            print("Extracting iris template from image...")
            time.sleep(0.5)  # Simulate processing delay
            
            # Mock template extraction - replace with actual SDK call
            # In production:
            # template_data = IriShieldSDK.ExtractTemplate(self.device_handle, iris_image)
            # return template_data
            
            # Generate mock template (512 bytes)
            # In reality, this would be the actual iris biometric features
            image_hash = hashlib.sha256(iris_image.tobytes()).digest()
            mock_template = image_hash * 16  # 512 bytes
            
            print("Iris template extracted successfully")
            return mock_template
            
        except Exception as e:
            raise IrisDeviceError(f"Failed to extract iris template: {str(e)}")
    
    def match_templates(self, template1: bytes, template2: bytes) -> Tuple[bool, float]:
        """
        Match two iris templates.
        
        Args:
            template1: First iris template
            template2: Second iris template
            
        Returns:
            Tuple of (match_result, match_score)
            match_result: True if templates match, False otherwise
            match_score: Matching score (0.0 to 1.0)
            
        Note:
            In production, use actual SDK matching:
            # score = IriShieldSDK.MatchTemplates(template1, template2)
        """
        try:
            print("Matching iris templates...")
            time.sleep(0.3)  # Simulate matching delay
            
            # Mock template matching - replace with actual SDK call
            # In production:
            # match_score = IriShieldSDK.MatchTemplates(template1, template2)
            # threshold = 0.85  # Adjust based on security requirements
            # return (match_score >= threshold, match_score)
            
            # Simple mock matching: compare bytes
            if len(template1) != len(template2):
                return (False, 0.0)
            
            # Calculate similarity (simplified)
            matching_bytes = sum(a == b for a, b in zip(template1, template2))
            match_score = matching_bytes / len(template1)
            
            print(f"Template matching complete. Score: {match_score:.2f}")
            return (match_score >= 0.85, match_score)
            
        except Exception as e:
            raise IrisDeviceError(f"Failed to match templates: {str(e)}")
    
    def capture_and_extract(self) -> bytes:
        """
        Convenience method to capture iris and extract template in one call.
        
        Returns:
            Iris template as bytes
        """
        iris_image = self.capture_iris()
        if iris_image is None:
            raise IrisDeviceError("Failed to capture iris image")
        
        return self.extract_template(iris_image)
    
    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.disconnect()
        return False
