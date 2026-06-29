from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.database import Base, engine
import app.models.role
import app.models.user
import app.models.medicine
import app.models.sale
import app.models.activity_log

from app.routers.authentication import router as auth_router
from app.routers.medicine import router as medicine_router
from app.routers.sale import router as sale_router
from app.routers.user import router as user_router
from app.routers.dashboard import router as dashboard_router

# ✅ App create
app = FastAPI(
    title="Pharmacy Management System",
    description="Complete pharmacy management backend with role-based access control",
    version="1.0.0"
)

# ✅ CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Static Files
try:
    app.mount("/static", StaticFiles(directory="static"), name="static")
except Exception as e:
    print(f"Warning: Static files not mounted - {e}")

# ✅ Routers Include
app.include_router(auth_router)
app.include_router(medicine_router)
app.include_router(sale_router)
app.include_router(user_router)
app.include_router(dashboard_router)

# ✅ Database Tables Create
Base.metadata.create_all(engine)

@app.get("/")
def root():
    return {
        "message": "Welcome to Pharmacy Management System",
        "version": "1.0.0",
        "docs": "/docs"
    }