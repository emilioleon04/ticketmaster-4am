import json
import urllib.request
import urllib.parse
import unicodedata
import re
import random
from datetime import datetime

# ================= CONFIGURATION =================
API_KEY = "HPuuWMPytWUlLhPFvQBGQSEUsg3JXdqr"
URL_BASE = "https://app.ticketmaster.com/discovery/v2/events.json"
OUTPUT_FILE = "3_api_inserts.sql"
VENUES_FILE = "inserts/2_inmubles-plano.sql"
SUBCATS_FILE = "inserts/1_categorias-subcategorias-cs.sql"

START_DATE = "2025-01-01T00:00:00Z"
END_DATE = "2026-12-31T23:59:59Z"

# ================= HELPER FUNCTIONS =================
def normalize_text(text):
    """Normalize text: lowercase, remove accents, strip special chars."""
    if not text: return ""
    text = text.lower()
    text = ''.join(c for c in unicodedata.normalize('NFD', text) if unicodedata.category(c) != 'Mn')
    text = re.sub(r'[^a-z0-9\s]', '', text)
    return text.strip()

def get_venue_mapping():
    """
    Parses the venues SQL file to map Venue Name -> Inmueble ID.
    Assumes the INSERT order corresponds to IDs 1..N.
    """
    mapping = {}
    try:
        with open(VENUES_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
            # Extract the VALUES block for inmueble
            # Look for "INSERT INTO inmueble ... VALUES"
            match = re.search(r"INSERT INTO inmueble.*?VALUES\s*(.*?)ON CONFLICT", content, re.DOTALL | re.IGNORECASE)
            if match:
                values_block = match.group(1)
                # Split by lines or try to regex extract names
                # Regex to find ('Name', ...
                # We assume one tuple per line or comma separated
                # Let's use a regex that captures the first string in the tuple
                items = re.findall(r"\('([^']+)'", values_block)
                for idx, name in enumerate(items):
                    mapping[normalize_text(name)] = idx + 1
    except Exception as e:
        print(f"Error parsing venues: {e}")
    return mapping

def get_subcategories_map():
    """
    Parses the subcategories file and assigns IDs based on order.
    Returns a dict: {normalized_name: id}
    """
    mapping = {}
    try:
        with open(SUBCATS_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        current_id = 1
        in_insert_block = False
        for line in lines:
            if "INSERT INTO subcategoria" in line:
                in_insert_block = True
                continue
            if in_insert_block and "ON CONFLICT" in line:
                break
            if in_insert_block:
                match = re.search(r"^\s*\('([^']+)'", line)
                if match:
                    name = match.group(1)
                    mapping[normalize_text(name)] = current_id
                    current_id += 1
    except Exception as e:
        print(f"Error parsing subcategories: {e}")
    return mapping

def fetch_all_events():
    """Fetches events by iterating through months to bypass the 1000-item deep paging limit."""
    all_events = []
    
    # Generate monthly intervals
    current_start = datetime.strptime(START_DATE, "%Y-%m-%dT%H:%M:%SZ")
    final_end = datetime.strptime(END_DATE, "%Y-%m-%dT%H:%M:%SZ")
    
    intervals = []
    from datetime import timedelta
    
    while current_start < final_end:
        current_end = current_start + timedelta(days=7)
        if current_end > final_end:
            current_end = final_end
            
        intervals.append((current_start, current_end))
        current_start = current_end

    for start, end in intervals:
        s_str = start.strftime("%Y-%m-%dT%H:%M:%SZ")
        e_str = end.strftime("%Y-%m-%dT%H:%M:%SZ")
        
        print(f"Fetching interval: {s_str} to {e_str}")
        
        page = 0
        size = 200
        while True:
            params = {
                "apikey": API_KEY,
                "countryCode": "MX",
                "startDateTime": s_str,
                "endDateTime": e_str,
                "size": size,
                "page": page,
                "sort": "date,asc"
            }
            url = f"{URL_BASE}?{urllib.parse.urlencode(params)}"
            
            try:
                with urllib.request.urlopen(url) as response:
                    if response.status == 200:
                        data = json.loads(response.read().decode())
                        if '_embedded' in data and 'events' in data['_embedded']:
                            events = data['_embedded']['events']
                            # Filter duplicates just in case
                            for e in events:
                                if not any(x['id'] == e['id'] for x in all_events):
                                    all_events.append(e)
                            
                            page_info = data.get('page', {})
                            total_pages = page_info.get('totalPages', 0)
                            if page >= total_pages - 1:
                                break
                            page += 1
                        else:
                            break
                    else:
                        print(f"  Error: Status {response.status}")
                        break
            except urllib.error.HTTPError as e:
                print(f"  API Request failed: {e.code} {e.reason}")
                try:
                    error_body = e.read().decode()
                    print(f"  Details: {error_body}")
                except:
                    pass
                break
            except Exception as e:
                print(f"  API Request failed: {e}")
                break
                
    return all_events

def escape_sql(text):
    if not text: return ""
    return text.replace("'", "''")

# ================= MAIN PROCESS =================
def main():
    print("--- STARTING IMPORT PROCESS ---")
    
    # 1. Load Mappings
    venue_map = get_venue_mapping()
    print(f"Loaded {len(venue_map)} venues.")
    
    subcat_map = get_subcategories_map()
    print(f"Loaded {len(subcat_map)} subcategories.")
    
    # 2. Fetch API Data
    events = fetch_all_events()
    print(f"Fetched {len(events)} events from API.")

    # 3. Process Data & Assign IDs
    
    # Pre-process to count events per artist for Group logic
    artist_event_count = {}
    for event in events:
        attractions = event.get('_embedded', {}).get('attractions', [])
        if attractions:
            artist_name = escape_sql(attractions[0].get('name', ''))
        else:
            artist_name = escape_sql(event.get('name', ''))
            
        artist_event_count[artist_name] = artist_event_count.get(artist_name, 0) + 1

    artist_id_counter = 1
    group_id_counter = 1
    event_id_counter = 1
    plano_evento_id_counter = 1
    seccion_id_counter = 1
    asiento_id_counter = 1
    
    # Determine max venue ID to start adding new ones
    venue_id_counter = max(venue_map.values()) + 1 if venue_map else 1
    
    artists_db = {} # Name -> ID
    groups_db = {}  # Name -> ID
    
    # Lists for bulk insert
    insert_new_venues = []
    insert_new_planos = []
    insert_artists = []
    insert_groups = []
    insert_events = []
    insert_plano_eventos = []
    insert_secciones = []
    insert_asientos = []
    insert_listas_precio = []
    insert_paquetes = []
    insert_detalles_paquete = []
    insert_asiento_precios = []

    lista_precio_id_counter = 1
    paquete_id_counter = 1
    detalle_paquete_id_counter = 1
    asiento_precio_id_counter = 1

    # Estadio GNP Seating Config
    gnp_sections = [
        ("Zona GNP 1", 799), ("Zona GNP 2", 799), ("Zona GNP 3", 831), ("Zona GNP 4", 831),
        ("Zona GNP 5", 831), ("Zona GNP 6", 831), ("Zona GNP 7", 831), ("Zona GNP 8", 831),
        ("Zona GNP 9", 831), ("Zona GNP 10", 831), ("Naranja B 11", 831), ("Naranja B 12", 831),
        ("Naranja B 13", 831), ("Naranja B 14", 831), ("Naranja B 15", 799), ("Naranja B 16", 799),
        ("Verde B 09", 38), ("Verde B 10", 38), ("Verde B 11", 355), ("Verde B 12", 355),
        ("Verde B 13", 355), ("Verde B 14", 355), ("Verde B 15", 341), ("Verde B 16", 341),
        ("Naranja C 17", 517), ("Naranja C 18", 517), ("Naranja C 19", 460), ("Naranja C 20", 460),
        ("Naranja C 21", 460), ("Naranja C 22", 460), ("Naranja C 23", 515), ("Naranja C 24", 515),
        ("Naranja C 25", 800), ("Naranja C 26", 800), ("Naranja C 27", 797), ("Naranja C 28", 797),
        ("Naranja C 29", 797), ("Naranja C 30", 797), ("Verde C 17", 256), ("Verde C 18", 256),
        ("Verde C 19", 341), ("Verde C 20", 341), ("Verde C 21", 335), ("Verde C 22", 335),
        ("Verde C 23", 341), ("Verde C 24", 341)
    ]

    # Translation Map for Genres (English -> Spanish Subcat Key)
    # Keys should be normalized (lowercase, no accents, NO SPACES)
    genre_translation = {
        # Theater & Arts
        "theatre": "obrasdeteatro",
        "theater": "obrasdeteatro",
        "musical": "musicales",
        "musicals": "musicales",
        "play": "obrasdeteatro",
        "broadway": "musicales",
        "offbroadway": "obrasdeteatro",
        "comedy": "comedia",
        "arts": "teatroycultura",
        "culture": "festivalesculturales",
        "cultural": "festivalesculturales",
        "fineart": "exhibiciones",
        "performanceart": "performance",
        "spectacular": "espectaculo",
        "variety": "espectaculo",
        "cabaret": "cabaret",
        "circus": "circosespectaculoinfantil",
        "magic": "magia",
        "illusion": "magia",
        
        # Music - Classical/Instrumental/Vocal
        "classical": "ensamblemusicaclasica",
        "symphonic": "orquestasopera",
        "symphony": "orquestasopera",
        "orchestra": "orquestasopera",
        "opera": "orquestasopera",
        "choir": "vocescoros",
        "vocal": "vocescoros",
        "instrumental": "jazzinstrumental",
        "jazz": "jazzinstrumental",
        "blues": "jazzinstrumental",
        "newage": "jazzinstrumental",
        
        # Music - Dance/Electronic
        "dance": "electronica", 
        "electronic": "electronica",
        "techno": "electronica",
        "house": "electronica",
        "dubstep": "electronica",
        "trance": "electronica",
        "club": "electronica",
        
        # Music - Rock/Pop/Alt
        "rock": "rockmetal",
        "metal": "rockmetal",
        "alternative": "rockmetal",
        "indie": "rockmetal",
        "punk": "rockmetal",
        "pop": "popromantica",
        "adultcontemporary": "popromantica",
        "top40": "popromantica",
        "romantic": "popromantica",
        
        # Music - Urban/R&B
        "urban": "urbanos",
        "hiphop": "urbanos",
        "rap": "urbanos",
        "r&b": "urbanos",
        "soul": "urbanos",
        "reggaeton": "urbanos",
        "trap": "urbanos",
        "funk": "urbanos",
        "reggae": "reggae",
        
        # Music - Latin/Regional
        "latin": "popromantica", # Generic fallback
        "latinurban": "urbanos", # Fix for Bad Bunny
        "urbano": "urbanos",
        "regionalmexican": "folclorpopular",
        "norteno": "folclorpopular",
        "banda": "folclorpopular",
        "ranchera": "folclorpopular",
        "mariachi": "folclorpopular",
        "cumbia": "folclorpopular",
        "salsa": "folclorpopular",
        "tropical": "folclorpopular",
        "flamenco": "flamencotango",
        "tango": "flamencotango",
        "world": "internacional",
        "folk": "folclorpopular",
        "country": "folclorpopular",
        
        # Dance (Performance)
        "ballet": "balletdanza",
        "danceperformance": "balletdanza",
        
        # Sports
        "soccer": "futbol",
        "football": "futbol",
        "basketball": "deportes",
        "baseball": "beisbol",
        "motorsports": "automovilismo",
        "racing": "automovilismo",
        "f1": "automovilismo",
        "formula1": "automovilismo",
        "tennis": "tenis",
        "boxing": "boxluchalibre",
        "wrestling": "boxluchalibre",
        "mma": "artesmarcialesmixtas",
        "fighting": "artesmarcialesmixtas",
        "equestrian": "equestre",
        "rodeo": "rodeo",
        "bullriding": "toros",
        "extreme": "deportesextremos",
        "handball": "handball",
        "americanfootball": "americano",
        
        # Family/Other
        "family": "familiares",
        "children": "infantil",
        "kids": "infantil",
        "iceshow": "onice",
        "fairs": "feriasfestivales",
        "festivals": "feriasfestivales",
        "miscellaneous": "especiales",
        "undefined": "especiales",
        "lecture": "seminariosconferencias",
        "hobby": "especiales"
    }

    for event in events:
        # Venue Match
        venues_data = event.get('_embedded', {}).get('venues', [])
        
        if venues_data:
            api_venue_name = venues_data[0].get('name', 'Recinto Desconocido')
        else:
            api_venue_name = "Ubicación Por Confirmar"
            
        norm_api_venue = normalize_text(api_venue_name)
        
        venue_id = None
        if norm_api_venue in venue_map:
            venue_id = venue_map[norm_api_venue]
        else:
            for db_venue_norm, db_id in venue_map.items():
                if db_venue_norm in norm_api_venue or norm_api_venue in db_venue_norm:
                    venue_id = db_id
                    break
        
        # If still no venue_id, create a new one
        if not venue_id:
            venue_id = venue_id_counter
            venue_map[norm_api_venue] = venue_id
            venue_id_counter += 1
            
            # Extract venue details
            v_name = escape_sql(api_venue_name)
            if venues_data:
                v_addr = escape_sql(venues_data[0].get('address', {}).get('line1', 'Dirección desconocida'))
                v_city = escape_sql(venues_data[0].get('city', {}).get('name', 'Ciudad desconocida'))
                v_country = escape_sql(venues_data[0].get('country', {}).get('name', 'México'))
                v_postal = escape_sql(venues_data[0].get('postalCode', '00000'))
            else:
                v_addr = 'Dirección desconocida'
                v_city = 'Ciudad desconocida'
                v_country = 'México'
                v_postal = '00000'
            
            # Insert into new venues list
            # (nombre, direccion, pais, codigo_postal, municipio_alcaldia, prefijo, capacidad)
            insert_new_venues.append(f"({venue_id}, '{v_name}', '{v_addr}', '{v_country}', '{v_postal}', '{v_city}', 'GEN', 10000)")
            
            # Create corresponding PLANO for the new venue (assuming 1:1 mapping for simplicity)
            # (plano_id, nombre, mapa, inmueble_id)
            insert_new_planos.append(f"({venue_id}, 'Plano General - {v_name}', 'http://maps.com/default', {venue_id})")

        # Event Details
        evt_name = escape_sql(event.get('name', ''))
        
        # Date Logic: Prefer localDate + localTime to avoid UTC shifts
        start_dates = event.get('dates', {}).get('start', {})
        local_date = start_dates.get('localDate', '')
        local_time = start_dates.get('localTime', '00:00:00') # Default time if missing
        
        if local_date:
            evt_raw_date = f"{local_date} {local_time}"
        else:
            # Fallback to dateTime if localDate is somehow missing (rare)
            evt_raw_date = start_dates.get('dateTime', '')
            if evt_raw_date:
                evt_raw_date = evt_raw_date.replace("T", " ").replace("Z", "")
            else:
                evt_raw_date = "2025-01-01 00:00:00" # Ultimate fallback
        
        evt_status = event.get('dates', {}).get('status', {}).get('code', 'onsale')
        
        # Logic to mark past events as 'finalizado'
        try:
            # evt_raw_date format is usually "YYYY-MM-DD HH:MM:SS" (from line 344 replacement)
            # But line 344 logic: evt_raw_date = evt_raw_date.replace("T", " ").replace("Z", "")
            # If it was localDate + " 00:00:00", it matches.
            event_dt = datetime.strptime(evt_raw_date, "%Y-%m-%d %H:%M:%S")
            simulated_now = datetime(2025, 12, 3)
            if event_dt < simulated_now and evt_status in ['onsale', 'rescheduled', 'postponed']:
                evt_status = 'finalizado'
        except:
            pass
        
        # Description (Info or PleaseNote)
        evt_info = event.get('info', '')
        evt_note = event.get('pleaseNote', '')
        # Prioritize info, fallback to note, then default
        raw_desc = evt_info if evt_info else (evt_note if evt_note else "Evento oficial Ticketmaster")
        # Truncate if necessary (though TEXT supports large strings, let's be safe with 2000 chars)
        if len(raw_desc) > 2000:
            raw_desc = raw_desc[:1997] + "..."
        evt_desc = escape_sql(raw_desc)
        
        # Image
        images = event.get('images', [])
        images.sort(key=lambda x: x.get('width', 0), reverse=True)
        cartel_url = images[0].get('url', '') if images else ''

        # Artist / Group
        attractions = event.get('_embedded', {}).get('attractions', [])
        
        subcat_id = 1 # Default
        
        if attractions:
            main_attraction = attractions[0]
            artist_name = escape_sql(main_attraction.get('name', ''))
            
            # Subcategory Logic with Translation
            classifications = main_attraction.get('classifications', [])
            
            if classifications:
                genre = classifications[0].get('genre', {}).get('name', '')
                subgenre = classifications[0].get('subGenre', {}).get('name', '')
                segment = classifications[0].get('segment', {}).get('name', '')
                
                # Normalize inputs
                norm_sub = normalize_text(subgenre)
                norm_gen = normalize_text(genre)
                norm_seg = normalize_text(segment)
                
                # 1. Try Direct Match (Spanish to Spanish)
                if norm_sub in subcat_map: subcat_id = subcat_map[norm_sub]
                elif norm_gen in subcat_map: subcat_id = subcat_map[norm_gen]
                
                # 2. Try Translation (English to Spanish Key)
                else:
                    # Check Subgenre translation
                    for key, val in genre_translation.items():
                        if key in norm_sub:
                            if val in subcat_map:
                                subcat_id = subcat_map[val]
                                break
                    
                    # Check Genre translation if not found
                    if subcat_id == 1:
                        for key, val in genre_translation.items():
                            if key in norm_gen:
                                if val in subcat_map:
                                    subcat_id = subcat_map[val]
                                    break
                                    
                    # Check Segment translation if still not found
                    if subcat_id == 1:
                        for key, val in genre_translation.items():
                            if key in norm_seg:
                                if val in subcat_map:
                                    subcat_id = subcat_map[val]
                                    break
        else:
            # No attractions found, use event name as artist
            artist_name = evt_name

        # Assign Artist ID
        if artist_name not in artists_db:
            artists_db[artist_name] = artist_id_counter
            insert_artists.append(f"({artist_id_counter}, '{artist_name}', {subcat_id})")
            artist_id_counter += 1
        current_artist_id = artists_db[artist_name]

        # Assign Group ID (Only if artist has > 1 event)
        current_group_id = "NULL"
        if artist_event_count.get(artist_name, 0) > 1:
            group_name = artist_name # Clean name, no "Gira"
            if group_name not in groups_db:
                groups_db[group_name] = group_id_counter
                insert_groups.append(f"({group_id_counter}, '{group_name}', 'Agrupación oficial')")
                group_id_counter += 1
            current_group_id = groups_db[group_name]

        # Assign Event ID
        current_event_id = event_id_counter
        insert_events.append(f"({current_event_id}, '{evt_name}', '{evt_desc}', '{evt_status}', '{cartel_url}', '{evt_raw_date}', {current_artist_id}, {current_group_id})")
        
        # Assign Plano Evento
        plano_id = venue_id 
        current_plano_evento_id = plano_evento_id_counter
        insert_plano_eventos.append(f"({current_plano_evento_id}, '{cartel_url}', {plano_id}, {current_event_id})")
        plano_evento_id_counter += 1
        
        # --- PRICING & PACKAGES GENERATION ---
        # Generate 3 Tiers of Standard Prices + 1 VIP Package for each event
        # Prices are randomized slightly around a base
        base_price = random.randint(500, 1500)
        
        # 1. Low Tier (Verde)
        price_low = base_price
        lp_low_id = lista_precio_id_counter
        insert_listas_precio.append(f"({lp_low_id}, 'General B - Verde', 'Venta General', 'GEN-B', {price_low}, false, 1, {current_event_id})")
        lista_precio_id_counter += 1
        
        # 2. Mid Tier (Naranja)
        price_mid = base_price * 2
        lp_mid_id = lista_precio_id_counter
        insert_listas_precio.append(f"({lp_mid_id}, 'General A - Naranja', 'Venta General', 'GEN-A', {price_mid}, false, 1, {current_event_id})")
        lista_precio_id_counter += 1
        
        # 3. High Tier (Zona GNP)
        price_high = base_price * 4
        lp_high_id = lista_precio_id_counter
        insert_listas_precio.append(f"({lp_high_id}, 'Platino - GNP', 'Venta General', 'PLAT', {price_high}, false, 1, {current_event_id})")
        lista_precio_id_counter += 1
        
        # 4. VIP Package (Zona GNP)
        price_vip = base_price * 6
        lp_vip_id = lista_precio_id_counter
        insert_listas_precio.append(f"({lp_vip_id}, 'Paquete VIP Experience', 'Venta Fans', 'VIP-EXP', {price_vip}, true, 1, {current_event_id})")
        lista_precio_id_counter += 1
        
        # Create Package and Details for VIP
        pkg_id = paquete_id_counter
        insert_paquetes.append(f"({pkg_id}, 'VIP Experience', 'Incluye M&G y Merch', 500.00, {lp_vip_id})")
        paquete_id_counter += 1
        
        # Add benefits to package (Random 2 benefits from 1-8)
        for _ in range(2):
            ben_id = random.randint(1, 8)
            insert_detalles_paquete.append(f"({detalle_paquete_id_counter}, 1, {pkg_id}, {ben_id})")
            detalle_paquete_id_counter += 1

        # SEATING GENERATION FOR ESTADIO GNP (ID 1)
        if venue_id == 1:
            posibles_puertas = ['Puerta 1', 'Puerta 2', 'Puerta 3', 'Puerta 4', 'Acceso A', 'Acceso B', 'Acceso C', 'Acceso Norte', 'Acceso Sur']
            posibles_pasillos = ['Pasillo 1', 'Pasillo 2', 'Pasillo 3', 'Pasillo Central', 'Pasillo Lateral Izq', 'Pasillo Lateral Der']
            
            for sec_name, num_seats in gnp_sections:
                current_seccion_id = seccion_id_counter
                
                # Randomize gate and aisle
                puerta = random.choice(posibles_puertas)
                pasillo = random.choice(posibles_pasillos)
                
                # (seccion_id, nombre, pasillo, acceso_puerta, plano_evento_id)
                insert_secciones.append(f"({current_seccion_id}, '{sec_name}', '{pasillo}', '{puerta}', {current_plano_evento_id})")
                seccion_id_counter += 1
                
                # Determine Price List based on Section Name
                # Zona GNP -> High & VIP
                # Naranja -> Mid
                # Verde -> Low
                target_lp_ids = []
                if "Zona GNP" in sec_name:
                    target_lp_ids.append(lp_high_id)
                    target_lp_ids.append(lp_vip_id) # Also available as VIP
                elif "Naranja" in sec_name:
                    target_lp_ids.append(lp_mid_id)
                else: # Verde
                    target_lp_ids.append(lp_low_id)

                # Generate Seats
                # (asiento_id, fila, numero, disponible, seccion_id, detalle_carrito_id)
                # We will generate seats in rows of 20 for simplicity
                for i in range(1, num_seats + 1):
                    row_num = (i - 1) // 20 + 1
                    seat_num = (i - 1) % 20 + 1
                    fila = f"Fila {row_num}"
                    numero = f"{seat_num}"
                    insert_asientos.append(f"({asiento_id_counter}, '{fila}', '{numero}', true, {current_seccion_id}, NULL)")
                    
                    # Link Seat to Prices
                    for lp_id in target_lp_ids:
                        insert_asiento_precios.append(f"({asiento_precio_id_counter}, {asiento_id_counter}, {lp_id})")
                        asiento_precio_id_counter += 1
                        
                    asiento_id_counter += 1

        event_id_counter += 1

    # 4. Generate SQL File
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("BEGIN;\n\n")
        
        # SKIPPING OTHER INSERTS AS REQUESTED
        # Only writing Sections and Seats for Estadio GNP
        
        if insert_secciones:
            f.write("-- SECCIONES (Estadio GNP)\n")
            f.write("INSERT INTO seccion (seccion_id, nombre, pasillo, acceso_puerta, plano_evento_id) VALUES \n")
            f.write(",\n".join(insert_secciones))
            f.write("\nON CONFLICT DO NOTHING;\n\n")
            f.write(f"SELECT setval('seccion_seccion_id_seq', {seccion_id_counter}, true);\n\n")

        if insert_asientos:
            f.write("-- ASIENTOS (Estadio GNP)\n")
            chunk_size = 5000
            for i in range(0, len(insert_asientos), chunk_size):
                chunk = insert_asientos[i:i + chunk_size]
                f.write("INSERT INTO asiento (asiento_id, fila, numero, disponible, seccion_id, detalle_carrito_id) VALUES \n")
                f.write(",\n".join(chunk))
                f.write("\nON CONFLICT DO NOTHING;\n\n")
            f.write(f"SELECT setval('asiento_asiento_id_seq', {asiento_id_counter}, true);\n\n")

        if insert_listas_precio:
            f.write("-- LISTAS DE PRECIO\n")
            f.write("INSERT INTO lista_precio (lista_precio_id, nombre, fase_venta, codigo, precio_base, paquete_precio, cargo_servicio_id, evento_id) VALUES \n")
            f.write(",\n".join(insert_listas_precio))
            f.write("\nON CONFLICT DO NOTHING;\n\n")
            f.write(f"SELECT setval('lista_precio_lista_precio_id_seq', {lista_precio_id_counter}, true);\n\n")

        if insert_paquetes:
            f.write("-- PAQUETES\n")
            f.write("INSERT INTO paquete (paquete_id, nombre, descripcion, costo_adicional, lista_precio_id) VALUES \n")
            f.write(",\n".join(insert_paquetes))
            f.write("\nON CONFLICT DO NOTHING;\n\n")
            f.write(f"SELECT setval('paquete_paquete_id_seq', {paquete_id_counter}, true);\n\n")

        if insert_detalles_paquete:
            f.write("-- DETALLES PAQUETE\n")
            f.write("INSERT INTO detalle_paquete (paquete_detalle_id, cantidad, paquete_id, beneficio_id) VALUES \n")
            f.write(",\n".join(insert_detalles_paquete))
            f.write("\nON CONFLICT DO NOTHING;\n\n")
            f.write(f"SELECT setval('detalle_paquete_paquete_detalle_id_seq', {detalle_paquete_id_counter}, true);\n\n")

        if insert_asiento_precios:
            f.write("-- ASIENTO PRECIOS\n")
            chunk_size = 5000
            for i in range(0, len(insert_asiento_precios), chunk_size):
                chunk = insert_asiento_precios[i:i + chunk_size]
                f.write("INSERT INTO asiento_precio (asiento_precio_id, asiento_id, lista_precio_id) VALUES \n")
                f.write(",\n".join(chunk))
                f.write("\nON CONFLICT DO NOTHING;\n\n")
            f.write(f"SELECT setval('asiento_precio_asiento_precio_id_seq', {asiento_precio_id_counter}, true);\n\n")

        f.write("COMMIT;\n")

    print(f"Generated SQL with ONLY sections, seats, prices, and packages for Estadio GNP.")
    print(f"Total: {len(insert_secciones)} sections, {len(insert_asientos)} seats, {len(insert_listas_precio)} price lists.")

if __name__ == "__main__":
    main()
