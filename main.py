from fastapi import FastAPI
import database
import models.student
import models.workshop
import models.registration
from router import student, workshop, registration

database.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Hệ thống đăng ký Workshop")

app.include_router(student.router)
app.include_router(workshop.router)
app.include_router(registration.router)