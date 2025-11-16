from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re

# Corregir regex: escapar el punto antes del TLD
EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')

class Usuario:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.password = data['password']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

        self.prestados = []
    
    @classmethod
    def save(cls, datos):
        query = "INSERT INTO usuarios (nombre, apellido, email, password) VALUES(%(nombre)s, %(apellido)s, %(email)s, %(password)s);"
        return connectToMySQL('db_libros').query_db(query, datos)

    @classmethod
    def get_all(cls):
        query = "SELECT * FROM usuarios;"
        usuarios_en_bd = connectToMySQL('db_libros').query_db(query)
        usuarios = []
        for usuario in usuarios_en_bd:
            usuarios.append(cls(usuario))
        return usuarios
    
    @classmethod
    def get_by_email(cls, datos):
        query = "SELECT * FROM usuarios WHERE email = %(email)s;"
        resultados = connectToMySQL('db_libros').query_db(query, datos)

        print(resultados)
        if not resultados:
            print('No hay un usuario con este email')
            return False
        return cls(resultados[0])
    
    @classmethod
    def get_by_id(cls, datos):
        query = "SELECT * FROM usuarios WHERE id = %(id)s;"
        resultado = connectToMySQL('db_libros').query_db(query, datos)
        print(resultado)
        return cls(resultado[0])
    
    @staticmethod
    def validar_usuario(usuario):
        es_valido = True

        if len(usuario['nombre']) < 2:
            flash("El nombre debe tener al menos 2 caracteres")
            es_valido = False

        if len(usuario['apellido']) < 2:
            flash("El apellido debe tener al menos 2 caracteres")
            es_valido = False

        if not EMAIL_REGEX.match(usuario['email']):
            flash("Email inválido")
            es_valido = False

        # Verificar si el email ya está registrado
        if Usuario.get_by_email(usuario['email']):
            flash("El email ya registrado")
            es_valido = False

        if len(usuario['password']) < 8:
            flash("La contraseña debe tener al menos 8 caracteres")
            es_valido = False

        return es_valido