from fastapi import APIRouter
from database import supabase
from pydantic import BaseModel
from typing import Optional, List

router = APIRouter()

class RFQItem(BaseModel):
    product_name: str
    quantity: int

class RFQCreate(BaseModel):
    title: str
    description: Optional[str] = None
    deadline: Optional[str] = None
    vendor_ids: List[str]
    items: List[RFQItem]

@router.get("/")
def get_rfqs():
    res = supabase.table("rfqs").select(", rfq_items(), rfq_vendors(*)").execute()
    return res.data

@router.post("/")
def create_rfq(rfq: RFQCreate):
    rfq_data = {
        "title": rfq.title,
        "description": rfq.description,
        "deadline": rfq.deadline,
        "status": "open"
    }
    res = supabase.table("rfqs").insert(rfq_data).execute()
    rfq_id = res.data[0]["id"]

    items = [{"rfq_id": rfq_id, **item.dict()} for item in rfq.items]
    supabase.table("rfq_items").insert(items).execute()

    assignments = [{"rfq_id": rfq_id, "vendor_id": vid} for vid in rfq.vendor_ids]
    supabase.table("rfq_vendors").insert(assignments).execute()

    return {"id": rfq_id, "message": "RFQ created"}

@router.patch("/{rfq_id}/status")
def update_rfq_status(rfq_id: str, status: str):
    res = supabase.table("rfqs").update({"status": status}).eq("id", rfq_id).execute()
    return res.data[0]