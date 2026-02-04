from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/tipohabitacion")
def tipohabitacion():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM tipohabitacion')
    datas=cur.fetchall()
    cur.close()
    return render_template('tipohabitacion.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_tipohabitacion",methods=['POST'])
def add_tipohabitacion():
    if request.method=='POST':
        nombre=request.form['nombre'].strip()
        precio=request.form['precio'].strip()
        imagen=request.form['imagen'].strip()
        estado=request.form['estado'].strip()
        if not nombre or not precio or not imagen or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('tipohabitacion'))
        try:
            precio_float = float(precio)
        except ValueError:
            flash('El precio debe ser un valor numérico.', 'error')
            return redirect(url_for('tipohabitacion'))
        cur=db.connection.cursor()
        try:
            cur.execute('INSERT INTO tipohabitacion (nombre, precio, imagen, estado) VALUES (%s,%s,%s,%s)',(nombre, precio, imagen, estado))
            db.connection.commit()
            flash('Tipo de habitación agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar tipo de habitación: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('tipohabitacion'))


@app.route("/edit_tipohabitacion/<string:id>")
def edit_tipohabitacion(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM tipohabitacion WHERE idtipohabitacion=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_tipohabitacion.html',datas=data)


@app.route("/update_tipohabitacion/<string:id>",methods=['POST'])
def update_tipohabitacion(id):
    if request.method=='POST':
        nombre=request.form['nombre'].strip()
        precio=request.form['precio'].strip()
        imagen=request.form['imagen'].strip()
        estado=request.form['estado'].strip()
        if not nombre or not precio or not imagen or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_tipohabitacion', id=id))
        try:
            precio_float = float(precio)
        except ValueError:
            flash('El precio debe ser un valor numérico.', 'error')
            return redirect(url_for('edit_tipohabitacion', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('UPDATE tipohabitacion SET nombre=%s, precio=%s, imagen=%s, estado=%s WHERE idtipohabitacion=%s',(nombre, precio, imagen, estado, id))
            db.connection.commit()
            flash('Tipo de habitación actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar tipo de habitación: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('tipohabitacion'))

@app.route("/delete_tipohabitacion/<string:id>")
def delete_tipohabitacion(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM tipohabitacion WHERE idtipohabitacion=%s', (id,))
        db.connection.commit()
        flash('Tipo de habitación eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar tipo de habitación: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('tipohabitacion'))