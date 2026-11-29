"""Business logic. Keep it independent of CLI, HTTP, and database frameworks."""
from dataclasses import replace
from uuid import uuid4
from devlab.models import Project, Task, TaskStatus
from devlab.repository import InMemoryRepository


class DevLabService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    def create_project(self, name: str) -> Project:
        if not name.strip():
            raise ValueError("Project name is required")
        project = Project(id=str(uuid4()), name=name.strip())
        self.repository.save_project(project)
        return project

    def add_task(self, project_id: str, title: str) -> Task:
        if self.repository.get_project(project_id) is None:
            raise ValueError("Project does not exist")
        if not title.strip():
            raise ValueError("Task title is required")
        task = Task(id=str(uuid4()), project_id=project_id, title=title.strip())
        self.repository.save_task(task)
        return task

    def change_task_status(self, task_id: str, status: TaskStatus) -> Task:
        task = self.repository.get_task(task_id)
        if task is None:
            raise ValueError("Task does not exist")
        updated = replace(task, status=TaskStatus(status))
        self.repository.save_task(updated)
        return updated

    def list_project_tasks(self, project_id: str) -> list[Task]:
        if self.repository.get_project(project_id) is None:
            raise ValueError("Project does not exist")
        return self.repository.list_tasks(project_id)

    def count_incomplete_tasks(self, project_id: str) -> int:
        tasks = self.list_project_tasks(project_id)
        return sum(task.status != TaskStatus.DONE for task in tasks)