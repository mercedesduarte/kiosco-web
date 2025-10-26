document.addEventListener('DOMContentLoaded', function() {
    console.log('🔧 Inicializando aplicación...');
    
    // Elementos DOM básicos
    const elementos = {
        contenedorProductos: document.getElementById('contenedor-productos'),
        contenedorDestacados: document.getElementById('contenedor-destacados'),
        filtroCategoria: document.getElementById('filtro-categoria')
    };
    
    // Cargar datos iniciales
    cargarCategorias();
    cargarProductos();
    cargarDestacados();
    
    // Event listeners
    if (elementos.filtroCategoria) {
        elementos.filtroCategoria.addEventListener('change', cargarProductos);
    }
    
    function cargarCategorias() {
        console.log('📂 Cargando categorías...');
        fetch('/api/categorias')
            .then(response => response.json())
            .then(categorias => {
                console.log('✅ Categorías cargadas:', categorias);
                if (elementos.filtroCategoria) {
                    categorias.forEach(cat => {
                        const option = document.createElement('option');
                        option.value = cat;
                        option.textContent = cat;
                        elementos.filtroCategoria.appendChild(option);
                    });
                }
            })
            .catch(error => {
                console.error('❌ Error cargando categorías:', error);
            });
    }
    
    function cargarProductos() {
        console.log('📦 Cargando productos...');
        const categoria = elementos.filtroCategoria ? elementos.filtroCategoria.value : '';
        let url = '/api/productos';
        
        if (categoria) {
            url += `?categoria=${categoria}`;
        }
        
        fetch(url)
            .then(response => response.json())
            .then(productos => {
                console.log('✅ Productos cargados:', productos);
                mostrarProductos(productos, elementos.contenedorProductos);
            })
            .catch(error => {
                console.error('❌ Error cargando productos:', error);
                mostrarError(elementos.contenedorProductos, 'Error cargando productos');
            });
    }
    
    function cargarDestacados() {
        console.log('⭐ Cargando destacados...');
        fetch('/api/productos/destacados')
            .then(response => response.json())
            .then(productos => {
                console.log('✅ Destacados cargados:', productos);
                mostrarProductos(productos, elementos.contenedorDestacados, true);
            })
            .catch(error => {
                console.error('❌ Error cargando destacados:', error);
                mostrarError(elementos.contenedorDestacados, 'Error cargando destacados');
            });
    }
    
    function mostrarProductos(productos, contenedor, esDestacado = false) {
        if (!contenedor) return;
        
        contenedor.innerHTML = '';
        
        if (productos.length === 0) {
            contenedor.innerHTML = '<div class="empty">No hay productos</div>';
            return;
        }
        
        productos.forEach((producto, index) => {
            const card = document.createElement('div');
            card.className = 'product-card';
            card.innerHTML = `
                <div class="product-image">
                    <img src="https://images.unsplash.com/photo-1577221084712-45b0445d2b00?w=300&h=200&fit=crop" alt="${producto.nombre}">
                </div>
                <div class="product-info">
                    <div class="product-category">${producto.categoria}</div>
                    <h3 class="product-name">${producto.nombre}</h3>
                    <p class="product-description">${producto.descripcion || 'Producto de calidad'}</p>
                    <div class="product-price">$${producto.precio}</div>
                    <div class="product-stock">Stock: ${producto.stock}</div>
                    <button class="btn btn-primary add-to-cart">
                        <i class="fas fa-cart-plus"></i> Agregar
                    </button>
                </div>
            `;
            
            contenedor.appendChild(card);
        });
    }
    
    function mostrarError(contenedor, mensaje) {
        if (!contenedor) return;
        contenedor.innerHTML = `
            <div class="error">
                <i class="fas fa-exclamation-triangle"></i>
                <h3>${mensaje}</h3>
                <button onclick="location.reload()">Reintentar</button>
            </div>
        `;
    }
});