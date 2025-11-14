"""
Unit tests for the Iris Device service.

Run with: pytest tests/test_iris_device.py -v
"""

import pytest
import numpy as np
from app.services.iris_device import IrisDevice, IrisDeviceError


def test_device_connection():
    """Test device connection and disconnection."""
    device = IrisDevice()
    
    # Test connection
    assert device.connect() == True
    assert device.is_connected == True
    
    # Test disconnection
    assert device.disconnect() == True
    assert device.is_connected == False


def test_iris_capture():
    """Test iris image capture."""
    device = IrisDevice()
    device.connect()
    
    # Capture iris
    iris_image = device.capture_iris()
    
    # Verify image properties
    assert iris_image is not None
    assert isinstance(iris_image, np.ndarray)
    assert iris_image.shape == (480, 640)
    assert iris_image.dtype == np.uint8
    
    device.disconnect()


def test_template_extraction():
    """Test iris template extraction."""
    device = IrisDevice()
    device.connect()
    
    # Capture and extract
    iris_image = device.capture_iris()
    template = device.extract_template(iris_image)
    
    # Verify template
    assert template is not None
    assert isinstance(template, bytes)
    assert len(template) == 512
    
    device.disconnect()


def test_template_matching_same():
    """Test matching identical templates."""
    device = IrisDevice()
    device.connect()
    
    # Capture and extract template
    iris_image = device.capture_iris()
    template = device.extract_template(iris_image)
    
    # Match with itself
    is_match, score = device.match_templates(template, template)
    
    # Verify match
    assert is_match == True
    assert score == 1.0
    
    device.disconnect()


def test_template_matching_different():
    """Test matching different templates."""
    device = IrisDevice()
    device.connect()
    
    # Capture two different templates
    iris_image1 = device.capture_iris()
    template1 = device.extract_template(iris_image1)
    
    iris_image2 = device.capture_iris()
    template2 = device.extract_template(iris_image2)
    
    # Match different templates
    is_match, score = device.match_templates(template1, template2)
    
    # Verify no match (different random images)
    assert is_match == False
    assert score < 0.85
    
    device.disconnect()


def test_context_manager():
    """Test device context manager."""
    with IrisDevice() as device:
        assert device.is_connected == True
        template = device.capture_and_extract()
        assert len(template) == 512


def test_capture_without_connection():
    """Test that capture fails without connection."""
    device = IrisDevice()
    
    with pytest.raises(IrisDeviceError):
        device.capture_iris()


def test_extract_without_connection():
    """Test that extract fails without connection."""
    device = IrisDevice()
    mock_image = np.random.randint(0, 256, (480, 640), dtype=np.uint8)
    
    with pytest.raises(IrisDeviceError):
        device.extract_template(mock_image)


def test_capture_and_extract():
    """Test convenience method capture_and_extract."""
    with IrisDevice() as device:
        template = device.capture_and_extract()
        assert isinstance(template, bytes)
        assert len(template) == 512
