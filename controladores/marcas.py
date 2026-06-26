from flask import Blueprint, Flask, jsonify
from flask_pymongo import PyMongo
from bson import ObjectId
from flask import Flask
from flask_cors import CORS
from flask import request, jsonify
from bson import ObjectId
# Crea un objeto Blueprint para las marcas
marcas_blueprint = Blueprint("marcas", __name__)


app = Flask(__name__)
app.config['MONGO_URI'] = 'mongodb+srv://ros:ros2021@cluster0.ymcp4od.mongodb.net/db_administrator?retryWrites=true&w=majority'
mongo = PyMongo(app)
cors = CORS(app, resources={r"/api/*": {"origins": "*"}})

@app.route('/api/v1/marcas/get_all', methods=['GET'])
def listar_marcas():
    # Recuperar todas las marcas de la colección 'marcas'
    marcas_cursor = mongo.db.marcas.find({})

    # Convertir el cursor a una lista de diccionarios
    marcas = list(marcas_cursor)

    # Convertir ObjectId a str para cada marca
    for marca in marcas:
        marca['_id'] = str(marca['_id'])

    # Devolver las marcas como JSON
    return jsonify(marcas)
@app.route('/api/v1/marcas/nuevamarca', methods=['POST'])
def agregar_nueva_marca():
    try:
        data = request.get_json()

        # Validar campos requeridos
        required_fields = ['marcaId', 'nombre', 'segmentoMercado', 'slogan', 'productosDestacados']
        if not all(field in data for field in required_fields):
            return jsonify({"error": "Faltan campos requeridos"}), 400

        # Preparar los datos de la marca
        marca = {
            "marcaId": int(data['marcaId']),
            "nombre": str(data['nombre']),
            "segmentoMercado": str(data['segmentoMercado']),
            "slogan": str(data['slogan']),
            "productosDestacados": str (data['productosDestacados']),
        }

        # Insertar en la base de datos
        result = mongo.db.marcas.insert_one(marca)

        if result.inserted_id:
            # Devolver mensaje de éxito e ID de la marca insertada
            return jsonify({"mensaje": "Marca insertada", "id": str(result.inserted_id)}), 201
        else:
            return jsonify({"error": "Marca no insertada"}), 500

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    
from bson import ObjectId

@app.route('/api/v1/marcas/porID/<string:id>', methods=['GET'])
def obtener_marca_por_id(id):
    try:
        # Intenta convertir el ID a ObjectId
        object_id = ObjectId(id)
        
        # Construir la consulta para buscar la marca por su ID
        query = {'_id': object_id}

        # Realizar la búsqueda en la colección 'marcas'
        resultado = mongo.db.marcas.find_one(query, {'_id': 0})  # Excluir el campo _id

        if resultado:
            # Si la consulta es exitosa, devuelve los datos en formato JSON
            return jsonify(resultado)
        else:
            # Si no se encuentra la marca, devuelve un mensaje adecuado
            return jsonify({"error": "No se encontró ninguna marca con el ID proporcionado"}), 404
    except Exception as e:
        return jsonify({"error": "Ha ocurrido un error"}), 500
    
    
    
#FALTA CORREGIR
from bson import ObjectId

@app.route('/api/v1/marcas/actualizar/<string:id>', methods=['PUT'])
def actualizar_marca(id):
    try:
        if request.content_type != 'application/json':
            return jsonify({"error": "Unsupported Media Type: Content-Type must be 'application/json'"}), 415

        data = request.get_json()

        # Eliminar el campo _id si está presente en los datos
        if '_id' in data:
            del data['_id']

        # Validar campos requeridos
        required_fields = ['marcaId', 'nombre', 'segmentoMercado', 'slogan', 'productosDestacados']
        if not all(field in data for field in required_fields):
            return jsonify({"error": "Faltan campos requeridos"}), 400

        # Preparar los datos actualizados de la marca
        marca_actualizada = {
            "marcaId": int(data['marcaId']),
            "nombre": str(data['nombre']),
            "segmentoMercado": str(data['segmentoMercado']),
            "slogan": str(data['slogan']),
            "productosDestacados": str(data['productosDestacados']),
        }

        # Actualizar el documento en la base de datos
        resultado = mongo.db.marcas.update_one({'_id': ObjectId(id)}, {"$set": marca_actualizada})

        if resultado.modified_count:
            return jsonify({"mensaje": "Documento actualizado"})
        else:
            return jsonify({"mensaje": "Documento no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
    
    from bson import ObjectId

@app.route('/api/v1/marcas/eliminar/<string:id>', methods=['DELETE'])
def eliminar_marca(id):
    try:
        # Convertir el ID a cadena
        str_id = str(id)

        # Convertir el ID a ObjectId
        object_id = ObjectId(str_id)

        # Intentar eliminar el documento
        resultado = mongo.db.marcas.delete_one({'_id': object_id})
        
        if resultado.deleted_count:
            # Si la consulta es exitosa, devuelve un mensaje indicando que la marca fue eliminada
            return jsonify({"mensaje": "Marca eliminada"})
        else:
            # Si no se encuentra la marca, devuelve un mensaje adecuado
            return jsonify({"mensaje": "Marca no encontrada"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500







    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000, debug=True)


    