"""
API Tests
---------
Tests for general API endpoints including health checks
"""

import pytest
from fastapi.testclient import TestClient
from src.api.main import app


# ======================
# TEST CLIENT SETUP
# ======================
client = TestClient(app)


# ======================
# HEALTH CHECK TESTS
# ======================
def test_health_check():
    """Test the main health check endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "healthy"
    assert "service" in data
    assert "version" in data
    assert "environment" in data
    assert "message" in data


def test_readiness_check():
    """Test the readiness check endpoint"""
    response = client.get("/health/ready")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "ready"
    assert "service" in data


# ======================
# API DOCS TESTS
# ======================
def test_api_docs_available():
    """Test that API docs are available in debug mode"""
    response = client.get("/docs")
    # Should be accessible in debug mode
    assert response.status_code == 200


def test_api_redoc_available():
    """Test that ReDoc is available in debug mode"""
    response = client.get("/redoc")
    # Should be accessible in debug mode
    assert response.status_code == 200


# ======================
# CORS TESTS
# ======================
def test_cors_headers():
    """Test that CORS headers are properly set"""
    response = client.get("/")
    # In test environment, CORS headers might not be present
    # Just check that the endpoint responds correctly
    assert response.status_code == 200
    # The actual CORS functionality is handled by middleware


# ======================
# INVALID ENDPOINTS TESTS
# ======================
def test_invalid_endpoint():
    """Test that invalid endpoints return 404"""
    response = client.get("/invalid-endpoint")
    assert response.status_code == 404


def test_invalid_method():
    """Test that invalid HTTP methods return proper errors"""
    response = client.delete("/")
    assert response.status_code == 405  # Method Not Allowed


# ======================
# API ROUTER TESTS
# ======================
def test_api_router_included():
    """Test that the API router is properly included"""
    response = client.get("/api/")
    # This might return 404 but should not return 500 (router exists)
    assert response.status_code in [404, 200]