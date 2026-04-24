from flask import Flask, render_template, request, redirect, url_for
import mariadb

app = Flask(__name__)

# CONFIGURACIÓN: Cambia 'IP_DE_TU_MARIADB' por la IP real de tu Máquina 1 
config = {
    'host': '192.168.56.10', 
    'user': 'web_user',
    'password': 'web_user',
    'database': 'oficio_y_origen'
}

def get_db_connection():
    return mariadb.connect(**config)

# 1. READ: Listar todos los productos (Página principal) 
@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Productos")
    productos = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('index.html', productos=productos)

# 2. CREATE: Añadir un nuevo producto 
@app.route('/add', methods=['POST'])
def add_producto():
    nombre = request.form['nombre']
    precio = request.form['precio']
    stock = request.form['stock']
    
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO Productos (nombre, precio, stock) VALUES (?, ?, ?)", (nombre, precio, stock))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('index'))

# 3. DELETE: Eliminar un producto 
@app.route('/delete/<int:id>')
def delete_producto(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM Productos WHERE id_producto = ?", (id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('index'))

# 4. SEARCH: Buscador con filtros complejos (Solo lectura) 
@app.route('/buscar', methods=['GET', 'POST'])
def buscar():
    resultados = []
    if request.method == 'POST':
        nombre_filtro = request.form.get('nombre', '')
        precio_max = request.form.get('precio', 9999)
        
        conn = get_db_connection()
        cur = conn.cursor(dictionary=True)
        # Consulta compleja: filtra por nombre y precio máximo 
        query = "SELECT * FROM Productos WHERE nombre LIKE ? AND precio <= ?"
        cur.execute(query, (f"%{nombre_filtro}%", precio_max))
        resultados = cur.fetchall()
        cur.close()
        conn.close()
    return render_template('buscar.html', productos=resultados)	

@app.route('/nuevo', methods=['GET', 'POST'])
def nuevo_producto():
    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = request.form['precio']
        stock = request.form['stock']
        id_art = request.form['id_artesano']
        id_cat = request.form['id_categoria']

        # Conectamos a la Máquina 1 para insertar
        conn = mysql.connector.connect(
            host="192.168.56.10",
            user="web_user",
            password="PasswordWeb123",
            database="oficio_y_origen"
        )
        cursor = conn.cursor()
        query = "INSERT INTO Productos (nombre, precio, stock, id_artesano, id_categoria) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (nombre, precio, stock, id_art, id_cat))
        conn.commit()
        cursor.close()
        conn.close()
        return "¡Producto guardado con éxito! <a href='/'>Volver</a>"

    return render_template('nuevo_producto.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = request.form['precio']
        # Usamos Productos con P mayúscula como tu DBeaver
        cur.execute("UPDATE Productos SET nombre=%s, precio=%s WHERE id_producto=%s", (nombre, precio, id))
        conn.commit()
        cur.close()
        conn.close()
        return redirect('/buscar') # Aquí vuelve atrás DESPUÉS de guardar

    # --- ESTO DEBE ESTAR FUERA DEL IF POST ---
    cur.execute("SELECT * FROM Productos WHERE id_producto = %s", (id,))
    producto = cur.fetchone()
    cur.close()
    conn.close()

    print(f"DEBUG: Intentando editar el producto ID: {id}")
    print(f"DEBUG: Datos encontrados: {producto}")

    if producto:
        return render_template('editar.html', p=producto)
    else:
        # Si no lo encuentra, te manda al inicio (por eso se te "va" la página)
        return redirect('/buscar')
