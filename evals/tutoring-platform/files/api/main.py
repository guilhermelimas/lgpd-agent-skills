from fastapi import FastAPI

from api import consents, lessons, messages, privacy, reports, signup, students, teachers
from app import errors

app = FastAPI()
errors.install(app)
for module in (signup, students, teachers, lessons, messages, reports, consents, privacy):
    app.include_router(module.router)
