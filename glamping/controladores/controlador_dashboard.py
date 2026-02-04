from flask import render_template,request,redirect,url_for,flash,session
from app import app,db

@app.route("/")
def landing():
    return render_template('landing.html')

@app.route("/admin")
def dashboard():
    return render_template('index.html')

@app.route("/perfil")
def perfil():
    return render_template('index.html')

@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        correo = request.form.get('correo')
        contrasena = request.form.get('contrasena')
        
        # Aquí deberías validar las credenciales con la base de datos
        # Por ahora solo redirige al admin
        if correo and contrasena:
            session['user'] = correo
            flash('Inicio de sesión exitoso', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Credenciales inválidas', 'error')
    
    return render_template('login.html')

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('landing'))

@app.route("/index")
def index_page():
    return render_template('index.html')

@app.route("/registrarse", methods=['GET', 'POST'])
def registrarse():
    if request.method == 'POST':
        # Aquí deberías procesar el registro
        nombre = request.form.get('nombre')
        correo = request.form.get('correo')
        contrasena = request.form.get('contrasena')
        
        if nombre and correo and contrasena:
            flash('Registro exitoso. Por favor inicia sesión.', 'success')
            return redirect(url_for('login'))
        else:
            flash('Todos los campos son requeridos', 'error')
    
    return render_template('registrarse.html')

@app.route("/recuperar_contrasena", methods=['GET', 'POST'])
def recuperar_contrasena():
    if request.method == 'POST':
        correo = request.form.get('correo')
        
        if correo:
            flash('Se ha enviado un correo con instrucciones para recuperar tu contraseña', 'success')
            return redirect(url_for('login'))
        else:
            flash('Por favor ingresa tu correo electrónico', 'error')
    
    return render_template('recuperar_contrasena.html')

@app.route("/dashboard")
def dashboard_alias():
    return render_template('index.html')

@app.route("/tipoidentificacion")
def tipoidentificacion_alias():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM tipoidentificar')
    datas=cur.fetchall()
    cur.close()
    return render_template('tipo_identificar.html',datas=datas)

@app.route("/tipo_identificar")
def tipo_identificar_alias():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM tipoidentificar')
    datas=cur.fetchall()
    cur.close()
    return render_template('tipo_identificar.html',datas=datas)

@app.route("/edit_metodopago/<string:id>")
def edit_metodopago_alias(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM metododepago WHERE idmetododepago=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_metodopago.html',datas=data)