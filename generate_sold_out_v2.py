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
    print("Generating NITRO SOLD OUT Simulation SQL script (Random Folio)...")
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("-- GENERATED NITRO SOLD OUT SIMULATION (Random Folio)\n")
        f.write(f"-- Applied to: {', '.join(TARGET_ARTISTS)}\n\n")
        
        # Reset sequences
        f.write("SELECT setval('carrito_carrito_id_seq', COALESCE((SELECT MAX(carrito_id) FROM carrito), 1) + 1, false);\n")
        f.write("SELECT setval('transaccion_transaccion_id_seq', COALESCE((SELECT MAX(transaccion_id) FROM transaccion), 1) + 1, false);\n")
        f.write("SELECT setval('detalle_transaccion_detalle_txn_id_seq', COALESCE((SELECT MAX(detalle_txn_id) FROM detalle_transaccion), 1) + 1, false);\n")
        f.write("SELECT setval('boleto_boleto_id_seq', COALESCE((SELECT MAX(boleto_id) FROM boleto), 1) + 1, false);\n\n")
        
        f.write("DO $$\n")
        f.write("DECLARE\n")
        f.write("    v_total_boletos INTEGER;\n")
        f.write("    v_num_ordenes INTEGER;\n")
        f.write("    v_min_cliente INT;\n")
        f.write("    v_max_cliente INT;\n")
        f.write("    v_start_carrito_id INT;\n")
        f.write("    v_start_txn_id INT;\n")
        f.write("    v_start_det_txn_id INT;\n")
        f.write("    FIXED_CARGO NUMERIC := 50.00;\n")
        f.write("    PCT_SERVICIO NUMERIC := 0.24;\n")
        f.write("    TOPE_SERVICIO NUMERIC := 2500.00;\n")
        f.write("BEGIN\n")
        f.write("    RAISE NOTICE '--- INICIANDO SOLD OUT MODO NITRO (RANDOM FOLIO) ---';\n")
        
        # 1. Identify Target Events
        conditions = " OR ".join([f"ao.nombre_artista_org ILIKE '%{art}%' OR e.nombre ILIKE '%{art}%'" for art in TARGET_ARTISTS])
        
        f.write("    -- 1. Identificar eventos target\n")
        f.write("    CREATE TEMPORARY TABLE eventos_target AS\n")
        f.write("    SELECT e.evento_id\n")
        f.write("    FROM evento e\n")
        f.write("    LEFT JOIN artista_organizacion ao ON e.artista_org_id = ao.artista_org_id\n")
        f.write(f"    WHERE {conditions};\n\n")
        
        f.write("    CREATE INDEX idx_evt_target ON eventos_target(evento_id);\n\n")

        # 2. Capture ALL available seats
        f.write("    -- 2. Capturar asientos disponibles (Snapshot)\n")
        f.write("    CREATE TEMPORARY TABLE temp_asientos_venta AS\n")
        f.write("    SELECT \n")
        f.write("        a.asiento_id,\n")
        f.write("        lp.precio_base,\n")
        f.write("        COALESCE(p.costo_adicional, 0.00) as costo_paquete,\n")
        f.write("        ROW_NUMBER() OVER () as rn -- Indice secuencial 1..N\n")
        f.write("    FROM asiento a\n")
        f.write("    JOIN asiento_precio ap ON a.asiento_id = ap.asiento_id\n")
        f.write("    JOIN lista_precio lp ON ap.lista_precio_id = lp.lista_precio_id\n")
        f.write("    LEFT JOIN paquete p ON lp.lista_precio_id = p.lista_precio_id\n")
        f.write("    JOIN seccion s ON a.seccion_id = s.seccion_id\n")
        f.write("    JOIN plano_evento pe ON s.plano_evento_id = pe.plano_evento_id\n")
        f.write("    WHERE pe.evento_id IN (SELECT evento_id FROM eventos_target) AND a.disponible = TRUE;\n\n")
        
        f.write("    GET DIAGNOSTICS v_total_boletos = ROW_COUNT;\n")
        f.write("    IF v_total_boletos = 0 THEN\n")
        f.write("        RAISE NOTICE 'No hay asientos para vender.';\n")
        f.write("        RETURN;\n")
        f.write("    END IF;\n\n")
        
        f.write("    CREATE INDEX idx_tav_rn ON temp_asientos_venta(rn);\n")
        f.write("    CREATE INDEX idx_tav_aid ON temp_asientos_venta(asiento_id);\n\n")

        # 3. Prepare Orders & Reserve IDs Safely
        f.write("    -- 3. Preparar Órdenes y Reservar IDs\n")
        f.write("    v_num_ordenes := ceil(v_total_boletos / 4.0);\n")
        f.write("    SELECT min(cliente_id), max(cliente_id) INTO v_min_cliente, v_max_cliente FROM cliente;\n\n")
        
        f.write("    -- Reservar IDs de forma SEGURA (Lock + Max)\n")
        f.write("    -- Carrito\n")
        f.write("    LOCK TABLE carrito IN EXCLUSIVE MODE;\n")
        f.write("    SELECT COALESCE(MAX(carrito_id), 0) + 1 INTO v_start_carrito_id FROM carrito;\n")
        f.write("    PERFORM setval('carrito_carrito_id_seq', v_start_carrito_id + v_num_ordenes + 100, false);\n\n")

        f.write("    -- Transacción\n")
        f.write("    LOCK TABLE transaccion IN EXCLUSIVE MODE;\n")
        f.write("    SELECT COALESCE(MAX(transaccion_id), 0) + 1 INTO v_start_txn_id FROM transaccion;\n")
        f.write("    PERFORM setval('transaccion_transaccion_id_seq', v_start_txn_id + v_num_ordenes + 100, false);\n\n")

        f.write("    -- Detalle Transacción\n")
        f.write("    LOCK TABLE detalle_transaccion IN EXCLUSIVE MODE;\n")
        f.write("    SELECT COALESCE(MAX(detalle_txn_id), 0) + 1 INTO v_start_det_txn_id FROM detalle_transaccion;\n")
        f.write("    PERFORM setval('detalle_transaccion_detalle_txn_id_seq', v_start_det_txn_id + v_total_boletos + 100, false);\n\n")
        
        f.write("    -- Crear tabla de órdenes\n")
        f.write("    CREATE TEMPORARY TABLE temp_ordenes AS\n")
        f.write("    SELECT \n")
        f.write("        gs.id as orden_rn,\n")
        f.write("        v_start_carrito_id + (gs.id - 1) as carrito_id,\n")
        f.write("        v_start_txn_id + (gs.id - 1) as transaccion_id,\n")
        f.write("        floor(random() * (v_max_cliente - v_min_cliente + 1) + v_min_cliente)::INT as cliente_id,\n")
        f.write("        1 as metodo_pago_id\n")
        f.write("    FROM generate_series(1, v_num_ordenes) gs(id);\n\n")
        
        f.write("    CREATE INDEX idx_to_rn ON temp_ordenes(orden_rn);\n")
        f.write("    CREATE INDEX idx_to_cid ON temp_ordenes(carrito_id);\n\n")

        # 4. Link Seats to Orders
        f.write("    -- 4. Vincular Asientos a Órdenes\n")
        f.write("    CREATE TEMPORARY TABLE temp_detalle_final AS\n")
        f.write("    SELECT \n")
        f.write("        av.asiento_id,\n")
        f.write("        av.precio_base,\n")
        f.write("        av.costo_paquete,\n")
        f.write("        LEAST((av.precio_base + av.costo_paquete) * PCT_SERVICIO, TOPE_SERVICIO) as cargo_calc,\n")
        f.write("        (av.precio_base + av.costo_paquete) as subtotal_calc,\n")
        f.write("        o.carrito_id,\n")
        f.write("        o.transaccion_id,\n")
        f.write("        o.cliente_id,\n")
        f.write("        v_start_det_txn_id + (av.rn - 1) as detalle_txn_id\n")
        f.write("    FROM temp_asientos_venta av\n")
        f.write("    JOIN temp_ordenes o ON o.orden_rn = (av.rn - 1) / 4 + 1;\n\n")
        
        # 5. Calculate Totals
        f.write("    -- 5. Calcular Totales\n")
        f.write("    CREATE TEMPORARY TABLE temp_totales AS\n")
        f.write("    SELECT \n")
        f.write("        carrito_id,\n")
        f.write("        SUM(subtotal_calc + cargo_calc) + FIXED_CARGO as gran_total\n")
        f.write("    FROM temp_detalle_final\n")
        f.write("    GROUP BY carrito_id;\n\n")
        
        f.write("    CREATE INDEX idx_tt_cid ON temp_totales(carrito_id);\n\n")

        # 6. Bulk Inserts
        f.write("    RAISE NOTICE 'Insertando % carritos y transacciones...', v_num_ordenes;\n")
        
        f.write("    -- A. Carrito\n")
        f.write("    INSERT INTO carrito (carrito_id, total, estatus, cargo_procesamiento, fecha_creacion)\n")
        f.write("    SELECT t.carrito_id, tt.gran_total, 'COMPLETADO', FIXED_CARGO, NOW()\n")
        f.write("    FROM temp_ordenes t\n")
        f.write("    JOIN temp_totales tt ON t.carrito_id = tt.carrito_id;\n\n")
        
        f.write("    -- B. Detalle Carrito\n")
        f.write("    INSERT INTO detalle_carrito (precio_base, cargo_servicio, precio_paquete, total, carrito_id)\n")
        f.write("    SELECT precio_base, cargo_calc, costo_paquete, (subtotal_calc + cargo_calc), carrito_id\n")
        f.write("    FROM temp_detalle_final;\n\n")
        
        f.write("    -- C. Transacción\n")
        f.write("    INSERT INTO transaccion (transaccion_id, total, estatus, cargo_procesamiento, fecha_hora, carrito_id, metodo_pago)\n")
        f.write("    SELECT t.transaccion_id, tt.gran_total, 'APROBADO', FIXED_CARGO, NOW(), t.carrito_id, t.metodo_pago_id\n")
        f.write("    FROM temp_ordenes t\n")
        f.write("    JOIN temp_totales tt ON t.carrito_id = tt.carrito_id;\n\n")
        
        f.write("    -- D. Detalle Transacción\n")
        f.write("    INSERT INTO detalle_transaccion (detalle_txn_id, precio_base, cargo_servicio, precio_paquete, total, transaccion_id)\n")
        f.write("    SELECT detalle_txn_id, precio_base, cargo_calc, costo_paquete, (subtotal_calc + cargo_calc), transaccion_id\n")
        f.write("    FROM temp_detalle_final;\n\n")
        
        f.write("    -- E. Boleto (RANDOM FOLIO PARA EVITAR COLISIONES)\n")
        f.write("    INSERT INTO boleto (folio, codigo_barras, hash_seguridad, token_digital, asiento_id, detalle_txn_id, cliente_actual_id)\n")
        f.write("    SELECT \n")
        f.write("        'TKT-' || substring(md5(random()::text || clock_timestamp()::text) from 1 for 15),\n")
        f.write("        md5(random()::text),\n")
        f.write("        sha256(random()::text::bytea),\n")
        f.write("        md5(random()::text),\n")
        f.write("        asiento_id,\n")
        f.write("        detalle_txn_id,\n")
        f.write("        cliente_id\n")
        f.write("    FROM temp_detalle_final;\n\n")
        
        f.write("    -- F. Actualizar Asientos\n")
        f.write("    RAISE NOTICE 'Actualizando estado de % asientos...', v_total_boletos;\n")
        f.write("    UPDATE asiento \n")
        f.write("    SET disponible = FALSE \n")
        f.write("    WHERE asiento_id IN (SELECT asiento_id FROM temp_asientos_venta);\n\n")
        
        f.write("    -- Limpieza\n")
        f.write("    DROP TABLE eventos_target;\n")
        f.write("    DROP TABLE temp_asientos_venta;\n")
        f.write("    DROP TABLE temp_ordenes;\n")
        f.write("    DROP TABLE temp_detalle_final;\n")
        f.write("    DROP TABLE temp_totales;\n\n")
        
        f.write("    RAISE NOTICE '¡NITRO SOLD OUT COMPLETADO!';\n")
        f.write("END $$;\n")

    print(f"Done! File: {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_sql()
