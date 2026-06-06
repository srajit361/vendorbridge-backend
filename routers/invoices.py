from fastapi import APIRouter
from database import supabase

router = APIRouter()

@router.get("/")
def get_invoices():
    res = supabase.table("invoices").select("*, purchase_orders(po_number)").execute()
    return res.data

@router.post("/{po_id}")
def generate_invoice(po_id: str, subtotal: float, tax_percent: float = 18):
    count = len(supabase.table("invoices").select("id").execute().data) + 1
    invoice_number = f"INV-2026-{count:04d}"
    total = subtotal + (subtotal * tax_percent / 100)

    res = supabase.table("invoices").insert({
        "po_id": po_id,
        "invoice_number": invoice_number,
        "subtotal": subtotal,
        "tax_percent": tax_percent,
        "total": round(total, 2),
        "status": "unpaid"
    }).execute()
    return res.data[0]

@router.patch("/{invoice_id}/pay")
def mark_paid(invoice_id: str):
    res = supabase.table("invoices").update({"status": "paid"}).eq("id", invoice_id).execute()
    return res.data[0]