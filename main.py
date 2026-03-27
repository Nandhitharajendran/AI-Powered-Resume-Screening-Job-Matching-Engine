from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import Counter, Histogram, make_asgi_app
import time

# Database
from app.database import engine, Base

# Models (important for table creation)
from app.models import user_model, resume_model, job_model

# Routers
from app.routers import auth_router, resume_router, job_router, matching_router

# Logger middleware
from app.utils.logger import log_requests


app = FastAPI(
    title="AI Resume Screening & Job Matching API",
    description="AI system for resume analysis, job matching and candidate ranking",
    version="1.0.0"
)

# ---------------------------
# CORS (Allow frontend access)
# ---------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # change to frontend domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------
# Logging Middleware
# ---------------------------

app.middleware("http")(log_requests)

# ---------------------------
# Prometheus Metrics
# ---------------------------

REQUEST_COUNT = Counter(
    "api_requests_total",
    "Total API Requests"
)

REQUEST_LATENCY = Histogram(
    "api_request_latency_seconds",
    "API request latency"
)


@app.middleware("http")
async def metrics_middleware(request: Request, call_next):

    start_time = time.time()

    response = await call_next(request)

    duration = time.time() - start_time

    REQUEST_COUNT.inc()
    REQUEST_LATENCY.observe(duration)

    return response


# ---------------------------
# Database Initialization
# ---------------------------

@app.on_event("startup")
async def startup():

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("Database tables created successfully")


# ---------------------------
# Root Endpoint
# ---------------------------

@app.get("/")
async def root():
    return {
        "message": "AI Resume Screening API running",
        "docs": "/docs",
        "metrics": "/metrics"
    }


# ---------------------------
# Include Routers
# ---------------------------

app.include_router(auth_router.router)
app.include_router(resume_router.router)
app.include_router(job_router.router)
app.include_router(matching_router.router)


# ---------------------------
# Prometheus Metrics Endpoint
# ---------------------------

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)