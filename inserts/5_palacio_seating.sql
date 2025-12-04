-- GENERATED SEATING FOR PALACIO DE LOS DEPORTES (PL/pgSQL)
-- This script iterates over existing events linked to Palacio (plano_id=17) and generates seating.

-- Reset sequences to max ID + 1
SELECT setval('lista_precio_lista_precio_id_seq', COALESCE((SELECT MAX(lista_precio_id) FROM lista_precio), 1) + 1, false);
SELECT setval('seccion_seccion_id_seq', COALESCE((SELECT MAX(seccion_id) FROM seccion), 1) + 1, false);
SELECT setval('asiento_asiento_id_seq', COALESCE((SELECT MAX(asiento_id) FROM asiento), 1) + 1, false);
SELECT setval('asiento_precio_asiento_precio_id_seq', COALESCE((SELECT MAX(asiento_precio_id) FROM asiento_precio), 1) + 1, false);

DO $$
DECLARE
    evt_rec RECORD;
    lp_b_id INT;
    lp_c_id INT;
    lp_d_id INT;
    lp_e_id INT;
    curr_sec_id INT;
    curr_seat_id INT;
    curr_plano_evento_id INT;
    i INT;
    row_num INT;
    seat_num INT;
    row_char TEXT;
BEGIN
    -- Iterate over all events linked to Palacio de los Deportes (ID 17)
    FOR evt_rec IN SELECT pe.evento_id, pe.plano_evento_id FROM plano_evento pe WHERE pe.plano_id = 17 LOOP
        curr_plano_evento_id := evt_rec.plano_evento_id;

        -- 1. Create Price Lists for this event
        INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id) VALUES 
        ('Nivel B', 'General', 'NIV-B', 2500.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_b_id;
        INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id) VALUES 
        ('Nivel C', 'General', 'NIV-C', 1800.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_c_id;
        INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id) VALUES 
        ('Nivel D', 'General', 'NIV-D', 1200.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_d_id;
        INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id) VALUES 
        ('Nivel E', 'General', 'NIV-E', 800.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_e_id;

        -- 2. Create Sections and Seats
        -- Section E1
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E1', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..153 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E2
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E2', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..180 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E3
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E3', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..179 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E4
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E4', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..191 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E5
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E5', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..181 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E6
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E6', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..185 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E7
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E7', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..161 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E8
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E8', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..190 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E9
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E9', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..180 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E10
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E10', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..200 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E11
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E11', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..180 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E12
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E12', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..190 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E13
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E13', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..180 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E14
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E14', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..166 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E15
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E15', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..182 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E16
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E16', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..190 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E17
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E17', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..181 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E18
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E18', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..179 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E19
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E19', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..144 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E20
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E20', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..180 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E21
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E21', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..180 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E22
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E22', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..180 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E23
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E23', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..181 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E24
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E24', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..159 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E25
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E25', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..181 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E26
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E26', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..190 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E27
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E27', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..181 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E28
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E28', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..190 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E29
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E29', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..181 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E30
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E30', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..192 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E31
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E31', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..159 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E32
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E32', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..188 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E33
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E33', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..184 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E34
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E34', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..190 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E35
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E35', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..180 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section E36
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('E36', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..189 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_e_id);
        END LOOP;

        -- Section D1
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D1', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..200 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D2
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D2', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..212 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D3
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D3', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..196 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D4
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D4', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..216 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D5
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D5', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..196 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D6
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D6', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..212 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D7
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D7', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..196 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D8
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D8', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..169 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D9
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D9', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..197 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D10
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D10', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..194 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D11
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D11', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..165 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D12
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D12', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..192 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D13
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D13', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..211 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D14
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D14', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..193 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D15
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D15', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..211 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D16
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D16', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..193 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D17
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D17', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..212 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D18
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D18', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..201 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D19
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D19', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..184 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D20
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D20', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..212 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D21
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D21', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..196 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D22
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D22', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..216 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D23
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D23', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..196 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D24
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D24', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..212 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D25
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D25', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..196 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D26
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D26', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..169 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D27
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D27', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..197 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D28
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D28', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..194 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D29
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D29', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..165 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D30
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D30', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..192 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D31
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D31', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..211 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D32
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D32', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..193 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D33
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D33', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..211 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D34
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D34', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..193 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D35
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D35', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..212 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section D36
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('D36', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..176 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_d_id);
        END LOOP;

        -- Section C3
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C3', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..156 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C4
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C4', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..252 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C5
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C5', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..270 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C6
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C6', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..252 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C7
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C7', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..255 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C8
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C8', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..192 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C9
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C9', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..221 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C10
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C10', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..211 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C11
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C11', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..228 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C12
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C12', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..224 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C13
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C13', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..191 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C14
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C14', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..254 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C15
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C15', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..268 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C16
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C16', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..255 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C17
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C17', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..246 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section C18
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('C18', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..244 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_c_id);
        END LOOP;

        -- Section B1
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('B1', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..83 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_b_id);
        END LOOP;

        -- Section B2
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('B2', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..176 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_b_id);
        END LOOP;

        -- Section B3
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('B3', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..176 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_b_id);
        END LOOP;

        -- Section B4
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('B4', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..176 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_b_id);
        END LOOP;

        -- Section B5
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('B5', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..102 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_b_id);
        END LOOP;

        -- Section B6
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('B6', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..176 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_b_id);
        END LOOP;

        -- Section B7
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('B7', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..176 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_b_id);
        END LOOP;

        -- Section B8
        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('B8', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;
        FOR i IN 1..109 LOOP
            row_num := (i - 1) / 20 + 1;
            seat_num := (i - 1) % 20 + 1;
            row_char := chr(64 + row_num);
            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;
            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, lp_b_id);
        END LOOP;

    END LOOP;
END $$;
