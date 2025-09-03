#!/usr/bin/env python3
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='static', static_url_path='')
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
                    "name": "BotRun - Discord Bot Platform",
                    "url": "https://botrun-bthr.onrender.com",
                    "description": "Plataforma para ejecutar bots de Discord con token personalizado"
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
        },
        "editing": {
            "title": "Edición de Video",
            "years": "3+",
            "description": "Creación de contenido audiovisual profesional",
            "details": [
                "Edición de video con software profesional y efectos avanzados",
                "Post-producción y corrección de color para contenido digital",
                "Creación de trailers y contenido promocional para videojuegos",
                "Montaje y sincronización de audio para proyectos multimedia"
            ]
        }
    },
    "projects": [
        {
            "id": "clickrush",
            "title": "ClickRush Game",
            "description": "Juego web interactivo tipo clicker con mecánicas adictivas y sistema de progresión dinámico.",
            "tags": ["JavaScript", "HTML5 Canvas", "Game Design"],
            "link": "https://clickrush.onrender.com",
            "type": "live",
            "category": "web"
        },
        {
            "id": "botrun",
            "title": "BotRun - Discord Bot Platform",
            "description": "Plataforma web donde puedes introducir tu token de Discord y ejecutar un bot completo y programado con múltiples funcionalidades.",
            "tags": ["Python", "Flask", "Discord API"],
            "link": "https://botrun-bthr.onrender.com",
            "type": "live",
            "category": "web"
        }
    ],
    "achievements": [
        {
            "id": "game_dev",
            "title": "2+ Años en Desarrollo de Videojuegos",
            "description": "Especialización en Unity 3D y Roblox Studio, creando experiencias inmersivas con física avanzada y mecánicas innovadoras.",
            "icon": "🎮",
            "highlight": "Unity & Roblox Studio",
            "skills": ["C# Scripting", "Lua Programming", "Game Physics", "Multiplayer Systems"]
        },
        {
            "id": "web_expertise",
            "title": "5+ Años en Desarrollo Web",
            "description": "Full-stack developer con experiencia comprobada en tecnologías modernas y arquitecturas escalables.",
            "icon": "💻",
            "highlight": "Full-Stack Development",
            "skills": ["React & Node.js", "Python Flask", "Bases de Datos", "APIs RESTful"]
        },
        {
            "id": "python_mastery",
            "title": "4+ Años con Python",
            "description": "Dominio completo del ecosistema Python, desde automatización hasta desarrollo de APIs robustas.",
            "icon": "🐍",
            "highlight": "Automation & Backend",
            "skills": ["Flask & FastAPI", "Web Scraping", "Automation Scripts", "Data Analysis"]
        },
        {
            "id": "video_editing",
            "title": "3+ Años en Edición",
            "description": "Creación de contenido audiovisual profesional, desde trailers de videojuegos hasta contenido promocional.",
            "icon": "🎬",
            "highlight": "Content Creation",
            "skills": ["Post-Producción", "Corrección de Color", "Motion Graphics", "Audio Sync"]
        }
    ]
}

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/profile')
def get_profile():
    return jsonify(portfolio_data["profile"])

@app.route('/api/skills')
def get_skills():
    return jsonify(portfolio_data["skills"])

@app.route('/api/projects')
def get_projects():
    return jsonify(portfolio_data["projects"])

@app.route('/api/achievements')
def get_achievements():
    return jsonify(portfolio_data["achievements"])

@app.route('/api/skills/<skill_type>')
def get_skill_details(skill_type):
    if skill_type in portfolio_data["skills"]:
        return jsonify(portfolio_data["skills"][skill_type])
    return jsonify({"error": "Skill not found"}), 404

if __name__ == '__main__':
    print("Starting Flask server...")
    app.run(host='0.0.0.0', port=5000, debug=True)