"""
Mukesh Kumar Ghosh — Portfolio Backend
Flask REST API with visitor tracking, contact form, and data endpoints
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import json, os, datetime, uuid, re

app = Flask(__name__, static_folder='static')
CORS(app)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(DATA_DIR, exist_ok=True)

# ─── Helpers ────────────────────────────────────────────────────────────────
def load_json(filename):
    path = os.path.join(DATA_DIR, filename)
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return []

def save_json(filename, data):
    path = os.path.join(DATA_DIR, filename)
    with open(path, 'w') as f:
        json.dump(data, f, indent=2, default=str)

def ts():
    return datetime.datetime.utcnow().isoformat() + 'Z'

# ─── Portfolio Data ──────────────────────────────────────────────────────────
PROFILE = {
    "name": "Mukesh Kumar Ghosh",
    "title": "AI/ML Engineer & Published Researcher",
    "tagline": "Building Intelligent Systems That Matter",
    "cgpa_mtech": 7.96,
    "cgpa_btech": 8.65,
    "cgpa_mba": 9.56,
    "reg_no": "25ETCS126009",
    "email": "official.mukeshkumar555@gmail.com",
    "phone": "+91 8388071880",
    "linkedin": "https://linkedin.com/in/mukesh-kumar-ghosh-5835b7220",
    "github": "https://github.com/mukeshghosh510",
    "location": "Bangalore, Karnataka, India",
    "university": "M. S. Ramaiah University of Applied Sciences",
    "batch": "2025-2027"
}

STATS = [
    {"label": "Publications", "value": 5, "icon": "📄", "detail": "IEEE ×3 · Springer ×2"},
    {"label": "Granted Patents", "value": 2, "icon": "🏆", "detail": "Design patents · Govt. of India"},
    {"label": "Copyrights", "value": 4, "icon": "©", "detail": "Registered · Govt. of India"},
    {"label": "B.Tech CGPA", "value": 8.65, "icon": "🎓", "detail": "VIT Bhopal University"},
    {"label": "Hackathon Wins", "value": 2, "icon": "🥇", "detail": "100+ teams each"},
    {"label": "Students Taught", "value": 50, "icon": "👨‍🏫", "detail": "Robotics & AI Instructor"},
]

SKILLS = [
    {"category": "AI/ML Frameworks", "icon": "🧠", "items": ["PyTorch", "TensorFlow", "Keras", "Scikit-learn", "HuggingFace Transformers", "XGBoost"]},
    {"category": "Computer Vision", "icon": "👁", "items": ["YOLOv5", "YOLOv8", "Mask R-CNN", "Vision Transformer", "MobileNetV2", "Grad-CAM", "OpenCV"]},
    {"category": "Languages & DB", "icon": "💻", "items": ["Python", "SQL", "JavaScript", "HTML", "CSS"]},
    {"category": "Data Engineering", "icon": "📊", "items": ["Pandas", "NumPy", "ETL Pipelines", "Feature Engineering", "Matplotlib", "Seaborn"]},
    {"category": "ML Techniques", "icon": "🔬", "items": ["Supervised Learning", "Neural Networks", "Transfer Learning", "NLP", "Explainable AI", "SHAP"]},
    {"category": "Tools & Platforms", "icon": "⚙️", "items": ["Git", "GitHub", "Django", "REST APIs", "Jupyter Notebook", "Google Colab", "VS Code", "MATLAB"]},
]

PROJECTS = [
    {
        "id": 1,
        "number": "01",
        "title": "Multimodal Lung Disease Detection",
        "tech": ["PyTorch", "MobileNetV2", "Vision Transformer", "Grad-CAM", "NIH ChestX-ray14"],
        "description": "Engineered multimodal deep learning fusion pipeline on 112,000-image dataset (14 classes). Achieves 8% above single-modality baseline. Springer 2026 (under review).",
        "metrics": {"macro_f1": 0.90, "auc": 0.82, "improvement": "8% above baseline", "dataset_size": 112000},
        "publication": "Springer 2026 (under review)",
        "type": "Research",
        "status": "Published"
    },
    {
        "id": 2,
        "number": "02",
        "title": "LaneGuard — Real-Time Road Hazard Detection",
        "tech": ["YOLOv5", "YOLOv8", "Mask R-CNN", "OpenCV"],
        "description": "Multi-model CV pipeline for real-time road hazard detection. Outperformed Faster R-CNN by 19%.",
        "metrics": {"precision": 0.95, "mAP": 0.93, "inference_ms": 32, "improvement": "19% over Faster RCNN"},
        "publication": "Springer 2025 · DOI: 10.1007/978-981-95-1058-0_25",
        "copyright": "SW-2025020559",
        "type": "Research + IP",
        "status": "Published"
    },
    {
        "id": 3,
        "number": "03",
        "title": "Disease Prediction System",
        "tech": ["Python", "Scikit-learn", "XGBoost", "Random Forest", "SHAP"],
        "description": "Ensemble ML models (Random Forest, XGBoost, Logistic Regression) for cancer and stroke risk prediction. Full SHAP interpretability and automated ETL preprocessing.",
        "metrics": {"accuracy": 0.88},
        "type": "ML System",
        "status": "Completed"
    },
    {
        "id": 4,
        "number": "04",
        "title": "Global Healthcare Connect",
        "tech": ["Python", "Django", "ML", "SQL", "REST APIs"],
        "description": "AI-powered hospital platform with ML predictive analytics across 5 clinical modules.",
        "metrics": {"modules": 5},
        "copyright": "SW-19742/2024",
        "type": "Full-Stack AI",
        "status": "Copyrighted"
    },
]

EDUCATION = [
    {
        "degree": "M.Tech — AI & Machine Learning",
        "school": "M. S. Ramaiah University of Applied Sciences, Bangalore",
        "period": "2025 – 2027",
        "cgpa": 7.96,
        "reg_no": "25ETCS126009",
        "subjects": {
            "Maths for ML": "B",
            "Programming for Data Science": "A",
            "Data Mining": "B+",
            "Artificial Intelligence": "A+",
            "Biomedical Signal Modalities": "A+",
            "Research Methodology & IPR": "A+",
            "Professional Communication": "P"
        }
    },
    {
        "degree": "MBA — Business Analytics",
        "school": "Dr. D. Y. Patil Vidyapeeth",
        "period": "2025 – Present",
        "cgpa": 9.56
    },
    {
        "degree": "B.Tech — Computer Science (AI & ML)",
        "school": "VIT Bhopal University",
        "period": "2021 – 2025",
        "cgpa": 8.65
    }
]

PATENTS = [
    {"type": "Design Patent Granted", "title": "Multitasking Humanoid Robot", "no": "464245-001", "date": "Jul 2025", "authority": "Patent Office, Govt. of India"},
    {"type": "Design Patent Granted", "title": "Hot and Cool Jacket", "no": "480323-001", "date": "Nov 2025", "authority": "Patent Office, Govt. of India"},
    {"type": "Utility Patent Filed", "title": "Multitasking Humanoid Robot", "no": "Pending"},
    {"type": "Utility Patent Filed", "title": "Hot and Cool Jacket", "no": "Pending"},
]

COPYRIGHTS = [
    {"title": "LaneGuard AI", "reg": "SW-2025020559"},
    {"title": "Global Health Connect", "reg": "SW-19742/2024"},
    {"title": "JourneyGenie AI", "reg": "SW-2025021144"},
    {"title": "Cool Veil", "reg": "SW-2025021053"},
]

AWARDS = [
    {"title": "Best Paper Award", "event": "IEEE IHCSP 2024", "icon": "🏅"},
    {"title": "Excellence Award", "event": "MediTech Expo 2025 — Healthcare AI Innovation", "icon": "🏅"},
    {"title": "Hackathon Winner 2023", "event": "100+ teams", "icon": "🥇"},
    {"title": "Hackathon Winner 2024", "event": "100+ teams", "icon": "🥇"},
    {"title": "Prompt Engineering", "event": "Infosys Springboard · May 2026", "icon": "📜"},
    {"title": "Student President", "event": "VIT Bhopal (2021–2024) · 15,000+ students", "icon": "👑"},
]

DRDO = {
    "advt": "DRDO/DG(Aero)/PI/001/2026",
    "window_start": "2026-05-26",
    "window_end": "2026-06-05",
    "stipend": "₹30,000 over 6 months",
    "eligibility": "Final year PG · Min 6.5 CGPA",
    "labs": [
        {"name": "ADE", "total_seats": 69, "cse_it_seats": 21, "location": "Bangalore"},
        {"name": "CABS", "total_seats": 60, "cse_it_seats": 25, "location": "Bangalore"},
        {"name": "GTRE", "total_seats": 31, "cse_it_seats": 4, "location": "Bangalore"},
    ]
}

# ─── API Routes ──────────────────────────────────────────────────────────────

@app.route('/api/profile', methods=['GET'])
def get_profile():
    return jsonify({"status": "ok", "data": PROFILE})

@app.route('/api/stats', methods=['GET'])
def get_stats():
    return jsonify({"status": "ok", "data": STATS, "count": len(STATS)})

@app.route('/api/skills', methods=['GET'])
def get_skills():
    category = request.args.get('category')
    if category:
        filtered = [s for s in SKILLS if s['category'].lower() == category.lower()]
        return jsonify({"status": "ok", "data": filtered})
    return jsonify({"status": "ok", "data": SKILLS, "count": len(SKILLS)})

@app.route('/api/projects', methods=['GET'])
def get_projects():
    ptype = request.args.get('type')
    if ptype:
        filtered = [p for p in PROJECTS if ptype.lower() in p['type'].lower()]
        return jsonify({"status": "ok", "data": filtered, "count": len(filtered)})
    return jsonify({"status": "ok", "data": PROJECTS, "count": len(PROJECTS)})

@app.route('/api/projects/<int:pid>', methods=['GET'])
def get_project(pid):
    project = next((p for p in PROJECTS if p['id'] == pid), None)
    if not project:
        return jsonify({"status": "error", "message": "Project not found"}), 404
    return jsonify({"status": "ok", "data": project})

@app.route('/api/education', methods=['GET'])
def get_education():
    return jsonify({"status": "ok", "data": EDUCATION, "count": len(EDUCATION)})

@app.route('/api/patents', methods=['GET'])
def get_patents():
    return jsonify({"status": "ok", "data": {"patents": PATENTS, "copyrights": COPYRIGHTS, "awards": AWARDS}})

@app.route('/api/drdo', methods=['GET'])
def get_drdo():
    from datetime import date
    today = date.today()
    end = date(2026, 6, 5)
    days_left = (end - today).days
    return jsonify({
        "status": "ok",
        "data": DRDO,
        "days_left": max(0, days_left),
        "is_active": days_left >= 0 and today >= date(2026, 5, 26)
    })

@app.route('/api/contact', methods=['POST'])
def contact():
    body = request.get_json(silent=True) or {}
    name = str(body.get('name', '')).strip()
    email = str(body.get('email', '')).strip()
    subject = str(body.get('subject', '')).strip()
    message = str(body.get('message', '')).strip()

    errors = {}
    if not name or len(name) < 2:
        errors['name'] = 'Name must be at least 2 characters'
    if not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
        errors['email'] = 'Valid email required'
    if not subject or len(subject) < 3:
        errors['subject'] = 'Subject required'
    if not message or len(message) < 10:
        errors['message'] = 'Message must be at least 10 characters'
    if errors:
        return jsonify({"status": "error", "errors": errors}), 400

    messages = load_json('messages.json')
    entry = {
        "id": str(uuid.uuid4())[:8],
        "name": name,
        "email": email,
        "subject": subject,
        "message": message,
        "timestamp": ts(),
        "read": False
    }
    messages.append(entry)
    save_json('messages.json', messages)

    return jsonify({
        "status": "ok",
        "message": f"Thanks {name}! Your message has been received. Mukesh will get back to you soon.",
        "id": entry['id']
    }), 201

@app.route('/api/messages', methods=['GET'])
def get_messages():
    messages = load_json('messages.json')
    return jsonify({"status": "ok", "data": messages, "count": len(messages)})

@app.route('/api/visitors/track', methods=['POST'])
def track_visitor():
    body = request.get_json(silent=True) or {}
    visitors = load_json('visitors.json')
    entry = {
        "id": str(uuid.uuid4())[:8],
        "page": body.get('page', '/'),
        "referrer": body.get('referrer', ''),
        "ua": request.headers.get('User-Agent', '')[:120],
        "ip": request.remote_addr,
        "timestamp": ts()
    }
    visitors.append(entry)
    save_json('visitors.json', visitors)
    return jsonify({"status": "ok", "total": len(visitors)})

@app.route('/api/visitors/stats', methods=['GET'])
def visitor_stats():
    visitors = load_json('visitors.json')
    page_counts = {}
    for v in visitors:
        p = v.get('page', '/')
        page_counts[p] = page_counts.get(p, 0) + 1
    return jsonify({
        "status": "ok",
        "total_visits": len(visitors),
        "by_page": page_counts,
        "recent": visitors[-5:][::-1] if visitors else []
    })

@app.route('/api/resume', methods=['GET'])
def resume_info():
    return jsonify({
        "status": "ok",
        "data": {
            "name": PROFILE['name'],
            "summary": "AI/ML Engineer and published researcher with expertise in Deep Learning, Computer Vision, NLP, and Explainable AI. Author of 5 peer-reviewed IEEE/Springer publications; holds 2 granted design patents and 4 registered copyrights.",
            "skills_summary": [cat['category'] for cat in SKILLS],
            "total_projects": len(PROJECTS),
            "total_patents": len(PATENTS),
            "total_copyrights": len(COPYRIGHTS),
            "highest_cgpa": 9.56
        }
    })

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy",
        "service": "Mukesh Kumar Ghosh Portfolio API",
        "version": "1.0.0",
        "timestamp": ts(),
        "endpoints": [
            "GET  /api/profile",
            "GET  /api/stats",
            "GET  /api/skills",
            "GET  /api/projects",
            "GET  /api/projects/<id>",
            "GET  /api/education",
            "GET  /api/patents",
            "GET  /api/drdo",
            "POST /api/contact",
            "GET  /api/messages",
            "POST /api/visitors/track",
            "GET  /api/visitors/stats",
            "GET  /api/resume",
            "GET  /api/health",
        ]
    })

@app.errorhandler(404)
def not_found(e):
    return jsonify({"status": "error", "message": "Endpoint not found"}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({"status": "error", "message": "Internal server error"}), 500

if __name__ == '__main__':
    print("\n🚀 Mukesh Kumar Ghosh — Portfolio API")
    print("=" * 45)
    print("  Running on http://localhost:5000")
    print("  Health: http://localhost:5000/api/health")
    print("=" * 45 + "\n")
    app.run(debug=True, port=5000)
