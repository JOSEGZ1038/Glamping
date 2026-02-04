from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/roles")
def roles():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM roles')
    datas=cur.fetchall()
    cur.close()
    return render_template('roles.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_roles",methods=['POST'])
def add_roles():
    if request.method=='POST':
        nombreRol=request.form['nombreRol'].strip()
        estado=request.form['estado'].strip()
        idUsuario=request.form['idUsuario'].strip()
        if not nombreRol or not estado or not idUsuario:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('roles'))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM usuarios WHERE idUsuario=%s', (idUsuario,))
            if cur.fetchone()[0] == 0:
                flash('El usuario seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('roles'))
            cur.execute('INSERT INTO roles (nombreRol, estado, idUsuario) VALUES (%s,%s,%s)',(nombreRol, estado, idUsuario))
            db.connection.commit()
            flash('Rol agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar rol: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('roles'))


@app.route("/edit_roles/<string:id>")
def edit_roles(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM roles WHERE idRol=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_roles.html',datas=data)


@app.route("/update_roles/<string:id>",methods=['POST'])
def update_roles(id):
    if request.method=='POST':
        nombreRol=request.form['nombreRol'].strip()
        estado=request.form['estado'].strip()
        idUsuario=request.form['idUsuario'].strip()
        if not nombreRol or not estado or not idUsuario:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_roles', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM usuarios WHERE idUsuario=%s', (idUsuario,))
            if cur.fetchone()[0] == 0:
                flash('El usuario seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_roles', id=id))
            cur.execute('UPDATE roles SET nombreRol=%s, estado=%s, idUsuario=%s WHERE idRol=%s',(nombreRol, estado, idUsuario, id))
            db.connection.commit()
            flash('Rol actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar rol: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('roles'))

@app.route("/delete_roles/<string:id>")
def delete_roles(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM roles WHERE idRol=%s', (id,))
        db.connection.commit()
        flash('Rol eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar rol: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('roles'))