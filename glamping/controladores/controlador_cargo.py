from flask import render_template,request,redirect,url_for,flash
from app import app,db
@app.route("/cargo")
def cargo():
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM cargo')
    datas=cur.fetchall()
    cur.close()
    return render_template('cargo.html',datas=datas)
#********************MODIFICAR********************************


@app.route("/add_cargo",methods=['POST'])
def add_cargo():
    if request.method=='POST':
        nombrecargo=request.form['nombrecargo'].strip()
        if not nombrecargo:
            flash('El nombre del cargo no puede estar vacío.', 'error')
            return redirect(url_for('cargo'))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM cargo WHERE nombrecargo=%s', (nombrecargo,))
        if cur.fetchone()[0] > 0:
            flash('El cargo ya existe.', 'error')
            cur.close()
            return redirect(url_for('cargo'))
        cur.execute('INSERT INTO cargo (nombrecargo) VALUES (%s)',(nombrecargo,))
        db.connection.commit()
        cur.close()
        flash('Cargo agregado correctamente.', 'success')
    return redirect(url_for('cargo'))


@app.route("/edit_cargo/<string:id>")
def edit_cargo(id):
    cur=db.connection.cursor()
    cur.execute('SELECT * FROM cargo WHERE idcargo=%s', (id,))
    data=cur.fetchone()
    cur.close()
    return render_template('edit_cargo.html',datas=data)


@app.route("/update_cargo/<string:id>",methods=['POST'])
def update_cargo(id):
    if request.method=='POST':
        nombrecargo=request.form['nombrecargo'].strip()
        if not nombrecargo:
            flash('El nombre del cargo no puede estar vacío.', 'error')
            return redirect(url_for('edit_cargo', id=id))
        cur=db.connection.cursor()
        cur.execute('SELECT COUNT(*) FROM cargo WHERE nombrecargo=%s AND idcargo!=%s', (nombrecargo, id))
        if cur.fetchone()[0] > 0:
            flash('Ya existe otro cargo con ese nombre.', 'error')
            cur.close()
            return redirect(url_for('edit_cargo', id=id))
        cur.execute('UPDATE cargo SET nombrecargo=%s WHERE idcargo=%s',(nombrecargo,id))
        db.connection.commit()
        cur.close()
        flash('Cargo actualizado correctamente.', 'success')
    return redirect(url_for('cargo'))

@app.route("/delete_cargo/<string:id>")
def delete_cargo(id):
    cur=db.connection.cursor()
    cur.execute('DELETE FROM cargo WHERE idcargo=%s', (id,))
    db.connection.commit()
    cur.close()
    flash('Cargo eliminado correctamente.', 'success')
    return redirect(url_for('cargo'))
