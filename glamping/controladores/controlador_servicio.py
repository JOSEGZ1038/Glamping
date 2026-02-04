from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/servicio")
def servicio():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM servicio')
    datas=cur.fetchall()
    cur.close()
    return render_template('servicio.html',datas=datas)
#********************MODIFICAR********************************

@app.route("/add_servicio",methods=['POST'])
def add_servicio():
    if request.method=='POST':
        nombreservicio=request.form['nombreservicio'].strip()
        if not nombreservicio:
            flash('El nombre del servicio es obligatorio.', 'error')
            return redirect(url_for('servicio'))
        cur=db.connection.cursor()
        try:
            cur.execute('INSERT INTO servicio (nombreservicio) VALUES (%s)',(nombreservicio,))
            db.connection.commit()
            flash('Servicio agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar servicio: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('servicio'))


@app.route("/edit_servicio/<string:id>")
def edit_servicio(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM servicio WHERE idservicio=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_servicio.html',datas=data)


@app.route("/update_servicio/<string:id>",methods=['POST'])
def update_servicio(id):
    if request.method=='POST':
        nombreservicio=request.form['nombreservicio'].strip()
        if not nombreservicio:
            flash('El nombre del servicio es obligatorio.', 'error')
            return redirect(url_for('edit_servicio', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('UPDATE servicio SET nombreservicio=%s WHERE idservicio=%s',(nombreservicio,id))
            db.connection.commit()
            flash('Servicio actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar servicio: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('servicio'))

@app.route("/delete_servicio/<string:id>")
def delete_servicio(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM servicio WHERE idservicio=%s', (id,))
        db.connection.commit()
        flash('Servicio eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar servicio: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('servicio'))
