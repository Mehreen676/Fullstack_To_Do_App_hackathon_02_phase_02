"""
FastAPI application entry point.

Main application with CORS, middleware, and route configuration.
"""
from fastapi import FastAPI, Request, status, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from .config import settings
from .database import init_db
from .utils.errors import ErrorCodes, create_error_response

# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description="Multi-user Todo Task Management API with JWT Authentication",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS configuration - use settings from config
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers including Authorization
)


# Custom exception handler for validation errors
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handle validation errors with standardized error format.

    Converts Pydantic validation errors to consistent API error response.
    """
    # Extract validation error details
    errors = []
    for error in exc.errors():
        field = ".".join(str(loc) for loc in error["loc"] if loc != "body")
        errors.append({
            "field": field,
            "message": error["msg"]
        })

    # Create standardized error response
    error_response = create_error_response(
        detail="Validation failed for one or more fields",
        code=ErrorCodes.VALIDATION_ERROR
    )

    # Add field-specific errors
    error_response["errors"] = errors

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=error_response
    )


# Custom exception handler for HTTP exceptions
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """
    Handle HTTP exceptions with standardized error format.

    Ensures all HTTPException responses follow the standardized format.
    """
    # If detail is already a dict (from our standardized errors), use it as-is
    if isinstance(exc.detail, dict):
        return JSONResponse(
            status_code=exc.status_code,
            content=exc.detail,
            headers=exc.headers
        )

    # Otherwise, wrap plain string errors in standardized format
    error_response = create_error_response(
        detail=str(exc.detail),
        code="HTTP_ERROR"
    )

    return JSONResponse(
        status_code=exc.status_code,
        content=error_response,
        headers=exc.headers
    )


@app.on_event("startup")
async def startup_event():
    """
    Application startup event.

    Initialize database tables on startup.
    """
    # Initialize database tables
    init_db()
    print("Backend server started successfully. Database tables initialized.")


@app.get("/", tags=["Health"])
async def root():
    """
    Health check endpoint.

    Returns basic API information.
    """
    return {
        "message": "Todo App API",
        "version": "1.0.0",
        "status": "healthy"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """
    Detailed health check endpoint.

    Returns system health status.
    """
    return {
        "status": "healthy",
        "database": "connected",  # TODO: Add actual DB health check
        "timestamp": "2026-01-06T12:00:00Z"
    }


# Import and include routers
from .routers import auth, tasks

# Register routers with /api prefix
app.include_router(auth.router, prefix="/api")
app.include_router(tasks.router, prefix="/api")
