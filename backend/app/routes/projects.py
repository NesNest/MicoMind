from fastapi import APIRouter, Depends, HTTPException

from app.models.user import User
from app.services.project_service import Project_service

from app.dependencies.auth_dependencies import get_current_user

routes_project = APIRouter(tags=["project"])


@routes_project.get("/projects/{owner}")
async def list_project(
        name: str | None = None, 
        starDate: str | None = None, 
        endDate: str | None = None, 
        page: int = 1, 
        limit: int = 10, 
        typeProject: str | None = None,
        # current_user: User = Depends(get_current_user),
        # # current_user: get_current_user = True,
        service: Project_service = Depends()
      ):
      # if not current_user:
      #     raise HTTPException(status_code=401, detail="Unauthorized")
      
      projects = await service.get_projects_by_owner( 
            # name=name, 
            # starDate=starDate, 
            # endDate=endDate, 
            page=page, 
            limit=limit, 
            # typeProject=typeProject 
            # current_user = current_user
            # current_user = "nene"
        )
      
      return projects


                

# @routhes_project.post("/projects")
# # async def get_project(name: str | None = None, 
# #                       starDate: str | None = None, 
# #                       date_end: str | None = None, 
# #                       page: int = 1, 
# #                       limit: int = 10, 
# #                     service: Project_service = Depends()
# #                     ): 
# #         return await service.get_projects( name=name, dateC=starDate, dateE=date_end, page=page, limit=limit )  

# @routhes_project.get("/projects/{name}")
# @routhes_project.get("/projects/{endEnd}")

# @routhes_project.put("/projects/{name}")

# @routes_project.delete("/projects/{name}")
