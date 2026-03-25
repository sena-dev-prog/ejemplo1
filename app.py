from flask import Flask, jsonify, request
from funciones.metodos import cargar, mostrar, mostrarxId, guardar, borrar, actProd
from modelos.productoModelo import Producto
from conexion.config import app
from modelos.productoModelo import db

# Ruta de bienvenida
@app.route('/')
def bienvenida():
    return cargar()

# GET - Obtener todas las tareas
@app.route('/api/producto', methods=['GET'])
def obtener_tareas():
   return mostrar()

# GET - Obtener una tarea específica
@app.route('/api/producto/<int:id>', methods=['GET'])
def obtener_tarea(id):
    return mostrarxId(id)

# POST - Crear una nueva tarea
@app.route('/api/addProducto', methods=['POST'])
def crear_tarea():
    return guardar(db)

# PUT - Actualizar una tarea
@app.route('/api/producto/<int:id>', methods=['PUT'])
def actualizar_tarea(id):
    return actProd(id, db)

# DELETE - Eliminar una tarea
@app.route('/api/producto/<int:id>', methods=['DELETE'])
def eliminar_tarea(id):
    return borrar(id , db)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
    
    