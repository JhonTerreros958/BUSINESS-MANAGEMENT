# ======================================================
# IMPORTACIONES
# ======================================================
from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ======================================================
# CORS (permitir frontend)
# ======================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ======================================================
# MODELOS
# ======================================================
class RegisterData(BaseModel):
    nombre: str
    correo: str
    contrasena: str
    rol: str

class LoginData(BaseModel):
    correo: str
    contrasena: str
    rol: str

# ======================================================
# CONEXIÓN MYSQL
# ======================================================
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="proyecto_db"
    )

# ======================================================
# REGISTRO
# ======================================================
@app.post("/register")
def register(data: RegisterData):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO usuarios(nombre, correo, contrasena, rol)
        VALUES (%s,%s,%s,%s)
    """, (data.nombre, data.correo, data.contrasena, data.rol))

    conn.commit()
    cursor.close()
    conn.close()

    return {"status": "ok"}

# ======================================================
# LOGIN
# ======================================================
@app.post("/login")
def login(data: LoginData):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT * FROM usuarios
        WHERE correo=%s AND contrasena=%s AND rol=%s
    """, (data.correo, data.contrasena, data.rol))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return {"status": "ok", "usuario": user} if user else {"status": "error"}

# ======================================================
# KPIs DASHBOARD
# ======================================================

# Total usuarios
@app.get("/dashboard/kpi/usuarios")
def kpi_usuarios():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM usuarios")
    total = cur.fetchone()[0]
    return {"total": total}

# Usuarios por rol
@app.get("/dashboard/kpi/roles")
def kpi_roles():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT rol, COUNT(*) FROM usuarios GROUP BY rol")
    return cur.fetchall()

# ======================================================
# VENTAS SIMULADAS
# ======================================================
@app.get("/dashboard/ventas")
def ventas():

    return {
        "labels": ["Ene","Feb","Mar","Abr","May"],
        "values": [1200,1900,3000,2500,4000]
    }

# ======================================================
# CRECIMIENTO %
# ======================================================
@app.get("/dashboard/crecimiento")
def crecimiento():

    ventas = [1200,1900,3000,2500,4000]
    result = []

    for i in range(1,len(ventas)):
        pct = ((ventas[i]-ventas[i-1]) / ventas[i-1]) * 100
        result.append(round(pct,2))

    return {
        "labels": ["Feb","Mar","Abr","May"],
        "values": result
    }

# ======================================================
# PREDICCIÓN
# ======================================================
@app.get("/dashboard/prediccion")
def prediccion():

    ventas = [1200,1900,3000,2500,4000]
    meses = ["Ene","Feb","Mar","Abr","May"]

    crecimiento = []
    for i in range(1,len(ventas)):
        crecimiento.append(ventas[i]-ventas[i-1])

    prom = sum(crecimiento)/len(crecimiento)

    pred = ventas.copy()

    for i in range(3):
        pred.append(round(pred[-1]+prom))

    meses += ["Jun","Jul","Ago"]

    return {
        "labels": meses,
        "reales": ventas,
        "prediccion": pred
    }