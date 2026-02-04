from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/permisos")
def permisos():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM permisos')
    datas=cur.fetchall()
    cur.close()
    return render_template('permisos.html',datas=datas)


#********************MODIFICAR********************************

@app.route("/add_permisos",methods=['POST'])
def add_permisos():
    if request.method=='POST':
        nombrePermiso=request.form['nombrePermiso'].strip()
        estado=request.form['estado'].strip()
        descripcion=request.form['descripcion'].strip()
        if not nombrePermiso or not estado or not descripcion:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('permisos'))
        cur=db.connection.cursor()
        cur.execute('INSERT INTO permisos (nombrePermiso, estado, descripcion) VALUES (%s,%s,%s)',(nombrePermiso, estado, descripcion))
        db.connection.commit()
        cur.close()
        flash('Permiso agregado correctamente.', 'success')
    return redirect(url_for('permisos'))


@app.route("/edit_permisos/<string:id>")
def edit_permisos(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM permisos WHERE idPermiso=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_permisos.html',datas=data)


@app.route("/update_permisos/<string:id>",methods=['POST'])
def update_permisos(id):
    if request.method=='POST':
        nombrePermiso=request.form['nombrePermiso'].strip()
        estado=request.form['estado'].strip()
        descripcion=request.form['descripcion'].strip()
        if not nombrePermiso or not estado or not descripcion:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('edit_permisos', id=id))
        cur=db.connection.cursor()
        cur.execute('UPDATE permisos SET nombrePermiso=%s, estado=%s, descripcion=%s WHERE idPermiso=%s',(nombrePermiso, estado, descripcion, id))
        db.connection.commit()
        cur.close()
        flash('Permiso actualizado correctamente.', 'success')
    return redirect(url_for('permisos'))

@app.route("/delete_permisos/<string:id>")
def delete_permisos(id):
    cur=db.connection.cursor()
    cur.execute('DELETE FROM permisos WHERE idPermiso=%s', (id,))
    db.connection.commit()
    cur.close()
    flash('Permiso eliminado correctamente.', 'success')
    return redirect(url_for('permisos'))