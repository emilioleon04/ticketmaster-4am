import os

# ================= CONFIGURATION =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "inserts", "7_sold_out.sql")

TARGET_ARTISTS = [
    "Dua Lipa",
    "Bad Bunny",
    "My Chemical Romance",
    "AC/DC",
    "Iron Maiden",
    "The Weeknd"
]

def generate_sql():
    print("Generating Sold Out Simulation SQL script...")
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("-- GENERATED SOLD OUT SIMULATION\n")
        f.write(f"-- Applied to: {', '.join(TARGET_ARTISTS)}\n\n")
        
        # Reset sequences
        f.write("SELECT setval('orden_compra_orden_compra_id_seq', COALESCE((SELECT MAX(orden_compra_id) FROM orden_compra), 1) + 1, false);\n")
        f.write("SELECT setval('boleto_boleto_id_seq', COALESCE((SELECT MAX(boleto_id) FROM boleto), 1) + 1, false);\n\n")
        
        f.write("DO $$\n")
        f.write("DECLARE\n")
        f.write("    evt_rec RECORD;\n")
        f.write("    seat_rec RECORD;\n")
        f.write("    client_id INT;\n")
        f.write("    order_id INT;\n")
        f.write("    seat_price DECIMAL(10,2);\n")
        f.write("    seats_to_buy INT;\n")
        f.write("    seats_bought INT;\n")
        f.write("    total_amount DECIMAL(10,2);\n")
        f.write("    temp_seats INT[];\n")
        f.write("    s_id INT;\n")
        f.write("    conditions TEXT;\n")
        f.write("BEGIN\n")
        
        # Build conditions
        conditions = " OR ".join([f"ao.nombre_artista_org ILIKE '%{art}%' OR e.nombre ILIKE '%{art}%'" for art in TARGET_ARTISTS])
        
        f.write("    -- Iterate over target events\n")
        f.write("    FOR evt_rec IN \n")
        f.write("        SELECT e.evento_id, e.nombre \n")
        f.write("        FROM evento e\n")
        f.write("        LEFT JOIN artista_organizacion ao ON e.artista_org_id = ao.artista_org_id\n")
        f.write(f"        WHERE {conditions}\n")
        f.write("    LOOP\n")
        f.write("        RAISE NOTICE 'Selling out event: %', evt_rec.nombre;\n")
        
        f.write("        -- Loop until no seats left\n")
        f.write("        LOOP\n")
        f.write("            -- Pick a random client\n")
        f.write("            SELECT cliente_id INTO client_id FROM cliente ORDER BY RANDOM() LIMIT 1;\n")
        
        f.write("            -- Decide how many tickets to buy (1 to 6)\n")
        f.write("            seats_to_buy := floor(random() * 6 + 1)::int;\n")
        
        f.write("            -- Find available seats for this event\n")
        f.write("            -- We need to join seat -> section -> plano_evento -> event\n")
        f.write("            -- And get price from asiento_precio -> lista_precio\n")
        f.write("            SELECT array_agg(a.asiento_id) INTO temp_seats\n")
        f.write("            FROM asiento a\n")
        f.write("            JOIN seccion s ON a.seccion_id = s.seccion_id\n")
        f.write("            JOIN plano_evento pe ON s.plano_evento_id = pe.plano_evento_id\n")
        f.write("            WHERE pe.evento_id = evt_rec.evento_id AND a.disponible = true\n")
        f.write("            LIMIT seats_to_buy;\n")
        
        f.write("            -- Exit if no seats left\n")
        f.write("            IF temp_seats IS NULL OR array_length(temp_seats, 1) IS NULL THEN\n")
        f.write("                EXIT;\n")
        f.write("            END IF;\n")
        
        f.write("            -- Calculate total (simplified, taking average price or specific price)\n")
        f.write("            total_amount := 0;\n")
        
        f.write("            -- Create Order\n")
        f.write("            INSERT INTO orden_compra (fecha_compra, total, cliente_id, metodo_pago_id, estatus)\n")
        f.write("            VALUES (NOW(), 0, client_id, 1, 'completada') RETURNING orden_compra_id INTO order_id;\n")
        
        f.write("            -- Process each seat\n")
        f.write("            FOREACH s_id IN ARRAY temp_seats LOOP\n")
        f.write("                -- Get price\n")
        f.write("                SELECT lp.precio_base INTO seat_price\n")
        f.write("                FROM asiento_precio ap\n")
        f.write("                JOIN lista_precio lp ON ap.lista_precio_id = lp.lista_precio_id\n")
        f.write("                WHERE ap.asiento_id = s_id LIMIT 1;\n")
        
        f.write("                IF seat_price IS NULL THEN seat_price := 1000.00; END IF;\n")
        
        f.write("                -- Create Boleto\n")
        f.write("                INSERT INTO boleto (precio_final, estado, asiento_id, orden_compra_id)\n")
        f.write("                VALUES (seat_price, 'vendido', s_id, order_id);\n")
        
        f.write("                -- Update Seat availability\n")
        f.write("                UPDATE asiento SET disponible = false WHERE asiento_id = s_id;\n")
        
        f.write("                total_amount := total_amount + seat_price;\n")
        f.write("            END LOOP;\n")
        
        f.write("            -- Update Order Total\n")
        f.write("            UPDATE orden_compra SET total = total_amount WHERE orden_compra_id = order_id;\n")
        
        f.write("            -- Commit every 100 orders? No, PL/pgSQL is one transaction.\n")
        f.write("            -- But for performance, this loop is fine for a few thousand seats.\n")
        f.write("            -- For 40k seats, it might be slow but robust.\n")
        
        f.write("        END LOOP;\n")
        f.write("    END LOOP;\n")
        f.write("END $$;\n")

    print(f"Done! File: {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_sql()
