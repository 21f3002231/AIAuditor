from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(url, key)

def get_client():
    return supabase
# --------------------------
# USERS / PROFILES
# --------------------------
def create_user_profile(user_id, name):
    supabase = get_client()
    return supabase.table("profiles").insert({
        "id": user_id,
        "name": name
    }).execute()

# --------------------------
# WEBSITES
# --------------------------
def add_website(user_id, name, url):
    supabase = get_client()
    return supabase.table("websites").insert({
        "user_id": user_id,
        "name": name,
        "url": url
    }).execute()

def get_websites(user_id):
    supabase = get_client()
    return supabase.table("websites").select("*").eq("user_id", user_id).execute()

# --------------------------
# RULES
# --------------------------
def add_rule(website_id, rule_text):
    supabase = get_client()
    return supabase.table("rules").insert({
        "website_id": website_id,
        "rule_text": rule_text
    }).execute()

def get_rules(website_id):
    supabase = get_client()
    return supabase.table("rules").select("*").eq("website_id", website_id).execute()

# --------------------------
# REPORTS
# --------------------------
def save_report(website_id, summary, full_json):
    supabase = get_client()
    return supabase.table("reports").insert({
        "website_id": website_id,
        "report_summary": summary,
        "full_report": full_json
    }).execute()

def get_reports(website_id):
    supabase = get_client()
    return supabase.table("reports").select("*").eq("website_id", website_id).execute()

# --------------------------
# ALERTS
# --------------------------
def add_alert(website_id, alert_type, message, severity="medium"):
    supabase = get_client()
    return supabase.table("alerts").insert({
        "website_id": website_id,
        "alert_type": alert_type,
        "message": message,
        "severity": severity
    }).execute()

def get_alerts(website_id):
    supabase = get_client()
    return supabase.table("alerts").select("*").eq("website_id", website_id).execute()
