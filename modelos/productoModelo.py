from flask_sqlalchemy import SQLAlchemy
from conexion.config import app

db = SQLAlchemy(app) 

class Producto(db.Model):
    id_prod = db.Column(db.Integer , primary_key = True)
    nom_prod = db.Column(db.String(100), unique = True, nullable = False)
    proveedor = db.Column(db.String(150), unique = True, nullable = False)
    
    def to_Dic(self):
        return { 
                "id_prod": self.id_prod , 
                "nom_prod": self.nom_prod , 
                "proveedor" : self.proveedor
                }
