from flask_app import app
from flask import render_template, redirect, request, session, flash
from flask_app.models.libro import Libro
from flask_app.models.usuario import Usuario
from flask_bcrypt import Bcrypt
bcrypt = Bcrypt(app)

@app.route('/dashboard')
def mostrar_libros():
    if 'usuario_id' not in session:
        return redirect('/')
    lista_libros = Libro.get_all()
    usuario = Usuario.get_by_id({'id': session['usuario_id']})
    # Añadir nombre del líder a cada libro (si es posible)
    for l in lista_libros:
        try:
            dueno = Usuario.get_by_id({'id': l.usuario_id})
            l.usuario_nombre = dueno.nombre if dueno else 'Desconocido'
        except Exception:
            l.usuario_nombre = 'Desconocido'
    return render_template('dashboard.html', libros=lista_libros, usuario=usuario)

@app.route('/nueva')
def nuevo_libro():
    if 'usuario_id' not in session:
        return redirect('/')
    return render_template('nuevo_libro.html')

@app.route('/crear_libro', methods=['POST'])
def crear_libro():
    datos = {
        "nombre": request.form['nombre'],
        "autor": request.form['autor'],
        "sinopsis": request.form['sinopsis'],
        "usuario_id": session['usuario_id']
    }
    Libro.save(datos)
    return redirect('/dashboard')

@app.route('/editar/<int:id>')
def editar_libro(id):
    if 'usuario_id' not in session:
        return redirect('/')
    datos = {
        'id': id
    }
    libro = Libro.get_by_id(datos)
    if int(libro.usuario_id) != int(session['usuario_id']):
        flash('No tienes permiso para editar este libro.', 'danger')
        return redirect('/dashboard')
    return render_template('editar_libro.html', libro=libro)

@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):
    datos = {
        "id": id,
        "nombre": request.form['nombre'],
        "autor": request.form['autor'],
        "sinopsis": request.form['sinopsis'],
        "usuario_id": session['usuario_id']
    }
    Libro.update(datos)
    return redirect(f'/ver/{id}')

@app.route('/ver/<int:id>')
def ver_libro(id):
    if 'usuario_id' not in session:
        return redirect('/')
    libro = Libro.get_by_id({'id': id})
    # Añadir nombre del autor para la vista de detalle
    try:
        dueno = Usuario.get_by_id({'id': libro.usuario_id})
        libro.usuario_nombre = dueno.nombre if dueno else 'Desconocido'
    except Exception:
        libro.usuario_nombre = 'Desconocido'
    # Cargar préstamos inscritos para el libro (si los hay) y comprobar si el usuario ya está inscrito
    try:
        prestamos = libro.get_usuarios_prestamos({'id': id})
        libro.prestamos = prestamos if prestamos else []
        # determinar si el usuario actual ya está inscrito
        try:
            usuario_id_actual = session.get('usuario_id')
            if usuario_id_actual:
                # comparar como enteros por si vienen como strings
                libro.usuario_es_prestamista = any(int(v.get('usuario_id') or 0) == int(usuario_id_actual) for v in libro.prestamos)
            else:
                libro.usuario_es_prestamista = False
        except Exception:
            libro.usuario_es_prestamista = False
    except Exception:
        libro.prestamos = []
        libro.usuario_es_prestamista = False
    return render_template('detalle_libro.html', libro=libro)

@app.route('/eliminar/<int:id>')
def eliminar_libro(id):
    if 'usuario_id' not in session:
        return redirect('/')
    # Solo el creador puede eliminar
    libro = Libro.get_by_id({'id': id})
    if int(libro.usuario_id) != int(session['usuario_id']):
        flash('No tienes permiso para eliminar este libro.', 'danger')
        return redirect('/dashboard')
    datos = {'id': id}
    try:
        Libro.delete(datos)
        flash('Libro eliminado correctamente.', 'success')
    except Exception as e:
        # Si falla, mostrar el error y no revelar detalles sensibles
        flash('No se pudo eliminar el libro. Intenta de nuevo o contacta al administrador.', 'danger')
    return redirect('/dashboard')
