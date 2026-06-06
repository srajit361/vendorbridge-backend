from fastapi import APIRouter
from database import supabase
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class QuotationCreate(BaseModel):
    rfq_id: str
    vendor_id: str
    unit_price: float
    delivery_days: Optional[int] = None
    notes: Optional[str] = None

@router.get("/rfq/{rfq_id}")
def get_quotations_by_rfq(rfq_id: str):
    res = supabase.table("quotations").select("*, vendors(name)").eq("rfq_id", rfq_id).execute()
    return res.data

@router.get("/")
def get_all_quotations():
    res = supabase.table("quotations").select("*, vendors(name), rfqs(title)").execute()
    return res.data

@router.post("/")
def submit_quotation(q: QuotationCreate):
    res = supabase.table("quotations").insert(q.dict()).execute()
    return res.data[0]

@router.patch("/{quotation_id}/approve")
def approve_quotation(quotation_id: str):
    res = supabase.table("quotations").update({"status": "approved"}).eq("id", quotation_id).execute()
    return res.data[0]

@router.patch("/{quotation_id}/reject")
def reject_quotation(quotation_id: str):
    res = supabase.table("quotations").update({"status": "rejected"}).eq("id", quotation_id).execute()
    return res.data[0]