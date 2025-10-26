from flask import Flask, render_template, jsonify, request
import sqlite3
import os

app = Flask(__name__)

def init_db():
    """Inicializar la base de datos"""
    conn = sqlite3.connect('kiosco.db')
    cursor = conn.cursor()
    
    # Crear tabla si no existe
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            precio REAL NOT NULL,
            categoria TEXT NOT NULL,
            stock INTEGER NOT NULL,
            imagen TEXT,
            destacado BOOLEAN DEFAULT 0
        )
    ''')
    
    # Verificar si hay datos
    cursor.execute('SELECT COUNT(*) FROM productos')
    count = cursor.fetchone()[0]
    
    if count == 0:
        # Insertar datos de ejemplo
        productos = [
            # Bebidas
            ('Coca Cola 500ml', 'Refresco de cola', 450, 'Bebidas', 20, '', 1),
            ('Pepsi 500ml', 'Refresco de pepsi', 420, 'Bebidas', 15, '', 0),
            ('Agua Villavicencio', 'Agua mineral', 300, 'Bebidas', 22, '', 0),
            # Golosinas
            ('Alfajor Jorgito', 'Alfajor triple', 250, 'Golosinas', 30, '', 1),
            ('Chocolate Milka', 'Tableta chocolate', 380, 'Golosinas', 12, '', 1),
            ('Galletas Oreo', 'Galletas con relleno', 280, 'Golosinas', 16, '', 0),
            # Snacks
            ('Papas Lays', 'Papas fritas', 320, 'Snacks', 25, '', 1),
            ('Pritty', 'Snack de maíz', 180, 'Snacks', 18, '', 0),
        ]
        
        cursor.executemany('''
            INSERT INTO productos (nombre, descripcion, precio, categoria, stock, imagen, destacado)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', productos)
        
        print("✅ Datos de ejemplo insertados")
    
    conn.commit()
    conn.close()
    return True

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/productos')
def obtener_productos():
    conn = sqlite3.connect('kiosco.db')
    cursor = conn.cursor()
    
    categoria = request.args.get('categoria', '')
    destacados = request.args.get('destacados', '')
    
    query = "SELECT * FROM productos WHERE 1=1"
    params = []
    
    if categoria:
        query += " AND categoria = ?"
        params.append(categoria)
    
    if destacados:
        query += " AND destacado = 1"
    
    cursor.execute(query, params)
    productos = cursor.fetchall()
    conn.close()
    
    productos_json = []
    for p in productos:
        productos_json.append({
            'id': p[0],
            'nombre': p[1],
            'descripcion': p[2],
            'precio': p[3],
            'categoria': p[4],
            'stock': p[5],
            'imagen': p[6],
            'destacado': bool(p[7])
        })
    
    return jsonify(productos_json)

@app.route('/api/categorias')
def obtener_categorias():
    conn = sqlite3.connect('kiosco.db')
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT categoria FROM productos")
    categorias = [row[0] for row in cursor.fetchall()]
    conn.close()
    return jsonify(categorias)

@app.route('/api/productos/destacados')
def obtener_destacados():
    conn = sqlite3.connect('kiosco.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos WHERE destacado = 1 LIMIT 6")
    productos = cursor.fetchall()
    conn.close()
    
    productos_json = []
    for p in productos:
        productos_json.append({
            'id': p[0],
            'nombre': p[1],
            'descripcion': p[2],
            'precio': p[3],
            'categoria': p[4],
            'stock': p[5],
            'imagen': p[6],
            'destacado': bool(p[7])
        })
    
    return jsonify(productos_json)

if __name__ == '__main__':
    print("🚀 Iniciando servidor Flask...")
    init_db()
    print("✅ Base de datos inicializada")
    app.run(debug=True, host='0.0.0.0', port=5000)