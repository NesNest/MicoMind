from fastapi import Depends

from app.repositories.project_repository import Project_repository

class Project_service:
    def __init__(self, project_repo: Project_repository = Depends()):
        self.repo = project_repo

    async def get_projects(self, 
                        #    name = None, 
                        #    starDate = None, 
                        #    endDate = None, 
                           page = 1, 
                           limit = 10, 
                        #    order = None
                           ) -> list:
        
        projects = self.repo.get_all_projects()

        start = (page - 1) * limit
        end = start + limit 
        return projects[start:end]
    
    def _order_by(self, projects: list, order: str) -> list:
        if order == "name":
            return sorted(projects, key=lambda x: x["name"])
        if order == "startDate":
            return sorted(projects, key=lambda x: x["startDate"])
        if order == "endDate":
            return sorted(projects, key=lambda x: x["endDate"])
        return projects

    def filter_by_owner(self, projects: list, owner_id: str) -> list:
        return [project for project in projects if project["owner"] == owner_id]

    def get_projects_by_owner(self, owner_id: str, page = 1, limit = 10) -> list:

        projects = self.get_projects(page=page, limit=limit)

        owner_projects = self.filter_by_owner(projects, owner_id)
        # owner_projects = self._order_by(owner_projects, order="name")
        return owner_projects