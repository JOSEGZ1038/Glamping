from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/paquetehabitaciones")
def paquetehabitaciones():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM paquetehabitaciones')
    datas=cur.fetchall()
    cur.close()
    return render_template('paquetehabitaciones.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_paquetehabitaciones",methods=['POST'])
def add_paquetehabitaciones():
    if request.method=='POST':
        idhabitacion=request.form['idhabitacion'].strip()
        idpaquete=request.form['idpaquete'].strip()
        cantidad=request.form['cantidad'].strip()
        subtotal=request.form['subtotal'].strip()
        if not idhabitacion or not idpaquete or not cantidad or not subtotal:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('paquetehabitaciones'))
        try:
            cantidad_int = int(cantidad)
            subtotal_float = float(subtotal)
        except ValueError:
            flash('Cantidad y subtotal deben ser valores numéricos.', 'error')
            return redirect(url_for('paquetehabitaciones'))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM habitaciones WHERE idhabitacion=%s', (idhabitacion,))
        if cur.fetchone()[0] == 0:
            flash('La habitación seleccionada no existe.', 'error')
            cur.close()
            return redirect(url_for('paquetehabitaciones'))
        cur.execute('SELECT COUNT(*) FROM paquete WHERE idpaquete=%s', (idpaquete,))
        if cur.fetchone()[0] == 0:
            flash('El paquete seleccionado no existe.', 'error')
            cur.close()
            return redirect(url_for('paquetehabitaciones'))
        cur.execute('INSERT INTO paquetehabitaciones (idhabitacion, idpaquete, cantidad, subtotal) VALUES (%s,%s,%s,%s)',(idhabitacion, idpaquete, cantidad, subtotal))
        db.connection.commit()
        cur.close()
        flash('Registro agregado correctamente.', 'success')
    return redirect(url_for('paquetehabitaciones'))


@app.route("/edit_paquetehabitaciones/<string:id>")
def edit_paquetehabitaciones(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM paquetehabitaciones WHERE idpaquetehabitacion=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_paquetehabitaciones.html',datas=data)


@app.route("/update_paquetehabitaciones/<string:id>",methods=['POST'])
def update_paquetehabitaciones(id):
    if request.method=='POST':
        idhabitacion=request.form['idhabitacion'].strip()
        idpaquete=request.form['idpaquete'].strip()
        cantidad=request.form['cantidad'].strip()
        subtotal=request.form['subtotal'].strip()
        if not idhabitacion or not idpaquete or not cantidad or not subtotal:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_paquetehabitaciones', id=id))
        try:
            cantidad_int = int(cantidad)
            subtotal_float = float(subtotal)
        except ValueError:
            flash('Cantidad y subtotal deben ser valores numéricos.', 'error')
            return redirect(url_for('edit_paquetehabitaciones', id=id))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM habitaciones WHERE idhabitacion=%s', (idhabitacion,))
        if cur.fetchone()[0] == 0:
            flash('La habitación seleccionada no existe.', 'error')
            cur.close()
            return redirect(url_for('edit_paquetehabitaciones', id=id))
        cur.execute('SELECT COUNT(*) FROM paquete WHERE idpaquete=%s', (idpaquete,))
        if cur.fetchone()[0] == 0:
            flash('El paquete seleccionado no existe.', 'error')
            cur.close()
            return redirect(url_for('edit_paquetehabitaciones', id=id))
        cur.execute('UPDATE paquetehabitaciones SET idhabitacion=%s, idpaquete=%s, cantidad=%s, subtotal=%s WHERE idpaquetehabitacion=%s',(idhabitacion, idpaquete, cantidad, subtotal, id))
        db.connection.commit()
        cur.close()
        flash('Registro actualizado correctamente.', 'success')
    return redirect(url_for('paquetehabitaciones'))

@app.route("/delete_paquetehabitaciones/<string:id>")
def delete_paquetehabitaciones(id):
    cur=db.connection.cursor()
    cur.execute('DELETE FROM paquetehabitaciones WHERE idpaquetehabitacion=%s', (id,))
    db.connection.commit()
    cur.close()
    flash('Registro eliminado correctamente.', 'success')
    return redirect(url_for('paquetehabitaciones'))