from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash

class Libro:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.autor = data['autor']
        self.sinopsis = data['sinopsis']
        self.usuario_id = data['usuario_id']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

        self.prestamos = []
    
    @classmethod
    def save(cls, datos):
        query = "INSERT INTO libros (nombre, autor, sinopsis, usuario_id) VALUES(%(nombre)s, %(autor)s, %(sinopsis)s, %(usuario_id)s);"
        return connectToMySQL('db_libros').query_db(query, datos)

    @classmethod
    def get_all(cls):
        query = "SELECT * FROM libros order by nombre asc;"
        libros_en_bd = connectToMySQL('db_libros').query_db(query)
        libros = []
        for libro in libros_en_bd:
            libros.append(cls(libro))
        return libros
    
    @classmethod
    def get_by_id(cls, datos):
        query = "SELECT * FROM libros WHERE id = %(id)s;"
        resultado = connectToMySQL('db_libros').query_db(query, datos)
        print(resultado)
        return cls(resultado[0])
    
    @classmethod
    def delete(cls, datos):
        query = "DELETE FROM libros WHERE id = %(id)s;"
        return connectToMySQL('db_libros').query_db(query, datos)

    
    #@classmethod
    #def delete_with_voluntarios(cls, datos):
    #    query1 = "DELETE FROM voluntarios WHERE mision_id = %(id)s;"
    #    connectToMySQL('bd_misiones').query_db(query1, datos)
    #    query2 = "DELETE FROM misiones WHERE id = %(id)s;"
    #   return connectToMySQL('bd_misiones').query_db(query2, datos)

    @classmethod
    def update(cls, datos):
        query = "UPDATE libros SET nombre=%(nombre)s, autor=%(autor)s, sinopsis=%(sinopsis)s, usuario_id=%(usuario_id)s, updated_at=NOW() WHERE id = %(id)s;"
        return connectToMySQL('db_libros').query_db(query, datos)
    
    #@classmethod
    #def get_usuarios_voluntarios(cls, datos):
    # Seleccionar campos explícitos y alias para evitar colisiones de columnas
    #    query = """
    #    SELECT
    #        U.id AS usuario_id,
    #        U.nombre AS nombre,
    #        U.email AS email,
    #        v.id AS voluntario_id,
    #        v.mision_id AS mision_id,
    #        v.created_at AS voluntario_created_at
    #    FROM usuarios U
    #    JOIN voluntarios v ON U.id = v.usuario_id
    #    WHERE v.mision_id = %(id)s;
    #    """
    #    resultados = connectToMySQL('db_libros').query_db(query, datos)
    #    usuarios_voluntarios = []
    #    for voluntario in resultados:
    #        usuarios_voluntarios.append(voluntario)
    #    return usuarios_voluntarios

    @classmethod
    def agregar_prestamo(cls, datos):
        query = "INSERT INTO prestamos (usuario_id, libro_id) VALUES (%(usuario_id)s, %(libro_id)s);"
        return connectToMySQL('db_libros').query_db(query, datos)
