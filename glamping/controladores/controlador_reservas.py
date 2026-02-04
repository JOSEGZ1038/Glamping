from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/reservas")
def reservas():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM reservas')
    datas=cur.fetchall()
    cur.close()
    return render_template('reservas.html',datas=datas)
#********************MODIFICAR********************************

@app.route("/add_reservas",methods=['POST'])
def add_reservas():
    if request.method=='POST':
        idcliente=request.form['idcliente'].strip()
        idtrabajador=request.form['idtrabajador'].strip()
        idpaquete=request.form['idpaquete'].strip()
        fechareserva=request.form['fechareserva'].strip()
        fechaingreso=request.form['fechaingreso'].strip()
        fechasalida=request.form['fechasalida'].strip()
        idfactura=request.form['idfactura'].strip()
        if not idcliente or not idtrabajador or not idpaquete or not fechareserva or not fechaingreso or not fechasalida or not idfactura:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('reservas'))
        # Validación simple de fechas (puedes mejorarla según tus necesidades)
        if fechaingreso > fechasalida:
            flash('La fecha de ingreso no puede ser posterior a la fecha de salida.', 'error')
            return redirect(url_for('reservas'))
        cur=db.connection.cursor()
        try:
            # Validar existencia de claves foráneas
            cur.execute('SELECT COUNT(*) FROM cliente WHERE idcliente=%s', (idcliente,))
            if cur.fetchone()[0] == 0:
                flash('El cliente seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('reservas'))
            cur.execute('SELECT COUNT(*) FROM trabajador WHERE idtrabajador=%s', (idtrabajador,))
            if cur.fetchone()[0] == 0:
                flash('El trabajador seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('reservas'))
            cur.execute('SELECT COUNT(*) FROM paquete WHERE idpaquete=%s', (idpaquete,))
            if cur.fetchone()[0] == 0:
                flash('El paquete seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('reservas'))
            cur.execute('SELECT COUNT(*) FROM factura WHERE idfactura=%s', (idfactura,))
            if cur.fetchone()[0] == 0:
                flash('La factura seleccionada no existe.', 'error')
                cur.close()
                return redirect(url_for('reservas'))
            cur.execute('INSERT INTO reservas (idcliente, idtrabajador, idpaquete, fechareserva, fechaingreso, fechasalida, idfactura) VALUES (%s,%s,%s,%s,%s,%s,%s)',(idcliente, idtrabajador, idpaquete, fechareserva, fechaingreso, fechasalida, idfactura))
            db.connection.commit()
            flash('Reserva agregada correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar reserva: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('reservas'))


@app.route("/edit_reservas/<string:id>")
def edit_reservas(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM reservas WHERE idreserva=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_reservas.html',datas=data)


@app.route("/update_reservas/<string:id>",methods=['POST'])
def update_reservas(id):
    if request.method=='POST':
        idcliente=request.form['idcliente'].strip()
        idtrabajador=request.form['idtrabajador'].strip()
        idpaquete=request.form['idpaquete'].strip()
        fechareserva=request.form['fechareserva'].strip()
        fechaingreso=request.form['fechaingreso'].strip()
        fechasalida=request.form['fechasalida'].strip()
        idfactura=request.form['idfactura'].strip()
        if not idcliente or not idtrabajador or not idpaquete or not fechareserva or not fechaingreso or not fechasalida or not idfactura:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_reservas', id=id))
        if fechaingreso > fechasalida:
            flash('La fecha de ingreso no puede ser posterior a la fecha de salida.', 'error')
            return redirect(url_for('edit_reservas', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM cliente WHERE idcliente=%s', (idcliente,))
            if cur.fetchone()[0] == 0:
                flash('El cliente seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_reservas', id=id))
            cur.execute('SELECT COUNT(*) FROM trabajador WHERE idtrabajador=%s', (idtrabajador,))
            if cur.fetchone()[0] == 0:
                flash('El trabajador seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_reservas', id=id))
            cur.execute('SELECT COUNT(*) FROM paquete WHERE idpaquete=%s', (idpaquete,))
            if cur.fetchone()[0] == 0:
                flash('El paquete seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_reservas', id=id))
            cur.execute('SELECT COUNT(*) FROM factura WHERE idfactura=%s', (idfactura,))
            if cur.fetchone()[0] == 0:
                flash('La factura seleccionada no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_reservas', id=id))
            cur.execute('UPDATE reservas SET idcliente=%s, idtrabajador=%s, idpaquete=%s, fechareserva=%s, fechaingreso=%s, fechasalida=%s, idfactura=%s WHERE idreserva=%s',(idcliente, idtrabajador, idpaquete, fechareserva, fechaingreso, fechasalida, idfactura, id))
            db.connection.commit()
            flash('Reserva actualizada correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar reserva: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('reservas'))

@app.route("/delete_reservas/<string:id>")
def delete_reservas(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM reservas WHERE idreserva=%s', (id,))
        db.connection.commit()
        flash('Reserva eliminada correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar reserva: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('reservas'))