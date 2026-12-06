from fastapi import FastAPI
from fastapi import Request
import uvicorn

app = FastAPI(
    title="Order Service",
    description=(
        "Internal API for managing Orders"
        "Handle creation and managing delivery systems"
    ),
    version="1.2.1",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

@app.get("/")
def read_root():
    """Root Enpoint - Health Check"""
    # FastAPI Converts this dict to json
    return {
        "message":"Welcome to Root",
        "Status":"Healthy"
    }
    
@app.get("/about")
def about():
    """Returns API Metadata"""
    return {
        "service":"Order Service",
        "team":"backend Platform"
    }
    
@app.get("/debug/request-info")
async def request_info(request: Request):
    """ Inspect the Raw Request Object"""
    return{
        "method": request.method,
        "url": str(request.url),
        "headers": dict(request.headers),
        "path_params": request.path_params,
        "query_params": dict(request.query_params),
    }
    
@app.get(
    "/orders/active",
    summary="Get active orders",
    description=("Returns all orders that are currently being prepared"
                 "Or are out for delivery"),
    tags=["orders"],
    response_description="List of active order Objects",
    deprecated=False
)
def get_active_order():
    """This docstring also appears in doc"""
    
    return{
        "active_orders":[
            {"id":1, "item":"tea","status":"delivered"}
        ]
    }