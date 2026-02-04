from flask import render_template, request, redirect, url_for, flash
from app import app, db

@app.route("/hospedaje")
def hospedaje():
    cur = db.connection.cursor()
    cur.execute('SELECT * FROM habitaciones')
    datas = cur.fetchall()
    cur.close()
    return render_template('hospedaje.html', datas=datas)

@app.route("/edit_hospedaje/<string:id>")
def edit_hospedaje(id):
    cur = db.connection.cursor()
    cur.execute('SELECT * FROM habitaciones WHERE idhabitacion=%s', (id,))
    data = cur.fetchone()
    cur.close()
    return render_template('edit_hospedaje.html', datas=data)

@app.route("/add_hospedaje", methods=['POST'])
def add_hospedaje():
    if request.method == 'POST':
        # Ejemplo de campos, ajusta según tu modelo
        numero = request.form.get('numero', '').strip()
        idtipohabitacion = request.form.get('idtipohabitacion', '').strip()
        estado = request.form.get('estado', '').strip()
        if not numero or not idtipohabitacion or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('hospedaje'))
        cur = db.connection.cursor()
        cur.execute('INSERT INTO habitaciones (numero, idtipohabitacion, estado) VALUES (%s, %s, %s)', (numero, idtipohabitacion, estado))
        db.connection.commit()
        cur.close()
        flash('Hospedaje agregado correctamente.', 'success')
    return redirect(url_for('hospedaje'))

@app.route("/update_hospedaje/<string:id>", methods=['POST'])
def update_hospedaje(id):
    if request.method == 'POST':
        # Ejemplo de campos, ajusta según tu modelo
        numero = request.form.get('numero', '').strip()
        idtipohabitacion = request.form.get('idtipohabitacion', '').strip()
        estado = request.form.get('estado', '').strip()
        if not numero or not idtipohabitacion or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_hospedaje', id=id))
        cur = db.connection.cursor()
        cur.execute('UPDATE habitaciones SET numero=%s, idtipohabitacion=%s, estado=%s WHERE idhabitacion=%s', (numero, idtipohabitacion, estado, id))
        db.connection.commit()
        cur.close()
        flash('Hospedaje actualizado correctamente.', 'success')
    return redirect(url_for('hospedaje'))

@app.route("/delete_hospedaje/<string:id>")
def delete_hospedaje(id):
    cur = db.connection.cursor()
    cur.execute('DELETE FROM habitaciones WHERE idhabitacion=%s', (id,))
    db.connection.commit()
    cur.close()
    flash('Hospedaje eliminado correctamente.', 'success')
    return redirect(url_for('hospedaje'))

@app.route("/export_hospedaje_excel")
def export_hospedaje_excel():
    flash('Funcionalidad de exportar a Excel en desarrollo', 'info')
    return redirect(url_for('hospedaje'))
