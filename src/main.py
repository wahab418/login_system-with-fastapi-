from fastapi import FastAPI
from src.database import engine, Base
from src.routes.auth_routes import router as auth_routes
from src.routes.user_routes import router as user_routes
from src.routes.admin_routes import router as admin_routes
from src.models import User, Role, Permission, user_role, role_permission, Task
from src.routes.task_routes import router as task_routes
from src.models import *  
from src.middleware import TimerMiddleware


Base.metadata.create_all(bind=engine)

import uvicorn

app = FastAPI()

app.add_middleware(TimerMiddleware)


Base.metadata.create_all(bind=engine)


# Include merged auth routes
app.include_router(auth_routes)
app.include_router(user_routes)
app.include_router(admin_routes)
app.include_router(task_routes)


print('get............')
if __name__=="__main__":
    uvicorn.run(
        app=app
    )