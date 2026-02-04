from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/productopaquete")
def productopaquete():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM productopaquete')
    datas=cur.fetchall()
    cur.close()
    return render_template('productopaquete.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_productopaquete",methods=['POST'])
def add_productopaquete():
    if request.method=='POST':
        idpaquete=request.form['idpaquete'].strip()
        idproducto=request.form['idproducto'].strip()
        cantidad=request.form['cantidad'].strip()
        subtotal=request.form['subtotal'].strip()
        if not idpaquete or not idproducto or not cantidad or not subtotal:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('productopaquete'))
        try:
            cantidad_int = int(cantidad)
            subtotal_float = float(subtotal)
        except ValueError:
            flash('Cantidad y subtotal deben ser valores numéricos.', 'error')
            return redirect(url_for('productopaquete'))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM paquete WHERE idpaquete=%s', (idpaquete,))
            if cur.fetchone()[0] == 0:
                flash('El paquete seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('productopaquete'))
            cur.execute('SELECT COUNT(*) FROM producto WHERE idproducto=%s', (idproducto,))
            if cur.fetchone()[0] == 0:
                flash('El producto seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('productopaquete'))
            cur.execute('INSERT INTO productopaquete (idpaquete, idproducto, cantidad, subtotal) VALUES (%s,%s,%s,%s)',(idpaquete, idproducto, cantidad, subtotal))
            db.connection.commit()
            flash('Producto-paquete agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar producto-paquete: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('productopaquete'))


@app.route("/edit_productopaquete/<string:id>")
def edit_productopaquete(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM productopaquete WHERE idproductopaquete=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_productopaquete.html',datas=data)


@app.route("/update_productopaquete/<string:id>",methods=['POST'])
def update_productopaquete(id):
    if request.method=='POST':
        idpaquete=request.form['idpaquete'].strip()
        idproducto=request.form['idproducto'].strip()
        cantidad=request.form['cantidad'].strip()
        subtotal=request.form['subtotal'].strip()
        if not idpaquete or not idproducto or not cantidad or not subtotal:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_productopaquete', id=id))
        try:
            cantidad_int = int(cantidad)
            subtotal_float = float(subtotal)
        except ValueError:
            flash('Cantidad y subtotal deben ser valores numéricos.', 'error')
            return redirect(url_for('edit_productopaquete', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM paquete WHERE idpaquete=%s', (idpaquete,))
            if cur.fetchone()[0] == 0:
                flash('El paquete seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_productopaquete', id=id))
            cur.execute('SELECT COUNT(*) FROM producto WHERE idproducto=%s', (idproducto,))
            if cur.fetchone()[0] == 0:
                flash('El producto seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_productopaquete', id=id))
            cur.execute('UPDATE productopaquete SET idpaquete=%s, idproducto=%s, cantidad=%s, subtotal=%s WHERE idproductopaquete=%s',(idpaquete, idproducto, cantidad, subtotal, id))
            db.connection.commit()
            flash('Producto-paquete actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar producto-paquete: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('productopaquete'))

@app.route("/delete_productopaquete/<string:id>")
def delete_productopaquete(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM productopaquete WHERE idproductopaquete=%s', (id,))
        db.connection.commit()
        flash('Producto-paquete eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar producto-paquete: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('productopaquete'))