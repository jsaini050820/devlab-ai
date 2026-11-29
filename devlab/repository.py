"""In-memory storage. Later episodes replace it with persistent storage."""
from dataclasses import replace
from devlab.models import Project, Task, TaskStatus


class InMemoryRepository:
    def __init__(self) -> None:
        self.projects: dict[str, Project] = {}
        self.tasks: dict[str, Task] = {}

    def save_project(self, project: Project) -> None:
        self.projects[project.id] = project

    def get_project(self, project_id: str) -> Project | None:
        return self.projects.get(project_id)

    def save_task(self, task: Task) -> None:
        self.tasks[task.id] = task

    def get_task(self, task_id: str) -> Task | None:
        return self.tasks.get(task_id)

    def list_tasks(self, project_id: str) -> list[Task]:
        return [task for task in self.tasks.values() if task.project_id == project_id]
