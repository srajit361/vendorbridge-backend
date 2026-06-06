from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import vendors, rfqs, quotations, orders, invoices

app = FastAPI(title="VendorBridge API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(vendors.router, prefix="/vendors", tags=["Vendors"])
app.include_router(rfqs.router, prefix="/rfqs", tags=["RFQs"])
app.include_router(quotations.router, prefix="/quotations", tags=["Quotations"])
app.include_router(orders.router, prefix="/orders", tags=["Orders"])
app.include_router(invoices.router, prefix="/invoices", tags=["Invoices"])

@app.get("/")
def root():
    return {"status": "VendorBridge API running"}