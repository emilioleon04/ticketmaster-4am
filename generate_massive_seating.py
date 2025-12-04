import os

# ================= CONFIGURATION =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "inserts", "6_massive_seating.sql")

# Artists to apply massive seating
TARGET_ARTISTS = [
    "Dua Lipa",
    "My Chemical Romance",
    "AC/DC",
    "Iron Maiden",
    "The Weeknd"
]

def generate_sql():
    print("Generating Massive Seating SQL script...")
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("-- GENERATED MASSIVE SEATING (General A & B)\n")
        f.write(f"-- Applied to: {', '.join(TARGET_ARTISTS)}\n\n")
        
        # Reset sequences just in case
        f.write("SELECT setval('lista_precio_lista_precio_id_seq', COALESCE((SELECT MAX(lista_precio_id) FROM lista_precio), 1) + 1, false);\n")
        f.write("SELECT setval('seccion_seccion_id_seq', COALESCE((SELECT MAX(seccion_id) FROM seccion), 1) + 1, false);\n")
        f.write("SELECT setval('asiento_asiento_id_seq', COALESCE((SELECT MAX(asiento_id) FROM asiento), 1) + 1, false);\n")
        f.write("SELECT setval('asiento_precio_asiento_precio_id_seq', COALESCE((SELECT MAX(asiento_precio_id) FROM asiento_precio), 1) + 1, false);\n\n")
        
        f.write("DO $$\n")
        f.write("DECLARE\n")
        f.write("    evt_rec RECORD;\n")
        f.write("    plano_evt_id INT;\n")
        f.write("    sec_a_id INT;\n")
        f.write("    sec_b_id INT;\n")
        f.write("    lp_a_id INT;\n")
        f.write("    lp_b_id INT;\n")
        f.write("BEGIN\n")
        
        # Build the OR condition for the query
        conditions = " OR ".join([f"ao.nombre_artista_org ILIKE '%{art}%' OR e.nombre ILIKE '%{art}%'" for art in TARGET_ARTISTS])
        
        f.write("    -- Iterate over events matching target artists\n")
        f.write("    FOR evt_rec IN \n")
        f.write("        SELECT e.evento_id, pe.plano_evento_id, e.nombre \n")
        f.write("        FROM evento e\n")
        f.write("        JOIN plano_evento pe ON e.evento_id = pe.evento_id\n")
        f.write("        LEFT JOIN artista_organizacion ao ON e.artista_org_id = ao.artista_org_id\n")
        f.write(f"        WHERE ({conditions}) AND e.nombre NOT ILIKE '%Estacionamiento%'\n")
        f.write("    LOOP\n")
        f.write("        RAISE NOTICE 'Processing event: %', evt_rec.nombre;\n")
        f.write("        plano_evt_id := evt_rec.plano_evento_id;\n\n")
        
        f.write("        -- Check if General A already exists to avoid duplicates\n")
        f.write("        PERFORM 1 FROM seccion WHERE nombre = 'General A' AND plano_evento_id = plano_evt_id;\n")
        f.write("        IF NOT FOUND THEN\n")
        
        f.write("            -- 1. Create Price Lists (General A & B)\n")
        f.write("            INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id)\n")
        f.write("            VALUES ('General A', 'Venta General', 'GEN-A', 3500.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_a_id;\n\n")
        
        f.write("            INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id)\n")
        f.write("            VALUES ('General B', 'Venta General', 'GEN-B', 2000.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_b_id;\n\n")

        f.write("            -- 2. Create Section General A (19,208 capacity)\n")
        f.write("            INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) \n")
        f.write("            VALUES ('General A', 'Pista', 'Puerta 6', plano_evt_id) RETURNING seccion_id INTO sec_a_id;\n\n")
        
        f.write("            -- 3. Generate Seats for General A (Batch Insert)\n")
        f.write("            INSERT INTO asiento (fila, numero, disponible, seccion_id)\n")
        f.write("            SELECT 'GEN', generate_series(1, 19208)::TEXT, true, sec_a_id;\n\n")
        
        f.write("            -- 4. Link Prices for General A\n")
        f.write("            INSERT INTO asiento_precio (asiento_id, lista_precio_id)\n")
        f.write("            SELECT asiento_id, lp_a_id FROM asiento WHERE seccion_id = sec_a_id;\n\n")

        f.write("            -- 5. Create Section General B (19,208 capacity)\n")
        f.write("            INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) \n")
        f.write("            VALUES ('General B', 'Pista', 'Puerta 7', plano_evt_id) RETURNING seccion_id INTO sec_b_id;\n\n")
        
        f.write("            -- 6. Generate Seats for General B (Batch Insert)\n")
        f.write("            INSERT INTO asiento (fila, numero, disponible, seccion_id)\n")
        f.write("            SELECT 'GEN', generate_series(1, 19208)::TEXT, true, sec_b_id;\n\n")
        
        f.write("            -- 7. Link Prices for General B\n")
        f.write("            INSERT INTO asiento_precio (asiento_id, lista_precio_id)\n")
        f.write("            SELECT asiento_id, lp_b_id FROM asiento WHERE seccion_id = sec_b_id;\n\n")
        
        f.write("        ELSE\n")
        f.write("            RAISE NOTICE 'Sections General A/B already exist for event %', evt_rec.nombre;\n")
        f.write("        END IF;\n")
        
        f.write("    END LOOP;\n")
        f.write("END $$;\n")

    print(f"Done! File: {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_sql()
