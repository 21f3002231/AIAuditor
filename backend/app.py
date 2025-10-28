import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from datetime import datetime

# ✅ Load environment variables early
load_dotenv()

# Import PostgreSQL database client (replacing Supabase)
import db_client_postgres as db

# Import modules
from src.scraper import scrape_website
from src.sop_parser import parse_pdf, parse_text_file, combine_rules_and_sops
from src.gemini_integration import send_to_gemini

# -----------------------------------
# Flask App Setup
# -----------------------------------
app = Flask(__name__)
CORS(app)

# Upload directory for SOP files (local storage instead of Supabase)
UPLOAD_DIR = os.getenv("STORAGE_PATH", "/var/www/uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# -------------------------------
# RULES & SOPs Endpoints
# -------------------------------
@app.route('/api/rules', methods=['GET'])
def get_rules():
    rules = db.get_rules()
    sops = db.get_sop_files()

    rules_list = rules.get("data", [])
    sops_list = [s["file_name"] for s in sops.get("data", [])]

    return jsonify({"rules": rules_list, "sops": sops_list}), 200


@app.route('/api/rules', methods=['POST'])
def add_rule():
    data = request.get_json()
    rule = data.get("rule")
    website_id = data.get("website_id")

    if not rule:
        return jsonify({"error": "Rule text is required"}), 400

    result = db.add_rule(website_id, rule)
    return jsonify({"message": "Rule added", "rule": result.get("data")}), 201


@app.route('/api/rules/<int:rule_id>', methods=['DELETE'])
def delete_rule(rule_id):
    db.delete_rule(rule_id)
    return jsonify({"message": "Rule deleted"}), 200


@app.route('/api/sop/upload', methods=['POST'])
def upload_sop():
    try:
        sop_file = request.files.get("sop_file")
        website_id = request.form.get("website_id")

        if not sop_file:
            return jsonify({"error": "No file uploaded"}), 400

        ext = sop_file.filename.split('.')[-1].lower()
        if ext not in ['pdf', 'txt', 'text']:
            return jsonify({"error": "Only PDF or TXT allowed"}), 400

        # Save file locally to upload directory
        file_path = os.path.join(UPLOAD_DIR, sop_file.filename)
        sop_file.save(file_path)
        print(f"[UPLOAD] File saved at {file_path}")

        # Generate URL for accessing the file
        file_url = f"/uploads/{sop_file.filename}"

        # Store file reference in database
        db.add_sop_file(website_id, sop_file.filename, file_url)

        print(f"[UPLOAD] Database entry created: {file_url}")

        return jsonify({
            "message": "SOP uploaded successfully",
            "filename": sop_file.filename,
            "file_url": file_url
        }), 201

    except Exception as e:
        import traceback
        traceback.print_exc()
        print("Error uploading SOP:", e)
        return jsonify({"error": str(e)}), 500


# -------------------------------
# WEBSITES Endpoints
# -------------------------------
@app.route('/api/websites', methods=['GET'])
def get_websites():
    websites = db.get_websites()
    websites_list = websites.get("data", [])

    # Normalize keys for frontend
    for site in websites_list:
        site["datetime"] = site.get("created_at")
    
    return jsonify(websites_list), 200


@app.route('/api/websites', methods=['POST'])
def add_website():
    data = request.get_json()
    name = data.get("name")
    url = data.get("url")
    user_id = data.get("user_id", None)

    if not name or not url:
        return jsonify({"error": "Name and URL are required"}), 400

    result = db.add_website(user_id, name, url)
    return jsonify({"message": "Website added", "website": result.get("data")}), 201


@app.route('/api/websites/<int:website_id>', methods=['DELETE'])
def delete_website(website_id):
    db.delete_website(website_id)
    return jsonify({"message": "Website deleted"}), 200


# -------------------------------
# ANALYSIS Endpoints
# -------------------------------
@app.route('/api/analyze/<int:website_id>', methods=['POST'])
def analyze_website(website_id):
    website_data = db.get_website_by_id(website_id)
    
    if not website_data.get("data"):
        return jsonify({"error": "Website not found"}), 404

    website = website_data["data"][0]

    try:
        # Scrape website content
        scraped_text = scrape_website(website["url"])
        
        # Get rules for this website
        rules_resp = db.get_rules(website_id)
        rules_text = "\n".join([r["rule_text"] for r in rules_resp.get("data", [])])

        # Get and parse SOP files
        sops_resp = db.get_sop_files(website_id)
        sop_combined = ""
        for sop in sops_resp.get("data", []):
            # Construct full file path
            file_path = os.path.join(UPLOAD_DIR, sop["file_name"])
            
            if os.path.exists(file_path):
                if sop["file_name"].endswith(".pdf"):
                    sop_combined += parse_pdf(file_path)
                else:
                    sop_combined += parse_text_file(file_path)

        # Combine rules and SOPs
        combined_rules_sops = combine_rules_and_sops(rules_text, sop_combined)
        
        # Send to AI for analysis
        ai_result = send_to_gemini(scraped_text, combined_rules_sops)

        # Store report in database
        db.save_report(
            website_id, 
            ai_result.get("summary", "No summary"), 
            ai_result
        )

        # Store alerts
        for alert in ai_result.get("alerts", []):
            db.add_alert(
                website_id,
                alert.get("type", "general"),
                alert.get("message", ""),
                alert.get("severity", "medium")
            )

        return jsonify({
            "message": "Analysis completed",
            "analysis": ai_result
        }), 200

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

# -------------------------------
# FETCH ALL ANALYSIS
# -------------------------------
@app.route('/api/analysis', methods=['GET'])
def get_all_analysis():
    reports = db.get_reports()
    return jsonify(reports.get("data", [])), 200


# -------------------------------
# ALERTS Endpoints
# -------------------------------
@app.route('/api/alerts', methods=['GET'])
def get_alerts():
    alerts = db.get_alerts()
    return jsonify(alerts.get("data", [])), 200


@app.route('/api/alerts', methods=['POST'])
def create_alert():
    data = request.get_json()
    website_id = data.get("website_id")
    message = data.get("message")
    severity = data.get("severity", "medium")
    alert_type = data.get("alert_type", "general")

    result = db.add_alert(website_id, alert_type, message, severity)
    return jsonify({"message": "Alert created", "alert": result.get("data")}), 201


# -------------------------------
# SERVE UPLOADED FILES
# -------------------------------
@app.route('/uploads/<path:filename>', methods=['GET'])
def serve_uploads(filename):
    """Serve uploaded SOP files"""
    return send_from_directory(UPLOAD_DIR, filename)


# -------------------------------
# HEALTH CHECK & DATABASE TEST
# -------------------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "AI Auditor Backend - Digital Ocean PostgreSQL 🚀"}), 200


@app.route("/api/health", methods=["GET"])
def health_check():
    """Check backend and database health"""
    try:
        db_test = db.test_connection()
        return jsonify({
            "status": "healthy",
            "database": "connected" if db_test["success"] else "disconnected",
            "db_info": db_test
        }), 200
    except Exception as e:
        return jsonify({
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
