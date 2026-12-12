from datetime import date
from enum import Enum
from typing import Optional

from fastapi import FastAPI, Query, status
from pydantic import BaseModel, Field, model_validator

app = FastAPI(title="Task Creation API")


class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    urgent = "urgent"


class TaskStatus(str, Enum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"


class TaskCreateRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    estimated_hours: float = Field(..., ge=0, le=100)
    task_code: str = Field(..., pattern=r"^TSK-\d{3}$")
    priority: Priority
    status: TaskStatus = TaskStatus.todo
    start_date: Optional[date] = None
    due_date: Optional[date] = None

    @model_validator(mode="after")
    def validate_dates(self) -> "TaskCreateRequest":
        if self.start_date is not None and self.due_date is not None:
            if self.due_date < self.start_date:
                raise ValueError("due_date cannot be earlier than start_date")
        return self


tasks_db: list[dict] = []


@app.get("/tasks/options")
def get_task_options() -> dict:
    return {
        "priorities": [member.value for member in Priority.__members__.values()],
        "statuses": [member.value for member in TaskStatus.__members__.values()],
    }


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreateRequest) -> dict:
    task = {"id": len(tasks_db) + 1, **payload.model_dump()}
    tasks_db.append(task)
    return task


@app.get("/tasks")
def list_tasks(
    priority: Optional[Priority] = Query(default=None),
    task_status: Optional[TaskStatus] = Query(default=None, alias="status"),
) -> list[dict]:
    result = tasks_db
    if priority is not None:
        result = [t for t in result if t["priority"] == priority]
    if task_status is not None:
        result = [t for t in result if t["status"] == task_status]
    return result