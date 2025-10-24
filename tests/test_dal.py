import os
import tempfile
import pytest
from DAL import init_db, insert_project, get_all_projects, get_connection

@pytest.fixture
def test_db():
    # Create a temporary file for the test database
    db_fd, db_path = tempfile.mkstemp()
    
    # Configure the DAL to use this test database
    original_db_path = 'projects.db'
    import DAL
    DAL.DB_PATH = db_path
    
    # Initialize the test database
    init_db(seed=False)  # Don't seed with sample data for tests
    
    yield db_path
    
    # Clean up - close and remove the temporary database
    os.close(db_fd)
    os.unlink(db_path)
    
    # Restore original DB path
    DAL.DB_PATH = original_db_path

def test_insert_and_get_project(test_db):
    """Test inserting a project and retrieving it"""
    # Insert a test project
    title = "Test Project"
    description = "Test Description"
    image = "test.jpg"
    
    project_id = insert_project(title, description, image)
    assert project_id > 0, "Project ID should be positive"
    
    # Get all projects and verify our test project is there
    projects = get_all_projects()
    assert len(projects) == 1, "Should have exactly one project"
    
    project = projects[0]
    assert project['title'] == title
    assert project['description'] == description
    assert project['imageFileName'] == image

def test_get_all_projects_empty(test_db):
    """Test getting projects from empty database"""
    projects = get_all_projects()
    assert isinstance(projects, list)
    assert len(projects) == 0

def test_multiple_projects(test_db):
    """Test inserting and retrieving multiple projects"""
    # Insert multiple test projects
    test_projects = [
        ("Project 1", "Description 1", "image1.jpg"),
        ("Project 2", "Description 2", "image2.jpg"),
        ("Project 3", "Description 3", None)
    ]
    
    for title, desc, img in test_projects:
        project_id = insert_project(title, desc, img)
        assert project_id > 0
    
    # Retrieve and verify all projects
    projects = get_all_projects()
    assert len(projects) == len(test_projects)
    
    # Verify projects are returned in reverse ID order (newest first)
    for i, project in enumerate(projects):
        test_idx = len(test_projects) - 1 - i
        assert project['title'] == test_projects[test_idx][0]
        assert project['description'] == test_projects[test_idx][1]
        assert project['imageFileName'] == test_projects[test_idx][2]