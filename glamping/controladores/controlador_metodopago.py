from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/metodo_pago")
def metodo_pago():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM metododepago')
    datas=cur.fetchall()
    cur.close()
    return render_template('metodo_pago.html',datas=datas)
#********************MODIFICAR********************************


@app.route("/add_metododepago",methods=['POST'])
def add_metododepago():
    if request.method=='POST':
        nombre_metododepago=request.form['nombre_metododepago'].strip()
        if not nombre_metododepago:
            flash('El nombre del método de pago no puede estar vacío.', 'error')
            return redirect(url_for('metodo_pago'))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM metododepago WHERE nombremetodo=%s', (nombre_metododepago,))
        if cur.fetchone()[0] > 0:
            flash('El método de pago ya existe.', 'error')
            cur.close()
            return redirect(url_for('metodo_pago'))
        cur.execute('INSERT INTO metododepago (nombremetodo) VALUES (%s)',(nombre_metododepago,))
        db.connection.commit()
        cur.close()
        flash('Método de pago agregado correctamente.', 'success')
    return redirect(url_for('metodo_pago'))


@app.route("/edit_metododepago/<string:id>")
def edit_metododepago(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM metododepago WHERE idmetododepago=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_metodopago.html',datas=data)


@app.route("/update_metododepago/<string:id>",methods=['POST'])
def update_metododepago(id):
    if request.method=='POST':
        nombre_metododepago=request.form['nombre_metododepago'].strip()
        if not nombre_metododepago:
            flash('El nombre del método de pago no puede estar vacío.', 'error')
            return redirect(url_for('edit_metododepago', id=id))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM metododepago WHERE nombremetodo=%s AND idmetododepago!=%s', (nombre_metododepago, id))
        if cur.fetchone()[0] > 0:
            flash('Ya existe otro método de pago con ese nombre.', 'error')
            cur.close()
            return redirect(url_for('edit_metododepago', id=id))
        cur.execute('UPDATE metododepago SET nombremetodo=%s WHERE idmetododepago=%s',(nombre_metododepago,id))
        db.connection.commit()
        cur.close()
        flash('Método de pago actualizado correctamente.', 'success')
    return redirect(url_for('metodo_pago'))

@app.route("/delete_metododepago/<string:id>")
def delete_metododepago(id):
    cur=db.connection.cursor()
    cur.execute('DELETE FROM metododepago WHERE idmetododepago=%s', (id,))
    db.connection.commit()
    cur.close()
    flash('Método de pago eliminado correctamente.', 'success')
    return redirect(url_for('metodo_pago'))