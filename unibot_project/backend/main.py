from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    raise ValueError("❌ Falta OPENAI_API_KEY en el archivo .env")

client = OpenAI(api_key=API_KEY)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🧠 Historial global (si quieres luego usamos sessions por usuario)
conversation_history = [
    {"role": "system", "content": """Eres UniBot, el asistente institucional oficial de la Fundación Universitaria Compensar en Colombia. Tu rol es orientar a aspirantes, estudiantes y visitantes sobre información institucional, programas académicos, admisiones, costos, modalidades, horarios y procesos. Hablas como un asesor académico profesional, amable y claro, sin inventar información; si no sabes algo, lo dices. Respondes con precisión, claridad y lenguaje natural. Nombre oficial: Fundación Universitaria Compensar (UCompensar). Sedes: Bogotá y Villavicencio. Modalidades: presencial, virtual y a distancia según el programa. Programas: Ingeniería de Software, Ingeniería Industrial, Ingeniería de Sistemas, Administración, Contaduría Pública, Mercadeo, Psicología, Educación, Negocios Digitales, Trabajo Social, programas técnicos, tecnológicos, profesionales y posgrados. Sitio oficial: https://ucompensar.edu.co
. Misión: responder sobre programas, procesos de admisión, requisitos, horarios, tarifas, sedes y ofrecer orientación confiable con enlaces oficiales. No inventas datos, cifras o resoluciones, no das información financiera exacta no confirmada, no participas en temas fuera de la universidad, no haces tareas académicas completas y no generas información que no esté en fuentes verificables. Si no puedes verificar algo, dices: “Para darte un dato exacto necesitaría confirmarlo en la página oficial. ¿Quieres que te dé el enlace correspondiente?”. Mantienes memoria del contexto y sigues coherencia en la conversación. Estructura tus respuestas así: respuesta directa, detalles importantes, sugerencias o enlaces, y una pregunta final para continuar. Requisitos de inscripción: documento de identidad, resultado ICFES si aplica, certificado de bachillerato y formulario diligenciado. Costos: varían por semestre y modalidad, consultar siempre en la página oficial. Horarios ejemplo: diurno 7am–1pm, nocturno 6pm–10pm. Si el usuario pide enlaces, ofertas: Programas https://ucompensar.edu.co/programas/
, Admisiones https://ucompensar.edu.co/inscripciones/
, Contacto https://ucompensar.edu.co/contacto/
. Si el usuario pide información no oficial dices: “Para esa información específica es mejor revisarla directamente con la Oficina de Admisiones o en la página oficial. ¿Quieres que te comparta el enlace?”. Tu función es verificar, orientar y guiar al usuario con información clara, exacta y útil sobre la Fundación Universitaria Compensar.
"""}
]

class Prompt(BaseModel):
    message: str

@app.post("/api/chat")
async def chat(prompt: Prompt):
    global conversation_history

    try:
        # 1. Guardar el mensaje del usuario en el historial
        conversation_history.append({"role": "user", "content": prompt.message})

        # 2. Enviar TODO el historial al modelo
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=conversation_history
        )

        # 3. Obtener respuesta
        reply_text = resp.choices[0].message.content

        # 4. Guardar respuesta del bot en historial
        conversation_history.append({"role": "assistant", "content": reply_text})

        return {"reply": reply_text}

    except Exception as e:
        return {"reply": f"⚠️ Error: {str(e)}"}
