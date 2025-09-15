
import os
from flask import Flask, render_template
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__, static_folder="static", template_folder="templates")

PROFILE = {
    "name": "Martin Alejandro Rivera Rios",
    "title": "Ingeniero de Desarrollo / Full‑Stack",
    "summary": "Ingeniero de Sistemas con experiencia en soluciones eficientes y escalables. Stack: Python (Flask/FastAPI), .NET, Angular, TypeScript, Bootstrap, MySQL y PostgreSQL. APIs REST, microservicios, AWS y metodologías ágiles.",
    "location": "Bogotá, Colombia",
    "email": "martin-rivera2001@hotmail.com",
    "phone": "+57 314 875 6463",
    "links": {"LinkedIn": "https://www.linkedin.com/in/martin-rivera-0a0318265"}
}

TECH = [
    {"name":"Python","logo":"python.svg","xp":"3+ años","desc":"Automatización, ETL, APIs (Flask/FastAPI)."},
    {"name":"Flask","logo":"flask.svg","xp":"3+ años","desc":"Apps monolíticas, blueprints, Jinja, deploy en IIS/NGINX."},
    {"name":".NET","logo":"dotnet.svg","xp":"2+ años","desc":"Servicios REST, procesos batch, logging y DI."},
    {"name":"Angular","logo":"angular.svg","xp":"2 años","desc":"SPAs, módulos, RxJS, formularios reactivos."},
    {"name":"TypeScript","logo":"typescript.svg","xp":"2 años","desc":"Tipado estricto, tooling, DX."},
    {"name":"Bootstrap","logo":"bootstrap.svg","xp":"4 años","desc":"Sistemas de diseño, responsive, utilidades."},
    {"name":"MySQL","logo":"mysql.svg","xp":"4+ años","desc":"SQL avanzado, índices, vistas, optimización."},
    {"name":"PostgreSQL","logo":"postgresql.svg","xp":"2 años","desc":"Funciones, CTEs, JSONB, performance."},
    {"name":"AWS","logo":"aws.svg","xp":"1-2 años","desc":"EC2, S3, RDS, buenas prácticas de despliegue."},
]

EXPERIENCE = [
    {"period":"Ago 2023 – Presente","role":"Ingeniero de Desarrollo Profesional","company":"Carvajal Soluciones de Comunicación",
     "bullets":[
        "Soluciones full‑stack con .NET, Python (Flask) y Angular: del diseño a producción.",
        "APIs REST/RESTful con estándares de seguridad e integración con servicios internos/externos.",
        "Herramientas de trazabilidad web para métricas y auditoría de procesos críticos.",
        "Proyectos de facturación electrónica y comunicaciones físicas/digitales.",
        "Automatización con Engage One y documentación dinámica.",
        "Diseño con UML, casos de uso y documentación mantenible.",
        "Trabajo ágil con Git y SCRUM."
     ]},
    {"period":"Ago 2022 – Feb 2023","role":"Desarrollador de Software","company":"Profamilia",
     "bullets":[
        "Aplicaciones web con Java, PrimeFaces y RichFaces.",
        "Módulo web para historial clínico y consultas SQL optimizadas.",
        "Interfaces responsivas y UX fluida.",
        "Metodología SCRUM; POO para código modular."
     ]},
]

EDU = [
    {"school":"Universidad Libre","program":"Ingeniería de Sistemas","years":"2018 – 2025"},
    {"school":"UA de Querétaro","program":"Diplomatura en Inteligencia Artificial","years":"2025"},
]

CERTS = [
    {"name":"English for IT B1+","by":"Credly","url":"https://www.credly.com/badges/2bd092d8-0836-4e4b-9796-001e9dac7e04/linked_in_profile"},
    {"name":"Diseño de Sistemas a Gran Escala","by":"Udemy","url":"https://www.udemy.com/certificate/UC-4e359b2e-3465-45cf-82a7-0cc91e4cc4e4/"},
    {"name":"Master en Webs Full‑Stack","by":"Udemy","url":"https://www.udemy.com/certificate/UC-7f20f20b-dffb-4348-80d7-53eca4a7d86d/"},
    {"name":"Cloud Foundations","by":"AWS Academy","url":"https://www.credly.com/badges/93761be4-69e1-4b34-8a9d-c477eabbcfc1/print"}
]

@app.route("/")
def home():
    return render_template("index.html", profile=PROFILE, tech=TECH, experience=EXPERIENCE, education=EDU, certs=CERTS)

@app.route("/health")
def health(): return {"ok": True}

if __name__ == "__main__":
    app.run(host=os.getenv("HOST","127.0.0.1"), port=int(os.getenv("PORT","5000")), debug=os.getenv("FLASK_ENV")=="development")
