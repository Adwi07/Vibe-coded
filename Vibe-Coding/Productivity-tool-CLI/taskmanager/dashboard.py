from typing import Any, Dict

from taskmanager.manager import TaskManager


def generate_dashboard(manager: TaskManager) -> Dict[str, Any]:
    """Generate dashboard statistics from the task manager."""

    stats = manager.stats()

    return {
        "total_tasks": stats["total"],
        "completed_tasks": stats["done"],
        "pending_tasks": stats["pending"],
        "overdue_tasks": stats["overdue"],
        "completion_rate": stats["completion_rate"],
    }