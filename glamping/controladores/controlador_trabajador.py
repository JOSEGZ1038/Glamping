from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/trabajador")
def trabajador():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM trabajador')
    datas=cur.fetchall()
    cur.close()
    return render_template('trabajador.html',datas=datas)
#********************MODIFICAR********************************

@app.route("/add_trabajador",methods=['POST'])
def add_trabajador():
    if request.method=='POST':
        idpersona=request.form['idpersona'].strip()
        idcargo=request.form['idcargo'].strip()
        estado=request.form['estado'].strip()
        if not idpersona or not idcargo or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('trabajador'))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM persona WHERE idpersona=%s', (idpersona,))
            if cur.fetchone()[0] == 0:
                flash('La persona seleccionada no existe.', 'error')
                cur.close()
                return redirect(url_for('trabajador'))
            cur.execute('SELECT COUNT(*) FROM cargo WHERE idcargo=%s', (idcargo,))
            if cur.fetchone()[0] == 0:
                flash('El cargo seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('trabajador'))
            cur.execute('INSERT INTO trabajador (idpersona, idcargo, estado) VALUES (%s,%s,%s)',(idpersona, idcargo, estado))
            db.connection.commit()
            flash('Trabajador agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar trabajador: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('trabajador'))


@app.route("/edit_trabajador/<string:id>")
def edit_trabajador(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM trabajador WHERE idtrabajador=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_trabajador.html',datas=data)


@app.route("/update_trabajador/<string:id>",methods=['POST'])
def update_trabajador(id):
    if request.method=='POST':
        idpersona=request.form['idpersona'].strip()
        idcargo=request.form['idcargo'].strip()
        estado=request.form['estado'].strip()
        if not idpersona or not idcargo or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_trabajador', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM persona WHERE idpersona=%s', (idpersona,))
            if cur.fetchone()[0] == 0:
                flash('La persona seleccionada no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_trabajador', id=id))
            cur.execute('SELECT COUNT(*) FROM cargo WHERE idcargo=%s', (idcargo,))
            if cur.fetchone()[0] == 0:
                flash('El cargo seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_trabajador', id=id))
            cur.execute('UPDATE trabajador SET idpersona=%s, idcargo=%s, estado=%s WHERE idtrabajador=%s',(idpersona, idcargo, estado, id))
            db.connection.commit()
            flash('Trabajador actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar trabajador: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('trabajador'))

@app.route("/delete_trabajador/<string:id>")
def delete_trabajador(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM trabajador WHERE idtrabajador=%s', (id,))
        db.connection.commit()
        flash('Trabajador eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar trabajador: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('trabajador'))