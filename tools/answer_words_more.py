"""Words for six more traveler answer pages, English and Spanish (Dec 28, 2026): how many days, where to stay, overrated, with family, LAX layover, tipping.
The English "how many days" and "where to stay" pages link to four attraction guide drafts (universal-studios-hollywood-guide, disneyland-guide, academy-museum-guide, los-angeles-museums-guide): those must go live first or together.
First drafts for Marlon to edit. Built by tools/build_answer_pages.py. A "todo" line is a red box: only Marlon can answer it.
Marlon does not want day itineraries (Dec 23): the "how many days" page only shows which places go together.
Facts read Dec 28, 2026 (UTC). Places, hours and prices already checked for the place guides: see tools/place_words_drafts.py. Trains and FlyAway: see tools/answer_words.py. New here:
- Closed days: griffithobservatory.lacity.gov/visit, academymuseum.org/visit, lacma.org/visit/plan-your-visit/hours (its page shows two tables; the regular one closes Wednesdays only). The Broad and the Getty Center close Mondays.
- California Science Center: free, 10 to 5; the space center with Endeavour opened Nov 13, 2026, timed reservation $4 (its press release via finance.yahoo.com).
- Natural History Museum prices: nhm.org/plan-your-visit. LACMA prices: lacma.org tickets page. Academy Museum free at 17 and under. La Brea Tar Pits museum closed July 2026 to 2028, park open: nhmlac.org.
- Griffith Observatory elevators, free wheelchairs, strollers: its accessibility page. Car seat law: chp.ca.gov (Vehicle Code 27360, 27363).
- Downtown to Santa Monica, 20 to 45 minutes on the 10: santamonica.com/transportation. Hotel tax 14% in the City of LA (Measure TT, 16%, was rejected in June 2026: cityclerk.lacity.org file 26-1100-S3).
- Layover: miles and the order of places from discoverlosangeles.com/travel/lax-layover-go-have-some-fun; its layover lengths (2 to 3, 4 to 6, 8 or more hours) are turned into free hours here, after the 2 or 3 hours before a flight from its LAX guide; no lockers and LAX-it from flylax.com; In-N-Out address from in-n-out.com;
  Big Blue Bus 3 from transit.wiki and bigbluebus.com ($1.25); immigration at the first US airport from onemileatatime.com. The bus's running time was not checked, so the page doesn't give one.
- Tipping amounts: nerdwallet.com and pewresearch.org (Nov 2023). Tips and wages: dir.ca.gov. Service charges: laist.com. Sales tax 9.75% LA and 10.75% Santa Monica: cdtfa.ca.gov (table through Sept 30, 2026).
  No tip amount for Marlon's own tours: Marlon says that in person (Dec 2026).
"""

FREE = {"en": ("Join a free tour", "/#book"), "es": ("Reserva el Free Tour", "/es#book")}
PRIV = {"en": ("See the private tours", "/los-angeles-tours"), "es": ("Ver los tours privados", "/excursiones-los-angeles")}

DAYS = {
 "en": dict(
  slug="how-many-days-in-los-angeles", twin="cuantos-dias-en-los-angeles", lang="en", name="How Many Days in Los Angeles? (draft)",
  h1="How many days do you need in Los Angeles?", lead="Count areas, not places. Los Angeles is spread out, so a good day stays in one area. Pick the areas you want and you have your number.",
  todo="Marlon: how many days do you tell first-time guests? One line.",
  hero=("hollywood-sign-10", "The hills and the Hollywood Sign under an orange sunset", "Sunset from Griffith Observatory"),
  jumps=[("together", "What goes together"), ("days", "By number of days"), ("closed", "Closed days")],
  secs=[
   ("cards", "together", "What goes together", "Each card is one area. Give it a day, or half a day if you move fast.", [
     ("angels-side", "An Angels Flight car on its track", "Downtown", "Walt Disney Concert Hall, The Broad, Angels Flight, Grand Central Market and Olvera Street. You can walk it all."),
     ("hollywood-sign-08", "Two visitors looking at the Hollywood Sign from Lake Hollywood Park", "Hollywood and Griffith Park", "The Walk of Fame, the Hollywood Sign and Griffith Observatory. The Observatory goes last, for sunset."),
     ("santa-monica-04", "Santa Monica Pier over the blue ocean", "Santa Monica and Venice", "The pier, the beach path and the canals. It's about 40 minutes on foot from one beach to the other."),
     ("rodeo0", "Rodeo Drive at night with holiday lights", "Beverly Hills and Miracle Mile", "Rodeo Drive, The Grove, LACMA and the Academy Museum. Urban Light, the lamp posts at LACMA, looks best after dark.")]),
   ("facts", "days", "By number of days", None, [
     ("1 day", "One area. Two if you have a ride and start early."),
     ("2 days", "Downtown and Hollywood, or Hollywood and the beach."),
     ("3 days", "Downtown, Hollywood and the beach."),
     ("4 or 5 days", 'Add Beverly Hills and the <a href="/los-angeles-museums-guide">museums</a>, or a theme park.'),
     ("Theme parks", '<a href="/universal-studios-hollywood-guide">Universal Studios</a> takes a full day. So does <a href="/disneyland-guide">Disneyland</a>, and it\'s in Anaheim, not in LA.')], "Marlon: would you change any of these?"),
   ("facts", "apart", "What doesn't fit in one day", None, [
     ("Downtown and the beach", "The E Line takes 47 minutes each way. By car it's 20 to 45 minutes, depending on traffic."),
     ("Universal and Hollywood", "They're one train stop apart, but the park takes the whole day."),
     ("The Getty and Downtown", "The Getty Center is on the Westside. Put it with Santa Monica or Beverly Hills.")], None),
   ("facts", "closed", "Check the closed days", None, [
     ("Monday", "Griffith Observatory, The Broad and the Getty Center."),
     ("Tuesday", 'The <a href="/academy-museum-guide">Academy Museum</a>.'),
     ("Wednesday", "LACMA."),
     ("Until 2028", "The museum at La Brea Tar Pits. The park and the pits are open."),
     ("From March 15, 2027", "The Getty Center closes for a year. It plans to reopen in spring 2028.")], None),
   ("faq", "faq", "Good to know", [
     ("Is one day in LA enough?", "Enough for one area. Downtown works well because everything is close together, and Marlon's free tour covers 9 stops in 2.5 hours.", ""),
     ("Do I need a car?", 'Not for Downtown, Hollywood or Santa Monica. Trains go to all three. See <a href="/los-angeles-without-a-car">LA without a car</a>.', ""),
     ("What should I leave out?", "A second area on the same day, if it's across the city.", "Marlon: which plan do guests show you that never works?")])],
  end="Start with Downtown", end_p="9 stops in 2.5 hours, with a guide who can help you plan the rest. Tip-based.",
  btn=FREE["en"], soft=("Where to stay in LA", "/where-to-stay-in-los-angeles"),
  seo="How Many Days Do You Need in Los Angeles? | MarlonWalksLA",
  desc="How many days in Los Angeles? What fits in 1, 2, 3 or 5 days, which places go together, what's too far apart and which days the big sights close."),
 "es": dict(
  slug="cuantos-dias-en-los-angeles", twin="how-many-days-in-los-angeles", lang="es", name="¿Cuántos días en Los Ángeles? (borrador)",
  h1="¿Cuántos días se recomienda estar en Los Ángeles?", lead="Cuenta zonas, no lugares. Los Ángeles es muy extensa, así que un buen día se queda en una sola zona. Escoge las zonas que quieres ver y ese es tu número.",
  todo="Marlon: ¿cuántos días les recomiendas a quienes vienen por primera vez? Una línea.",
  hero=("hollywood-sign-10", "Los cerros y el letrero de Hollywood en un atardecer naranja", "Atardecer en el Observatorio Griffith"),
  jumps=[("together", "Qué va junto"), ("days", "Según tus días"), ("closed", "Qué día cierran")],
  secs=[
   ("cards", "together", "Qué lugares van juntos", "Cada tarjeta es una zona. Dale un día, o medio día si vas rápido.", [
     ("angels-side", "Un vagón de Angels Flight en su vía", "El centro", "Walt Disney Concert Hall, The Broad, Angels Flight, Grand Central Market y la Placita Olvera. Todo se camina."),
     ("hollywood-sign-08", "Dos visitantes mirando el letrero de Hollywood desde Lake Hollywood Park", "Hollywood y Griffith Park", "El Paseo de la Fama, el letrero de Hollywood y el Observatorio Griffith. Deja el Observatorio al final, para el atardecer."),
     ("santa-monica-04", "El muelle de Santa Monica sobre el mar azul", "Santa Monica y Venice", "El muelle, el camino junto a la playa y los canales. De una playa a la otra son como 40 minutos caminando."),
     ("rodeo0", "Rodeo Drive de noche con luces navideñas", "Beverly Hills y Miracle Mile", "Rodeo Drive, The Grove, LACMA y el Academy Museum. Urban Light, los faroles de LACMA, se ve mejor de noche.")]),
   ("facts", "days", "Según tus días", None, [
     ("1 día", "Una zona. Dos si tienes en qué moverte y empiezas temprano."),
     ("2 días", "El centro y Hollywood, o Hollywood y la playa."),
     ("3 días", "El centro, Hollywood y la playa."),
     ("4 o 5 días", "Agrega Beverly Hills y los museos, o un parque de diversiones."),
     ("Parques", "Universal Studios toma un día completo. Disneyland también, y está en Anaheim, no en Los Ángeles.")], "Marlon: ¿cambiarías algo de esta lista?"),
   ("facts", "apart", "Lo que no cabe en un día", None, [
     ("El centro y la playa", "La línea E tarda 47 minutos de ida y otros 47 de regreso. En auto son de 20 a 45 minutos, según el tráfico."),
     ("Universal y Hollywood", "Están a una parada de tren, pero el parque se lleva todo el día."),
     ("El Getty y el centro", "El Getty Center está en el oeste de la ciudad. Júntalo con Santa Monica o Beverly Hills.")], None),
   ("facts", "closed", "Revisa qué día cierran", None, [
     ("Lunes", "El Observatorio Griffith, The Broad y el Getty Center."),
     ("Martes", "El Academy Museum."),
     ("Miércoles", "LACMA."),
     ("Hasta 2028", "El museo de La Brea Tar Pits. El parque y los pozos están abiertos."),
     ("Desde el 15 de marzo de 2027", "El Getty Center cierra por un año. Planea abrir otra vez en la primavera de 2028.")], None),
   ("faq", "faq", "Bueno saberlo", [
     ("¿Un día en Los Ángeles es suficiente?", "Alcanza para una zona. El centro funciona bien porque todo está cerca, y el Free Tour de Marlon hace 9 paradas en 2.5 horas.", ""),
     ("¿Necesito auto?", 'Para el centro, Hollywood o Santa Monica, no. El tren llega a los tres. Mira <a href="/los-angeles-sin-auto">Los Ángeles sin auto</a>.', ""),
     ("¿Qué conviene dejar fuera?", "Una segunda zona el mismo día, si está del otro lado de la ciudad.", "Marlon: ¿qué plan te enseñan tus invitados que nunca funciona?")])],
  end="Empieza por el centro", end_p="9 paradas en 2.5 horas, en español, con un guía que te ayuda a planear lo demás. Con propina.",
  btn=FREE["es"], soft=("Dónde hospedarse", "/donde-hospedarse-en-los-angeles"),
  seo="¿Cuántos Días se Recomienda Estar en Los Ángeles? | MarlonWalksLA",
  desc="¿Cuántos días necesitas en Los Ángeles? Qué cabe en 1, 2, 3 o 5 días, qué lugares van juntos, qué queda muy lejos y qué día cierra cada lugar."),
}

STAY = {
 "en": dict(
  slug="where-to-stay-in-los-angeles", twin="donde-hospedarse-en-los-angeles", lang="en", name="Where to Stay in Los Angeles (draft)",
  h1="Where to stay in Los Angeles", lead="There's no single center in LA. Sleep near the things you came to see, or near a train that goes there.",
  todo="Marlon: which area do you recommend the most, and why? One or two lines.",
  hero=("getty-02", "Los Angeles at sunset from the Getty Center", "Los Angeles from the Getty Center"),
  jumps=[("areas", "The areas"), ("trip", "By type of trip"), ("book", "Before you book")],
  secs=[
   ("cards", "areas", "Four areas to compare", "What you can reach from each one.", [
     ("dis24", "Downtown towers framed by the steel of Walt Disney Concert Hall", "Downtown", "The most trains in the city. Walk to The Broad, Grand Central Market and Olvera Street."),
     ("hollywood-01", "The Chinese Theatre on Hollywood Boulevard", "Hollywood", "The Walk of Fame at your door. The B Line goes to Universal Studios and Downtown."),
     ("santa-monica-07", "Sunset over the coast from Palisades Park", "Santa Monica", "The beach, the pier and the Promenade on foot. The E Line goes to Downtown in 47 minutes."),
     ("beverly-hills-02", "The Beverly Hills sign reflected in the lily pond at night", "Beverly Hills", "Rodeo Drive on foot. In the middle, between Hollywood and the beach, but you'll want a car or rides.")]),
   ("facts", "trip", "By type of trip", None, [
     ("No car", "Downtown, Hollywood, Koreatown or Santa Monica. All four are on a train line."),
     ("Beach", "Santa Monica or Venice."),
     ("Universal Studios", 'Universal City, or Hollywood, one train stop away. See the <a href="/universal-studios-hollywood-guide">Universal Studios guide</a>.'),
     ("Disneyland", 'Anaheim, for those nights only. It\'s far from everything else on your list. See the <a href="/disneyland-guide">Disneyland guide</a>.'),
     ("Early flight", "The hotels around LAX, for the last night.")], "Marlon: where would you send a couple, a family and a group of friends?"),
   ("facts", "book", "Before you book", None, [
     ("Tax", "The City of Los Angeles adds 14% to the room. Santa Monica and Beverly Hills are their own cities and set their own."),
     ("Parking", "Ask for the price per night before you rent a car."),
     ("Extra fees", "Look for a resort or amenity fee in the total."),
     ("The map", "Check the exact block, not only the name of the area.")], None),
   ("faq", "faq", "Good to know", [
     ("Is Downtown LA safe to stay in?", 'It changes from block to block. See <a href="/is-downtown-la-safe">Is Downtown LA safe?</a>', ""),
     ("Is it better to stay in one hotel or two?", "With 5 nights or more, two areas can save you time: some nights in Downtown or Hollywood, some by the beach.", "Marlon: do you agree?"),
     ("Is Hollywood a good place to stay?", "It's close to the Walk of Fame, Universal Studios and Griffith Observatory, and it's busy until late.", "Marlon: what do your guests say about staying in Hollywood?")])],
  end="Tell Marlon where you're staying", end_p="On a driving tour, Marlon picks you up at your hotel. Up to 4 guests, one price.",
  btn=PRIV["en"], soft=("How many days in LA?", "/how-many-days-in-los-angeles"),
  seo="Where to Stay in Los Angeles: Areas Compared | MarlonWalksLA",
  desc="Where to stay in Los Angeles with or without a car: Downtown, Hollywood, Santa Monica and Beverly Hills compared, plus hotel tax and parking."),
 "es": dict(
  slug="donde-hospedarse-en-los-angeles", twin="where-to-stay-in-los-angeles", lang="es", name="Dónde hospedarse en Los Ángeles (borrador)",
  h1="Dónde hospedarse en Los Ángeles", lead="Los Ángeles no tiene un solo centro. Duerme cerca de lo que vienes a ver, o cerca de un tren que llegue ahí.",
  todo="Marlon: ¿qué zona recomiendas más y por qué? Una o dos líneas.",
  hero=("getty-02", "Los Ángeles al atardecer desde el Getty Center", "Los Ángeles desde el Getty Center"),
  jumps=[("areas", "Las zonas"), ("trip", "Según tu viaje"), ("book", "Antes de reservar")],
  secs=[
   ("cards", "areas", "Cuatro zonas para comparar", "A dónde llegas desde cada una.", [
     ("dis24", "Torres del centro enmarcadas por el acero del Walt Disney Concert Hall", "El centro", "Donde pasan más trenes. Caminas a The Broad, Grand Central Market y la Placita Olvera."),
     ("hollywood-01", "El Teatro Chino en Hollywood Boulevard", "Hollywood", "El Paseo de la Fama en la puerta. La línea B va a Universal Studios y al centro."),
     ("santa-monica-07", "Atardecer en la costa desde Palisades Park", "Santa Monica", "La playa, el muelle y la Promenade caminando. La línea E llega al centro en 47 minutos."),
     ("beverly-hills-02", "El letrero de Beverly Hills reflejado en el estanque de noche", "Beverly Hills", "Rodeo Drive caminando. Queda en medio, entre Hollywood y la playa, pero vas a querer auto o Uber.")]),
   ("facts", "trip", "Según tu viaje", None, [
     ("Sin auto", "El centro, Hollywood, Koreatown o Santa Monica. Los cuatro tienen tren."),
     ("Playa", "Santa Monica o Venice."),
     ("Universal Studios", "Universal City, o Hollywood, a una parada de tren."),
     ("Disneyland", "Anaheim, solo por esas noches. Queda lejos de todo lo demás."),
     ("Vuelo temprano", "Los hoteles alrededor de LAX, para la última noche.")], "Marlon: ¿a dónde mandarías a una pareja, a una familia y a un grupo de amigos?"),
   ("facts", "book", "Antes de reservar", None, [
     ("Impuesto", "La ciudad de Los Ángeles le suma 14% al cuarto. Santa Monica y Beverly Hills son otras ciudades y tienen el suyo."),
     ("Estacionamiento", "Pregunta cuánto cuesta por noche antes de rentar un auto."),
     ("Cargos extra", "Busca en el total si cobran un resort fee o amenity fee."),
     ("El mapa", "Revisa la cuadra exacta, no solo el nombre de la zona.")], None),
   ("faq", "faq", "Bueno saberlo", [
     ("¿Es seguro hospedarse en el centro?", 'Cambia de una cuadra a otra. Mira <a href="/es-seguro-el-centro-de-los-angeles">¿Es seguro el centro de Los Ángeles?</a>', ""),
     ("¿Un hotel o dos?", "Con 5 noches o más, dos zonas te pueden ahorrar tiempo: unas noches en el centro o Hollywood y otras cerca de la playa.", "Marlon: ¿estás de acuerdo?"),
     ("¿Conviene hospedarse en Hollywood?", "Está cerca del Paseo de la Fama, Universal Studios y el Observatorio Griffith, y hay movimiento hasta tarde.", "Marlon: ¿qué dicen tus invitados que se quedan en Hollywood?")])],
  end="Dile a Marlon dónde te quedas", end_p="En los tours en auto, Marlon te recoge en tu hotel. Hasta 4 personas, un solo precio.",
  btn=PRIV["es"], soft=("¿Cuántos días?", "/cuantos-dias-en-los-angeles"),
  seo="Dónde Hospedarse en Los Ángeles: Zonas | MarlonWalksLA",
  desc="Dónde hospedarse en Los Ángeles, con auto o sin auto: el centro, Hollywood, Santa Monica y Beverly Hills, más impuestos y estacionamiento."),
}

OVER = {
 "en": dict(
  slug="overrated-los-angeles", twin="lugares-sobrevalorados-los-angeles", lang="en", name="What's Overrated in Los Angeles? (draft)",
  h1="What's overrated in Los Angeles?", lead="Mostly it's a surprise: the place is real, but it isn't what people pictured. Here's what you'll find at each one, and what to do next door.",
  todo="Marlon: your most overrated place in LA, and where you'd go instead. This is the whole page, so say it your way.",
  hero=("boul4", "Stars on the sidewalk of Hollywood Boulevard", "The Walk of Fame is a sidewalk"),
  jumps=[("expect", "What to expect"), ("better", "How to do it better"), ("faq", "Quick answers")],
  secs=[
   ("cards", "expect", "What to expect", "Four places people ask about before they go.", [
     ("boul6", "The front of the Chinese Theatre with its red columns", "Hollywood Walk of Fame", "A busy sidewalk with more than 2,700 stars. It's free, and an hour is enough."),
     ("rodeo4", "A sports car parked on Rodeo Drive at night", "Rodeo Drive", "Three blocks of luxury stores. You go to look, not to buy."),
     ("venice-beach-01", "A lifeguard tower on Venice Beach at sunset", "Venice Beach", "Street vendors, skaters and an outdoor gym. The quiet canals are 10 minutes away on foot."),
     ("hollywood-sign-09", "The Hollywood Sign on Mount Lee, seen up close", "The Hollywood Sign", "You can't touch it, it's fenced off. From Griffith Observatory it looks small.")]),
   ("facts", "better", "How to do it better", None, [
     ("Walk of Fame", "Look up your star first at walkoffame.com. Then see the handprints at the Chinese Theatre, also free."),
     ("Rodeo Drive", "Go after dark, when the windows are lit. The city garages nearby give you the first 2 hours free."),
     ("Venice", "Go late in the afternoon on a weekday. See the skatepark, then the canals, then the sunset."),
     ("Hollywood Sign", "Go to Lake Hollywood Park. It's the closest easy view, and it's free.")], "Marlon: what would you add or change?"),
   ("faq", "faq", "Quick answers", [
     ("Is the Walk of Fame worth it?", "As one stop on the way to something else, it's easy: it's free and the B Line comes up right there.", "Marlon: worth it or skip it?"),
     ("Is Downtown LA worth it?", "It has Walt Disney Concert Hall, The Broad, Angels Flight, Grand Central Market and Olvera Street, all close enough to walk.", "Marlon: what surprises your guests about Downtown?"),
     ("What's underrated?", "This one is Marlon's.", "Marlon: three places you'd send a friend that most visitors miss.")])],
  end="See the LA you didn't expect", end_p="Historic Downtown LA on foot with Marlon. 2.5 hours, 9 stops, tip-based.",
  btn=FREE["en"], soft=("How many days in LA?", "/how-many-days-in-los-angeles"),
  seo="What's Overrated in Los Angeles, and What to Do | MarlonWalksLA",
  desc="Is the Walk of Fame worth it? What to really expect at the Walk of Fame, Rodeo Drive, Venice Beach and the Hollywood Sign, and how to do each one better."),
 "es": dict(
  slug="lugares-sobrevalorados-los-angeles", twin="overrated-los-angeles", lang="es", name="Lugares sobrevalorados de Los Ángeles (borrador)",
  h1="¿Qué lugares de Los Ángeles están sobrevalorados?", lead="Casi siempre es la sorpresa: el lugar es real, pero no es como la gente lo imaginaba. Esto es lo que vas a encontrar en cada uno, y qué hacer ahí cerca.",
  todo="Marlon: el lugar más sobrevalorado de Los Ángeles para ti, y a dónde irías en su lugar. De esto trata la página, así que dilo a tu manera.",
  hero=("boul4", "Estrellas en la banqueta de Hollywood Boulevard", "El Paseo de la Fama es una banqueta"),
  jumps=[("expect", "Qué esperar"), ("better", "Cómo hacerlo mejor"), ("faq", "Respuestas rápidas")],
  secs=[
   ("cards", "expect", "Qué esperar", "Cuatro lugares por los que la gente pregunta antes de ir.", [
     ("boul6", "La entrada del Teatro Chino con sus columnas rojas", "Paseo de la Fama", "Una banqueta con mucha gente y más de 2,700 estrellas. Es gratis, y con una hora basta."),
     ("rodeo4", "Un auto deportivo en Rodeo Drive de noche", "Rodeo Drive", "Tres cuadras de tiendas de lujo. Se va a mirar, no a comprar."),
     ("venice-beach-01", "Una torre de salvavidas en Venice Beach al atardecer", "Venice Beach", "Vendedores, patinadores y un gimnasio al aire libre. Los canales, muy tranquilos, están a 10 minutos caminando."),
     ("hollywood-sign-09", "El letrero de Hollywood visto de cerca", "El letrero de Hollywood", "No se puede tocar, tiene cerca. Desde el Observatorio Griffith se ve chiquito.")]),
   ("facts", "better", "Cómo hacerlo mejor", None, [
     ("Paseo de la Fama", "Busca antes tu estrella en walkoffame.com. Luego ve las huellas en el Teatro Chino, también gratis."),
     ("Rodeo Drive", "Ve de noche, con las vitrinas encendidas. En los estacionamientos de la ciudad, las primeras 2 horas son gratis."),
     ("Venice", "Ve entre semana, ya en la tarde. Primero el skatepark, luego los canales y al final el atardecer."),
     ("Letrero de Hollywood", "Ve a Lake Hollywood Park. Es la vista más cercana y fácil, y es gratis.")], "Marlon: ¿qué agregarías o cambiarías?"),
   ("faq", "faq", "Respuestas rápidas", [
     ("¿Vale la pena el Paseo de la Fama?", "Como una parada en camino a otro lugar, es fácil: es gratis y la línea B te deja ahí mismo.", "Marlon: ¿vale la pena o no?"),
     ("¿Vale la pena el centro?", "Tiene el Walt Disney Concert Hall, The Broad, Angels Flight, Grand Central Market y la Placita Olvera, y todo se camina.", "Marlon: ¿qué les sorprende del centro a tus invitados?"),
     ("¿Qué lugar merece más atención?", "Esta la contesta Marlon.", "Marlon: tres lugares a donde mandarías a un amigo y que casi nadie visita.")])],
  end="Conoce el Los Ángeles que no esperabas", end_p="El centro histórico a pie con Marlon, en español. 2.5 horas, 9 paradas, con propina.",
  btn=FREE["es"], soft=("¿Cuántos días?", "/cuantos-dias-en-los-angeles"),
  seo="Lugares Sobrevalorados de Los Ángeles | MarlonWalksLA",
  desc="¿Vale la pena el Paseo de la Fama? Qué esperar en el Paseo de la Fama, Rodeo Drive, Venice Beach y el letrero de Hollywood, y cómo verlos mejor."),
}

FAM = {
 "en": dict(
  slug="los-angeles-with-family", twin="los-angeles-en-familia", lang="en", name="Los Angeles with Kids, Teens or Parents (draft)",
  h1="Los Angeles with kids, teens or parents", lead="The best family days here are short on driving. Pick one area, one big thing, and leave time to sit down.",
  todo="Marlon: one thing you've learned from guiding families.",
  hero=("sm3", "A family under the Route 66 End of the Trail sign on Santa Monica Pier", "Santa Monica Pier"),
  jumps=[("kids", "Kids"), ("teens", "Teens"), ("parents", "Parents and grandparents"), ("car", "Car seats")],
  secs=[
   ("facts", "kids", "With kids", None, [
     ("Space shuttle", "Endeavour stands ready for launch at the California Science Center. The museum is free. Book a timed ticket for the shuttle, $4."),
     ("Dinosaurs", "The Natural History Museum, next door. $18 for adults, $7 for ages 3 to 12. Closed the first Tuesday of most months."),
     ("Santa Monica Pier", "Free to walk in. Rides are $8 to $20 each, or a wristband for $20 to $30 for kids 7 and under."),
     ("Angels Flight", "A train ride that lasts about a minute, for $1.50."),
     ("Griffith Observatory", "Free. Closed Mondays."),
     ("Closed", "The museum at La Brea Tar Pits, until 2028. You can still see the pits from the park.")], "Marlon: what do kids like the most on your tours?"),
   ("cards", "teens", "With teens", "Places with something to do, not only to see.", [
     ("sm22", "The yellow roller coaster at Pacific Park", "The pier and Venice", "Ride the roller coaster, then walk or bike to the skatepark."),
     ("boul7", "The carved dragon above the door of the Chinese Theatre", "Hollywood", "Match your hands with the stars at the Chinese Theatre. Universal Studios is one train stop away."),
     ("lacma-urban-light-04", "A guest standing between the lamp posts of Urban Light", "The museums", "The Academy Museum is about movies, and it's free at 17 and under. Urban Light is right next door.")]),
   ("facts", "parents", "With parents and grandparents", None, [
     ("Griffith Observatory", "Elevators and ramps to every level. Free wheelchairs with a photo ID."),
     ("Getty Center", "A free tram takes you up the hill to the garden and the view. It closes March 15, 2027, until spring 2028."),
     ("Olvera Street", "Music, food and places to sit, on one short street with no cars."),
     ("The beach path", "Santa Monica to Venice is flat."),
     ("Angels Flight", "There are stairs. Tell Marlon before a tour if someone uses a wheelchair or stroller.")], None),
   ("facts", "car", "Car seats", None, [
     ("Under 8", "California law: a car seat or booster, in the back seat. Kids who are 4 feet 9 or taller can use the seat belt."),
     ("Under 2", "The seat faces the back, unless the child weighs 40 pounds or is 40 inches tall."),
     ("On Marlon's tours", "Marlon doesn't have car seats.")], "Marlon: can families bring their own seat and install it in your car?"),
   ("faq", "faq", "Good to know", [
     ("Is the free tour good for kids?", "It's 2.5 hours on foot with 9 stops, and food at Grand Central Market.", "Marlon: from what age does the free tour work?"),
     ("Is a private tour better for a family?", "Your group sets the pace, and Marlon plans breaks when the kids need them. Up to 4 guests fit in the car.", ""),
     ("What do families say?", "\u201cWe went with our 8 and 10-year-old children, and it was a lot of fun.\u201d Valeria B., Google, translated from Spanish.", "")])],
  end="A day at your family's pace", end_p="Private tours for up to 4 guests. Hotel pickup on the driving tours.",
  btn=PRIV["en"], soft=("How many days in LA?", "/how-many-days-in-los-angeles"),
  seo="Los Angeles with Kids, Teens or Parents | MarlonWalksLA",
  desc="What to do in Los Angeles with kids, teens or grandparents: the space shuttle, the pier, free museums, easy places to walk and the car seat law."),
 "es": dict(
  slug="los-angeles-en-familia", twin="los-angeles-with-family", lang="es", name="Los Ángeles en familia (borrador)",
  h1="Qué hacer en Los Ángeles en familia", lead="Los mejores días en familia son los de poco auto. Escoge una zona, una cosa grande, y deja tiempo para sentarse.",
  todo="Marlon: algo que has aprendido guiando familias.",
  hero=("sm3", "Una familia bajo el letrero del final de la Ruta 66 en el muelle de Santa Monica", "Muelle de Santa Monica"),
  jumps=[("kids", "Niños"), ("teens", "Adolescentes"), ("parents", "Papás y abuelos"), ("car", "Sillas para el auto")],
  secs=[
   ("facts", "kids", "Con niños", None, [
     ("Transbordador espacial", "El Endeavour está de pie, listo para despegar, en el California Science Center. El museo es gratis. Reserva tu hora para ver el transbordador, $4."),
     ("Dinosaurios", "El Natural History Museum, al lado. $18 adultos, $7 de 3 a 12 años. Cierra el primer martes de casi todos los meses."),
     ("Muelle de Santa Monica", "Entrar es gratis. Los juegos cuestan de $8 a $20 cada uno, o una pulsera de $20 a $30 para niños de 7 o menos."),
     ("Angels Flight", "Un viaje en tren de como un minuto, por $1.50."),
     ("Observatorio Griffith", "Gratis. Cierra los lunes."),
     ("Cerrado", "El museo de La Brea Tar Pits, hasta 2028. Los pozos se pueden ver desde el parque.")], "Marlon: ¿qué es lo que más les gusta a los niños en tus tours?"),
   ("cards", "teens", "Con adolescentes", "Lugares con algo que hacer, no solo que ver.", [
     ("sm22", "La montaña rusa amarilla de Pacific Park", "El muelle y Venice", "Súbanse a la montaña rusa y luego vayan al skatepark, caminando o en bici."),
     ("boul7", "El dragón tallado sobre la puerta del Teatro Chino", "Hollywood", "Comparen sus manos con las de las estrellas en el Teatro Chino. Universal Studios está a una parada de tren."),
     ("lacma-urban-light-04", "Un invitado entre los faroles de Urban Light", "Los museos", "El Academy Museum es de cine, y es gratis para menores de 18. Urban Light está al lado.")]),
   ("facts", "parents", "Con papás y abuelos", None, [
     ("Observatorio Griffith", "Elevadores y rampas a todos los niveles. Sillas de ruedas gratis con identificación."),
     ("Getty Center", "Un tranvía gratis sube al jardín y a la vista. Cierra el 15 de marzo de 2027, hasta la primavera de 2028."),
     ("Placita Olvera", "Música, comida y dónde sentarse, en una calle corta y sin autos."),
     ("El camino de la playa", "De Santa Monica a Venice todo es plano."),
     ("Angels Flight", "Hay escaleras. Avísale a Marlon antes del tour si alguien usa silla de ruedas o carriola.")], None),
   ("facts", "car", "Sillas para el auto", None, [
     ("Menores de 8", "Ley de California: silla o asiento elevador, en el asiento de atrás. Si miden 1.45 m o más, pueden usar el cinturón."),
     ("Menores de 2", "La silla va mirando hacia atrás, a menos que pesen 18 kg o midan 1 metro."),
     ("En los tours de Marlon", "Marlon no tiene sillas para niños.")], "Marlon: ¿las familias pueden traer su silla y ponerla en tu auto?"),
   ("faq", "faq", "Bueno saberlo", [
     ("¿El Free Tour es bueno para niños?", "Son 2.5 horas caminando con 9 paradas, y comida en Grand Central Market.", "Marlon: ¿desde qué edad funciona el Free Tour?"),
     ("¿Conviene más un tour privado?", "El ritmo lo marca tu grupo, y Marlon hace pausas cuando los niños las necesitan. Caben hasta 4 personas en el auto.", ""),
     ("¿Qué dicen las familias?", "\u201cFuimos con nuestros hijos de 8 y 10 años y fue muy divertido.\u201d Valeria B., Google.", "")])],
  end="Un día al ritmo de tu familia", end_p="Tours privados para hasta 4 personas. En los tours en auto, Marlon los recoge en su hotel.",
  btn=PRIV["es"], soft=("¿Cuántos días?", "/cuantos-dias-en-los-angeles"),
  seo="Qué Hacer en Los Ángeles en Familia, con Niños | MarlonWalksLA",
  desc="Qué hacer en Los Ángeles con niños, adolescentes o abuelos: el transbordador espacial, el muelle, museos gratis y la ley de sillas para el auto."),
}

LAX = {
 "en": dict(
  slug="lax-layover", twin="escala-en-los-angeles", lang="en", name="LAX Layover (draft)",
  h1="Long layover at LAX? Here's what fits", lead="Start from the end: be back 2 hours before a domestic flight and 3 hours before an international one. What's left is your time in LA.",
  todo="Marlon: how many free hours does someone need before you'd tell them to leave the airport?",
  hero=("venice-beach-01", "A lifeguard tower on the beach at sunset", "Venice Beach, about 10 miles from LAX"),
  jumps=[("fits", "What fits"), ("out", "Getting out"), ("bags", "Bags and immigration")],
  secs=[
   ("facts", "fits", "What fits in your free time", None, [
     ("1 to 2 hours", "Stay close. The In-N-Out at 9149 S Sepulveda Blvd is just north of the airport, and planes land right over the little park across the street."),
     ("3 to 4 hours", "The beach, by car. Manhattan Beach is about 5 miles away and Venice about 10."),
     ("5 hours or more", "Downtown. The FlyAway bus goes straight to Union Station, and Olvera Street is across the street."),
     ("Overnight", "A hotel near LAX. Many are within a mile of the airport.")], None),
   ("facts", "out", "Getting out of LAX", None, [
     ("Uber, Lyft, taxi", "From the LAX-it lot, next to Terminal 1. Walk, or take the free shuttle from arrivals, day or night."),
     ("To Downtown", "FlyAway bus, $15, about every 30 minutes."),
     ("To the beach", "Take the free shuttle to LAX/Metro Transit Center, then Big Blue Bus 3 to Santa Monica, $1.25."),
     ("Coming back", "Leave earlier than the map says. The roads around LAX fill up in the afternoon.")], None),
   ("facts", "bags", "Bags and immigration", None, [
     ("Lockers", "LAX has none. Luggage storage companies near the airport charge by the day. Book before you land."),
     ("From another country", "Almost everyone goes through immigration at their first US airport, even with a connection. You usually pick up your bags and check them again."),
     ("Your visa", "You need a visa or an ESTA to come in, even for a few hours. Check yours before you fly.")], None),
   ("cards", "close", "If you make it out", "One place is enough.", [
     ("venice-canals-04", "A bridge over the Venice Canals", "Venice", "The beach, the skatepark and the canals are all close together."),
     ("santa-monica-04", "Santa Monica Pier over the blue ocean", "Santa Monica", "The pier is free, and there's food a few blocks up."),
     ("olv36", "Dancers in the plaza by Olvera Street", "Olvera Street", "The plaza where LA began, across from Union Station and the bus back.")]),
   ("faq", "faq", "Good to know", [
     ("Can I see the Hollywood Sign on a layover?", "Only with a long one. It's on the other side of the city, and you need a car to get close.", "Marlon: how many hours would you need to do it with pickup at LAX?"),
     ("Can Marlon pick me up at LAX?", "Marlon does airport pickups for travel agency groups.", "Marlon: would you do layover tours for regular guests? From what price?")])],
  end="Want someone to plan it?", end_p="Tell Marlon your flight times and what you'd like to see.",
  btn=PRIV["en"], soft=("LA without a car", "/los-angeles-without-a-car"),
  seo="LAX Layover: What to Do in 3, 6 or 8 Hours | MarlonWalksLA",
  desc="What to do on a long LAX layover: what fits in 3, 6 or 8 hours, how to get to the beach or Downtown, where to leave bags and when to be back."),
 "es": dict(
  slug="escala-en-los-angeles", twin="lax-layover", lang="es", name="Escala en Los Ángeles (borrador)",
  h1="¿Escala larga en Los Ángeles? Esto es lo que cabe", lead="Empieza por el final: regresa 2 horas antes de un vuelo nacional y 3 horas antes de uno internacional. Lo que queda es tu tiempo en la ciudad.",
  todo="Marlon: ¿cuántas horas libres necesita alguien para que le digas que salga del aeropuerto?",
  hero=("venice-beach-01", "Una torre de salvavidas en la playa al atardecer", "Venice Beach, a 16 km de LAX"),
  jumps=[("fits", "Qué te da tiempo"), ("out", "Cómo salir"), ("bags", "Maletas y migración")],
  secs=[
   ("facts", "fits", "Qué cabe en tu tiempo libre", None, [
     ("1 a 2 horas", "Quédate cerca. El In-N-Out de 9149 S Sepulveda Blvd está al norte del aeropuerto, y los aviones pasan justo encima del parquecito de enfrente."),
     ("3 a 4 horas", "La playa, en auto. Manhattan Beach está a unos 8 km y Venice a unos 16."),
     ("5 horas o más", "El centro. El autobús FlyAway va directo a Union Station, y la Placita Olvera está enfrente."),
     ("Toda la noche", "Un hotel cerca de LAX. Hay muchos a menos de 2 km.")], None),
   ("facts", "out", "Cómo salir de LAX", None, [
     ("Uber, Lyft o taxi", "Desde el lote LAX-it, junto a la Terminal 1. Camina o toma el autobús gratis afuera de llegadas, a cualquier hora."),
     ("Al centro", "Autobús FlyAway, $15, cada 30 minutos más o menos."),
     ("A la playa", "Toma el autobús gratis a LAX/Metro Transit Center y luego el Big Blue Bus 3 a Santa Monica, $1.25."),
     ("El regreso", "Sal antes de lo que dice el mapa. Las calles alrededor de LAX se llenan en la tarde.")], None),
   ("facts", "bags", "Maletas y migración", None, [
     ("Casilleros", "En LAX no hay. Cerca del aeropuerto hay empresas que guardan maletas y cobran por día. Reserva antes de llegar."),
     ("Si vienes de otro país", "Casi todos pasan migración en su primer aeropuerto de Estados Unidos, aunque tengan conexión. Lo normal es recoger tus maletas y documentarlas otra vez."),
     ("Tu visa", "Necesitas visa o ESTA para entrar, aunque sea por unas horas. Revísalo antes de volar.")], None),
   ("cards", "close", "Si alcanzas a salir", "Con un lugar basta.", [
     ("venice-canals-04", "Un puente sobre los canales de Venice", "Venice", "La playa, el skatepark y los canales están muy cerca."),
     ("santa-monica-04", "El muelle de Santa Monica sobre el mar azul", "Santa Monica", "El muelle es gratis, y hay comida a unas cuadras."),
     ("olv36", "Bailarines en la plaza junto a la Placita Olvera", "Placita Olvera", "La plaza donde nació Los Ángeles, enfrente de Union Station y del autobús de regreso.")]),
   ("faq", "faq", "Bueno saberlo", [
     ("¿Puedo ver el letrero de Hollywood en una escala?", "Solo si es larga. Está del otro lado de la ciudad y necesitas auto para verlo de cerca.", "Marlon: ¿cuántas horas necesitarías para hacerlo recogiendo en LAX?"),
     ("¿Marlon me puede recoger en LAX?", "Marlon recoge en el aeropuerto a grupos de agencias de viaje.", "Marlon: ¿harías tours de escala para otros invitados? ¿Desde qué precio?")])],
  end="¿Quieres que alguien te lo planee?", end_p="Dile a Marlon tus horarios de vuelo y qué te gustaría ver.",
  btn=PRIV["es"], soft=("Los Ángeles sin auto", "/los-angeles-sin-auto"),
  seo="Escala en Los Ángeles: Qué Hacer Cerca de LAX | MarlonWalksLA",
  desc="Qué hacer en una escala larga en Los Ángeles: qué cabe en 3, 6 u 8 horas, cómo ir a la playa o al centro, dónde dejar maletas y cuándo regresar."),
}

TIP = {
 "en": dict(
  slug="tipping-in-los-angeles", twin="propinas-en-los-angeles", lang="en", name="Tipping in Los Angeles (draft)",
  h1="How tipping works in Los Angeles", lead="At a restaurant with table service, people tip 15% to 20%. At a counter, it's up to you. Here's the rest.",
  todo="Marlon: what do you tell guests from countries where nobody tips?",
  hero=("market", "Musicians playing inside Grand Central Market", "Grand Central Market"),
  jumps=[("much", "How much"), ("bill", "Reading the bill"), ("tour", "Free tours")],
  secs=[
   ("facts", "much", "How much to tip", None, [
     ("Restaurant", "15% to 20% of the price before tax. Many guides now say 18% to 20%."),
     ("Bar", "$1 to $2 a drink, or 15% to 20% of the tab."),
     ("Coffee, counter", "Optional. The screen will ask. You can say no."),
     ("Uber, Lyft", "15% to 20%, in the app."),
     ("Hotel room", "$4 to $5 a night for housekeeping, left in the room each day."),
     ("Bags", "About $2 a bag."),
     ("Valet", "$2 to $5 when you get the car back.")], None),
   ("facts", "bill", "Reading the bill", None, [
     ("Tax", "It isn't in the menu price. It adds almost 10% in Los Angeles, and a bit more in Santa Monica."),
     ("Service charge", "Read what it says. If it replaces the tip, you're done. If it's a small fee of 3% to 6%, it usually isn't the tip."),
     ("Big groups", "Look for a tip already added before you add yours."),
     ("Paying by card", "You write the tip on the receipt, or pick it on the screen.")], None),
   ("text", "tour", "How a tip-based tour works", [
     "Booking Marlon's free tour costs nothing. At the end, you tip what the tour was worth to you. There's no minimum.",
     "Cash, card, Venmo, PayPal and Revolut all work."]),
   ("faq", "faq", "Good to know", [
     ("Is a tip required?", "No, unless the bill already includes it. At a table, almost everyone leaves one: 92% of diners in the US say they always or often do.", ""),
     ("Who gets the tip?", "The worker. In California the boss can't keep it or count it as part of the minimum wage.", ""),
     ("Do I tip on a private tour?", "The price of a private tour is fixed, and it covers the group.", "Marlon: what should this say about tips on private tours?")])],
  end="Try a tip-based tour", end_p="Historic Downtown LA with Marlon. 2.5 hours, 9 stops, and you decide what it was worth.",
  btn=FREE["en"], soft=("LA without a car", "/los-angeles-without-a-car"),
  seo="Tipping in Los Angeles: How Much and When | MarlonWalksLA",
  desc="How much to tip in Los Angeles at restaurants, bars, hotels and in an Uber, how to read a service charge, and how a tip-based free tour works."),
 "es": dict(
  slug="propinas-en-los-angeles", twin="tipping-in-los-angeles", lang="es", name="Propinas en Los Ángeles (borrador)",
  h1="Cómo funcionan las propinas en Los Ángeles", lead="En un restaurante con mesero se deja del 15% al 20%. En un mostrador, tú decides. Aquí está lo demás.",
  todo="Marlon: ¿qué les dices a los invitados que vienen de países donde no se deja propina?",
  hero=("market", "Músicos tocando dentro de Grand Central Market", "Grand Central Market"),
  jumps=[("much", "Cuánto dejar"), ("bill", "Cómo leer la cuenta"), ("tour", "Free tours")],
  secs=[
   ("facts", "much", "Cuánto dejar", None, [
     ("Restaurante", "Del 15% al 20% del precio sin impuesto. Muchas guías ya dicen del 18% al 20%."),
     ("Bar", "$1 a $2 por bebida, o del 15% al 20% de la cuenta."),
     ("Café, mostrador", "Opcional. La pantalla te va a preguntar. Puedes decir que no."),
     ("Uber, Lyft", "Del 15% al 20%, en la app."),
     ("Cuarto de hotel", "$4 a $5 por noche para quien limpia. Déjalos en el cuarto cada día."),
     ("Maletas", "Como $2 por maleta."),
     ("Valet parking", "$2 a $5 cuando te entregan el auto.")], None),
   ("facts", "bill", "Cómo leer la cuenta", None, [
     ("Impuesto", "No viene en el precio del menú. Suma casi 10% en Los Ángeles, y un poco más en Santa Monica."),
     ("Service charge", "Lee qué dice. Si reemplaza la propina, ya está. Si es un cargo chico, del 3% al 6%, casi nunca es la propina."),
     ("Grupos grandes", "Revisa si ya viene incluida antes de dejar la tuya."),
     ("Con tarjeta", "Escribes la propina en el recibo, o la escoges en la pantalla.")], None),
   ("text", "tour", "Cómo funciona un free tour", [
     "Reservar el Free Tour de Marlon no cuesta nada. Al final, das lo que el tour valió para ti. No hay mínimo.",
     "Puedes pagar en efectivo, con tarjeta, Venmo, PayPal o Revolut."]),
   ("faq", "faq", "Bueno saberlo", [
     ("¿La propina es obligatoria?", "No, a menos que ya venga en la cuenta. En una mesa casi todos la dejan: 92% de los clientes en Estados Unidos dice que la da siempre o casi siempre.", ""),
     ("¿Quién se queda con la propina?", "El trabajador. En California el patrón no se la puede quedar ni contarla como parte del salario mínimo.", ""),
     ("¿Se da propina en un tour privado?", "El precio de un tour privado es fijo y es por grupo.", "Marlon: ¿qué debe decir aquí sobre las propinas en los tours privados?")])],
  end="Prueba un free tour", end_p="El centro histórico de Los Ángeles con Marlon, en español. 2.5 horas, 9 paradas, y tú decides cuánto valió.",
  btn=FREE["es"], soft=("Los Ángeles sin auto", "/los-angeles-sin-auto"),
  seo="Propinas en Los Ángeles: Cuánto Dejar y Cuándo | MarlonWalksLA",
  desc="Cuánto dejar de propina en Los Ángeles en restaurantes, bares, hoteles y Uber, qué es el service charge y cómo funciona un free tour."),
}
MORE = [d[k] for d in (DAYS, STAY, OVER, FAM, LAX, TIP) for k in ("en", "es")]
