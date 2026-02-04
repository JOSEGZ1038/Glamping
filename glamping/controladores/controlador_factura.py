from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/factura")
def factura():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM factura')
    datas=cur.fetchall()
    cur.close()
    return render_template('factura.html',datas=datas)
#********************MODIFICAR********************************


@app.route("/add_factura",methods=['POST'])
def add_factura():
    if request.method=='POST':
        fecha=request.form['fecha'].strip()
        monto=request.form['monto'].strip()
        idtipodepago=request.form['idtipodepago'].strip()
        if not fecha or not monto or not idtipodepago:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('factura'))
        try:
            monto_float = float(monto)
        except ValueError:
            flash('El monto debe ser un número.', 'error')
            return redirect(url_for('factura'))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM tipodepago WHERE idpago=%s', (idtipodepago,))
        if cur.fetchone()[0] == 0:
            flash('El tipo de pago seleccionado no existe.', 'error')
            cur.close()
            return redirect(url_for('factura'))
        cur.execute('INSERT INTO factura (fecha, monto, idtipodepago) VALUES (%s,%s,%s)',(fecha, monto, idtipodepago))
        db.connection.commit()
        cur.close()
        flash('Factura agregada correctamente.', 'success')
    return redirect(url_for('factura'))


@app.route("/edit_factura/<string:id>")
def edit_factura(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM factura WHERE idfactura=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_factura.html',datas=data)


@app.route("/update_factura/<string:id>",methods=['POST'])
def update_factura(id):
    if request.method=='POST':
        fecha=request.form['fecha'].strip()
        monto=request.form['monto'].strip()
        idtipodepago=request.form['idtipodepago'].strip()
        if not fecha or not monto or not idtipodepago:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_factura', id=id))
        try:
            monto_float = float(monto)
        except ValueError:
            flash('El monto debe ser un número.', 'error')
            return redirect(url_for('edit_factura', id=id))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM tipodepago WHERE idpago=%s', (idtipodepago,))
        if cur.fetchone()[0] == 0:
            flash('El tipo de pago seleccionado no existe.', 'error')
            cur.close()
            return redirect(url_for('edit_factura', id=id))
        cur.execute('UPDATE factura SET fecha=%s, monto=%s, idtipodepago=%s WHERE idfactura=%s',(fecha, monto, idtipodepago, id))
        db.connection.commit()
        cur.close()
        flash('Factura actualizada correctamente.', 'success')
    return redirect(url_for('factura'))

@app.route("/delete_factura/<string:id>")
def delete_factura(id):
    cur=db.connection.cursor()
    cur.execute('DELETE FROM factura WHERE idfactura=%s', (id,))
    db.connection.commit()
    cur.close()
    flash('Factura eliminada correctamente.', 'success')
    return redirect(url_for('factura'))