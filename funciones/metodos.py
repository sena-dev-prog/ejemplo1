from flask import Flask, jsonify, request
from modelos.productoModelo import Producto
# Datos de ejemplo (simulando una base de datos)
# tareas = [
#     {'id': 1, 'titulo': 'Comprar leche', 'completada': False},
#     {'id': 2, 'titulo': 'Estudiar Python', 'completada': True},
#     {'id': 3, 'titulo': 'Hacer ejercicio', 'completada': False}
# ]

def cargar():
    return jsonify({'mensaje': 'Bienvenido a mi API REST con Flask'})

def mostrar():
    productos = Producto.query.all()
    prod = jsonify([producto.to_Dic() for producto in productos])
    return prod
 
def mostrarxId(id):
    productos = Producto.query.get(id)
    if productos:
        return jsonify([productos.to_Dic()])
    else:
        return jsonify({'error': 'Producto no encontrado....'}), 404

def guardar(db):
    newProducto = request.get_json()
    if not newProducto or "nom_prod" not in newProducto:
        return jsonify( { "Error:" : "Los campos no pueden estar vacios..."})
    producto = Producto(
        id_prod = newProducto['id_prod'],
        nom_prod = newProducto['nom_prod'],
        proveedor = newProducto['proveedor']
    )
    db.session.add(producto)
    db.session.commit()
    return jsonify({"Message:" : "El producto ha sido ingresado..."}), 201

def actProd(id, db):
    producto = Producto.query.get(id)
    newProducto = request.get_json()
    if producto:
        producto.nom_prod = newProducto['nom_prod']
        producto.proveedor = newProducto['proveedor']
        db.session.commit()
        return jsonify({"Message:" : f"El producto con ID: {id}, ha sido actualizado..."}), 201
    else:
        return jsonify({"Error:" : "El producto no ha sido localizado..."}), 404

def borrar(id , db):
    producto = Producto.query.get(id)
    if producto:
        db.session.delete(producto)
        db.session.commit()
        return jsonify({"Message:" : f"El producto con ID: {id}, ha sido borrado..."}), 201
    else:
        return jsonify({"Message:" : f"El producto con ID: {id}, NO existe..."}), 404
    