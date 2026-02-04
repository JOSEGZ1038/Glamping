from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/tipodepago")
def tipodepago():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM tipodepago')
    datas=cur.fetchall()
    cur.close()
    return render_template('tipodepago.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_tipodepago",methods=['POST'])
def add_tipodepago():
    if request.method=='POST':
        fechapago=request.form['fechapago'].strip()
        idmetododepago=request.form['idmetododepago'].strip()
        if not fechapago or not idmetododepago:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('tipodepago'))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM metodopago WHERE idmetododepago=%s', (idmetododepago,))
            if cur.fetchone()[0] == 0:
                flash('El método de pago seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('tipodepago'))
            cur.execute('INSERT INTO tipodepago (fechapago, idmetododepago) VALUES (%s,%s)',(fechapago, idmetododepago))
            db.connection.commit()
            flash('Tipo de pago agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar tipo de pago: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('tipodepago'))


@app.route("/edit_tipodepago/<string:id>")
def edit_tipodepago(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM tipodepago WHERE idpago=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_tipodepago.html',datas=data)


@app.route("/update_tipodepago/<string:id>",methods=['POST'])
def update_tipodepago(id):
    if request.method=='POST':
        fechapago=request.form['fechapago'].strip()
        idmetododepago=request.form['idmetododepago'].strip()
        if not fechapago or not idmetododepago:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_tipodepago', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('SELECT COUNT(*) FROM metodopago WHERE idmetododepago=%s', (idmetododepago,))
            if cur.fetchone()[0] == 0:
                flash('El método de pago seleccionado no existe.', 'error')
                cur.close()
                return redirect(url_for('edit_tipodepago', id=id))
            cur.execute('UPDATE tipodepago SET fechapago=%s, idmetododepago=%s WHERE idpago=%s',(fechapago, idmetododepago, id))
            db.connection.commit()
            flash('Tipo de pago actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar tipo de pago: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('tipodepago'))

@app.route("/delete_tipodepago/<string:id>")
def delete_tipodepago(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM tipodepago WHERE idpago=%s', (id,))
        db.connection.commit()
        flash('Tipo de pago eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar tipo de pago: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('tipodepago'))