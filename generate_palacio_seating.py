import os

# ================= CONFIGURATION =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "inserts", "5_palacio_seating.sql")
PALACIO_VENUE_ID = 17 

# ================= SEATING CONFIGURATION =================
SECTIONS_E = {
    "E1": 153, "E2": 180, "E3": 179, "E4": 191, "E5": 181, "E6": 185,
    "E7": 161, "E8": 190, "E9": 180, "E10": 200, "E11": 180, "E12": 190,
    "E13": 180, "E14": 166, "E15": 182, "E16": 190, "E17": 181, "E18": 179,
    "E19": 144, "E20": 180, "E21": 180, "E22": 180, "E23": 181, "E24": 159,
    "E25": 181, "E26": 190, "E27": 181, "E28": 190, "E29": 181, "E30": 192,
    "E31": 159, "E32": 188, "E33": 184, "E34": 190, "E35": 180, "E36": 189
}

SECTIONS_D = {
    "D1": 200, "D2": 212, "D3": 196, "D4": 216, "D5": 196, "D6": 212,
    "D7": 196, "D8": 169, "D9": 197, "D10": 194, "D11": 165, "D12": 192,
    "D13": 211, "D14": 193, "D15": 211, "D16": 193, "D17": 212, "D18": 201,
    "D19": 184, "D20": 212, "D21": 196, "D22": 216, "D23": 196, "D24": 212,
    "D25": 196, "D26": 169, "D27": 197, "D28": 194, "D29": 165, "D30": 192,
    "D31": 211, "D32": 193, "D33": 211, "D34": 193, "D35": 212, "D36": 176
}

SECTIONS_C = {
    "C3": 156, "C4": 252, "C5": 270, "C6": 252, "C7": 255, "C8": 192,
    "C9": 221, "C10": 211, "C11": 228, "C12": 224, "C13": 191, "C14": 254,
    "C15": 268, "C16": 255, "C17": 246, "C18": 244
}

SECTIONS_B = {
    "B1": 83, "B2": 176, "B3": 176, "B4": 176, "B5": 102, "B6": 176,
    "B7": 176, "B8": 109
}

ALL_SECTIONS = {**SECTIONS_E, **SECTIONS_D, **SECTIONS_C, **SECTIONS_B}

def generate_pl_pgsql():
    print("Generating PL/pgSQL script...")
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("-- GENERATED SEATING FOR PALACIO DE LOS DEPORTES (PL/pgSQL)\n")
        f.write("-- This script iterates over existing events linked to Palacio (plano_id=17) and generates seating.\n\n")
        
        # Reset sequences to avoid duplicate key errors
        f.write("-- Reset sequences to max ID + 1\n")
        f.write("SELECT setval('lista_precio_lista_precio_id_seq', COALESCE((SELECT MAX(lista_precio_id) FROM lista_precio), 1) + 1, false);\n")
        f.write("SELECT setval('seccion_seccion_id_seq', COALESCE((SELECT MAX(seccion_id) FROM seccion), 1) + 1, false);\n")
        f.write("SELECT setval('asiento_asiento_id_seq', COALESCE((SELECT MAX(asiento_id) FROM asiento), 1) + 1, false);\n")
        f.write("SELECT setval('asiento_precio_asiento_precio_id_seq', COALESCE((SELECT MAX(asiento_precio_id) FROM asiento_precio), 1) + 1, false);\n\n")
        
        f.write("DO $$\n")
        f.write("DECLARE\n")
        f.write("    evt_rec RECORD;\n")
        f.write("    lp_b_id INT;\n")
        f.write("    lp_c_id INT;\n")
        f.write("    lp_d_id INT;\n")
        f.write("    lp_e_id INT;\n")
        f.write("    curr_sec_id INT;\n")
        f.write("    curr_seat_id INT;\n")
        f.write("    curr_plano_evento_id INT;\n")
        f.write("    i INT;\n")
        f.write("    row_num INT;\n")
        f.write("    seat_num INT;\n")
        f.write("    row_char TEXT;\n")
        f.write("BEGIN\n")
        f.write(f"    -- Iterate over all events linked to Palacio de los Deportes (ID {PALACIO_VENUE_ID})\n")
        f.write(f"    FOR evt_rec IN SELECT pe.evento_id, pe.plano_evento_id FROM plano_evento pe WHERE pe.plano_id = {PALACIO_VENUE_ID} LOOP\n")
        f.write("        curr_plano_evento_id := evt_rec.plano_evento_id;\n\n")
        
        f.write("        -- 1. Create Price Lists for this event\n")
        f.write("        INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id) VALUES \n")
        f.write("        ('Nivel B', 'General', 'NIV-B', 2500.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_b_id;\n")
        f.write("        INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id) VALUES \n")
        f.write("        ('Nivel C', 'General', 'NIV-C', 1800.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_c_id;\n")
        f.write("        INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id) VALUES \n")
        f.write("        ('Nivel D', 'General', 'NIV-D', 1200.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_d_id;\n")
        f.write("        INSERT INTO lista_precio (nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id) VALUES \n")
        f.write("        ('Nivel E', 'General', 'NIV-E', 800.00, false, 1, evt_rec.evento_id) RETURNING lista_precio_id INTO lp_e_id;\n\n")
        
        f.write("        -- 2. Create Sections and Seats\n")
        
        # Iterate through sections and generate PL/pgSQL code blocks
        for sec_name, cap in ALL_SECTIONS.items():
            # Determine price list variable
            if sec_name.startswith('B'): lp_var = "lp_b_id"
            elif sec_name.startswith('C'): lp_var = "lp_c_id"
            elif sec_name.startswith('D'): lp_var = "lp_d_id"
            else: lp_var = "lp_e_id"
            
            f.write(f"        -- Section {sec_name}\n")
            f.write(f"        INSERT INTO seccion (nombre, pasillo, acceso_puerta, plano_evento_id) VALUES ('{sec_name}', 'General', 'General', curr_plano_evento_id) RETURNING seccion_id INTO curr_sec_id;\n")
            
            # Generate seats loop
            # We can use a simple loop in PL/pgSQL from 1 to cap
            f.write(f"        FOR i IN 1..{cap} LOOP\n")
            f.write("            row_num := (i - 1) / 20 + 1;\n")
            f.write("            seat_num := (i - 1) % 20 + 1;\n")
            f.write("            row_char := chr(64 + row_num);\n") # A, B, C...
            
            f.write("            INSERT INTO asiento (fila, numero, disponible, seccion_id) VALUES (row_char, seat_num::TEXT, true, curr_sec_id) RETURNING asiento_id INTO curr_seat_id;\n")
            f.write(f"            INSERT INTO asiento_precio (asiento_id, lista_precio_id) VALUES (curr_seat_id, {lp_var});\n")
            f.write("        END LOOP;\n\n")
            
        f.write("    END LOOP;\n")
        f.write("END $$;\n")

    print(f"Done! File: {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_pl_pgsql()
