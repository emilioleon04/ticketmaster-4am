-- GENERATED MASSIVE SEATING (General A & B)
-- Applied to: Dua Lipa, My Chemical Romance, AC/DC, Iron Maiden, The Weeknd

SELECT setval('lista_precio_lista_precio_id_seq', COALESCE((SELECT MAX(lista_precio_id) FROM lista_precio), 1) + 1, false);
SELECT setval('seccion_seccion_id_seq', COALESCE((SELECT MAX(seccion_id) FROM seccion), 1) + 1, false);
SELECT setval('asiento_asiento_id_seq', COALESCE((SELECT MAX(asiento_id) FROM asiento), 1) + 1, false);
SELECT setval('asiento_precio_asiento_precio_id_seq', COALESCE((SELECT MAX(asiento_precio_id) FROM asiento_precio), 1) + 1, false);

DO $$
DECLARE
    evt_rec RECORD;
    plano_evt_id INT;
    sec_a_id INT;
    sec_b_id INT;
    lp_a_id INT;
    lp_b_id INT;
BEGIN
    -- Iterate over events matching target artists
    FOR evt_rec IN 
        SELECT e.evento_id, pe.plano_evento_id, e.nombre 
        FROM evento e
        JOIN plano_evento pe ON e.evento_id = pe.evento_id
        LEFT JOIN artista_organizacion ao ON e.artista_org_id = ao.artista_org_id
        WHERE (ao.nombre_artista_org ILIKE '%Dua Lipa%' OR e.nombre ILIKE '%Dua Lipa%' OR ao.nombre_artista_org ILIKE '%My Chemical Romance%' OR e.nombre ILIKE '%My Chemical Romance%' OR ao.nombre_artista_org ILIKE '%AC/DC%' OR e.nombre ILIKE '%AC/DC%' OR ao.nombre_artista_org ILIKE '%Iron Maiden%' OR e.nombre ILIKE '%Iron Maiden%' OR ao.nombre_artista_org ILIKE '%The Weeknd%' OR e.nombre ILIKE '%The Weeknd%') AND e.nombre NOT ILIKE '%Estacionamiento%'
    LOOP
        RAISE NOTICE 'Processing event: %', evt_rec.nombre;
        plano_evt_id := evt_rec.plano_evento_id;

        -- Check if General A already exists to avoid duplicates
        PERFORM 1 FROM seccion WHERE nombre = 'General A' AND plano_evento_id = plano_evt_id;
        IF NOT FOUND THEN
            -- 1. Create Price Lists (General A & B)
            INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id)
            VALUES ('General A', 'Venta General', 'GEN-A', 3500.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_a_id;

            INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id)
            VALUES ('General B', 'Venta General', 'GEN-B', 2000.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_b_id;

            -- 2. Create Section General A (19,208 capacity)
            INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) 
            VALUES ('General A', 'Pista', 'Puerta 6', plano_evt_id) RETURNING seccion_id INTO sec_a_id;

            -- 3. Generate Seats for General A (Batch Insert)
            INSERT INTO asiento (fila, numero, disponible, seccion_id)
            SELECT 'GEN', generate_series(1, 19208)::TEXT, true, sec_a_id;

            -- 4. Link Prices for General A
            INSERT INTO asiento_precio (asiento_id, lista_precio_id)
            SELECT asiento_id, lp_a_id FROM asiento WHERE seccion_id = sec_a_id;

            -- 5. Create Section General B (19,208 capacity)
            INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) 
            VALUES ('General B', 'Pista', 'Puerta 7', plano_evt_id) RETURNING seccion_id INTO sec_b_id;

            -- 6. Generate Seats for General B (Batch Insert)
            INSERT INTO asiento (fila, numero, disponible, seccion_id)
            SELECT 'GEN', generate_series(1, 19208)::TEXT, true, sec_b_id;

            -- 7. Link Prices for General B
            INSERT INTO asiento_precio (asiento_id, lista_precio_id)
            SELECT asiento_id, lp_b_id FROM asiento WHERE seccion_id = sec_b_id;

        ELSE
            RAISE NOTICE 'Sections General A/B already exist for event %', evt_rec.nombre;
        END IF;
    END LOOP;
END $$;
