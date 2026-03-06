from flask import Flask, render_template, abort

app = Flask(__name__)

def agregar_ruta_imagen(lista_productos):
    for i, producto in enumerate(lista_productos):

        if "imagenes" in producto:
            nuevas = []
            for img in producto["imagenes"]:
                if img.startswith("/static/"):
                    nuevas.append(img)
                else:
                    nuevas.append(f"/static/img/{img}")
            producto["imagenes"] = nuevas

        elif "imagen" in producto:

            if isinstance(producto["imagen"], list):
                nuevas = []
                for img in producto["imagen"]:
                    if img.startswith("/static/"):
                        nuevas.append(img)
                    else:
                        nuevas.append(f"/static/img/{img}")
                producto["imagenes"] = nuevas
            else:
                img = producto["imagen"]
                if img.startswith("/static/"):
                    producto["imagenes"] = [img]
                else:
                    producto["imagenes"] = [f"/static/img/{img}"]

        producto["id"] = i

    return lista_productos


# ================= PRODUCTOS VENTAS =================
productos = [

{"nombre": "Pants Jogger Corte Suelto Deportivo Casual Echt 231107 Xsh",
 "precio": 249,
 "imagenes": ["1.11.webp","1.12.webp","1.13.webp","1.14.webp",],
 "tipo": "ropa",
 "tallas": ["M","L","XL"],
 "colores": ["Negro","Gris","Azul"],
 "pz": True},

{"nombre": "Leggins Mujer Tipo Campana Para Yoga Y Gimnacio",
 "precio": 229,
 "imagen": ["2.22.webp","2.24.webp",],
 "tipo": "ropa",
 "tallas": ["S","M","L","XL","XLL"],
 "colores": ["Negro","Morado","Azul Marino","Azul Cielo"],
 "pz": True},

{"nombre": "Leggings Deportivos Mujer Licras Mallas Levanta Gluteos Gym",
 "precio": 249,
 "imagen": ["3.33.webp","3.34.webp"],
 "tipo": "ropa",
 "tallas": ["M","L","XL","2XL"],
 "colores": ["Negro"],
 "pz": True},

{"nombre": "Playera Deportiva Secado Rápid Larga Mujer Sugarzoon",
 "precio": 169,
 "imagen": ["3.webp","3.01.webp"],
 "tipo": "ropa",
 "tallas": ["S","M","L","XL"],
 "colores": ["Negro","Azul"],
 "pz": True},

{"nombre": "Playera Para Mujer Dry Fit Gym Deportiva Ligera",
 "precio": 149,
 "imagen": ["15.webp","15.6.webp"],
 "tipo": "ropa",
 "tallas": ["S","M","L"],
 "colores": ["Negro","Verde Agua","Blanca","Naranja","Roja"],
 "pz": True},

{"nombre": "Playera Deportiva Para Hombre Licra Para Gym",
 "precio": 149,
 "imagen": ["9.9.webp","99.webp"],
 "tipo": "ropa",
 "tallas": ["CH","M","G","EG"],
 "colores": ["Negro","Blanco","Azul Marino","Rojo"],
 "pz": True},

{"nombre": "Sudaderas Hoodie Capucha Hombre Felpa Gruesa",
 "precio": 259,
 "imagen": ["16.webp","166.webp","1666.webp"],
 "tipo": "ropa",
 "tallas": ["M","L","XL"],
 "colores": ["Negro","Gris"],
 "pz": True},

{"nombre": "Strap De 65 Cm Para Gimnasio",
 "precio": 99,
 "imagen": ["4.webp"],
 "tipo": "accesorio",
 "tallas": [],
 "colores": ["Negro"],
 "pz": True},

{"nombre": "Muñequeras Para Gym Crossfit Fitness",
 "precio": 99,
 "imagen": ["5.webp","44.webp"],
 "tipo": "accesorio",
 "tallas": [],
 "colores": ["Negro Con Griz","Azul Con Negro"],
 "pz": True},

{"nombre": "Vaso Mezclador Multifuncional",
 "precio": 149,
 "imagen": ["66.webp","666.webp"],
 "tipo": "accesorio",
 "tallas": [],
 "colores": ["Negro","Morado","Rojo"],
 "pz": True},

{"nombre": "Botella Agua Mujer 1.2l",
 "precio": 269,
 "imagen": ["7.webp","77.webp","777.webp"],
 "tipo": "accesorio",
 "tallas": ["1.2L"],
 "colores": ["Crema","Lila","Rosa Claro "],
 "pz": True},

{"nombre": "Guantes Para Gimnasio Tácticos",
 "precio": 189,
 "imagen": ["8.webp","88.webp","888.webp"],
 "tipo": "accesorio",
 "tallas": ["M","L","XL"],
 "colores": ["Negro","Negro Con Azul","Negro Con Rosa"],
 "pz": True}

]


# ================= PRODUCTOS ENCARGO =================
productos_encargo = [

{"nombre": "Playera G Shark Onyx 5.0",
 "precio": 649,
 "imagen": ["10.webp","111.webp","1111.webp"],
 "tipo": "ropa",
 "tallas": ["G","XG","2XL"],
 "colores": ["Negro V2","Negro Con Griz","Negro Con Azul"],
 "pz": True},

{"nombre": "Playera Dragon 4009 Golds Gym",
 "precio": 649,
 "imagen": ["11.webp","122.webp","1222.webp","12222.webp",],
 "tipo": "ropa",
 "tallas": ["L","XL","XLL"],
 "colores": ["Negro","Griz","Arena"],
 "pz": True},

{"nombre": "Playera Compresión Bersek",
 "precio": 399,
 "imagen": ["12.webp","100.webp","1000.webp","10000.webp",],
 "tipo": "ropa",
 "tallas": ["S","M","L"],
 "colores": ["Negro Con Rojo","Azul Con Rojo","Negro Con Blanco"],
 "pz": True},

{"nombre": "Conjunto Mujer Camiseta y Pantalón",
 "precio": 299,
 "imagen": ["13.webp","133.webp","1333.webp",],
 "tipo": "ropa",
 "tallas": ["M","G","XL"],
 "colores": ["Negro","Blanco"],
 "pz": True},

{"nombre": "Conjunto De Manga Larga Y Pantalones DE Dama Para Entrenar",
 "precio": 349,
 "imagen": ["17.webp","177.webp","1777.webp","17777.webp",],
 "tipo": "ropa",
 "tallas": ["M","L","XL"],
 "colores": ["Negro","Griz","Marron Claro"],
 "pz": True}

]

productos = agregar_ruta_imagen(productos)
productos_encargo = agregar_ruta_imagen(productos_encargo)


@app.route("/")
def ventas():
    return render_template("index.html", productos=productos, pagina="ventas")

@app.route("/encargo")
def encargo():
    return render_template("index.html", productos=productos_encargo, pagina="encargo")

@app.route("/producto/<tipo>/<int:id>")
def producto(tipo, id):
    if tipo == "ventas":
        lista = productos
    else:
        lista = productos_encargo

    if id >= len(lista):
        abort(404)

    return render_template("producto.html", producto=lista[id], tipo=tipo)


if __name__ == "__main__":
    app.run(debug=True)