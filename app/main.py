from fastapi import FastAPI
from app.routers import plan, user, auth
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.include_router(plan.router)
app.include_router(user.router)
app.include_router(auth.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)









# expense_tracker_db