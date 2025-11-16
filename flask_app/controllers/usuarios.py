from flask_app import app
from flask import render_template, redirect, request, session, flash
from flask_app.models.usuario import Usuario
from flask_app.models.libro import Libro
from flask_bcrypt import Bcrypt
bcrypt = Bcrypt(app)

@app.route('/')
def login_registro():
    return render_template('index.html')

@app.route('/registro', methods=['POST'])
def registro_usuario():
    pass_hasheada=bcrypt.generate_password_hash(request.form['password'])

    datos = {
        "nombre": request.form['nombre'],
        "apellido": request.form['apellido'],
        "email": request.form['email'],
        "password": pass_hasheada,
        "confirmar_password": request.form['confirmar_password']
    }

    if not Usuario.validar_usuario(datos):
        print("Usuario no válido")
        return redirect('/')
    
    datos_validados = {
        "nombre": request.form['nombre'],
        "apellido": request.form['apellido'],
        "email": request.form['email'],
        "password": pass_hasheada
    }

    usuario_id = Usuario.save(datos_validados)
    # Guardar solo el id en sesión
    #session['usuario_id'] = usuario_id
    #return redirect(f'/usuario/{usuario_id}')
    return redirect('/')

@app.route('/login', methods=['POST'])
def login_usuario():
    datos = {
        "email": request.form['email'],
        "password": request.form['password']
    }
    print(datos)
    # Obtener usuario por email (get_by_email acepta ahora string o dict)
    usuario = Usuario.get_by_email({'email': datos['email']})
    print(usuario)
    if not usuario or not bcrypt.check_password_hash(usuario.password, datos['password']):
        
        flash("usuario o contraseña incorrecta")
        return redirect('/')
    session['usuario_id'] = usuario.id
    return redirect('/dashboard')


@app.route('/usuario/<int:id>')
def mostrar_usuario(id):
    if 'usuario_id' not in session:
        return redirect('/')
    datos = {
        "id": id
    }
    usuario = Usuario.get_by_id(datos)
    if not usuario:
        flash("Usuario no encontrado")
        return redirect('/')
    return render_template('perfil.html', usuario=usuario)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')