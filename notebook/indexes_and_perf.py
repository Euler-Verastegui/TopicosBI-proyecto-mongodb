from connect import db

libros = db.libros

# Crear índice simple
libros.create_index('titulo')

# Índice compuesto
libros.create_index([('autor', 1), ('anio', -1)])

# Índice en array (multikey)
libros.create_index('categorias')

# Índice único
libros.create_index('isbn', unique=True, sparse=True)

# Obtener índices creados
print('Índices:', libros.index_information())

# Eliminar índice de ejemplo
# libros.drop_index('titulo_1')
