import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017')
DB_NAME = os.getenv('MONGODB_NAME', 'biblioteca27')

client = MongoClient(MONGODB_URI)
db = client[DB_NAME]

if __name__ == '__main__':
    print('Conectado a MongoDB Localhost:', DB_NAME)
    print('Colecciones existentes:', db.list_collection_names())
    