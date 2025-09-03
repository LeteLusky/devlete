from flask import Flask, jsonify, send_from_directory, send_file
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Datos del portfolio
portfolio_data = {
    "profile": {
        "name": "lete",
        "title": "Desarrollador de Videojuegos",
        "description": "Especialista en Unity & Roblox Studio | +5 años en desarrollo web | +4 años en Python",
        "contact": {
            "discord": "soyleteee",
            "github": "LeteLusky"
        }
    },
    "skills": {
        "games": {
            "title": "Desarrollo de Videojuegos",
            "years": "2+",
            "description": "Especialista en crear experiencias inmersivas",
            "details": [
                "Unity 3D - Física avanzada y sistemas de gameplay complejos",
                "Roblox Studio - Experiencias multiplayer con Lua scripting",
                "Mecánicas de juego innovadoras y sistemas de progresión",
                "Optimización de rendimiento para múltiples plataformas"
            ]
        },
        "web": {
            "title": "Desarrollo Web",
            "years": "5+",
            "description": "Full-stack developer con experiencia comprobada",
            "details": [
                "React, Node.js, TypeScript - Stack moderno y escalable",
                "Bases de datos relacionales y NoSQL",
                "APIs RESTful y arquitecturas microservicios"
            ],
            "projects": [
                {
                    "name": "ClickRush Game",
                    "url": "https://clickrush.onrender.com",
                    "description": "Juego web interactivo tipo clicker con mecánicas adictivas"
                },
                {
                    "name": "DBR - Discord Bot Runner",
                    "url": "https://botrun-bthr.onrender.com",
                    "description": "Una web simple donde puedes poner el token de un bot de discord y se ejecutaría un gran bot con amplias funciones"
                }
            ]
        },
        "python": {
            "title": "Python Development",
            "years": "4+",
            "description": "Automatización y desarrollo backend robusto",
            "details": [
                "Scripts de automatización y herramientas de productividad",
                "APIs con Flask y FastAPI para aplicaciones escalables",
                "Integración con bases de datos y servicios externos",
                "Web scraping y análisis de datos automatizado"
            ]
        }
    },
    "projects": [
        {
            "id": "clickrush",
            "title": "ClickRush Game",
            "description": "Juego web interactivo tipo clicker con mecánicas adictivas y sistema de progresión.",
            "tags": ["JavaScript", "HTML5", "CSS3"],
            "link": "https://clickrush.onrender.com",
            "type": "live",
            "category": "web"
        },
        {
            "id": "botrun",
            "title": "DBR - Discord Bot Runner",
            "description": "Una web simple donde puedes poner el token de un bot de discord y se ejecutaría un gran bot con amplias funciones",
            "tags": ["Python", "Flask", "Game Logic"],
            "link": "https://botrun-bthr.onrender.com",
            "type": "live",
            "category": "web"
        },
        {
            "id": "unity",
            "title": "Unity Game Development",
            "description": "Desarrollo de videojuegos 3D con Unity, física avanzada y sistemas de gameplay complejos.",
            "tags": ["Unity", "C#", "3D"],
            "type": "development",
            "category": "games"
        },
        {
            "id": "roblox",
            "title": "Roblox Experiences",
            "description": "Creación de experiencias multiplayer en Roblox Studio con Lua scripting avanzado.",
            "tags": ["Roblox Studio", "Lua", "Multiplayer"],
            "type": "private",
            "category": "games"
        },
        {
            "id": "python-tools",
            "title": "Herramientas Python",
            "description": "Scripts de automatización, APIs y herramientas de productividad desarrolladas en Python.",
            "tags": ["Python", "Automation", "APIs"],
            "type": "internal",
            "category": "python"
        }
    ]
}

# API Routes
@app.route('/api/profile')
def get_profile():
    return jsonify(portfolio_data["profile"])

@app.route('/api/skills')
def get_skills():
    return jsonify(portfolio_data["skills"])

@app.route('/api/projects')
def get_projects():
    return jsonify(portfolio_data["projects"])

@app.route('/api/skills/<skill_type>')
def get_skill_details(skill_type):
    if skill_type in portfolio_data["skills"]:
        return jsonify(portfolio_data["skills"][skill_type])
    return jsonify({"error": "Skill not found"}), 404

# Serve static files
@app.route('/')
def serve_frontend():
    return send_file('static/index.html')

@app.route('/<path:path>')
def serve_static_files(path):
    if os.path.exists(f'static/{path}'):
        return send_from_directory('static', path)
    return send_file('static/index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)