import random
import os
from datetime import datetime, timedelta
from faker import Faker

# ================= CONFIGURATION =================
OUTPUT_FILE = "inserts/17_clientes_resenas.sql"
NUM_CLIENTS = 3000
NUM_REVIEWS = 3500
BATCH_SIZE = 1000  # Rows per INSERT statement

START_CLIENT_ID = 500000
START_CARTERA_ID = 500000
START_METODO_ID = 500000
START_FACTURACION_ID = 500000
START_RESENA_ID = 500000
START_PROMOCION_ID = 500000
START_PRECIO_PROMOCION_ID = 500000
START_CUPON_ID = 500000

# Initialize Faker with Mexico locale
fake = Faker('es_MX')

# Artist Specific Reviews
artist_reviews = {
    "Luis Miguel": [
        ("El Sol nunca decepciona", "Increíble voz y presencia escénica, cantó todos los éxitos."),
        ("Producción impecable", "El mariachi fue lo mejor de la noche."),
        ("Un poco tarde", "Empezó tarde pero valió la pena cada segundo."),
        ("Eterno Luis Mi", "La mejor noche de mi vida, lloré con La Incondicional.")
    ],
    "Banda MS": [
        ("Gran ambiente", "No dejamos de bailar en toda la noche."),
        ("Qué voz de Walo", "Se escuchan igual o mejor que en el disco."),
        ("Puro sentimiento", "Las románticas estuvieron increíbles.")
    ],
    "Metallica": [
        ("Brutal", "La energía de esta banda es de otro planeta."),
        ("Master of Puppets!", "El solo de guitarra fue legendario."),
        ("Mucho slam", "El mejor concierto de metal al que he ido.")
    ],
    "Bad Bunny": [
        ("YHLQMDLG", "El conejo malo la rompió, perreo hasta el suelo."),
        ("Show visual", "Las luces y el escenario volador estuvieron top."),
        ("Sin voz", "Me quedé afónico de tanto gritar.")
    ],
    "Taylor Swift": [
        ("The Eras Tour", "3 horas de pura magia, recorrió toda su carrera."),
        ("Swiftie forever", "El intercambio de brazaletes fue muy lindo."),
        ("Producción nivel dios", "Cada era tenía su propia escenografía increíble.")
    ],
    "Coldplay": [
        ("Mágico", "Las pulseras de luces hacen que te sientas parte del show."),
        ("Lleno de color", "Una vibra muy positiva y llena de amor."),
        ("Fix You", "Lloré como bebé, fue hermoso.")
    ]
}

generic_positive = [
    ("Excelente evento", "Muy buena organización y el sonido estuvo perfecto."),
    ("Gran noche", "Me divertí mucho con mis amigos."),
    ("Recomendado", "Vale la pena el precio del boleto."),
    ("Buen show", "El artista interactuó mucho con el público.")
]

generic_negative = [
    ("Mala organización", "La entrada fue un caos y tardamos horas."),
    ("Sonido deficiente", "No se entendía nada de lo que cantaban."),
    ("Muy caro", "Para lo que ofrecieron, el precio fue excesivo."),
    ("Lugar incómodo", "Los asientos estaban muy pegados y sucios.")
]

def escape_sql(text):
    if text is None: return "NULL"
    if isinstance(text, (int, float)): return str(text)
    return "'" + str(text).replace("'", "''") + "'"

def write_batch(f, table, columns, data, conflict_action=""):
    if not data: return
    
    f.write(f"INSERT INTO {table} ({', '.join(columns)}) VALUES\n")
    
    rows = []
    for row in data:
        escaped_row = [escape_sql(val) for val in row]
        rows.append(f"({', '.join(escaped_row)})")
    
    f.write(",\n".join(rows))
    f.write(f"\n{conflict_action};\n\n")

def main():
    print("--- GENERATING CLIENTS, WALLETS, REVIEWS (BATCH SQL) ---")
    
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("-- GENERATED DATA FOR CLIENTS, WALLETS, REVIEWS (BATCHED)\n\n")

        # Counters
        client_id = START_CLIENT_ID
        cartera_id = START_CARTERA_ID
        metodo_id = START_METODO_ID
        fact_id = START_FACTURACION_ID
        resena_id = START_RESENA_ID
        promocion_id = START_PROMOCION_ID
        pp_id = START_PRECIO_PROMOCION_ID
        cupon_id = START_CUPON_ID

        # Buffers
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

        # 1. Generate Clients & Wallets
        print("Generating Clients...")
        for _ in range(NUM_CLIENTS):
            fn = fake.first_name()
            ln = fake.last_name()
            email = f"{fn.lower()}.{ln.lower()}{client_id}@{fake.free_email_domain()}".replace(" ", "")
            phone = f"55{fake.msisdn()[3:]}"
            cp = fake.postcode()
            pwd = "password123"
            
            curr_client_id = client_id
            curr_cartera_id = cartera_id
            
            clients.append([curr_client_id, fn, ln, email, phone, 'México', cp, pwd, curr_cartera_id])
            carteras.append([curr_cartera_id, curr_client_id])
            
            # Payment Methods
            num_methods = random.randint(1, 3)
            for _ in range(num_methods):
                is_card = random.random() < 0.8
                curr_metodo_id = metodo_id
                
                if is_card:
                    card_type_str = random.choice(['Tarjeta de Crédito', 'Tarjeta de Débito'])
                    metodos.append([curr_metodo_id, card_type_str, curr_cartera_id])
                    
                    num_tar = fake.credit_card_number(card_type=None)
                    cvv = fake.credit_card_security_code()
                    exp = fake.credit_card_expire(start="now", end="+3y", date_format="%Y-%m-%d")
                    addr = fake.street_address()
                    city = fake.city()
                    
                    tarjetas.append([curr_metodo_id, num_tar, 'México', cp, cvv, f"{fn} {ln}", city, addr, '', exp])
                else:
                    metodos.append([curr_metodo_id, 'Tarjeta Regalo', curr_cartera_id])
                    
                    saldo = random.choice([200, 500, 1000])
                    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    regalos.append([curr_metodo_id, now_str, saldo, saldo])
                
                metodo_id += 1
                
            # Billing Address
            addr = fake.street_address()
            city = fake.city()
            colonia = fake.secondary_address()
            direcciones.append([fact_id, addr, colonia, 'México', city, cp, curr_cartera_id])
            fact_id += 1
            
            # Favorites
            num_favs = random.randint(0, 5)
            fav_artists = random.sample(range(1, 100), num_favs)
            for aid in fav_artists:
                favoritos.append([curr_client_id, aid])

            client_id += 1
            cartera_id += 1

        # 2. Reviews
        print("Generating Reviews...")
        for _ in range(NUM_REVIEWS):
            if random.random() < 0.4:
                artist_name = random.choice(list(artist_reviews.keys()))
                review_pair = random.choice(artist_reviews[artist_name])
                title, desc = review_pair
                aid = random.randint(1, 525) 
            else:
                if random.random() < 0.8:
                    review_pair = random.choice(generic_positive)
                    rating = random.randint(4, 5)
                else:
                    review_pair = random.choice(generic_negative)
                    rating = random.randint(1, 3)
                title, desc = review_pair
                aid = random.randint(1, 525)

            author = fake.name()
            status = "aprobada"
            rev_date = fake.date_time_between(start_date='-1y', end_date='now').strftime("%Y-%m-%d %H:%M:%S")
            
            resenas.append([resena_id, rating, author, title, desc, rev_date, status, aid])
            resena_id += 1

        # 3. Promotions
        print("Generating Promotions...")
        promos = [
            ("Jueves 2x1", "Compra 2 boletos al precio de 1", "2x1", 0.50, 1000),
            ("Descuento Citibanamex", "30% de descuento con tarjetas Citibanamex", "descuento", 0.30, 5000),
            ("Preventa Fans", "Acceso anticipado y 10% off", "descuento", 0.10, 2000),
            ("Buen Fin", "20% de descuento en todo", "descuento", 0.20, 10000)
        ]
        
        for p_name, p_desc, p_tipo, p_val, p_lim in promos:
            promociones.append([promocion_id, p_name, p_desc, p_tipo, p_val, p_lim, "2024-01-01 00:00:00", "2026-12-31 23:59:59"])
            
            for i in range(1, 21): 
                precios_promocion.append([pp_id, 500.00, 100, True, promocion_id, i])
                pp_id += 1
                
            promocion_id += 1

        # 4. Coupons
        print("Generating Coupons...")
        coupons_data = [
            ("WELCOME10", "10% off first purchase", "porcentaje", 0.10, 1000),
            ("BDAY500", "$500 pesos de regalo", "monto", 500.00, 500),
            ("VIPACCESS", "Acceso VIP", "acceso", 0.00, 100)
        ]
        
        for c_code, c_desc, c_tipo, c_val, c_lim in coupons_data:
            cupones.append([cupon_id, c_code, c_desc, c_tipo, c_val, "2024-01-01 00:00:00", "2026-12-31 23:59:59", c_lim, 1, True, True, None])
            cupon_id += 1

        # WRITE BATCHES
        print("Writing to file...")
        
        # Helper to chunk list
        def chunker(seq, size):
            return (seq[pos:pos + size] for pos in range(0, len(seq), size))

        for chunk in chunker(clients, BATCH_SIZE):
            write_batch(f, "cliente", ["cliente_id", "nombre", "apellido", "correo_electronico", "num_telefono", "pais", "codigo_postal", "contrasena", "cartera_id"], chunk, "ON CONFLICT DO NOTHING", override_system=True)
            
        for chunk in chunker(carteras, BATCH_SIZE):
            write_batch(f, "cartera", ["cartera_id", "cliente_id"], chunk, "ON CONFLICT DO NOTHING", override_system=True)
            
        for chunk in chunker(metodos, BATCH_SIZE):
            write_batch(f, "metodo_pago", ["metodo_id", "tipo", "cartera_id"], chunk, override_system=True)
            
        for chunk in chunker(tarjetas, BATCH_SIZE):
            write_batch(f, "tarjeta", ["metodo_id", "numero_tarjeta", "pais", "codigo_postal", "cvv", "nombre_titular", "ciudad", "direccion", "direccion2", "fecha_expiracion"], chunk)
            
        for chunk in chunker(regalos, BATCH_SIZE):
            write_batch(f, "tarjeta_regalo", ["metodo_id", "fecha_creacion", "saldo", "saldo_restante"], chunk)
            
        for chunk in chunker(direcciones, BATCH_SIZE):
            write_batch(f, "direccion_facturacion", ["facturacion_id", "direccion", "direccion2", "pais", "ciudad", "codigo_postal", "cartera_id"], chunk, override_system=True)
            
        for chunk in chunker(favoritos, BATCH_SIZE):
            write_batch(f, "favorito", ["cliente_id", "artista_org_id"], chunk, "ON CONFLICT DO NOTHING")
            
        for chunk in chunker(resenas, BATCH_SIZE):
            write_batch(f, "resena", ["resena_id", "calificacion", "nombre_autor", "titulo", "descripcion", "fecha_hora", "status", "artista_org_id"], chunk, "ON CONFLICT DO NOTHING", override_system=True)
            
        write_batch(f, "promocion", ["promocion_id", "nombre", "descripcion", "tipo", "valor", "limite_uso", "fecha_inicio", "fecha_fin"], promociones, override_system=True)
        
        for chunk in chunker(precios_promocion, BATCH_SIZE):
            write_batch(f, "precio_promocion", ["precio_promocion_id", "tope_descuento", "cantidad_max", "activo", "promocion_id", "lista_precio_id"], chunk, override_system=True)
            
        write_batch(f, "cupon", ["cupon_id", "codigo", "descripcion", "tipo", "valor", "fecha_inicio", "fecha_fin", "limite_uso", "limite_uso_cliente", "activo", "aplica_total", "detalle_carrito_id"], cupones, override_system=True)

        # Update Sequences
        f.write(f"SELECT setval('cliente_cliente_id_seq', {client_id}, true);\n")
        f.write(f"SELECT setval('cartera_cartera_id_seq', {cartera_id}, true);\n")
        f.write(f"SELECT setval('metodo_pago_metodo_id_seq', {metodo_id}, true);\n")
        f.write(f"SELECT setval('direccion_facturacion_facturacion_id_seq', {fact_id}, true);\n")
        f.write(f"SELECT setval('resena_resena_id_seq', {resena_id}, true);\n")
        f.write(f"SELECT setval('promocion_promocion_id_seq', {promocion_id}, true);\n")
        f.write(f"SELECT setval('precio_promocion_precio_promocion_id_seq', {pp_id}, true);\n")
        f.write(f"SELECT setval('cupon_cupon_id_seq', {cupon_id}, true);\n")

    print(f"Generated Batch SQL file: {OUTPUT_FILE}")

import traceback

if __name__ == "__main__":
    try:
        main()
    except Exception:
        with open("error_log.txt", "w") as f:
            traceback.print_exc(file=f)
        print("Error occurred. Check error_log.txt")
