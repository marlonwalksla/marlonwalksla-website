"""Words for the two traveler answer pages, English and Spanish (Dec 28, 2026). First drafts for Marlon to edit. Built by tools/build_answer_pages.py.

A "todo" line is a red box: only Marlon can answer it. Nothing in the normal text claims to be Marlon's opinion.
Facts read Dec 28, 2026 (UTC):
- Fares, caps, bank cards, under 6 free: metro.net/fares and /fares/fare-capping. D Line (La Brea, Fairfax, La Cienega open since May 8, 2026; next part fall 2027): metro.net/projects/westside, thesource.metro.net.
- Train times: Metro timetables 802 (June 7, 2026: Union Station to Hollywood/Highland 23 min, Universal 27) and 804 (Dec 14, 2025: 7th St/Metro to Downtown Santa Monica 47).
- LAX: free shuttle every 10 min (metro.net/riding/airport-routes); 45 to 55 min 7th St to LAX/Metro Transit Center (thesource.metro.net); FlyAway $15 since Nov 19, 2026 (flylax.com), about every 30 min (lawa.org schedule).
  People mover still closed, contractor projects March 2027 (yovenice.com, Dec 7, 2026). CHECK AGAIN before go-live.
- DASH 50 cents: ladottransit.com. Big Blue Bus $1.25 by card: bigbluebus.com. Waymo area, not LAX: waymo.com/waymo-one-los-angeles. Rideshare $20 to $40: Marlon's own figure (CANON).
- Crime: LAPD COMPSTAT Central Area, Jan 1 to Dec 19, 2026: 8,629 reports against 8,526 in 2025 (+1.2%); person crimes 2,294 against 2,190 (+4.7%); property 6,335 against 6,336.
  Citywide Jan 1 to Nov 28: total down 8.8%, person crimes down 4.3% (LAPD figures via mynewsla.com, Dec 17, 2026). Preliminary. UPDATE when the full year is out.
- Skid Row, 3rd to 7th and Main to Alameda: Wikipedia, citing the city. Purple shirts 24 hours, (213) 624-2425: downtownla.com. Metro security numbers: metro.net. LAPD non-emergency: lapdonline.org.
"""
LAPD = "https://lapdonlinestrgeacc.blob.core.usgovcloudapi.net/lapdonlinemedia/cntprof.pdf"


def L(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


def T(num, text):
    return f'<a href="tel:{num}">{text}</a>'


SAFE = {
 "en": dict(
  slug="is-downtown-la-safe", twin="es-seguro-el-centro-de-los-angeles", lang="en", name="Is Downtown LA Safe? (draft)",
  h1="Is Downtown LA safe?", lead="The places visitors come for sit close together, and Marlon's free tour walks between them every week. Skid Row starts two blocks east of Broadway, so it helps to know where to turn.",
  todo="Marlon: your answer in one line. Start with yes, no or it depends.",
  hero=("disney-hall-07", "Walt Disney Concert Hall on Grand Avenue by day", "Grand Avenue by day"),
  jumps=[("walk", "Where to walk"), ("night", "At night"), ("help", "Who to call")],
  secs=[
   ("cards", "walk", "Where to walk", "Three areas. You can see them all in one day.", [
     ("the-broad-01", "The Broad museum on Grand Avenue", "Grand Avenue", "Walt Disney Concert Hall, The Broad and MOCA are on the same street."),
     ("angels-side", "An Angels Flight car on its track", "Angels Flight and the market", "Ride down to Hill Street for $1.50. Grand Central Market is across the street. Walk through it to Broadway and the Bradbury Building is right there."),
     ("olv36", "Dancers in the plaza by Olvera Street", "Olvera Street", "The plaza where LA began, across from Union Station.")]),
   ("facts", "skid", "Know where Skid Row is", None, [
     ("Where", "Roughly 3rd to 7th Street, between Main and Alameda."),
     ("What", "A neighborhood where thousands of people live, many of them on the street. It's not a sight. Don't take photos of people."),
     ("Little Tokyo", "From Broadway, walk east on 1st or 2nd Street. You stay north of Skid Row."),
     ("Arts District", "Take the A or E Line to Little Tokyo/Arts District, or get a ride. Don't cut across on foot."),
     ("Check your map", "The shortest walk on your phone may go right through it.")], None),
   ("facts", "night", "At night", None, [
     ("Closing", "Grand Central Market closes at 9 PM and Angels Flight at 10 PM. The streets around them get quieter."),
     ("Your way back", "Decide before dinner. Metro trains run until about midnight."),
     ("Walking", "Stay with other people, on busy, well-lit streets. Going far? Get a ride to the door."),
     ("Your car", "Leave nothing inside that people can see.")], "Marlon: which streets do you walk at night, and where do you stop?"),
   ("text", "numbers", "What the numbers say", [
     "From January 1 to December 19, 2026, " + L(LAPD, "police reports in LAPD's Central area") + ", which includes Downtown and Skid Row, were up 1% from last year. Crimes against people were up 5%. Across the whole city, both went down.",
     "Almost 3 out of 4 reports were theft, break-ins and other property crime. Keep your phone and bag close."]),
   ("facts", "help", "Who to call", None, [
     ("Emergency", T("911", "911")),
     ("Police", T("+18772755273", "877-275-5273") + ", when it's not an emergency."),
     ("Purple shirts", "The safety team in the center of Downtown, 24 hours a day. " + T("+12136242425", "213-624-2425")),
     ("On the Metro", "Text security at " + '<a href="sms:+12137882777">213-788-2777</a>' + " or call " + T("+18889507233", "888-950-7233") + ".")], None),
   ("faq", "faq", "Good to know", [
     ("Is Grand Central Market in Skid Row?", "No. The market is on Broadway. Skid Row starts at Main Street, two blocks east.", ""),
     ("Can I walk from Walt Disney Concert Hall to Olvera Street?", "Yes, it's about a mile. The free tour does it in 2.5 hours, with 9 stops. By train, take the B or D Line from Pershing Square to Union Station, two stops.", ""),
     ("Is it a good place to stay?", "Every Metro rail line except the C and K stops Downtown, so it's easy to get around without a car.", "Marlon: would you tell a guest to stay Downtown? Which part?"),
     ("Is the Metro safe?", "You can text Metro security from any train or station, any time of day.", "Marlon: what do you tell guests about riding the Metro?")])],
  end="Walk it with Marlon", end_p="See Historic Downtown LA with a guide and a group. 2.5 hours, 9 stops, tip-based.",
  btn=("Join a free tour", "/#book"), soft=("LA without a car", "/los-angeles-without-a-car"),
  seo="Is Downtown LA Safe? Where to Walk, Day and Night | MarlonWalksLA",
  desc="Is Downtown LA safe to walk around? Where visitors go, where Skid Row starts, what changes at night, this year's police numbers and who to call."),
 "es": dict(
  slug="es-seguro-el-centro-de-los-angeles", twin="is-downtown-la-safe", lang="es", name="¿Es seguro el centro de Los Ángeles? (borrador)",
  h1="¿Es seguro el centro de Los Ángeles?", lead="Los lugares que vienes a ver están cerca uno del otro, y el Free Tour de Marlon los camina cada semana. Skid Row empieza a dos cuadras al este de Broadway, así que conviene saber dónde dar vuelta.",
  todo="Marlon: tu respuesta en una línea. Empieza con sí, no o depende.",
  hero=("disney-hall-07", "El Walt Disney Concert Hall en Grand Avenue de día", "Grand Avenue de día"),
  jumps=[("walk", "Por dónde caminar"), ("night", "De noche"), ("help", "A quién llamar")],
  secs=[
   ("cards", "walk", "Por dónde caminar", "Son tres zonas. Puedes verlas todas en un día.", [
     ("the-broad-01", "El museo The Broad en Grand Avenue", "Grand Avenue", "El Walt Disney Concert Hall, The Broad y MOCA están en la misma calle."),
     ("angels-side", "Un vagón de Angels Flight en su vía", "Angels Flight y el mercado", "Baja a Hill Street por $1.50. Grand Central Market está enfrente. Crúzalo hasta Broadway y ahí está el Bradbury Building."),
     ("olv36", "Bailarines en la plaza junto a la Placita Olvera", "Placita Olvera", "La plaza donde nació Los Ángeles, enfrente de Union Station.")]),
   ("facts", "skid", "Ubica dónde está Skid Row", None, [
     ("Dónde", "Más o menos de la calle 3 a la 7, entre Main y Alameda."),
     ("Qué es", "Un barrio donde viven miles de personas, muchas de ellas en la calle. No es una atracción. No le tomes fotos a la gente."),
     ("Little Tokyo", "Desde Broadway, camina al este por la calle 1 o la 2. Así te quedas al norte de Skid Row."),
     ("Arts District", "Toma la línea A o E hasta Little Tokyo/Arts District, o pide un auto. No cruces caminando."),
     ("Revisa el mapa", "La ruta más corta en tu teléfono puede pasar justo por ahí.")], None),
   ("facts", "night", "De noche", None, [
     ("Cierran", "Grand Central Market cierra a las 9 PM y Angels Flight a las 10 PM. Las calles de alrededor se vacían."),
     ("El regreso", "Decídelo antes de cenar. El Metro pasa hasta la medianoche, más o menos."),
     ("Caminar", "Quédate donde haya gente y buena luz. ¿Vas lejos? Pide un auto hasta la puerta."),
     ("Tu auto", "No dejes nada a la vista.")], "Marlon: ¿por qué calles caminas de noche y hasta dónde llegas?"),
   ("text", "numbers", "Lo que dicen los números", [
     "Del 1 de enero al 19 de diciembre de 2026, " + L(LAPD, "los reportes en la zona Central de la policía (LAPD)") + ", que incluye el centro y Skid Row, subieron 1% frente al año pasado. Los delitos contra personas subieron 5%. En toda la ciudad, los dos bajaron.",
     "Casi 3 de cada 4 reportes fueron robos sin violencia y otros delitos contra la propiedad. Cuida tu teléfono y tu bolsa."]),
   ("facts", "help", "A quién llamar", None, [
     ("Emergencia", T("911", "911")),
     ("Policía", T("+18772755273", "877-275-5273") + ", si no es una emergencia. Marca 2 para español."),
     ("Camisas moradas", "El equipo de seguridad de la zona central, las 24 horas. " + T("+12136242425", "213-624-2425")),
     ("En el Metro", "Manda un mensaje a seguridad al " + '<a href="sms:+12137882777">213-788-2777</a>' + " o llama al " + T("+18889507233", "888-950-7233") + ".")], None),
   ("faq", "faq", "Bueno saberlo", [
     ("¿Grand Central Market está en Skid Row?", "No. El mercado está en Broadway. Skid Row empieza en Main Street, dos cuadras al este.", ""),
     ("¿Puedo caminar del Walt Disney Concert Hall a la Placita Olvera?", "Sí, es como una milla (1.6 km). El Free Tour lo hace en 2.5 horas, con 9 paradas. En tren, toma la línea B o D de Pershing Square a Union Station, dos paradas.", ""),
     ("¿Conviene hospedarse en el centro?", "Todas las líneas de tren del Metro, menos la C y la K, paran en el centro. Es fácil moverte sin auto.", "Marlon: ¿le dirías a un invitado que se quede en el centro? ¿En qué parte?"),
     ("¿Es seguro el Metro?", "Puedes mandarle un mensaje a seguridad desde cualquier tren o estación, a cualquier hora.", "Marlon: ¿qué les dices a tus invitados sobre el Metro?")])],
  end="Camínalo con Marlon", end_p="Conoce el centro histórico de Los Ángeles con un guía y un grupo, en español. 2.5 horas, 9 paradas, con propina.",
  btn=("Reserva el Free Tour", "/es#book"), soft=("Los Ángeles sin auto", "/los-angeles-sin-auto"),
  seo="¿Es Seguro el Centro de Los Ángeles? De Día y de Noche | MarlonWalksLA",
  desc="¿Es seguro caminar por el centro de Los Ángeles? Por dónde ir, dónde empieza Skid Row, qué cambia de noche, las cifras de este año y a quién llamar."),
}

CAR = {
 "en": dict(
  slug="los-angeles-without-a-car", twin="los-angeles-sin-auto", lang="en", name="Los Angeles Without a Car (draft)",
  h1="Los Angeles without a car", lead="Trains reach Downtown, Hollywood, Universal Studios, the museums and the beach in Santa Monica. For the Hollywood Sign and Malibu, plan on a ride.",
  todo="Marlon: would you tell a friend to skip the car? One or two lines.",
  hero=("sm24", "Santa Monica beach seen from the pier", "Santa Monica, end of the E Line"),
  jumps=[("trains", "Where trains go"), ("pay", "How to pay"), ("lax", "From LAX"), ("days", "3 days by train")],
  secs=[
   ("lines", "trains", "Where the trains take you", "Times are on the train, from Downtown.", [
     ("BD", "Angels Flight and Grand Central Market", "Pershing Square station."),
     ("AE", "Walt Disney Concert Hall and The Broad", "Grand Av Arts/Bunker Hill station."),
     ("ABD", "Olvera Street", "Union Station. It's across the street."),
     ("B", "Hollywood Walk of Fame", "Hollywood/Highland station, 23 minutes from Union Station."),
     ("B", "Universal Studios", "Universal City/Studio City station, 27 minutes from Union Station. Then a free shuttle up the hill."),
     ("B", "Griffith Observatory", "Vermont/Sunset station, then the DASH Observatory bus for 50 cents."),
     ("D", "LACMA, Academy Museum and Petersen", "Wilshire/Fairfax station, open since May 2026."),
     ("E", "Lucas Museum and Exposition Park", "Expo Park/USC station."),
     ("E", "Santa Monica Pier", "Downtown Santa Monica station, 47 minutes from 7th St/Metro. Then walk a few blocks.")]),
   ("facts", "pay", "How to pay", None, [
     ("One ride", "$1.75, with 2 hours of free transfers. No round trips."),
     ("The most you pay", "$5 a day or $18 in 7 days."),
     ("Tap", "Your bank card, phone or a TAP card. Use the same one every time, or the limit doesn't count."),
     ("Cash", "On buses only, exact change. The $5 limit doesn't count."),
     ("Kids", "Under 6 ride free with you."),
     ("Hours", "About 4 AM to midnight. Every 10 minutes for most of the day.")], None),
   ("facts", "lax", "From LAX to Downtown", None, [
     ("Bus, $15", "FlyAway goes straight to Union Station, about every 30 minutes. Wait at the blue columns outside arrivals."),
     ("Train, $1.75", "Take the free shuttle to LAX/Metro Transit Center, the K Line to Expo/Crenshaw, then the E Line. About an hour on the trains, plus the shuttle."),
     ("Not open yet", "The airport's new train, the People Mover. No opening date so far.")], None),
   ("cards", "ride", "Where you need a ride", "Rideshares run $20 to $40 between the big sights. Waymo, the cars with no driver, covers Santa Monica, Hollywood and Downtown, but not LAX.", [
     ("hollywood-sign-08", "Two visitors looking at the Hollywood Sign from Lake Hollywood Park", "The Hollywood Sign", "Lake Hollywood Park has the close view, and no good bus gets you there."),
     ("rodeo0", "Rodeo Drive at night with holiday lights", "Beverly Hills", "The D Line stops at Wilshire/La Cienega, on the east side. Rodeo Drive is a short ride from there."),
     ("venice-canals-04", "A bridge over the Venice Canals", "Venice", "From Santa Monica, walk the beach path or take Big Blue Bus 1 for $1.25.")]),
   ("days", "days", "3 days by train", "One area a day. That's what makes it work.", [
     ("Day 1", "Downtown", "Walt Disney Concert Hall, The Broad, Angels Flight, lunch at Grand Central Market, then Olvera Street. The Broad closes Mondays."),
     ("Day 2", "Hollywood", "The Walk of Fame in the morning. Then the B Line to Vermont/Sunset and the DASH bus up to Griffith Observatory for sunset. It's closed Mondays."),
     ("Day 3", "The beach", "The E Line to Santa Monica, the pier, then the beach path to Venice.")]),
   ("facts", "stay", "Where to stay without a car", None, [
     ("Downtown", "The most trains. One ride to Hollywood, Santa Monica or the museums."),
     ("Hollywood", "B Line to Downtown and Universal Studios."),
     ("Koreatown", "B and D Lines. Between Downtown, Hollywood and the museums."),
     ("Santa Monica", "E Line to Downtown. You can walk to the beach.")], "Marlon: which one would you pick, and for who?")],
  end="No car? Marlon drives.", end_p="Hotel pickup, the Hollywood Sign up close and sunset at Griffith Observatory. Up to 4 guests.",
  btn=("See the Sunset Hike", "/hollywood-sign-sunset-hike"), soft=("Is Downtown LA safe?", "/is-downtown-la-safe"),
  seo="Los Angeles Without a Car: Trains, Fares and LAX | MarlonWalksLA",
  desc="Los Angeles without a car: where the Metro takes you, what it costs, how to get from LAX to Downtown, where you need a ride, and 3 days by train."),
 "es": dict(
  slug="los-angeles-sin-auto", twin="los-angeles-without-a-car", lang="es", name="Los Ángeles sin auto (borrador)",
  h1="Los Ángeles sin auto", lead="El tren llega al centro, Hollywood, Universal Studios, los museos y la playa de Santa Monica. Para el letrero de Hollywood y Malibú, vas a necesitar que alguien te lleve.",
  todo="Marlon: ¿le dirías a un amigo que no rente auto? Una o dos líneas.",
  hero=("sm24", "La playa de Santa Monica vista desde el muelle", "Santa Monica, al final de la línea E"),
  jumps=[("trains", "A dónde llega"), ("pay", "Cómo pagar"), ("lax", "Desde LAX"), ("days", "3 días en tren")],
  secs=[
   ("lines", "trains", "A dónde te lleva el tren", "Los tiempos son en el tren, desde el centro.", [
     ("BD", "Angels Flight y Grand Central Market", "Estación Pershing Square."),
     ("AE", "Walt Disney Concert Hall y The Broad", "Estación Grand Av Arts/Bunker Hill."),
     ("ABD", "Placita Olvera", "Union Station. Está enfrente."),
     ("B", "Paseo de la Fama de Hollywood", "Estación Hollywood/Highland, a 23 minutos de Union Station."),
     ("B", "Universal Studios", "Estación Universal City/Studio City, a 27 minutos de Union Station. De ahí sube un autobús gratis."),
     ("B", "Observatorio Griffith", "Estación Vermont/Sunset y luego el autobús DASH Observatory, 50 centavos."),
     ("D", "LACMA, Academy Museum y Petersen", "Estación Wilshire/Fairfax, abierta desde mayo de 2026."),
     ("E", "Lucas Museum y Exposition Park", "Estación Expo Park/USC."),
     ("E", "Muelle de Santa Monica", "Estación Downtown Santa Monica, a 47 minutos de 7th St/Metro. Luego caminas unas cuadras.")]),
   ("facts", "pay", "Cómo pagar", None, [
     ("Un viaje", "$1.75, con 2 horas de transbordos gratis. No cuenta ida y vuelta."),
     ("Lo máximo", "$5 al día o $18 en 7 días."),
     ("Acerca", "Tu tarjeta del banco, tu teléfono o una tarjeta TAP. Usa siempre la misma, o no cuenta el límite."),
     ("Efectivo", "Solo en el autobús, con el monto exacto. No cuenta el límite de $5."),
     ("Niños", "Menores de 6 viajan gratis contigo."),
     ("Horario", "De 4 AM a medianoche, más o menos. Cada 10 minutos casi todo el día.")], None),
   ("facts", "lax", "Del aeropuerto (LAX) al centro", None, [
     ("Autobús, $15", "FlyAway va directo a Union Station, cada 30 minutos más o menos. Espéralo en las columnas azules, afuera de llegadas."),
     ("Tren, $1.75", "Toma el autobús gratis a LAX/Metro Transit Center, la línea K a Expo/Crenshaw y luego la línea E. Como una hora en los trenes, más el autobús."),
     ("Aún no abre", "El tren nuevo del aeropuerto, el People Mover. Todavía no hay fecha.")], None),
   ("cards", "ride", "Dónde necesitas un auto", "Un Uber o Lyft cuesta de $20 a $40 entre los lugares más visitados. Waymo, el auto sin chofer, cubre Santa Monica, Hollywood y el centro, pero no LAX.", [
     ("hollywood-sign-08", "Dos visitantes mirando el letrero de Hollywood desde Lake Hollywood Park", "El letrero de Hollywood", "Desde Lake Hollywood Park se ve de cerca, y ningún autobús te deja bien ahí."),
     ("rodeo0", "Rodeo Drive de noche con luces navideñas", "Beverly Hills", "La línea D para en Wilshire/La Cienega, del lado este. De ahí a Rodeo Drive es un viaje corto en auto."),
     ("venice-canals-04", "Un puente sobre los canales de Venice", "Venice", "Desde Santa Monica, camina junto a la playa o toma el Big Blue Bus 1 por $1.25.")]),
   ("days", "days", "3 días en tren", "Una zona por día. Así sí funciona.", [
     ("Día 1", "El centro", "Walt Disney Concert Hall, The Broad, Angels Flight, comida en Grand Central Market y luego la Placita Olvera. The Broad cierra los lunes."),
     ("Día 2", "Hollywood", "El Paseo de la Fama en la mañana. Luego la línea B a Vermont/Sunset y el autobús DASH al Observatorio Griffith para el atardecer. Cierra los lunes."),
     ("Día 3", "La playa", "La línea E a Santa Monica, el muelle y después el camino junto a la playa hasta Venice.")]),
   ("facts", "stay", "Dónde hospedarte sin auto", None, [
     ("El centro", "Donde pasan más trenes. Un solo tren a Hollywood, Santa Monica o los museos."),
     ("Hollywood", "Línea B al centro y a Universal Studios."),
     ("Koreatown", "Líneas B y D. Entre el centro, Hollywood y los museos."),
     ("Santa Monica", "Línea E al centro. Llegas a la playa caminando.")], "Marlon: ¿cuál escogerías y para quién?")],
  end="¿Sin auto? Maneja Marlon.", end_p="Te recoge en tu hotel, ves el letrero de Hollywood de cerca y el atardecer en el Observatorio Griffith. Hasta 4 personas.",
  btn=("Ver la caminata al atardecer", "/caminata-letrero-hollywood-atardecer"), soft=("¿Es seguro el centro?", "/es-seguro-el-centro-de-los-angeles"),
  seo="Los Ángeles sin Auto: Cómo Moverte en Metro | MarlonWalksLA",
  desc="Cómo moverse en Los Ángeles sin auto: a dónde llega el Metro, cuánto cuesta, cómo ir de LAX al centro, dónde necesitas un auto y 3 días en tren."),
}
PAGES = [SAFE["en"], SAFE["es"], CAR["en"], CAR["es"]]
