from fastapi import APIRouter, HTTPException
from database import supabase
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class VendorCreate(BaseModel):
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    gst_number: Optional[str] = None
    category: Optional[str] = None

@router.get("/")
def get_vendors():
    res = supabase.table("vendors").select("*").execute()
    return res.data

@router.post("/")
def create_vendor(vendor: VendorCreate):
    res = supabase.table("vendors").insert(vendor.dict()).execute()
    return res.data[0]

@router.put("/{vendor_id}")
def update_vendor(vendor_id: str, vendor: VendorCreate):
    res = supabase.table("vendors").update(vendor.dict()).eq("id", vendor_id).execute()
    return res.data[0]

@router.delete("/{vendor_id}")
def delete_vendor(vendor_id: str):
    supabase.table("vendors").delete().eq("id", vendor_id).execute()
    return {"message": "Vendor deleted"}