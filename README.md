# ✨ LUMINA: AI-Powered UI/UX Heuristics & Design Intelligence Platform

> **LUMINA** is an AI-driven interface auditing platform that analyzes UI/UX mockups through the lens of design principles, accessibility standards, and heuristic evaluation. Powered by **Google Gemini 2.0 Flash Vision**, it intelligently critiques interfaces, scores usability metrics, extracts design palettes, and generates actionable recommendations for creating visually balanced and accessible digital experiences.

---

# 🚀 Overview

Design is more than aesthetics—it's communication, usability, and accessibility.

Traditional design reviews rely heavily on subjective feedback. **LUMINA** transforms UI evaluation into a structured, AI-assisted process by combining computer vision, heuristic analysis, and accessibility principles to deliver objective, data-driven design critiques.

Upload any interface mockup, and LUMINA automatically evaluates visual hierarchy, typography, spacing, contrast, color harmony, and accessibility while providing professional recommendations that help designers and developers refine their products faster.

Whether you're a UI designer, frontend developer, UX researcher, or product team, LUMINA serves as an intelligent design reviewer available on demand.

---

# ✨ Features

## 🎯 AI-Powered UI Heuristic Analysis

Analyze complete interface mockups using **Gemini 2.0 Flash Vision**.

The engine evaluates:

- Visual hierarchy
- Layout balance
- Typography consistency
- Component organization
- Readability
- User attention flow
- Design clarity
- Interface consistency

Each evaluation is accompanied by AI-generated observations and improvement suggestions.

---

## 📊 Intelligent Component Scoring

Every uploaded design receives structured heuristic scores across multiple usability categories.

Evaluation Metrics:

- Visual Hierarchy
- Typography
- Spacing
- Color Consistency
- Layout Structure
- Accessibility
- Navigation Clarity
- Component Alignment

Overall interface quality is summarized into an intuitive scoring dashboard.

---

## ♿ Accessibility Evaluation

LUMINA performs accessibility-focused analysis based on modern design principles.

Detects:

- Low contrast combinations
- Poor visual emphasis
- Weak focal points
- Readability concerns
- Accessibility risks
- Color dependency issues

Helping teams design more inclusive interfaces.

---

## 🎨 Automatic Color Palette Extraction

The system extracts dominant interface colors directly from uploaded mockups.

Outputs include:

- Primary colors
- Secondary colors
- Accent colors
- Background colors
- HEX values
- Palette visualization

Useful for maintaining design consistency and design system documentation.

---

## ⚡ Engineering Mock Mode

Development mode allows designers and developers to interact with the full dashboard experience without invoking Gemini APIs.

Ideal for:

- Frontend development
- UI animation testing
- Dashboard prototyping
- Offline demonstrations
- API quota conservation

---

## 🗂 Audit History

Every evaluation is stored using SQLite.

Audit records include:

- Uploaded image
- Timestamp
- AI analysis
- Design score
- Accessibility findings
- Color palette
- Recommendations

Allowing users to revisit previous design reviews.

---

# 🏗️ System Architecture

```
                 UI Mockup Upload
                         │
                         ▼
                  Flask Web Server
                         │
        ┌────────────────┴────────────────┐
        ▼                                 ▼
 Image Processing                  Gemini Vision API
    (Pillow)                            Analysis
        │                                 │
        └──────────────┬──────────────────┘
                       ▼
             Heuristic Evaluation Engine
                       │
                       ▼
          Accessibility & Palette Analysis
                       │
                       ▼
            SQLite Audit History Storage
                       │
                       ▼
          Interactive Design Dashboard
```

---

# ⚙️ Technology Stack

## Backend

- Python 3.13
- Flask
- SQLAlchemy
- Werkzeug

---

## Artificial Intelligence

- Google Gemini 2.0 Flash Vision
- Google GenAI SDK

---

## Frontend

- HTML5
- Tailwind CSS
- Vanilla JavaScript

---

## Image Processing

- Pillow (PIL)

---

## Database

- SQLite

---

# 📂 Project Structure

```
LUMINA/
│
├── app.py
├── requirements.txt
├── README.md
│
├── static/
│   ├── css/
│   ├── js/
│   ├── uploads/
│   └── assets/
│
├── templates/
│   └── index.html
│
├── database/
│   └── audits.db
│
├── models/
│
├── services/
│   ├── ai_analyzer.py
│   ├── palette.py
│   ├── accessibility.py
│   └── history.py
│
└── utils/
```

---

# 🛠 Installation

## Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/LUMINA.git

cd LUMINA
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Run the Application

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

# 🔬 Analysis Pipeline

```
UI Mockup Upload
        │
        ▼
Image Processing (Pillow)
        │
        ▼
Gemini Vision Analysis
        │
        ▼
UI Component Recognition
        │
        ▼
Heuristic Evaluation
        │
        ▼
Accessibility Inspection
        │
        ▼
Color Palette Extraction
        │
        ▼
Design Score Generation
        │
        ▼
SQLite History Storage
        │
        ▼
Interactive Dashboard
```

---

# 📊 Example Audit Output

```
Design Evaluation
──────────────────────────

Overall Score
91 / 100

Visual Hierarchy
94

Typography
90

Spacing
88

Color Consistency
95

Accessibility
86

Detected Issues

⚠ Low contrast button

⚠ Weak visual emphasis

⚠ Uneven spacing between cards

⚠ Heading hierarchy could be improved

Suggested Improvements

✔ Increase button contrast

✔ Add stronger focal point

✔ Improve whitespace consistency

✔ Use larger typography for section titles
```

---

# 🎯 Key Capabilities

- AI-powered interface evaluation
- Heuristic usability scoring
- Accessibility-focused design analysis
- Automatic color palette extraction
- Professional UI critique generation
- Persistent audit history
- Mock mode for frontend development
- Interactive analytics dashboard
- Responsive web interface
- SQLite-powered storage

---

# 🌍 Use Cases

- UI Design Reviews
- UX Research
- Accessibility Audits
- Product Design Validation
- Frontend Quality Assurance
- Design System Evaluation
- Portfolio Design Analysis
- Design Education
- Rapid Interface Critiques
- AI-Assisted Design Workflows

---

# 📈 Future Enhancements

- Multi-screen design comparison
- Figma plugin integration
- Adobe XD support
- Sketch support
- Component-level heatmaps
- Design system compliance checker
- AI-generated redesign suggestions
- Brand consistency analysis
- Team collaboration dashboard
- Exportable PDF audit reports
- Multi-language support

---

# 🤝 Contributing

Contributions are always welcome!

To contribute:

1. Fork the repository

2. Create a feature branch

```bash
git checkout -b feature/new-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push your branch

```bash
git push origin feature/new-feature
```

5. Open a Pull Request

---

