from connect import db
from bson.objectid import ObjectId

libros = db.libros

# Encontrar todos
for doc in libros.find():
    print(doc)

# Filtrar por autor
for doc in libros.find({'autor': 'Gabriel García Márquez'}):
    print(doc['titulo'], doc['anio'])

# Operadores de comparación (>= 1950)
for doc in libros.find({'anio': {'$gte': 1950}}):
    print(doc['titulo'], doc['anio'])

# Buscar por ObjectId (reemplaza por uno real si deseas probarlo)
# _example_id = ObjectId('000000000000000000000000')
# print(libros.find_one({'_id': _example_id}))
