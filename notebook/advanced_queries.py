from connect import db

libros = db.libros

# $and implícito
print('--- $and implícito ---')
for doc in libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc)

# $or
print('--- $or ---')
for doc in libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc)

# $not
print('--- $not ---')
for doc in libros.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc)

# $nor
print('--- $nor ---')
for doc in libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}]}):
    print(doc)

# Arrays: $all, $size, $elemMatch
for doc in libros.find({'categorias': {'$all': ['novela', 'historia']}}):
    print(doc)

for doc in libros.find({'categorias': {'$size': 2}}):
    print(doc)

for doc in libros.find({'reseñas': {'$elemMatch': {'usuario': 'juan', 'puntos': {'$gte': 4}}}}):
    print(doc)

# Documentos embebidos
for doc in libros.find({'editorial.pais': 'EE.UU.'}):
    print(doc)

# Expresiones regulares (búsqueda por título que empiece con "La")
for doc in libros.find({'titulo': {'$regex': '^La', '$options': 'i'}}):
    print(doc)

# Ordenar, limitar, saltar y contar
print('--- Top 5 ordenados desc ---')
for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])

count = libros.count_documents({'anio': {'$gte': 1900}})
print('Cantidad >= 1900:', count)
