"""
PostgreSQL Database Client for Digital Ocean Managed Database
Handles all database operations for AI Auditor application
"""

import psycopg2
from psycopg2.extras import RealDictCursor
import os
from dotenv import load_dotenv
import json
from datetime import datetime

load_dotenv()

# Digital Ocean PostgreSQL Connection Configuration
DB_CONFIG = {
    'host': os.getenv('POSTGRES_HOST', 'postgres-aiaudit-do-user-27323449-0.i.db.ondigitalocean.com'),
    'port': int(os.getenv('POSTGRES_PORT', 25060)),
    'database': os.getenv('POSTGRES_DATABASE', 'defaultdb'),
    'user': os.getenv('POSTGRES_USER', 'doadmin'),
    'password': os.getenv('POSTGRES_PASSWORD', 'your_password_from_digital_ocean_dashboard'),
    'sslmode': 'require'
}

def get_connection():
    """Get PostgreSQL connection to Digital Ocean Managed Database"""
    try:
        return psycopg2.connect(**DB_CONFIG)
    except Exception as e:
        print(f"Database connection error: {e}")
        raise

# --------------------------
# USERS / PROFILES
# --------------------------
def create_user_profile(user_id, name):
    """Create a new user profile"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute("""
            INSERT INTO profiles (id, name, created_at)
            VALUES (%s, %s, NOW())
            ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name
            RETURNING *
        """, (user_id, name))
        result = cursor.fetchone()
        conn.commit()
        return {"data": [dict(result)]} if result else {"data": []}
    except Exception as e:
        conn.rollback()
        print(f"Error creating user profile: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def get_user_profile(user_id):
    """Get user profile by ID"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute("SELECT * FROM profiles WHERE id = %s", (user_id,))
        result = cursor.fetchone()
        return {"data": [dict(result)]} if result else {"data": []}
    finally:
        cursor.close()
        conn.close()

# --------------------------
# WEBSITES
# --------------------------
def add_website(user_id, name, url):
    """Add a new website to monitor"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute("""
            INSERT INTO websites (user_id, name, url, created_at)
            VALUES (%s, %s, %s, NOW())
            RETURNING *
        """, (user_id, name, url))
        result = cursor.fetchone()
        conn.commit()
        return {"data": [dict(result)]} if result else {"data": []}
    except Exception as e:
        conn.rollback()
        print(f"Error adding website: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def get_websites(user_id=None):
    """Get all websites or websites for a specific user"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        if user_id:
            cursor.execute("""
                SELECT * FROM websites 
                WHERE user_id = %s 
                ORDER BY created_at DESC
            """, (user_id,))
        else:
            cursor.execute("SELECT * FROM websites ORDER BY created_at DESC")
        
        results = cursor.fetchall()
        return {"data": [dict(row) for row in results]}
    finally:
        cursor.close()
        conn.close()

def get_website_by_id(website_id):
    """Get a specific website by ID"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute("SELECT * FROM websites WHERE id = %s", (website_id,))
        result = cursor.fetchone()
        return {"data": [dict(result)]} if result else {"data": []}
    finally:
        cursor.close()
        conn.close()

def delete_website(website_id):
    """Delete a website (cascades to related data)"""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM websites WHERE id = %s", (website_id,))
        conn.commit()
        return {"success": True, "deleted_count": cursor.rowcount}
    except Exception as e:
        conn.rollback()
        print(f"Error deleting website: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

# --------------------------
# RULES
# --------------------------
def add_rule(website_id, rule_text):
    """Add a compliance rule for a website"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute("""
            INSERT INTO rules (website_id, rule_text, created_at)
            VALUES (%s, %s, NOW())
            RETURNING *
        """, (website_id, rule_text))
        result = cursor.fetchone()
        conn.commit()
        return {"data": [dict(result)]} if result else {"data": []}
    except Exception as e:
        conn.rollback()
        print(f"Error adding rule: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def get_rules(website_id=None):
    """Get all rules or rules for a specific website"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        if website_id:
            cursor.execute("""
                SELECT * FROM rules 
                WHERE website_id = %s 
                ORDER BY created_at DESC
            """, (website_id,))
        else:
            cursor.execute("SELECT * FROM rules ORDER BY created_at DESC")
        
        results = cursor.fetchall()
        return {"data": [dict(row) for row in results]}
    finally:
        cursor.close()
        conn.close()

def delete_rule(rule_id):
    """Delete a specific rule"""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM rules WHERE id = %s", (rule_id,))
        conn.commit()
        return {"success": True, "deleted_count": cursor.rowcount}
    except Exception as e:
        conn.rollback()
        print(f"Error deleting rule: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

# --------------------------
# REPORTS
# --------------------------
def save_report(website_id, summary, full_json):
    """Save an analysis report"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        # Convert dict to JSON string for JSONB column
        full_report_json = json.dumps(full_json) if isinstance(full_json, dict) else full_json
        
        cursor.execute("""
            INSERT INTO reports (website_id, report_summary, full_report, created_at)
            VALUES (%s, %s, %s::jsonb, NOW())
            RETURNING *
        """, (website_id, summary, full_report_json))
        result = cursor.fetchone()
        conn.commit()
        return {"data": [dict(result)]} if result else {"data": []}
    except Exception as e:
        conn.rollback()
        print(f"Error saving report: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def get_reports(website_id=None):
    """Get all reports or reports for a specific website"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        if website_id:
            cursor.execute("""
                SELECT * FROM reports 
                WHERE website_id = %s 
                ORDER BY created_at DESC
            """, (website_id,))
        else:
            cursor.execute("SELECT * FROM reports ORDER BY created_at DESC")
        
        results = cursor.fetchall()
        return {"data": [dict(row) for row in results]}
    finally:
        cursor.close()
        conn.close()

def get_report_by_id(report_id):
    """Get a specific report by ID"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute("SELECT * FROM reports WHERE id = %s", (report_id,))
        result = cursor.fetchone()
        return {"data": [dict(result)]} if result else {"data": []}
    finally:
        cursor.close()
        conn.close()

# --------------------------
# ALERTS
# --------------------------
def add_alert(website_id, alert_type, message, severity="medium"):
    """Add a compliance alert"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute("""
            INSERT INTO alerts (website_id, alert_type, message, severity, created_at)
            VALUES (%s, %s, %s, %s, NOW())
            RETURNING *
        """, (website_id, alert_type, message, severity))
        result = cursor.fetchone()
        conn.commit()
        return {"data": [dict(result)]} if result else {"data": []}
    except Exception as e:
        conn.rollback()
        print(f"Error adding alert: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def get_alerts(website_id=None):
    """Get all alerts or alerts for a specific website"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        if website_id:
            cursor.execute("""
                SELECT * FROM alerts 
                WHERE website_id = %s 
                ORDER BY created_at DESC
            """, (website_id,))
        else:
            cursor.execute("SELECT * FROM alerts ORDER BY created_at DESC")
        
        results = cursor.fetchall()
        return {"data": [dict(row) for row in results]}
    finally:
        cursor.close()
        conn.close()

def delete_alert(alert_id):
    """Delete a specific alert"""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM alerts WHERE id = %s", (alert_id,))
        conn.commit()
        return {"success": True, "deleted_count": cursor.rowcount}
    except Exception as e:
        conn.rollback()
        print(f"Error deleting alert: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

# --------------------------
# SOP FILES
# --------------------------
def add_sop_file(website_id, file_name, file_url):
    """Add an SOP file reference"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute("""
            INSERT INTO sop_files (website_id, file_name, file_url, created_at)
            VALUES (%s, %s, %s, NOW())
            RETURNING *
        """, (website_id, file_name, file_url))
        result = cursor.fetchone()
        conn.commit()
        return {"data": [dict(result)]} if result else {"data": []}
    except Exception as e:
        conn.rollback()
        print(f"Error adding SOP file: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

def get_sop_files(website_id=None):
    """Get all SOP files or files for a specific website"""
    conn = get_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        if website_id:
            cursor.execute("""
                SELECT * FROM sop_files 
                WHERE website_id = %s 
                ORDER BY created_at DESC
            """, (website_id,))
        else:
            cursor.execute("SELECT * FROM sop_files ORDER BY created_at DESC")
        
        results = cursor.fetchall()
        return {"data": [dict(row) for row in results]}
    finally:
        cursor.close()
        conn.close()

def delete_sop_file(sop_id):
    """Delete a specific SOP file reference"""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM sop_files WHERE id = %s", (sop_id,))
        conn.commit()
        return {"success": True, "deleted_count": cursor.rowcount}
    except Exception as e:
        conn.rollback()
        print(f"Error deleting SOP file: {e}")
        raise
    finally:
        cursor.close()
        conn.close()

# --------------------------
# UTILITY FUNCTIONS
# --------------------------
def test_connection():
    """Test database connection"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()
        cursor.close()
        conn.close()
        return {"success": True, "version": version[0]}
    except Exception as e:
        return {"success": False, "error": str(e)}

if __name__ == "__main__":
    # Test connection when run directly
    result = test_connection()
    if result["success"]:
        print(f"✅ Database connection successful!")
        print(f"PostgreSQL version: {result['version']}")
    else:
        print(f"❌ Database connection failed: {result['error']}")
