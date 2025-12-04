import random
import os
from datetime import datetime, timedelta
from faker import Faker

# ================= CONFIGURATION =================
OUTPUT_FILE = "inserts/17_clientes_resenas.sql"
NUM_CLIENTS = 3000
NUM_REVIEWS = 3500
BATCH_SIZE = 1000

# Start IDs (Assuming tables are empty or we want to start here)
# If tables are SERIAL, we can insert explicit IDs and then update sequence.
START_ID = 1 

fake = Faker('es_MX')

# ================= DATA GENERATION HELPERS =================

def escape_sql(val):
    if val is None:
        return "NULL"
    if isinstance(val, (int, float)):
        return str(val)
    if isinstance(val, bool):
        return "TRUE" if val else "FALSE"
    # String escaping for SQL
    return "'" + str(val).replace("'", "''") + "'"

def generate_sql_file():
    print("--- GENERATING CLEAN SQL DATA ---")
    
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    
    # Data Containers
    clients = []
    carteras = []
    metodos = []
    tarjetas = []
    regalos = []
    direcciones = []
    favoritos = []
    resenas = []
    promociones = []
    precios_promocion = []
    cupones = []

    # ID Counters
    client_id_counter = START_ID
    cartera_id_counter = START_ID
    metodo_id_counter = START_ID
    fact_id_counter = START_ID
    resena_id_counter = START_ID
    promo_id_counter = START_ID
    pp_id_counter = START_ID
    cupon_id_counter = START_ID

    # --- 1. CLIENTS & RELATED ---
    print(f"Generating {NUM_CLIENTS} clients...")
    for _ in range(NUM_CLIENTS):
        # Client Data
        c_id = client_id_counter
        cart_id = cartera_id_counter
        
        fn = fake.first_name()
        ln = fake.last_name()
        email = f"{fn.lower()}.{ln.lower()}{c_id}@example.com" # Simple email
        phone = f"55{random.randint(10000000, 99999999)}"
        pwd = "password123"
        cp = fake.postcode()
        
        # Add Client
        clients.append((c_id, fn, ln, email, phone, 'México', cp, pwd, cart_id))
        
        # Add Wallet
        carteras.append((cart_id, c_id))
        
        # Add Payment Methods (1-2 per client)
        for _ in range(random.randint(1, 2)):
            m_id = metodo_id_counter
            is_card = random.random() < 0.8
            
            if is_card:
                tipo = random.choice(['Tarjeta de Crédito', 'Tarjeta de Débito'])
                metodos.append((m_id, tipo, cart_id))
                
                # Card Details
                num = fake.credit_card_number(card_type=None)
                cvv = str(random.randint(100, 999))
                exp = fake.future_date(end_date="+3y").strftime("%Y-%m-%d")
                titular = f"{fn} {ln}"
                
                tarjetas.append((m_id, num, 'México', cp, cvv, titular, 'CDMX', 'Av. Reforma', '', exp))
            else:
                metodos.append((m_id, 'Tarjeta Regalo', cart_id))
                saldo = random.choice([200, 500, 1000])
                now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                regalos.append((m_id, now, saldo, saldo))
            
            metodo_id_counter += 1

        # Add Billing Address
        f_id = fact_id_counter
        addr = fake.street_address()
        col = fake.street_name() # Fake colonia
        direcciones.append((f_id, addr, col, 'México', 'CDMX', cp, cart_id))
        fact_id_counter += 1
        
        # Add Favorites (0-3)
        for _ in range(random.randint(0, 3)):
            # Random artist ID 1-500
            aid = random.randint(1, 500)
            favoritos.append((c_id, aid))

        client_id_counter += 1
        cartera_id_counter += 1

    # --- 2. REVIEWS ---
    print(f"Generating {NUM_REVIEWS} reviews...")
    for _ in range(NUM_REVIEWS):
        r_id = resena_id_counter
        rating = random.randint(1, 5)
        author = fake.name()
        title = fake.sentence(nb_words=3)
        desc = fake.text(max_nb_chars=100)
        date = fake.past_date(start_date="-1y").strftime("%Y-%m-%d %H:%M:%S")
        aid = random.randint(1, 500)
        
        resenas.append((r_id, rating, author, title, desc, date, 'aprobada', aid))
        resena_id_counter += 1

    # --- 3. PROMOS & COUPONS ---
    print("Generating promos...")
    # Static Promos
    promos_data = [
        ("Jueves 2x1", "2x1 en boletos", "2x1", 0.5, 1000),
        ("Descuento Citibanamex", "30% off", "descuento", 0.3, 5000),
        ("Buen Fin", "20% off total", "descuento", 0.2, 10000)
    ]
    
    for p in promos_data:
        pid = promo_id_counter
        promociones.append((pid, p[0], p[1], p[2], p[3], p[4], '2024-01-01', '2025-12-31'))
        
        # Link to price lists 1-20
        for pl_id in range(1, 21):
            pp_id = pp_id_counter
            precios_promocion.append((pp_id, 500, 100, True, pid, pl_id))
            pp_id_counter += 1
            
        promo_id_counter += 1

    # Static Coupons
    coupons_data = [
        ("WELCOME10", "10% off", "porcentaje", 0.1, 1000),
        ("BDAY500", "$500 gift", "monto", 500, 500)
    ]
    
    for c in coupons_data:
        cid = cupon_id_counter
        cupones.append((cid, c[0], c[1], c[2], c[3], '2024-01-01', '2025-12-31', c[4], 1, True, True, None))
        cupon_id_counter += 1

    # --- 4. WRITE SQL FILE ---
    print("Writing SQL file...")
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("-- GENERATED DATA\n")
        
        # Helper to write chunks
        def write_chunk(table, cols, rows):
            if not rows: return
            
            # Split into chunks of BATCH_SIZE
            for i in range(0, len(rows), BATCH_SIZE):
                chunk = rows[i:i + BATCH_SIZE]
                f.write(f"INSERT INTO {table} ({', '.join(cols)}) VALUES\n")
                
                values_list = []
                for row in chunk:
                    escaped = [escape_sql(x) for x in row]
                    values_list.append(f"({', '.join(escaped)})")
                
                f.write(",\n".join(values_list))
                f.write(";\n\n")

        # 1. Insert Clients with NULL cartera_id first to avoid FK violation
        # We create a temporary list where cartera_id is NULL
        clients_init = []
        for c in clients:
            # c = (id, fn, ln, email, phone, country, cp, pwd, cartera_id)
            # Replace last element (cartera_id) with None
            clients_init.append(c[:-1] + (None,))
            
        write_chunk("cliente", ["cliente_id", "nombre", "apellido", "correo_electronico", "num_telefono", "pais", "codigo_postal", "contrasena", "cartera_id"], clients_init)
        
        # 2. Insert Carteras (now client exists)
        write_chunk("cartera", ["cartera_id", "cliente_id"], carteras)
        
        # 3. Update Clients with correct cartera_id
        # We can do this in batch using a temporary table or multiple UPDATEs.
        # For simplicity and standard SQL, let's use a multi-row UPDATE via FROM VALUES (Postgres specific but efficient)
        # UPDATE cliente AS c SET cartera_id = v.cartera_id FROM (VALUES (1, 1), (2, 2)...) AS v(client_id, cartera_id) WHERE c.cliente_id = v.client_id;
        
        if clients:
            f.write("-- UPDATE CLIENTS WITH CARTERA_ID\n")
            # Chunk updates too
            for i in range(0, len(clients), BATCH_SIZE):
                chunk = clients[i:i + BATCH_SIZE]
                values_list = []
                for row in chunk:
                    # row[0] is client_id, row[8] is cartera_id
                    values_list.append(f"({row[0]}, {row[8]})")
                
                f.write("UPDATE cliente AS c SET cartera_id = v.cart_id FROM (VALUES \n")
                f.write(",\n".join(values_list))
                f.write("\n) AS v(cli_id, cart_id) WHERE c.cliente_id = v.cli_id;\n\n")

        write_chunk("metodo_pago", ["metodo_id", "tipo", "cartera_id"], metodos)
        write_chunk("tarjeta", ["metodo_id", "numero_tarjeta", "pais", "codigo_postal", "cvv", "nombre_titular", "ciudad", "direccion", "direccion2", "fecha_expiracion"], tarjetas)
        write_chunk("tarjeta_regalo", ["metodo_id", "fecha_creacion", "saldo", "saldo_restante"], regalos)
        write_chunk("direccion_facturacion", ["facturacion_id", "direccion", "direccion2", "pais", "ciudad", "codigo_postal", "cartera_id"], direcciones)
        write_chunk("favorito", ["cliente_id", "artista_org_id"], favoritos)
        write_chunk("resena", ["resena_id", "calificacion", "nombre_autor", "titulo", "descripcion", "fecha_hora", "status", "artista_org_id"], resenas)
        write_chunk("promocion", ["promocion_id", "nombre", "descripcion", "tipo", "valor", "limite_uso", "fecha_inicio", "fecha_fin"], promociones)
        write_chunk("precio_promocion", ["precio_promocion_id", "tope_descuento", "cantidad_max", "activo", "promocion_id", "lista_precio_id"], precios_promocion)
        write_chunk("cupon", ["cupon_id", "codigo", "descripcion", "tipo", "valor", "fecha_inicio", "fecha_fin", "limite_uso", "limite_uso_cliente", "activo", "aplica_total", "detalle_carrito_id"], cupones)

        # Update Sequences (Critical for SERIAL columns)
        f.write(f"SELECT setval('cliente_cliente_id_seq', {client_id_counter}, true);\n")
        f.write(f"SELECT setval('cartera_cartera_id_seq', {cartera_id_counter}, true);\n")
        f.write(f"SELECT setval('metodo_pago_metodo_id_seq', {metodo_id_counter}, true);\n")
        f.write(f"SELECT setval('direccion_facturacion_facturacion_id_seq', {fact_id_counter}, true);\n")
        f.write(f"SELECT setval('resena_resena_id_seq', {resena_id_counter}, true);\n")
        f.write(f"SELECT setval('promocion_promocion_id_seq', {promo_id_counter}, true);\n")
        f.write(f"SELECT setval('precio_promocion_precio_promocion_id_seq', {pp_id_counter}, true);\n")
        f.write(f"SELECT setval('cupon_cupon_id_seq', {cupon_id_counter}, true);\n")

    print(f"Done! File: {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_sql_file()
