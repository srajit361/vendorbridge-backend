
from fastapi import APIRouter
from database import supabase

router = APIRouter()

@router.get("/")
def get_orders():
    res = supabase.table("purchase_orders").select(", quotations(, vendors(name), rfqs(title))").execute()
    return res.data

@router.post("/{quotation_id}")
def create_order(quotation_id: str):
    count = len(supabase.table("purchase_orders").select("id").execute().data) + 1
    po_number = f"PO-2026-{count:04d}"

    res = supabase.table("purchase_orders").insert({
        "quotation_id": quotation_id,
        "po_number": po_number,
        "status": "pending"
    }).execute()
    return res.data[0]

@router.patch("/{order_id}/status")
def update_order_status(order_id: str, status: str):
    res = supabase.table("purchase_orders").update({"status": status}).eq("id", order_id).execute()
    return res.data[0]