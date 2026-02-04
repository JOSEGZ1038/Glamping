
import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL


# =================== Cargar variables de entorno ===================
load_dotenv()

# =================== Configuración de la app ===================
app = Flask(__name__)

# Seguridad: usar variables de entorno para la clave secreta y credenciales
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'CAMBIA_ESTO_POR_SEGURIDAD')
app.config['MYSQL_HOST'] = os.environ.get('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER'] = os.environ.get('MYSQL_USER', 'root')
app.config['MYSQL_PASSWORD'] = os.environ.get('MYSQL_PASSWORD', '')
app.config['MYSQL_DB'] = os.environ.get('MYSQL_DB', 'dbglamping')

# =================== Conexión a la base de datos ===================
try:
    db = MySQL(app)
except Exception as e:
    print(f"Error al conectar con la base de datos: {e}")
    db = None

# =================== Importación de controladores ===================
from controladores.controlador_tipoidentificar import *
from controladores.controlador_cargo import *
from controladores.controlador_persona import *
from controladores.controlador_cliente import *
from controladores.controlador_trabajador import *
from controladores.controlador_tipohabitacion import *
from controladores.controlador_habitaciones import *
from controladores.controlador_paquete import *
from controladores.controlador_producto import *
from controladores.controlador_paquetehabitaciones import *
from controladores.controlador_productopaquete import *
from controladores.controlador_tipodepago import *
from controladores.controlador_factura import *
from controladores.controlador_reservas import *
from controladores.controlador_usuarios import *
from controladores.controlador_roles import *
from controladores.controlador_permisos import *
from controladores.controlador_rolespermisos import *
from controladores.controlador_servicio import *
from controladores.controlador_metodopago import *
from controladores.controlador_hospedaje import *
from controladores.controlador_dashboard import *

# =================== Ejecución de la app ===================
if __name__ == '__main__':
    app.run(debug=True, port=5000)

