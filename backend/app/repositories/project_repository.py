import json
from pathlib import Path
from app.models.project import Project

FILE_PATH = Path(__file__).parent.parent / "projects.json"

class Project_repository:
    def _load(self):
        with open(FILE_PATH, "r") as f:
            data = json.load(f)
            return data
        
    def _save(self, data):
        with open(FILE_PATH, "w") as f:
            json.dump(data, f, indent=4)

    def save(self, project: Project) -> None:
        data = self._load()
        data["projects"][project.name] = project.model_dump()
        self._save(data)

    def get_all_projects(self):
        return self._load()["projects"]
