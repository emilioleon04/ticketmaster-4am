import random
import os
from datetime import datetime, timedelta
from faker import Faker

# ================= CONFIGURATION =================
OUTPUT_FILE = "inserts/18_resenas_premium.sql"
NUM_REVIEWS = 3500
BATCH_SIZE = 1000

fake = Faker('es_MX')

# ================= ARTIST MAPPING (REAL IDs FROM DB) =================
# Based on inserts/3_api_inserts.sql
ARTIST_MAP = {
    "Dua Lipa": 67,
    "Bad Bunny": 139,
    "Shakira": 372,
    "Formula 1": 521,
    "Chayanne": 459,
    "Lenny Kravitz": 397,
    "Caifanes": 58,
    "The Weeknd": 458,
    "Iron Maiden": 519,
    "P!NK": 469,
    "Mon Laferte": 471,
    "El Rey León": 6,
    "Cruz Azul": 2
}

# ================= SPECIFIC REVIEWS (Artist ID must match content) =================
specific_reviews = [
    # Dua Lipa (67)
    (67, 5, "Dua Lipa reina", "Qué mujer, qué show. La producción impecable. Lo único malo es que duró poquito, quería más."),
    (67, 5, "Future Nostalgia", "Bailé toda la noche. Levitating en vivo es una experiencia religiosa."),
    
    # Bad Bunny (139)
    (139, 5, "Benito no falla", "El mejor perreo de mi vida. La playa voladora estuvo increíble. YHLQMDLG."),
    (139, 1, "Caos total", "Sobreventa masiva, no pude entrar aunque tenía boleto legítimo. Ticketmaster ratero."),
    (139, 4, "Buen show, mala logística", "El concierto de 10, pero la salida del Azteca fue un infierno de 3 horas."),

    # Shakira (372)
    (372, 5, "Loba", "Shakira sigue moviendo las caderas como nadie. Qué nostalgia escuchar Antología."),
    (372, 5, "Diosa", "Vale cada centavo. La producción visual y su voz en vivo son de otro planeta."),

    # Formula 1 (521)
    (521, 5, "F1esta", "El ambiente en el Foro Sol es único en el mundo. Ver pasar los coches a esa velocidad es impresionante."),
    (521, 2, "Precios abusivos", "Una cerveza 180 pesos y la comida fría. Se pasan de listos con los precios."),
    (521, 4, "Checo Pérez", "Lástima que Checo chocó en la primera vuelta, pero el apoyo de la gente fue incondicional."),

    # Chayanne (459)
    (459, 5, "Papá de México", "Llevé a mi mamá y salió enamorada. Chayanne baila increíble para su edad."),
    (459, 5, "Torero", "Gran espectáculo, cantó todos los éxitos. Salóné y Torero pusieron a todos a bailar."),

    # Lenny Kravitz (397)
    (397, 5, "Rockstar", "Qué estilo tiene este hombre. Are You Gonna Go My Way sonó brutal."),

    # Caifanes (58)
    (58, 5, "Ritual", "La célula que explota con todo el estadio cantando te pone la piel chinita."),
    (58, 4, "Clásicos", "Saúl sigue teniendo esa voz mística. Gran noche de rock en español."),

    # The Weeknd (458)
    (458, 5, "Abel tesfaye", "La estatua gigante y las luces... producción nivel Super Bowl. Blinding Lights fue épico."),
    (458, 3, "No se veía", "Estaba en general B y la estructura del escenario tapaba mucho. Deberían poner más pantallas."),

    # Iron Maiden (519)
    (519, 5, "Up the Irons!", "Eddie en el escenario, duelos de guitarras, Bruce corriendo como loco. Maiden nunca muere."),
    (519, 5, "Metal puro", "El mejor concierto de metal que he visto. La acústica del Foro Sol ayudó mucho."),

    # El Rey León (6)
    (6, 5, "Magia pura", "Los disfraces y la música te transportan a África. Lloré cuando empezó el Ciclo de la Vida."),
    (6, 4, "Excelente obra", "Muy buena producción, aunque los precios de la dulcería del teatro son un robo."),

    # Cruz Azul (2)
    (2, 5, "La Máquina", "Gran ambiente en el estadio. Ganamos y la afición se entregó. Azul de por vida."),
    (2, 1, "Cruzazuleada", "Otra vez perdiendo en el último minuto. Ya no vuelvo a venir."),
]

# ================= GENERIC REVIEWS (Can apply to random artists) =================
generic_positive = [
    ("¡Increíble!", "No tengo palabras, el mejor evento de mi vida. Gracias por traerlos a México."),
    ("Gran experiencia", "Todo muy bien, el acceso fue rápido con el boleto digital."),
    ("Excelente servicio", "Compré en preventa y todo fluyó bien. Recogí mis boletos sin filas."),
    ("Buen ambiente", "La gente súper prendida. Me tocó buen lugar y se disfrutó mucho."),
    ("10/10", "Sin quejas. Baños limpios, buena seguridad, y empezó puntual."),
    ("Lo volvería a vivir", "Fue un regalo y salí encantado. Gran producción."),
    ("Vale la pena", "Aunque los boletos estaban caros, el show lo desquitó.")
]

generic_negative = [
    ("Pésima organización", "Un caos para entrar. Filas de 2 horas y el personal no sabía nada."),
    ("El audio horrible", "No se entendía nada, puro rebote. Parecía que cantaban debajo del agua."),
    ("Robo en despoblado", "La cerveza carísima y te la sirven caliente. Además te obligan a usar cashless."),
    ("Vista parcial", "Tenía una torre de sonido tapándome todo. Ticketmaster no avisó."),
    ("Will Call basura", "No había sistema para imprimir mis boletos. Casi no entro."),
    ("Estacionamiento pesadilla", "2 horas para salir del estacionamiento. No lleven coche."),
    ("Revendedores", "Lleno de revendedores afuera y la policía no hace nada."),
    ("Asientos incómodos", "Las gradas son de cemento y súper pegadas. Terminas con dolor de espalda."),
    ("Sobreventa", "No cabía ni un alfiler. Era peligroso, la gente se empujaba."),
    ("Cargos excesivos", "Pagué casi el doble solo de cargos por servicio. Un abuso.")
]

# ================= HELPERS =================

def escape_sql(val):
    if val is None: return "NULL"
    return "'" + str(val).replace("'", "''") + "'"

def generate_reviews():
    print("--- GENERATING REALISTIC LINKED REVIEWS ---")
    
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    
    resenas = []
    
    for _ in range(NUM_REVIEWS):
        rand_val = random.random()
        
        # 30% Specific Artist Review (High Quality Linked)
        if rand_val < 0.3:
            aid, rating, title, body = random.choice(specific_reviews)
            
        # 70% Generic Review (Random Artist 1-525)
        else:
            aid = random.randint(1, 525)
            if random.random() < 0.7: # Mostly positive
                title, body = random.choice(generic_positive)
                rating = random.randint(4, 5)
            else:
                title, body = random.choice(generic_negative)
                rating = random.randint(1, 2)
        
        # Add slight variation
        if random.random() < 0.2:
            body += " " + fake.sentence()
            
        author = fake.first_name()
        date = fake.past_date(start_date="-1y").strftime("%Y-%m-%d %H:%M:%S")
        status = "aprobada"
        
        # NO ID included, relying on sequence
        resenas.append((rating, author, title, body, date, status, aid))

    # Write SQL
    print("Writing SQL file...")
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("-- GENERATED REALISTIC REVIEWS (LINKED ARTISTS)\n")
        f.write("-- Run this AFTER loading clients/artists\n")
        f.write("ALTER SEQUENCE resena_resena_id_seq RESTART WITH 1;\n\n")
        
        def write_chunk(rows):
            if not rows: return
            for i in range(0, len(rows), BATCH_SIZE):
                chunk = rows[i:i + BATCH_SIZE]
                f.write("INSERT INTO resena (calificacion, nombre_autor, titulo, descripcion, fecha_hora, status, artista_org_id) VALUES\n")
                
                vals = []
                for r in chunk:
                    # r = (rating, author, title, body, date, status, aid)
                    escaped = [escape_sql(x) for x in r]
                    vals.append(f"({', '.join(escaped)})")
                
                f.write(",\n".join(vals))
                f.write(";\n\n")

        write_chunk(resenas)

    print(f"Done! File: {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_reviews()
