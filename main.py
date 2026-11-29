"""Episode 1: a CLI demo of the DevLab AI business layer."""
from devlab.models import TaskStatus
from devlab.repository import InMemoryRepository
from devlab.service import DevLabService


def main() -> None:
    service = DevLabService(InMemoryRepository())
    project = service.create_project("DevLab AI Platform")
    task1 = service.add_task(project.id, "Build the Python core")
    service.add_task(project.id, "Expose REST endpoints")
    service.change_task_status(task1.id, TaskStatus.DONE)

    print(f"Project: {project.name}")
    for task in service.list_project_tasks(project.id):
        print(f"- {task.title}: {task.status.value}")


if __name__ == "__main__":
    main()
