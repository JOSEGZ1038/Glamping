
from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/cliente")
def cliente():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM cliente')
    datas=cur.fetchall()
    cur.close()
    return render_template('cliente.html',datas=datas)
#********************MODIFICAR********************************

@app.route("/add_cliente",methods=['POST'])
def add_cliente():
    if request.method=='POST':
        idpersona=request.form['idpersona'].strip()
        estado=request.form['estado'].strip()
        if not idpersona or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('cliente'))
        if estado not in ['Activo', 'Inactivo']:
            flash('Estado no válido.', 'error')
            return redirect(url_for('cliente'))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM persona WHERE idpersona=%s', (idpersona,))
        if cur.fetchone()[0] == 0:
            flash('La persona seleccionada no existe.', 'error')
            cur.close()
            return redirect(url_for('cliente'))
        cur.execute('INSERT INTO cliente (idpersona, estado) VALUES (%s,%s)',(idpersona, estado))
        db.connection.commit()
        cur.close()
        flash('Cliente agregado correctamente.', 'success')
    return redirect(url_for('cliente'))


@app.route("/edit_cliente/<string:id>")
def edit_cliente(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM cliente WHERE idcliente=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_cliente.html',datas=data)


@app.route("/update_cliente/<string:id>",methods=['POST'])
def update_cliente(id):
    if request.method=='POST':
        idpersona=request.form['idpersona'].strip()
        estado=request.form['estado'].strip()
        if not idpersona or not estado:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_cliente', id=id))
        if estado not in ['Activo', 'Inactivo']:
            flash('Estado no válido.', 'error')
            return redirect(url_for('edit_cliente', id=id))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM persona WHERE idpersona=%s', (idpersona,))
        if cur.fetchone()[0] == 0:
            flash('La persona seleccionada no existe.', 'error')
            cur.close()
            return redirect(url_for('edit_cliente', id=id))
        cur.execute('UPDATE cliente SET idpersona=%s, estado=%s WHERE idcliente=%s',(idpersona, estado, id))
        db.connection.commit()
        cur.close()
        flash('Cliente actualizado correctamente.', 'success')
    return redirect(url_for('cliente'))

@app.route("/delete_cliente/<string:id>")
def delete_cliente(id):
    cur=db.connection.cursor()
    cur.execute('DELETE FROM cliente WHERE idcliente=%s', (id,))
    db.connection.commit()
    cur.close()
    flash('Cliente eliminado correctamente.', 'success')
    return redirect(url_for('cliente'))