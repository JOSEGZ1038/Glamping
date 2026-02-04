from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/rolespermisos")
def rolespermisos():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM rolespermisos')
    datas=cur.fetchall()
    cur.close()
    return render_template('rolespermisos.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_rolespermisos",methods=['POST'])
def add_rolespermisos():
    if request.method=='POST':
        idRol=request.form['idRol'].strip()
        idPermiso=request.form['idPermiso'].strip()
        if not idRol or not idPermiso:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('rolespermisos'))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM roles WHERE idRol=%s', (idRol,))
            if cur.fetchone()[0] == 0:
                flash('El rol seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('rolespermisos'))
            cur.execute('SELECT COUNT(*) FROM permisos WHERE idPermiso=%s', (idPermiso,))
            if cur.fetchone()[0] == 0:
                flash('El permiso seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('rolespermisos'))
            cur.execute('INSERT INTO rolespermisos (idRol, idPermiso) VALUES (%s,%s)',(idRol, idPermiso))
            db.connection.commit()
            flash('Rol-permiso agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar rol-permiso: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('rolespermisos'))


@app.route("/edit_rolespermisos/<string:id>")
def edit_rolespermisos(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM rolespermisos WHERE idRolPermiso=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_rolespermisos.html',datas=data)


@app.route("/update_rolespermisos/<string:id>",methods=['POST'])
def update_rolespermisos(id):
    if request.method=='POST':
        idRol=request.form['idRol'].strip()
        idPermiso=request.form['idPermiso'].strip()
        if not idRol or not idPermiso:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_rolespermisos', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM roles WHERE idRol=%s', (idRol,))
            if cur.fetchone()[0] == 0:
                flash('El rol seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_rolespermisos', id=id))
            cur.execute('SELECT COUNT(*) FROM permisos WHERE idPermiso=%s', (idPermiso,))
            if cur.fetchone()[0] == 0:
                flash('El permiso seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_rolespermisos', id=id))
            cur.execute('UPDATE rolespermisos SET idRol=%s, idPermiso=%s WHERE idRolPermiso=%s',(idRol, idPermiso, id))
            db.connection.commit()
            flash('Rol-permiso actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar rol-permiso: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('rolespermisos'))

@app.route("/delete_rolespermisos/<string:id>")
def delete_rolespermisos(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM rolespermisos WHERE idRolPermiso=%s', (id,))
        db.connection.commit()
        flash('Rol-permiso eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar rol-permiso: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('rolespermisos'))