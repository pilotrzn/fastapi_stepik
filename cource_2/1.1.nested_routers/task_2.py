from fastapi import FastAPI, APIRouter


app = FastAPI()

company_router = APIRouter(prefix="/company")


@company_router.get("/", tags=["Company"])
def get_company():
    return {"message": "This is the company level"}


department_router = APIRouter(prefix="/departments/{dept_id}")


@department_router.get("/", tags=["Departments"])
def get_dept_by_id(dept_id: int):
    return {"message": f"This is department {dept_id}"}


team_router = APIRouter(prefix="/teams/{team_id}")


@team_router.get("/", tags=["Teams"])
def get_team_by_id(dept_id: int, team_id: int):
    return {"message": f"This is team {team_id} in department {dept_id}"}


employee_router = APIRouter(prefix="/employees/{emp_id}")


@employee_router.get("/", tags=["Employees"])
def get_emp(dept_id: int, team_id: int, emp_id: int):
    return {
        "message": f"This is employee {emp_id} in team {team_id}, department {dept_id}"
    }


team_router.include_router(employee_router)
department_router.include_router(team_router)
company_router.include_router(department_router)
app.include_router(company_router, prefix="/api")
