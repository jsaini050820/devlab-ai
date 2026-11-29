import pytest
from devlab.models import TaskStatus
from devlab.repository import InMemoryRepository
from devlab.service import DevLabService


@pytest.fixture
def service():
    return DevLabService(InMemoryRepository())


def test_create_project(service):
    project = service.create_project("My app")
    assert project.name == "My app"
    assert project.id


def test_add_task_to_project(service):
    project = service.create_project("My app")
    task = service.add_task(project.id, "Write tests")
    assert task.status == TaskStatus.TODO
    assert service.list_project_tasks(project.id) == [task]


def test_change_task_status(service):
    project = service.create_project("My app")
    task = service.add_task(project.id, "Write tests")
    updated = service.change_task_status(task.id, TaskStatus.DONE)
    assert updated.status == TaskStatus.DONE
    assert service.list_project_tasks(project.id)[0].status == TaskStatus.DONE


def test_reject_task_for_unknown_project(service):
    with pytest.raises(ValueError, match="Project does not exist"):
        service.add_task("missing", "Write tests")


def test_reject_blank_project_name(service):
    with pytest.raises(ValueError, match="Project name is required"):
        service.create_project("  ")
