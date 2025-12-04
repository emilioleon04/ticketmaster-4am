-- GENERATED NITRO SOLD OUT SIMULATION (Random Folio)
-- Applied to: Dua Lipa, Bad Bunny, My Chemical Romance, AC/DC, Iron Maiden, The Weeknd

SELECT setval('carrito_carrito_id_seq', COALESCE((SELECT MAX(carrito_id) FROM carrito), 1) + 1, false);
SELECT setval('transaccion_transaccion_id_seq', COALESCE((SELECT MAX(transaccion_id) FROM transaccion), 1) + 1, false);
SELECT setval('detalle_transaccion_detalle_txn_id_seq', COALESCE((SELECT MAX(detalle_txn_id) FROM detalle_transaccion), 1) + 1, false);
SELECT setval('boleto_boleto_id_seq', COALESCE((SELECT MAX(boleto_id) FROM boleto), 1) + 1, false);

DO $$
DECLARE
    v_total_boletos INTEGER;
    v_num_ordenes INTEGER;
    v_min_cliente INT;
    v_max_cliente INT;
    v_start_carrito_id INT;
    v_start_txn_id INT;
    v_start_det_txn_id INT;
    FIXED_CARGO NUMERIC := 50.00;
    PCT_SERVICIO NUMERIC := 0.24;
    TOPE_SERVICIO NUMERIC := 2500.00;
BEGIN
    RAISE NOTICE '--- INICIANDO SOLD OUT MODO NITRO (RANDOM FOLIO) ---';
    -- 1. Identificar eventos target
    CREATE TEMPORARY TABLE eventos_target AS
    SELECT e.evento_id
    FROM evento e
    LEFT JOIN artista_organizacion ao ON e.artista_org_id = ao.artista_org_id
    WHERE ao.nombre_artista_org ILIKE '%Dua Lipa%' OR e.nombre ILIKE '%Dua Lipa%' OR ao.nombre_artista_org ILIKE '%Bad Bunny%' OR e.nombre ILIKE '%Bad Bunny%' OR ao.nombre_artista_org ILIKE '%My Chemical Romance%' OR e.nombre ILIKE '%My Chemical Romance%' OR ao.nombre_artista_org ILIKE '%AC/DC%' OR e.nombre ILIKE '%AC/DC%' OR ao.nombre_artista_org ILIKE '%Iron Maiden%' OR e.nombre ILIKE '%Iron Maiden%' OR ao.nombre_artista_org ILIKE '%The Weeknd%' OR e.nombre ILIKE '%The Weeknd%';

    CREATE INDEX idx_evt_target ON eventos_target(evento_id);

    -- 2. Capturar asientos disponibles (Snapshot)
    CREATE TEMPORARY TABLE temp_asientos_venta AS
    SELECT 
        a.asiento_id,
        lp.precio_base,
        COALESCE(p.costo_adicional, 0.00) as costo_paquete,
        ROW_NUMBER() OVER () as rn -- Indice secuencial 1..N
    FROM asiento a
    JOIN asiento_precio ap ON a.asiento_id = ap.asiento_id
    JOIN lista_precio lp ON ap.lista_precio_id = lp.lista_precio_id
    LEFT JOIN paquete p ON lp.lista_precio_id = p.lista_precio_id
    JOIN seccion s ON a.seccion_id = s.seccion_id
    JOIN plano_evento pe ON s.plano_evento_id = pe.plano_evento_id
    WHERE pe.evento_id IN (SELECT evento_id FROM eventos_target) AND a.disponible = TRUE;

    GET DIAGNOSTICS v_total_boletos = ROW_COUNT;
    IF v_total_boletos = 0 THEN
        RAISE NOTICE 'No hay asientos para vender.';
        RETURN;
    END IF;

    CREATE INDEX idx_tav_rn ON temp_asientos_venta(rn);
    CREATE INDEX idx_tav_aid ON temp_asientos_venta(asiento_id);

    -- 3. Preparar Órdenes y Reservar IDs
    v_num_ordenes := ceil(v_total_boletos / 4.0);
    SELECT min(cliente_id), max(cliente_id) INTO v_min_cliente, v_max_cliente FROM cliente;

    -- Reservar IDs de forma SEGURA (Lock + Max)
    -- Carrito
    LOCK TABLE carrito IN EXCLUSIVE MODE;
    SELECT COALESCE(MAX(carrito_id), 0) + 1 INTO v_start_carrito_id FROM carrito;
    PERFORM setval('carrito_carrito_id_seq', v_start_carrito_id + v_num_ordenes + 100, false);

    -- Transacción
    LOCK TABLE transaccion IN EXCLUSIVE MODE;
    SELECT COALESCE(MAX(transaccion_id), 0) + 1 INTO v_start_txn_id FROM transaccion;
    PERFORM setval('transaccion_transaccion_id_seq', v_start_txn_id + v_num_ordenes + 100, false);

    -- Detalle Transacción
    LOCK TABLE detalle_transaccion IN EXCLUSIVE MODE;
    SELECT COALESCE(MAX(detalle_txn_id), 0) + 1 INTO v_start_det_txn_id FROM detalle_transaccion;
    PERFORM setval('detalle_transaccion_detalle_txn_id_seq', v_start_det_txn_id + v_total_boletos + 100, false);

    -- Crear tabla de órdenes
    CREATE TEMPORARY TABLE temp_ordenes AS
    SELECT 
        gs.id as orden_rn,
        v_start_carrito_id + (gs.id - 1) as carrito_id,
        v_start_txn_id + (gs.id - 1) as transaccion_id,
        floor(random() * (v_max_cliente - v_min_cliente + 1) + v_min_cliente)::INT as cliente_id,
        1 as metodo_pago_id
    FROM generate_series(1, v_num_ordenes) gs(id);

    CREATE INDEX idx_to_rn ON temp_ordenes(orden_rn);
    CREATE INDEX idx_to_cid ON temp_ordenes(carrito_id);

    -- 4. Vincular Asientos a Órdenes
    CREATE TEMPORARY TABLE temp_detalle_final AS
    SELECT 
        av.asiento_id,
        av.precio_base,
        av.costo_paquete,
        LEAST((av.precio_base + av.costo_paquete) * PCT_SERVICIO, TOPE_SERVICIO) as cargo_calc,
        (av.precio_base + av.costo_paquete) as subtotal_calc,
        o.carrito_id,
        o.transaccion_id,
        o.cliente_id,
        v_start_det_txn_id + (av.rn - 1) as detalle_txn_id
    FROM temp_asientos_venta av
    JOIN temp_ordenes o ON o.orden_rn = (av.rn - 1) / 4 + 1;

    -- 5. Calcular Totales
    CREATE TEMPORARY TABLE temp_totales AS
    SELECT 
        carrito_id,
        SUM(subtotal_calc + cargo_calc) + FIXED_CARGO as gran_total
    FROM temp_detalle_final
    GROUP BY carrito_id;

    CREATE INDEX idx_tt_cid ON temp_totales(carrito_id);

    RAISE NOTICE 'Insertando % carritos y transacciones...', v_num_ordenes;
    -- A. Carrito
    INSERT INTO carrito (carrito_id, total, estatus, cargo_procesamiento, fecha_creacion)
    SELECT t.carrito_id, tt.gran_total, 'COMPLETADO', FIXED_CARGO, NOW()
    FROM temp_ordenes t
    JOIN temp_totales tt ON t.carrito_id = tt.carrito_id;

    -- B. Detalle Carrito
    INSERT INTO detalle_carrito (precio_base, cargo_servicio, precio_paquete, total, carrito_id)
    SELECT precio_base, cargo_calc, costo_paquete, (subtotal_calc + cargo_calc), carrito_id
    FROM temp_detalle_final;

    -- C. Transacción
    INSERT INTO transaccion (transaccion_id, total, estatus, cargo_procesamiento, fecha_hora, carrito_id, metodo_pago)
    SELECT t.transaccion_id, tt.gran_total, 'APROBADO', FIXED_CARGO, NOW(), t.carrito_id, t.metodo_pago_id
    FROM temp_ordenes t
    JOIN temp_totales tt ON t.carrito_id = tt.carrito_id;

    -- D. Detalle Transacción
    INSERT INTO detalle_transaccion (detalle_txn_id, precio_base, cargo_servicio, precio_paquete, total, transaccion_id)
    SELECT detalle_txn_id, precio_base, cargo_calc, costo_paquete, (subtotal_calc + cargo_calc), transaccion_id
    FROM temp_detalle_final;

    -- E. Boleto (RANDOM FOLIO PARA EVITAR COLISIONES)
    INSERT INTO boleto (folio, codigo_barras, hash_seguridad, token_digital, asiento_id, detalle_txn_id, cliente_actual_id)
    SELECT 
        'TKT-' || substring(md5(random()::text || clock_timestamp()::text) from 1 for 15),
        md5(random()::text),
        sha256(random()::text::bytea),
        md5(random()::text),
        asiento_id,
        detalle_txn_id,
        cliente_id
    FROM temp_detalle_final;

    -- F. Actualizar Asientos
    RAISE NOTICE 'Actualizando estado de % asientos...', v_total_boletos;
    UPDATE asiento 
    SET disponible = FALSE 
    WHERE asiento_id IN (SELECT asiento_id FROM temp_asientos_venta);

    -- Limpieza
    DROP TABLE eventos_target;
    DROP TABLE temp_asientos_venta;
    DROP TABLE temp_ordenes;
    DROP TABLE temp_detalle_final;
    DROP TABLE temp_totales;

    RAISE NOTICE '¡NITRO SOLD OUT COMPLETADO!';
END $$;
