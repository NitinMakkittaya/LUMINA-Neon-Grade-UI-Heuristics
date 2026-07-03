import os
import json
import io
import time
from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from google import genai
import PIL.Image
from datetime import datetime, timezone
from dotenv import load_dotenv

# Load environment variables from the .env file immediately
load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///lumina_enterprise.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB limit

db = SQLAlchemy(app)

# ==========================================
# ENGINEERING TOGGLE
# Set to True to test UI without using API limits.
# Set to False for real production use.
# ==========================================
MOCK_MODE = True

# --- DATABASE MODELS ---
class AuditHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    overall_score = db.Column(db.Integer)
    metrics_json = db.Column(db.Text)  # Stores Hierarchy, Typography, etc.
    color_palette = db.Column(db.Text) # Stores Hex codes
    accessibility = db.Column(db.Text) # Stores WCAG warnings
    fixes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

with app.app_context():
    db.create_all()

# --- AI CONFIGURATION ---
# Securely pull the API key from the environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("CRITICAL ERROR: GEMINI_API_KEY is missing from the environment. Check your .env file.")

client = genai.Client(api_key=GEMINI_API_KEY)

# --- ROUTES: PAGES ---
@app.route('/')
def landing_page():
    return render_template('index.html')

@app.route('/app')
def application_page():
    return render_template('app.html')

# --- ROUTES: API ---
@app.route('/api/analyze', methods=['POST'])
def analyze_ui():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file:
        filename = secure_filename(file.filename)
        
        # -----------------------------------------------------------------
        # MOCK MODE BYPASS (Saves API Quota)
        # -----------------------------------------------------------------
        if MOCK_MODE:
            time.sleep(1.5) # Simulate network latency for the UI spinner
            
            mock_data = {
                "overall_score": 82,
                "metrics": {
                    "hierarchy": 85,
                    "typography": 75,
                    "contrast": 90,
                    "spacing": 80
                },
                "color_palette": ["#0f172a", "#3b82f6", "#f8fafc", "#ef4444"],
                "accessibility_warnings": ["Mock: Low contrast on secondary text.", "Mock: Missing aria-labels on buttons."],
                "action_items": ["Mock: Increase whitespace around the hero text.", "Mock: Make the primary CTA button larger."]
            }
            
            # Save mock to DB so the history sidebar works
            new_audit = AuditHistory(
                filename=filename,
                overall_score=mock_data['overall_score'],
                metrics_json=json.dumps(mock_data['metrics']),
                color_palette=json.dumps(mock_data['color_palette']),
                accessibility=json.dumps(mock_data['accessibility_warnings']),
                fixes=json.dumps(mock_data['action_items'])
            )
            db.session.add(new_audit)
            db.session.commit()
            
            return jsonify(mock_data)
        # -----------------------------------------------------------------

        # Read image into memory for AI
        image_bytes = file.read()
        image = PIL.Image.open(io.BytesIO(image_bytes))

        # --- ENGINEERING FIX: Compress the image before sending to Gemini ---
        # Strip alpha channels if it's a massive transparent PNG
        if image.mode == 'RGBA':
            image = image.convert('RGB')
            
        # Resize to max 1024x1024 to drastically reduce token usage and prevent 429s
        image.thumbnail((1024, 1024), PIL.Image.Resampling.LANCZOS)
        # --------------------------------------------------------------------

        # Advanced multi-metric prompt
        prompt = """
        You are an elite UX/UI Auditor. Analyze this interface and return ONLY a strict JSON object with this exact structure:
        {
            "overall_score": <int 0-100>,
            "metrics": {
                "hierarchy": <int 0-100>,
                "typography": <int 0-100>,
                "contrast": <int 0-100>,
                "spacing": <int 0-100>
            },
            "color_palette": ["<hex1>", "<hex2>", "<hex3>", "<hex4>"],
            "accessibility_warnings": ["<warning1>", "<warning2>"],
            "action_items": ["<fix1>", "<fix2>", "<fix3>"]
        }
        """

        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=[prompt, image],
                config={'response_mime_type': 'application/json'}
            )
            data = json.loads(response.text)

            # Save to Database
            new_audit = AuditHistory(
                filename=filename,
                overall_score=data.get('overall_score', 0),
                metrics_json=json.dumps(data.get('metrics', {})),
                color_palette=json.dumps(data.get('color_palette', [])),
                accessibility=json.dumps(data.get('accessibility_warnings', [])),
                fixes=json.dumps(data.get('action_items', []))
            )
            db.session.add(new_audit)
            db.session.commit()

            return jsonify(data)

        # --- ENGINEERING FIX: Catch the 429 Rate Limit error gracefully ---
        except Exception as e:
            error_msg = str(e)
            if "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg:
                return jsonify({'error': 'Rate limit exceeded. The AI is busy processing too many requests. Please wait 60 seconds and try again.'}), 429
            return jsonify({'error': error_msg}), 500
        # ------------------------------------------------------------------

@app.route('/api/history', methods=['GET'])
def get_history():
    audits = AuditHistory.query.order_by(AuditHistory.created_at.desc()).limit(10).all()
    result = []
    for a in audits:
        result.append({
            'filename': a.filename,
            'score': a.overall_score,
            'date': a.created_at.strftime("%b %d, %Y")
        })
    return jsonify(result)

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True, port=5000)