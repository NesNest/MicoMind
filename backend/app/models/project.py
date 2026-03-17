from pydantic import BaseModel
from datetime import datetime
from app.models.user import User

class Project(BaseModel):
    name: str
    typeProject: str
    startDate: datetime
    endDate: datetime
    owner: User
    collaborators: list[User]
