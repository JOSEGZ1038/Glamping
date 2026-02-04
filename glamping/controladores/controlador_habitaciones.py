from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/habitaciones")
def habitaciones():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM habitaciones')
    datas=cur.fetchall()
    cur.close()
    return render_template('habitaciones.html',datas=datas)
#********************MODIFICAR********************************

@app.route("/add_habitaciones",methods=['POST'])
def add_habitaciones():
    if request.method=='POST':
        numero=request.form['numero'].strip()
        idtipohabitacion=request.form['idtipohabitacion'].strip()
        estado=request.form['estado'].strip()
        if not numero or not idtipohabitacion or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('habitaciones'))
        if estado not in ['Disponible', 'Ocupada', 'Mantenimiento']:
            flash('Estado no válido.', 'error')
            return redirect(url_for('habitaciones'))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM tipohabitacion WHERE idtipohabitacion=%s', (idtipohabitacion,))
        if cur.fetchone()[0] == 0:
            flash('El tipo de habitación seleccionado no existe.', 'error')
            cur.close()
            return redirect(url_for('habitaciones'))
        cur.execute('INSERT INTO habitaciones (numero, idtipohabitacion, estado) VALUES (%s,%s,%s)',(numero, idtipohabitacion, estado))
        db.connection.commit()
        cur.close()
        flash('Habitación agregada correctamente.', 'success')
    return redirect(url_for('habitaciones'))


@app.route("/edit_habitaciones/<string:id>")
def edit_habitaciones(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM habitaciones WHERE idhabitacion=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_habitaciones.html',datas=data)


@app.route("/update_habitaciones/<string:id>",methods=['POST'])
def update_habitaciones(id):
    if request.method=='POST':
        numero=request.form['numero'].strip()
        idtipohabitacion=request.form['idtipohabitacion'].strip()
        estado=request.form['estado'].strip()
        if not numero or not idtipohabitacion or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_habitaciones', id=id))
        if estado not in ['Disponible', 'Ocupada', 'Mantenimiento']:
            flash('Estado no válido.', 'error')
            return redirect(url_for('edit_habitaciones', id=id))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM tipohabitacion WHERE idtipohabitacion=%s', (idtipohabitacion,))
        if cur.fetchone()[0] == 0:
            flash('El tipo de habitación seleccionado no existe.', 'error')
            cur.close()
            return redirect(url_for('edit_habitaciones', id=id))
        cur.execute('UPDATE habitaciones SET numero=%s, idtipohabitacion=%s, estado=%s WHERE idhabitacion=%s',(numero, idtipohabitacion, estado, id))
        db.connection.commit()
        cur.close()
        flash('Habitación actualizada correctamente.', 'success')
    return redirect(url_for('habitaciones'))

@app.route("/delete_habitaciones/<string:id>")
def delete_habitaciones(id):
    cur=db.connection.cursor()
    cur.execute('DELETE FROM habitaciones WHERE idhabitacion=%s', (id,))
    flash('Habitación eliminada correctamente.', 'success')
    cur.close()
    db.connection.commit()
    return redirect(url_for('habitaciones'))