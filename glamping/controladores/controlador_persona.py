from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/persona")
def persona():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM persona')
    datas=cur.fetchall()
    cur.close()
    return render_template('persona.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_persona",methods=['POST'])
def add_persona():
    if request.method=='POST':
        nombre=request.form['nombre'].strip()
        apellido=request.form['apellido'].strip()
        direccion=request.form['direccion'].strip()
        telefono=request.form['telefono'].strip()
        email=request.form['email'].strip()
        idtipoidentificacion=request.form['idtipoidentificacion'].strip()
        cedula=request.form['cedula'].strip()
        if not nombre or not apellido or not direccion or not telefono or not email or not idtipoidentificacion or not cedula:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('persona'))
        if not telefono.isdigit():
            flash('El teléfono debe ser numérico.', 'error')
            return redirect(url_for('persona'))
        if '@' not in email or '.' not in email:
            flash('El correo electrónico no es válido.', 'error')
            return redirect(url_for('persona'))
        cur=db.connection.cursor()
        try:
            cur.execute('INSERT INTO persona (nombre, apellido, direccion, telefono, email, idtipoidentificacion, cedula) VALUES (%s,%s,%s,%s,%s,%s,%s)',(nombre, apellido, direccion, telefono, email, idtipoidentificacion, cedula))
            db.connection.commit()
            flash('Persona agregada correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar persona: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('persona'))


@app.route("/edit_persona/<string:id>")
def edit_persona(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM persona WHERE idpersona=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_persona.html',datas=data)


@app.route("/update_persona/<string:id>",methods=['POST'])
def update_persona(id):
    if request.method=='POST':
        nombre=request.form['nombre'].strip()
        apellido=request.form['apellido'].strip()
        direccion=request.form['direccion'].strip()
        telefono=request.form['telefono'].strip()
        email=request.form['email'].strip()
        idtipoidentificacion=request.form['idtipoidentificacion'].strip()
        cedula=request.form['cedula'].strip()
        if not nombre or not apellido or not direccion or not telefono or not email or not idtipoidentificacion or not cedula:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_persona', id=id))
        if not telefono.isdigit():
            flash('El teléfono debe ser numérico.', 'error')
            return redirect(url_for('edit_persona', id=id))
        if '@' not in email or '.' not in email:
            flash('El correo electrónico no es válido.', 'error')
            return redirect(url_for('edit_persona', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('UPDATE persona SET nombre=%s, apellido=%s, direccion=%s, telefono=%s, email=%s, idtipoidentificacion=%s, cedula=%s WHERE idpersona=%s',(nombre, apellido, direccion, telefono, email, idtipoidentificacion, cedula, id))
            db.connection.commit()
            flash('Persona actualizada correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar persona: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('persona'))

@app.route("/delete_persona/<string:id>")
def delete_persona(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM persona WHERE idpersona=%s', (id,))
        db.connection.commit()
        flash('Persona eliminada correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar persona: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    db.connection.commit()
    return redirect(url_for('persona'))