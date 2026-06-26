from flask import Blueprint, Flask, jsonify
from flask_pymongo import PyMongo
from bson import ObjectId
from flask import Flask
from flask_cors import CORS
from flask import request, jsonify
from bson import ObjectId


proveedor = Blueprint("proveedores", __name__)

app = Flask(__name__)
app.config['MONGO_URI'] = 'mongodb+srv://ros:ros2021@cluster0.ymcp4od.mongodb.net/db_administrator?retryWrites=true&w=majority'
mongo = PyMongo(app)
cors = CORS(app, resources={r"/api/*": {"origins": "*"}})

@app.route('/api/v1/proveedores/get_all', methods=['GET'])
def listar_proveedores():
    # Recuperar todos los proveedores de la colección 'proveedores'
    proveedores_cursor = mongo.db.proveedores.find({})

    # Convertir el cursor a una lista de diccionarios
    proveedores = list(proveedores_cursor)

    # Convertir ObjectId a str para cada proveedor
    for proveedor in proveedores:
        proveedor['_id'] = str(proveedor['_id'])

    # Devolver los proveedores como JSON
    return jsonify(proveedores)



@app.route('/api/v1/proveedores/nuevoprove', methods=['POST'])
def agregar_nuevo_proveedor():
    try:
        data = request.get_json()

        # Validar campos requeridos
        required_fields = ['provId', 'nombre', 'direccion', 'correoElectronico', 'telefono']
        if not all(field in data for field in required_fields):
            return jsonify({"error": "Faltan campos requeridos"}), 400

        # Preparar los datos del proveedor
        proveedor = {
            "provId": str(data['provId']),
            "nombre": str(data['nombre']),
            "direccion": str(data['direccion']),
            "correoElectronico": str(data['correoElectronico']),
            "telefono": int(data['telefono'])  # Convertir a int32
        }

        # Insertar en la base de datos
        result = mongo.db.proveedores.insert_one(proveedor)

        if result.inserted_id:
            # Devolver mensaje de éxito e ID del proveedor insertado
            return jsonify({"mensaje": "Proveedor insertado", "id": str(result.inserted_id)}), 201
        else:
            return jsonify({"error": "Proveedor no insertado"}), 500

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
@app.route('/api/v1/proveedores/porID/<string:id>', methods=['GET'])
def obtener_proveedor_por_id(id):
    try:
        # Intenta convertir el ID a ObjectId
        object_id = ObjectId(id)

        # Construir la consulta para buscar el proveedor por su ID
        query = {'_id': object_id}

        # Realizar la búsqueda en la colección 'proveedores'
        resultado = mongo.db.proveedores.find_one(query, {'_id': 0})  # Excluir el campo _id

        if resultado:
            # Si la consulta es exitosa, devuelve los datos en formato JSON
            return jsonify(resultado)
        else:
            # Si no se encuentra el proveedor, devuelve un mensaje adecuado
            return jsonify({"error": "No se encontró ningún proveedor con el ID proporcionado"}), 404
    except Exception as e:
        return jsonify({"error": "Ha ocurrido un error"}), 500




@app.route('/api/v1/proveedores/actualizar/<string:id>', methods=['PUT'])
def actualizar_proveedor(id):
    try:
        if request.content_type != 'application/json':
            return jsonify({"error": "Unsupported Media Type: Content-Type must be 'application/json'"}), 415

        data = request.get_json()

        # Eliminar el campo _id si está presente en los datos
        if '_id' in data:
            del data['_id']

        # Validar campos requeridos
        required_fields = ['correoElectronico', 'direccion', 'nombre', 'provId', 'telefono']
        if not all(field in data for field in required_fields):
            return jsonify({"error": "Faltan campos requeridos"}), 400

        # Preparar los datos actualizados del proveedor
        proveedor_actualizado = {
            "correoElectronico": str(data['correoElectronico']),
            "direccion": str(data['direccion']),
            "nombre": str(data['nombre']),
            "provId": str(data['provId']),
            "telefono": int(data['telefono']),  # Convertir a cadena
        }

        # Actualizar el documento en la base de datos
        resultado = mongo.db.proveedores.update_one({'_id': ObjectId(id)}, {"$set": proveedor_actualizado})

        if resultado.modified_count:
            return jsonify({"mensaje": "Documento actualizado"})
        else:
            return jsonify({"mensaje": "Documento no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/v1/proveedores/eliminar/<string:id>', methods=['DELETE'])
def eliminar_proveedor(id):
    try:
        # Convertir el ID a cadena
        str_id = str(id)

        # Convertir el ID a ObjectId
        object_id = ObjectId(str_id)

        # Intentar eliminar el documento
        resultado = mongo.db.proveedores.delete_one({'_id': object_id})
        
        if resultado.deleted_count:
            # Si la consulta es exitosa, devuelve los datos en formato JSON
            return jsonify({"mensaje": "Proveedor eliminado"})
        else:
            # Si no se encuentra el documento, devuelve un mensaje adecuado
            return jsonify({"mensaje": "Proveedor no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500





if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000, debug=True)


    