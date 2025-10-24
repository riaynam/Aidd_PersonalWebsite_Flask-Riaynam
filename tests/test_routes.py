import os
import tempfile
import pytest
from flask import url_for

@pytest.fixture
def client(app):
    """Create a test client for the app"""
    return app.test_client()

@pytest.fixture
def app():
    """Create a Flask test app with test config"""
    from app import app
    
    # Configure app for testing
    app.config.update({
        'TESTING': True,
    })
    
    return app

def test_home_page(client):
    """Test that home page loads"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Rithu Aynampudi' in response.data

def test_projects_page(client):
    """Test that projects page loads and shows projects table"""
    response = client.get('/projects')
    assert response.status_code == 200
    assert b'Projects' in response.data
    assert b'table' in response.data

def test_add_project_form(client):
    """Test that contact page shows add project form"""
    response = client.get('/contact')
    assert response.status_code == 200
    assert b'Add a Project' in response.data
    assert b'form' in response.data

def test_add_project(client):
    """Test adding a new project via form submission"""
    test_project = {
        'title': 'Test Project via Form',
        'description': 'This is a test project added through the web form',
        'imageFileName': 'test-form.jpg'
    }
    
    # Submit the form
    response = client.post('/contact', data=test_project)
    assert response.status_code == 302  # Should redirect after successful add
    
    # Follow redirect to projects page
    response = client.get('/projects')
    assert response.status_code == 200
    
    # Verify our test project appears on the page
    assert test_project['title'].encode() in response.data
    assert test_project['description'].encode() in response.data