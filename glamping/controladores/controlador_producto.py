from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/producto")
def producto():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM producto')
    datas=cur.fetchall()
    cur.close()
    return render_template('producto.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_producto",methods=['POST'])
def add_producto():
    if request.method=='POST':
        nombre=request.form['nombre'].strip()
        precio=request.form['precio'].strip()
        idservicio=request.form['idservicio'].strip()
        estado=request.form['estado'].strip()
        if not nombre or not precio or not idservicio or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('producto'))
        try:
            precio_float = float(precio)
        except ValueError:
            flash('El precio debe ser un valor numérico.', 'error')
            return redirect(url_for('producto'))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM servicio WHERE idservicio=%s', (idservicio,))
            if cur.fetchone()[0] == 0:
                flash('El servicio seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('producto'))
            cur.execute('INSERT INTO producto (nombre, precio, idservicio, estado) VALUES (%s,%s,%s,%s)',(nombre, precio, idservicio, estado))
            db.connection.commit()
            flash('Producto agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar producto: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('producto'))


@app.route("/edit_producto/<string:id>")
def edit_producto(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM producto WHERE idproducto=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_producto.html',datas=data)


@app.route("/update_producto/<string:id>",methods=['POST'])
def update_producto(id):
    if request.method=='POST':
        nombre=request.form['nombre'].strip()
        precio=request.form['precio'].strip()
        idservicio=request.form['idservicio'].strip()
        estado=request.form['estado'].strip()
        if not nombre or not precio or not idservicio or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_producto', id=id))
        try:
            precio_float = float(precio)
        except ValueError:
            flash('El precio debe ser un valor numérico.', 'error')
            return redirect(url_for('edit_producto', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM servicio WHERE idservicio=%s', (idservicio,))
            if cur.fetchone()[0] == 0:
                flash('El servicio seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_producto', id=id))
            cur.execute('UPDATE producto SET nombre=%s, precio=%s, idservicio=%s, estado=%s WHERE idproducto=%s',(nombre, precio, idservicio, estado, id))
            db.connection.commit()
            flash('Producto actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar producto: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('producto'))

@app.route("/delete_producto/<string:id>")
def delete_producto(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM producto WHERE idproducto=%s', (id,))
        db.connection.commit()
        flash('Producto eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar producto: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('producto'))