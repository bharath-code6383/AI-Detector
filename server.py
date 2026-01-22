from flask import Flask, request, jsonify, render_template
import os
import random
import time
import uuid

# Initialize Flask App
app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# --- Helper Functions ---
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def analyze_image_for_ai_artifacts(filepath):
    """
    Mock AI analysis of the image.
    """
    print(f"Analyzing file: {filepath}")
    time.sleep(2)  # Simulate processing time
    
    is_ai_generated = random.choice([True, False])
    confidence_score = random.uniform(65, 99.9)
    details = (
        "Diffusion artifacts detected in high-frequency spectrum." 
        if is_ai_generated else 
        "Natural sensor noise distribution observed."
    )

    return {
        "is_ai": is_ai_generated,
        "confidence": round(confidence_score, 1),
        "details": details
    }

# --- Routes ---
@app.route('/')
def index():
    # Serve the frontend
    return render_template('index.html')

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    print(f"Login attempt: {username}")
    
    # Hardcoded credentials
    if username == "admin" and password == "atom123":
        return jsonify({"status": "success", "token": "mock-jwt-token-xyz"}), 200
    else:
        return jsonify({"status": "error", "message": "Invalid Credentials"}), 401

@app.route('/api/analyze', methods=['POST'])
def analyze():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    if file and allowed_file(file.filename):
        # Use UUID to avoid filename conflicts
        filename = f"{uuid.uuid4().hex}_{file.filename}"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        try:
            result = analyze_image_for_ai_artifacts(filepath)
            os.remove(filepath)  # Clean up
            return jsonify(result), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    
    return jsonify({"error": "File type not allowed"}), 400

# --- Run Server ---
if __name__ == '__main__':
    print("System Online: Nucleus ID Backend running on port 5000...")
    app.run(debug=True, port=5000)
