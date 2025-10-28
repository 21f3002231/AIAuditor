import os
from src.db_client import get_client
from dotenv import load_dotenv

load_dotenv()

BUCKET_NAME = os.getenv("SUPABASE_BUCKET")

def upload_sop_file(file_path, website_id):
    supabase = get_client()
    file_name = os.path.basename(file_path)

    # Upload file to Supabase storage
    with open(file_path, "rb") as f:
        supabase.storage.from_(BUCKET_NAME).upload(file_name, f)

    # Construct public URL
    file_url = f"{os.getenv('SUPABASE_URL')}/storage/v1/object/public/{BUCKET_NAME}/{file_name}"

    # Save record to database
    supabase.table("sop_files").insert({
        "website_id": website_id,
        "file_name": file_name,
        "file_url": file_url
    }).execute()

    return file_url
