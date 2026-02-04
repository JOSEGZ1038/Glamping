from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/paquete")
def paquete():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM paquete')
    datas=cur.fetchall()
    cur.close()
    return render_template('paquete.html',datas=datas)
#********************MODIFICAR********************************

@app.route("/add_paquete",methods=['POST'])
def add_paquete():
    if request.method=='POST':
        nombre=request.form['nombre'].strip()
        descripcion=request.form['descripcion'].strip()
        monto=request.form['monto'].strip()
        imagen=request.form['imagen'].strip()
        estado=request.form['estado'].strip()
        descuento=request.form['descuento'].strip()
        numeropersonas=request.form['numeropersonas'].strip()
        if not nombre or not descripcion or not monto or not estado or not descuento or not numeropersonas:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('paquete'))
        try:
            monto_float = float(monto)
            descuento_float = float(descuento)
            numeropersonas_int = int(numeropersonas)
        except ValueError:
            flash('Monto, descuento y número de personas deben ser valores numéricos.', 'error')
            return redirect(url_for('paquete'))
        if estado not in ['Activo', 'Inactivo']:
            flash('Estado no válido.', 'error')
            return redirect(url_for('paquete'))
        cur=db.connection.cursor()
        cur.execute('INSERT INTO paquete (nombre, descripcion, monto, imagen, estado, descuento, numeropersonas) VALUES (%s,%s,%s,%s,%s,%s,%s)',(nombre, descripcion, monto, imagen, estado, descuento, numeropersonas))
        db.connection.commit()
        cur.close()
        flash('Paquete agregado correctamente.', 'success')
    return redirect(url_for('paquete'))


@app.route("/edit_paquete/<string:id>")
def edit_paquete(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM paquete WHERE idpaquete=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_paquete.html',datas=data)


@app.route("/update_paquete/<string:id>",methods=['POST'])
def update_paquete(id):
    if request.method=='POST':
        nombre=request.form['nombre'].strip()
        descripcion=request.form['descripcion'].strip()
        monto=request.form['monto'].strip()
        imagen=request.form['imagen'].strip()
        estado=request.form['estado'].strip()
        descuento=request.form['descuento'].strip()
        numeropersonas=request.form['numeropersonas'].strip()
        if not nombre or not descripcion or not monto or not estado or not descuento or not numeropersonas:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_paquete', id=id))
        try:
            monto_float = float(monto)
            descuento_float = float(descuento)
            numeropersonas_int = int(numeropersonas)
        except ValueError:
            flash('Monto, descuento y número de personas deben ser valores numéricos.', 'error')
            return redirect(url_for('edit_paquete', id=id))
        if estado not in ['Activo', 'Inactivo']:
            flash('Estado no válido.', 'error')
            return redirect(url_for('edit_paquete', id=id))
        cur=db.connection.cursor()
        cur.execute('UPDATE paquete SET nombre=%s, descripcion=%s, monto=%s, imagen=%s, estado=%s, descuento=%s, numeropersonas=%s WHERE idpaquete=%s',(nombre, descripcion, monto, imagen, estado, descuento, numeropersonas, id))
        db.connection.commit()
        cur.close()
        flash('Paquete actualizado correctamente.', 'success')
    return redirect(url_for('paquete'))

@app.route("/delete_paquete/<string:id>")
def delete_paquete(id):
    cur=db.connection.cursor()
    cur.execute('DELETE FROM paquete WHERE idpaquete=%s', (id,))
    db.connection.commit()
    cur.close()
    flash('Paquete eliminado correctamente.', 'success')
    return redirect(url_for('paquete'))