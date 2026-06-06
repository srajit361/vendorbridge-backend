from supabase import create_client
import os

supabase = create_client(
    "https://cvofdkstedoaqhxspnsn.supabase.co",
    os.environ.get("SUPABASE_KEY", "your-key-heregit add .")
)
