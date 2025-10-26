import sqlite3
import os

def init_db():
    # Crear la base de datos si no existe
    conn = sqlite3.connect('kiosco.db')
    cursor = conn.cursor()
    
    # Crear tabla de productos si no existe
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            precio REAL NOT NULL,
            categoria TEXT NOT NULL,
            stock INTEGER NOT NULL,
            imagen TEXT,
            destacado BOOLEAN DEFAULT 0,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Verificar si la tabla está vacía
    cursor.execute('SELECT COUNT(*) FROM productos')
    count = cursor.fetchone()[0]
    
    if count == 0:
        # Insertar datos de ejemplo más realistas
        productos_ejemplo = [
            # Bebidas
            ('Coca Cola 500ml', 'Refresco de cola 500ml', 450, 'Bebidas', 20, 'bebida-cocacola.jpg', 1),
            ('Pepsi 500ml', 'Refresco de pepsi 500ml', 420, 'Bebidas', 15, 'bebida-pepsi.jpg', 0),
            ('Agua Villavicencio', 'Agua mineral 500ml', 300, 'Bebidas', 22, 'bebida-agua.jpg', 0),
            ('Fernet Branca', 'Bebida alcohólica 750ml', 1200, 'Bebidas', 5, 'bebida-fernet.jpg', 1),
            ('Vino Toro', 'Vino tinto 750ml', 650, 'Bebidas', 7, 'bebida-vino.jpg', 0),
            ('Jugo Cepita', 'Jugo de naranja 1L', 380, 'Bebidas', 12, 'bebida-jugo.jpg', 0),
            
            # Golosinas
            ('Alfajor Jorgito', 'Alfajor triple', 250, 'Golosinas', 30, 'golosina-jorgito.jpg', 1),
            ('Chocolate Milka', 'Tableta de chocolate', 380, 'Golosinas', 12, 'golosina-milka.jpg', 1),
            ('Galletas Oreo', 'Galletas con relleno', 280, 'Golosinas', 16, 'golosina-oreo.jpg', 0),
            ('Chicles Beldent', 'Chicles de menta', 150, 'Golosinas', 35, 'golosina-beldent.jpg', 0),
            ('Caramelos Menthoplus', 'Caramelos de menta', 120, 'Golosinas', 40, 'golosina-menthoplus.jpg', 0),
            ('Chupetín Pop', 'Chupetín surtido', 80, 'Golosinas', 50, 'golosina-pop.jpg', 0),
            
            # Snacks
            ('Papas Lays', 'Papas fritas', 320, 'Snacks', 25, 'snack-lays.jpg', 1),
            ('Pritty', 'Snack de maíz', 180, 'Snacks', 18, 'snack-pritty.jpg', 0),
            ('Barra Cereal', 'Barra de cereal integral', 200, 'Snacks', 14, 'snack-barra.jpg', 0),
            ('Mani Salado', 'Mani con sal 50g', 220, 'Snacks', 20, 'snack-mani.jpg', 0),
            
            # Tabaco
            ('Cigarrillos Marlboro', 'Cigarrillos rojos', 850, 'Tabaco', 10, 'tabaco-marlboro.jpg', 1),
            ('Cigarrillos Lucky', 'Cigarrillos azules', 820, 'Tabaco', 8, 'tabaco-lucky.jpg', 0)
        ]
        
        cursor.executemany('''
            INSERT INTO productos (nombre, descripcion, precio, categoria, stock, imagen, destacado)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', productos_ejemplo)
        
        print("Datos de ejemplo insertados en la base de datos")
    
    conn.commit()
    conn.close()
    return sqlite3.connect('kiosco.db') 