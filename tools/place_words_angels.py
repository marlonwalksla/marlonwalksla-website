"""Words, facts and small drawings for the Angels Flight guide (Dec 26, 2026). Built by tools/build_place_guides.py.

Facts checked Dec 26, 2026 on angelsflight.org (operations and FAQ pages): fares, souvenir round trip, TAP fare, hours, both addresses, wheelchair
boarding at the top, no dogs, 100 million rides, closing dates for filming. Pay at the top and public stairs beside the track: Marlon's own notes and
recent visitor reviews. Dates 1901, 1969, 1996, 2013 and 2017, 298 feet, half a block south: Wikipedia and discoverlosangeles.com.
Left out on purpose, because no source was found: "Olivet always runs on the north side" and "La La Land helped it reopen" (old story text).
The old photo is an early 1900s postcard, out of copyright.
"""
EN, ES = "angels-flight-guide", "guia-angels-flight"
P = "angels-guide-"

T = {
 "en": dict(
  slug=EN, lang="en", h1="Angels Flight Railway", sub="Tickets, hours, photos and what to do at the top.",
  scene="Drawing of Angels Flight at sunset, two orange railway cars climbing Bunker Hill behind the orange arch on Hill Street, with Ernesto taking a photo",
  ern="Ernesto the piñata donkey taking a photo with his instant camera", nav="In this guide",
  jumps=[("go", "Tickets and hours"), ("do", "Things to do"), ("see", "What to see"), ("photos", "Photos to take")],
  go="Angels Flight tickets and hours", facts=[
    ("Cost", "$1.50 each way. 75 cents with a Metro TAP card."), ("Souvenir", "$3 round trip, and you keep the ticket."),
    ("Open", "Every day, 6:45 AM to 10 PM."), ("Pay", "At the top, even if you get on at the bottom. No need to book."),
    ("Ride", "About a minute. It's 298 feet long."), ("Bottom", "351 S Hill St, across from Grand Central Market."), ("Top", "350 S Grand Ave, at California Plaza."),
    ("Metro", "Pershing Square station (B and D Lines), about a block away."), ("Stairs", "Free, right next to the track."),
    ("Access", "Wheelchairs get on at the top. Tell the staff when you arrive."), ("Dogs", "Service animals only."),
    ("Closed?", 'Some days, for filming. Check <a href="https://www.angelsflight.org/" target="_blank" rel="noopener">angelsflight.org</a> before you go.')],
  worth="Is it worth it?", one="One minute, $1.50 and a piece of old LA.", todo="Marlon: your honest answer goes here, in one or two lines.",
  photos="Photos you can get here", light={"hill": "Hill Street", "inside": "Inside", "track": "By the track"}, shots=[
   (P + "arch-640", "The orange Angels Flight arch on Hill Street with a railway car behind it", "hill", "The orange arch", "Stand on the sidewalk and get the car in too."),
   (P + "group-640", "Six guests in front of an Angels Flight car on an instant photo", "hill", "All of you and the car", "Wait for a car to come down, then line up."),
   (P + "skyline-640", "Marlon holding a balloon at Angels Flight with the Downtown LA towers behind", "hill", "Old LA, new LA", "Point up and get the towers behind the arch."),
   (P + "inside-640", "Marlon and guests taking a selfie inside an Angels Flight car", "inside", "The group selfie", "You have about a minute. Be ready."),
   (P + "lamps-640", "A couple standing inside an Angels Flight car under the light bulbs", "inside", "Under the light bulbs", "Stand at the end of the car and shoot down the middle."),
   (P + "side-640", "An Angels Flight car climbing its track on Bunker Hill, seen from the side", "track", "The car on the hill", "Catch it from the side as it climbs.")],
  need="Marlon: we have no photo of Angels Flight lit up at night. One would be great here.",
  do="Things to do", acts=[
   (P + "market-640", "Musicians playing inside Grand Central Market", "Eat at Grand Central Market", "It's right across the street. Go hungry, then ride up."),
   (P + "plaza-640", "California Plaza at the top of Angels Flight, with trees and towers", "Get off at California Plaza", "Sit down and look up. The towers are all around you."),
   (P + "disney-640", "The steel curves of Walt Disney Concert Hall", "Keep going to Grand Avenue", "MOCA, The Broad and Walt Disney Concert Hall are a short walk away.")],
  see="Cool things to see", see_p="Start at the top and ride down.", floors=[
   ("roof", "At the top", [("station", "The station house", "One person runs both cars from here. It's also where you pay.")]),
   ("ride", "On the ride", [
     ("cars", "Sinai and Olivet", "The two cars share one cable. One goes up, the other comes down, and they pass in the middle."),
     ("ads", "The old ads", "Look up, above the windows. They line both sides of the car.")]),
   ("street", "At the bottom", [("arch", "The orange arch", "Look under it. It's full of light bulbs.")])],
  story="The story of Angels Flight", old=(P + "old-624", "Old postcard of Angels Flight climbing Bunker Hill next to the Third Street Tunnel, early 1900s", "Early 1900s, next to the Third Street Tunnel"), years=[
   ("1901", "Bunker Hill is where the rich live, and the hill is steep. Colonel J.W. Eddy builds a little railway to carry them up. They call it the world's shortest railway."),
   ("1969", "The city clears the old houses on Bunker Hill to build towers. Angels Flight is taken apart, and the cars sit in storage for 27 years."),
   ("1996", "It comes back, half a block south of where it started."),
   ("2016", "La La Land comes out. Angels Flight was closed, but it ran for one day so Emma Stone and Ryan Gosling could film their kiss on board."),
   ("2017", "After four years closed, the cars run again. More than 100 million rides so far.")],
  end="Explore it with Marlon", end_p="Angels Flight is a stop on the free walking tour of Downtown LA.",
  btn=("Join a free tour", "/#book"), soft=("More LA Guides", "/guides"), crumb="LA Guides", crumb_u="/guides",
  desc="Angels Flight costs $1.50 each way and runs every day, 6:45 AM to 10 PM. Where to pay, the photos to take and what to do at the top, from an LA guide."),
 "es": dict(
  slug=ES, lang="es", h1="Angels Flight", sub="Boletos, horario, fotos y qué hacer al llegar arriba.",
  scene="Dibujo de Angels Flight al atardecer, dos vagones naranjas subiendo Bunker Hill detrás del arco naranja de Hill Street, con Ernesto tomando una foto",
  ern="Ernesto, el burro piñata, tomando una foto con su cámara instantánea", nav="En esta guía",
  jumps=[("go", "Boletos y horario"), ("do", "Qué hacer"), ("see", "Qué ver"), ("photos", "Qué fotos tomar")],
  go="Boletos y horario de Angels Flight", facts=[
    ("Costo", "$1.50 por viaje. 75 centavos con la tarjeta TAP de Metro."), ("Recuerdo", "$3 ida y vuelta, y te quedas con el boleto."),
    ("Horario", "Todos los días, de 6:45 AM a 10 PM."), ("Pago", "Arriba, aunque te subas abajo. No necesitas reservar."),
    ("Viaje", "Más o menos un minuto. Son 298 pies (91 metros)."), ("Abajo", "351 S Hill St, enfrente del Grand Central Market."), ("Arriba", "350 S Grand Ave, en California Plaza."),
    ("Metro", "Estación Pershing Square (líneas B y D), a una cuadra más o menos."), ("Escaleras", "Gratis, justo al lado de la vía."),
    ("Acceso", "Las sillas de ruedas suben por la estación de arriba. Avísale al personal cuando llegues."), ("Perros", "Solo animales de servicio."),
    ("¿Cerrado?", 'Algunos días, por filmaciones. Revisa <a href="https://www.angelsflight.org/" target="_blank" rel="noopener">angelsflight.org</a> antes de ir.')],
  worth="¿Vale la pena?", one="Un minuto, $1.50 y un pedazo del viejo LA.", todo="Marlon: aquí va tu respuesta honesta, en una o dos líneas.",
  photos="Las fotos que puedes tomar aquí", light={"hill": "Hill Street", "inside": "Adentro", "track": "Junto a la vía"}, shots=[
   (P + "arch-640", "El arco naranja de Angels Flight en Hill Street con un vagón detrás", "hill", "El arco naranja", "Párate en la banqueta y que salga también el vagón."),
   (P + "group-640", "Seis invitados frente a un vagón de Angels Flight en una foto instantánea", "hill", "Todos con el vagón", "Espera a que baje un vagón y acomódense."),
   (P + "skyline-640", "Marlon con un globo en Angels Flight y las torres del centro de LA detrás", "hill", "El viejo LA y el nuevo", "Apunta hacia arriba para que salgan las torres."),
   (P + "inside-640", "Marlon e invitados en una selfie dentro de un vagón de Angels Flight", "inside", "La selfie del grupo", "Tienes como un minuto. Prepárate."),
   (P + "lamps-640", "Una pareja de pie dentro de un vagón de Angels Flight bajo los focos", "inside", "Bajo los focos", "Que posen al fondo. Toma la foto desde la otra punta del vagón."),
   (P + "side-640", "Un vagón de Angels Flight subiendo por la vía en Bunker Hill, visto de lado", "track", "El vagón en la colina", "Tómalo de lado mientras sube.")],
  need="Marlon: no tenemos foto de Angels Flight iluminado de noche. Aquí quedaría muy bien.",
  do="Qué hacer", acts=[
   (P + "market-640", "Músicos tocando dentro del Grand Central Market", "Come en Grand Central Market", "Está justo enfrente. Llega con hambre y después súbete."),
   (P + "plaza-640", "California Plaza, arriba de Angels Flight, con árboles y torres", "Bájate en California Plaza", "Siéntate y mira hacia arriba. Tienes las torres por todos lados."),
   (P + "disney-640", "Las curvas de acero del Walt Disney Concert Hall", "Sigue hasta Grand Avenue", "MOCA, The Broad y el Walt Disney Concert Hall quedan a unos pasos.")],
  see="Lo que tienes que ver", see_p="Empieza arriba y baja en el vagón.", floors=[
   ("roof", "Arriba", [("station", "La estación", "Una sola persona maneja los dos vagones desde aquí. También es donde pagas.")]),
   ("ride", "En el viaje", [
     ("cars", "Sinai y Olivet", "Los dos vagones comparten un cable. Uno sube, el otro baja, y se cruzan a la mitad."),
     ("ads", "Los anuncios viejos", "Mira arriba de las ventanas. Hay por los dos lados del vagón.")]),
   ("street", "Abajo", [("arch", "El arco naranja", "Míralo por debajo. Está lleno de focos.")])],
  story="La historia de Angels Flight", old=(P + "old-624", "Postal antigua de Angels Flight subiendo Bunker Hill junto al túnel de Third Street, a principios de 1900", "Principios de 1900, junto al túnel de Third Street"), years=[
   ("1901", "En Bunker Hill viven los ricos, y la colina es muy empinada. El coronel J.W. Eddy construye un trencito para subirlos. Le dicen el ferrocarril más corto del mundo."),
   ("1969", "La ciudad tumba las casas viejas de Bunker Hill para construir torres. Desarman Angels Flight y guardan los vagones 27 años."),
   ("1996", "Regresa, media cuadra al sur de donde empezó."),
   ("2016", "Se estrena La La Land. Angels Flight estaba cerrado, pero funcionó un día para que Emma Stone y Ryan Gosling filmaran su beso a bordo."),
   ("2017", "Después de cuatro años cerrado, los vagones vuelven a subir. Van más de 100 millones de viajes.")],
  end="Explóralo con Marlon", end_p="Angels Flight es una parada del Free Tour por el centro de LA.",
  btn=("Reserva el Free Tour", "/es#book"), soft=("Más Guías de LA", "/guias"), crumb="Guías de LA", crumb_u="/guias",
  desc="Angels Flight cuesta $1.50 por viaje y abre todos los días, de 6:45 AM a 10 PM. Dónde pagar, qué fotos tomar y qué hacer arriba, según un guía de LA."),
}
PINS = [(262, 214), (92, 336), (196, 536), (96, 632)]

ICON = {
 "station": '<path d="M14 62V30h44v32z" fill="#F47A2A"/><path d="M6 32l9-14h42l9 14z" fill="#1D242B"/><path d="M20 62V40h13v22z" fill="#7A3524"/><path d="M39 40h13v12H39z" fill="#FFE066"/><path d="M36 18V6M36 6h11l-3 3 3 3H36" fill="#FF3FA4"/>',
 "cars": '<path d="M4 66L68 30" fill="none"/><path d="M8 58V44l24-14v14z" fill="#F47A2A"/><path d="M40 40V26l24-14v14z" fill="#F47A2A"/><path d="M13 47v-5l4-2v5zM22 42v-5l4-2v5zM45 29v-5l4-2v5zM54 24v-5l4-2v5z" fill="#BFE6F5" stroke-width="1.8"/><path d="M5 45L35 27M37 27L67 9" fill="none" stroke-width="5"/>',
 "ads": '<path d="M6 14h60v44H6z" fill="#FFF3D6"/><path d="M14 28V21h18v7M23 21v26M17 47h12" fill="none"/><path d="M40 22h18v18H40z" fill="#FFC873"/><circle cx="49" cy="31" r="5" fill="#F47A2A"/><path d="M40 47h18" fill="none"/>',
 "arch": '<path d="M10 28h11v36H10zM51 28h11v36H51z" fill="#F47A2A"/><path d="M21 38q15-20 30 0v-8H21z" fill="#FFC873"/><path d="M5 18h62v13H5z" fill="#F47A2A"/><path d="M2 12h68l-4 7H6z" fill="#1D242B"/><path d="M22 12V5h28v7z" fill="#F47A2A"/><path d="M7 64h17M48 64h17" fill="none" stroke-width="5"/>',
}
# the top of the cutaway: the track with both cars, on its way up to the station
CAP = ('<svg class="pg-dome is-track" viewBox="0 0 400 118" width="400" height="118" aria-hidden="true" focusable="false">'
       '<path d="M10 116L390 30v14L72 116z" fill="#C9B49A"/><path d="M96 90V56l84-19v34zM230 60V26l84-19v34z" fill="#F47A2A"/>'
       '<path d="M104 66l10-2.3v13l-10 2.3zM120 62.400l10-2.300v13l-10 2.300zM136 58.800l10-2.300v13l-10 2.300zM152 55.200l10-2.300v13l-10 2.300zM238 36l10-2.300v13l-10 2.300zM254 32.400l10-2.300v13l-10 2.300zM270 28.800l10-2.300v13l-10 2.300zM286 25.200l10-2.300v13l-10 2.300z" fill="#BFE6F5"/>'
       '<path d="M90 57L186 35M224 27L320 5" fill="none" stroke-width="8"/></svg>')


def place(url, t):
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return {"@type": "TouristAttraction", "@id": url + "#place", "name": "Angels Flight Railway", "alternateName": "Angels Flight", "description": t["one"], "isAccessibleForFree": False,
            "sameAs": ["https://www.angelsflight.org/", "https://en.wikipedia.org/wiki/Angels_Flight"], "image": "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6b306c997763a844f1b2d085_angels-flight-guide-share-1200x630.jpg",
            "address": {"@type": "PostalAddress", "streetAddress": "351 S Hill St", "addressLocality": "Los Angeles", "addressRegion": "CA", "postalCode": "90013", "addressCountry": "US"},
            "geo": {"@type": "GeoCoordinates", "latitude": 34.0514, "longitude": -118.2502},
            "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": days, "opens": "06:45", "closes": "22:00"}]}
