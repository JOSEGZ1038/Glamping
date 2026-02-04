from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/tipoidentificar")
def index():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM tipoidentificar')
    datas=cur.fetchall()
    cur.close()
    return render_template('tipo_identificar.html',datas=datas)
@app.route("/tipo_identificar")
def redirect_tipo_identificar():
    return redirect(url_for('index'))
#********************MODIFICAR********************************


@app.route("/add_tipoidentificar",methods=['POST'])
def add_tipoidentificar():
    if request.method=='POST':
        tipoidentificar=request.form['nombretipoidentificacion'].strip()
        if not tipoidentificar:
            flash('El nombre del tipo de identificación es obligatorio.', 'error')
            return redirect(url_for('index'))
        cur=db.connection.cursor()
        try:
            cur.execute('INSERT INTO tipoidentificar (nombretipoidentificacion) VALUES (%s)',(tipoidentificar,))
            db.connection.commit()
            flash('Tipo de identificación agregado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al agregar tipo de identificación: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('index'))


@app.route("/edit_tipoidentificacion/<string:id>")
def edit_tipoidentificacion(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM tipoidentificar WHERE idtipoidentificacion=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_tipoidentificacion.html',datas=data)


@app.route("/update_tipoidentificacion/<string:id>",methods=['POST'])
def update_tipoidentificacion(id):
    if request.method=='POST':
        nombretipoidentificacion=request.form['nombretipoidentificacion'].strip()
        if not nombretipoidentificacion:
            flash('El nombre del tipo de identificación es obligatorio.', 'error')
            return redirect(url_for('edit_tipoidentificacion', id=id))
        cur=db.connection.cursor()
        try:
            cur.execute('UPDATE tipoidentificar SET nombretipoidentificacion=%s WHERE idtipoidentificacion=%s',(nombretipoidentificacion,id))
            db.connection.commit()
            flash('Tipo de identificación actualizado correctamente.', 'success')
        except Exception as e:
            db.connection.rollback()
            flash('Error al actualizar tipo de identificación: {}'.format(str(e)), 'error')
        finally:
            cur.close()
    return redirect(url_for('index'))

@app.route("/delete_tipoidentificacion/<string:id>")
def delete_tipoidentificacion(id):
    cur=db.connection.cursor()
    try:
        cur.execute('DELETE FROM tipoidentificar WHERE idtipoidentificacion=%s', (id,))
        db.connection.commit()
        flash('Tipo de identificación eliminado correctamente.', 'success')
    except Exception as e:
        db.connection.rollback()
        flash('Error al eliminar tipo de identificación: {}'.format(str(e)), 'error')
    finally:
        cur.close()
    return redirect(url_for('index'))
