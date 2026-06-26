from flask import Flask
from flask_cors import CORS
from flask_pymongo import PyMongo  
from productos import productos  # Importa el objeto app desde el módulo productos

from carrito import carrito
from Usuario import usuario
from cliente import client
from marcas import marcas_blueprint  # Importa el blueprint de marcas
from proveedores import proveedor

app = Flask(__name__)
CORS(app)

# Configura la URI de MongoDB
app.config['MONGO_URI'] = 'mongodb+srv://ros:ros2021@cluster0.ymcp4od.mongodb.net/db_administrator?retryWrites=true&w=majority'

# Inicializa PyMongo con la instancia de la aplicación Flask
mongo = PyMongo(app)

# Registrar los blueprints
app.register_blueprint(productos)
app.register_blueprint(proveedor)
app.register_blueprint(carrito )
app.register_blueprint(usuario )
app.register_blueprint(client )
app.register_blueprint(marcas_blueprint)  # Utiliza el objeto blueprint importado correctamente

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000, debug=True)
