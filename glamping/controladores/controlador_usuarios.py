from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/usuarios")
def usuarios():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM usuarios')
    datas=cur.fetchall()
    cur.close()
    return render_template('usuarios.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_usuarios",methods=['POST'])
def add_usuarios():
    if request.method=='POST':
        idPersona=request.form['idPersona'].strip()
        usuario=request.form['usuario'].strip()
        contrasena=request.form['contrasena'].strip()
        estado=request.form['estado'].strip()
        if not idPersona or not usuario or not contrasena or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('usuarios'))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM persona WHERE idpersona=%s', (idPersona,))
            if cur.fetchone()[0] == 0:
                flash('La persona seleccionada no existe.', 'error')
                cur.close()
                return redirect(url_for('usuarios'))
            cur.execute('INSERT INTO usuarios (idPersona, usuario, contrasena, estado) VALUES (%s,%s,%s,%s)',(idPersona, usuario, contrasena, estado))
            db.connection.commit()
            flash('Usuario agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar usuario: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('usuarios'))


@app.route("/edit_usuarios/<string:id>")
def edit_usuarios(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM usuarios WHERE idUsuario=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_usuarios.html',datas=data)


@app.route("/update_usuarios/<string:id>",methods=['POST'])
def update_usuarios(id):
    if request.method=='POST':
        idPersona=request.form['idPersona'].strip()
        usuario=request.form['usuario'].strip()
        contrasena=request.form['contrasena'].strip()
        estado=request.form['estado'].strip()
        if not idPersona or not usuario or not contrasena or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_usuarios', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM persona WHERE idpersona=%s', (idPersona,))
            if cur.fetchone()[0] == 0:
                flash('La persona seleccionada no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_usuarios', id=id))
            cur.execute('UPDATE usuarios SET idPersona=%s, usuario=%s, contrasena=%s, estado=%s WHERE idUsuario=%s',(idPersona, usuario, contrasena, estado, id))
            db.connection.commit()
            flash('Usuario actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar usuario: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('usuarios'))

@app.route("/delete_usuarios/<string:id>")
def delete_usuarios(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM usuarios WHERE idUsuario=%s', (id,))
        db.connection.commit()
        flash('Usuario eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar usuario: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('usuarios'))