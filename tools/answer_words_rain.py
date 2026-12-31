"""Words for the rainy day answer page, English and Spanish (Dec 30, 2026, LA). Built by tools/build_answer_pages.py.
Started from Marlon's own reply to a guest who asked what to do solo on a rainy New Year's Eve: the Getty for the day, a late movie or a comedy show at night.
A "todo" line is a red box: only Marlon can answer it.
Facts: the Getty Center, The Broad and Grand Central Market from tools/place_words_drafts.py (checked Dec 27 and 28, 2026). Read Dec 30, 2026: the Getty Center closes early on New Year's Eve and is closed New Year's Day (getty.edu/visit/center);
the 2026 Grand Park New Year's Eve event was cancelled for the storm (nbclosangeles.com); Metro was free on New Year's Eve 2026 (nbclosangeles.com). Theaters: americancinematheque.com and thenewbev.com. Comedy: thecomedystore.com and Hollywood Improv.
"""
from answer_words import L

GETTY = "https://www.getty.edu/visit/center/"
BROAD = "https://www.thebroad.org/visit"
FREE = {"en": ("Join a free tour", "/#book"), "es": ("Reserva el Free Tour", "/es#book")}

RAIN = {
 "en": dict(
  slug="rainy-day-in-los-angeles", twin="que-hacer-en-los-angeles-cuando-llueve", lang="en", name="Rainy Day in Los Angeles (draft)",
  h1="What to do in Los Angeles when it rains", lead="Be indoors for the day, then catch a movie or a comedy show at night. It works solo too.",
  todo="Marlon: does your free tour run in the rain? One line.",
  hero=("market", "Musicians playing inside Grand Central Market", "Inside Grand Central Market"),
  jumps=[("day", "For the day"), ("night", "At night"), ("nye", "New Year's Eve")],
  secs=[
   ("cards", "day", "For the day", "Pick one and stay a while.", [
     ("getty4", "The view from the Getty Center terrace", "The Getty Center", "The hard part is getting there. The good part is that it's a large space with a lot of indoor buildings. Free with a timed ticket. Closed Mondays, and closed for a year from March 15, 2027."),
     ("the-broad-01", "The Broad museum on Grand Avenue", "The Broad", "Modern art in Downtown. Free with a timed ticket. Closed Mondays."),
     ("grand-central-market-04", "Grand Central Market in Downtown LA", "Grand Central Market", "Over 30 places to eat under one roof. Open every day, 8 AM to 9 PM.")]),
   ("facts", "night", "At night", None, [
     ("Late movie", "LA has a lot of amazing movie theaters. For older films, look at the " + L("https://www.americancinematheque.com/", "American Cinematheque") + " and the " + L("https://thenewbev.com/", "New Beverly") + "."),
     ("Comedy show", L("https://thecomedystore.com/calendar/", "The Comedy Store") + " or the Hollywood Improv. Check the age limit and drink minimum before you buy."),
     ("Tickets", "Buy them before you leave. Everyone else is looking for a roof too.")], "Marlon: which movie theaters do you love? Name two or three."),
   ("text", "nye", "If it rains on New Year's Eve", [
     "It rained on New Year's a few years ago, and Marlon went out with friends anyway. Many buildings didn't have awnings, so they moved when the rain was light. Once they got inside a bar, everyone was glad to be there and really chummy. The feeling was great when it turned into New Year's.",
     "Check the big outdoor events before you go. In 2026 the storm cancelled the Grand Park celebration in Downtown. The Getty Center closes early on New Year's Eve and doesn't open on New Year's Day."]),
   ("faq", "faq", "Good to know", [
     ("What should I skip in the rain?", "The Hollywood Sign hike and the beach. Save them for a clear day.", "Marlon: anything else you would skip?"),
     ("Is it a good plan if I'm alone?", "Yes. A museum, a movie and a comedy show all work with one ticket.", ""),
     ("How do I get around?", 'Avoid driving if possible, and take the Metro. If you do drive, slow down and turn on your headlights. See <a href="/los-angeles-without-a-car">LA without a car</a>. If there is a flood warning, stay close to where you\'re staying.', "")])],
  end="Back when the sun is out?", end_p="Historic Downtown LA with Marlon. 2.5 hours, 9 stops. Tip-based.",
  btn=FREE["en"], soft=("LA without a car", "/los-angeles-without-a-car"),
  seo="What to Do in Los Angeles When It Rains | MarlonWalksLA",
  desc="Rainy day in Los Angeles? Indoor places for the day, late movies and comedy shows at night, and what to do if it rains on New Year's Eve."),
 "es": dict(
  slug="que-hacer-en-los-angeles-cuando-llueve", twin="rainy-day-in-los-angeles", lang="es", name="Qué hacer en Los Ángeles cuando llueve (borrador)",
  h1="Qué hacer en Los Ángeles cuando llueve", lead="De día, quédate bajo techo. De noche, ve al cine o a un show de comedia. También funciona si viajas por tu cuenta.",
  todo="Marlon: ¿haces el Free Tour cuando llueve? Una línea.",
  hero=("market", "Músicos tocando dentro de Grand Central Market", "Dentro de Grand Central Market"),
  jumps=[("day", "De día"), ("night", "De noche"), ("nye", "Fin de año")],
  secs=[
   ("cards", "day", "De día", "Escoge uno y quédate un buen rato.", [
     ("getty4", "La vista desde la terraza del Getty Center", "Getty Center", "Lo difícil es llegar. Lo bueno es que es un lugar muy grande con muchos edificios bajo techo. Gratis con boleto con horario. Cierra los lunes, y cierra por un año a partir del 15 de marzo de 2027."),
     ("the-broad-01", "El museo The Broad en Grand Avenue", "The Broad", "Arte moderno en el centro. Gratis con boleto con horario. Cierra los lunes."),
     ("grand-central-market-04", "Grand Central Market en el centro de Los Ángeles", "Grand Central Market", "Más de 30 lugares para comer bajo un mismo techo. Abre todos los días, de 8 AM a 9 PM.")]),
   ("facts", "night", "De noche", None, [
     ("Cine", "Los Ángeles tiene muchos cines increíbles. Para películas clásicas, mira la " + L("https://www.americancinematheque.com/", "American Cinematheque") + " y el " + L("https://thenewbev.com/", "New Beverly") + "."),
     ("Comedia", L("https://thecomedystore.com/calendar/", "The Comedy Store") + " o el Hollywood Improv. Los shows son en inglés. Revisa la edad mínima y el consumo mínimo antes de comprar."),
     ("Boletos", "Cómpralos antes de salir. Todos los demás también buscan un techo.")], "Marlon: ¿qué cines te encantan? Dos o tres."),
   ("text", "nye", "Si llueve en fin de año", [
     "Hace unos años llovió en Año Nuevo, y Marlon salió con sus amigos de todos modos. Muchos edificios no tenían techo hacia la calle, así que caminaban cuando llovía poco. Ya dentro de un bar, todos estaban contentos de estar ahí y con ganas de platicar. Se sintió muy bien cuando llegó el Año Nuevo.",
     "Revisa los eventos grandes al aire libre antes de salir. En 2026 la tormenta canceló la fiesta de Grand Park en el centro. El Getty Center cierra temprano el 31 de diciembre y no abre el 1 de enero."]),
   ("faq", "faq", "Bueno saberlo", [
     ("¿Qué dejo para otro día?", "La caminata al letrero de Hollywood y la playa. Guárdalas para un día despejado.", "Marlon: ¿qué más dejarías para otro día?"),
     ("¿Funciona si viajo por mi cuenta?", "Sí. Un museo, una película y un show de comedia funcionan con un solo boleto.", ""),
     ("¿Cómo me muevo?", 'Si puedes, evita manejar y usa el Metro. Si manejas, baja la velocidad y prende las luces. Mira <a href="/los-angeles-sin-auto">Los Ángeles sin auto</a>. Si hay alerta de inundación, quédate cerca de donde te hospedas.', "")])],
  end="¿Vuelves cuando salga el sol?", end_p="El centro histórico de Los Ángeles con Marlon, en español. 2.5 horas, 9 paradas, basado en propinas.",
  btn=FREE["es"], soft=("Los Ángeles sin auto", "/los-angeles-sin-auto"),
  seo="Qué Hacer en Los Ángeles Cuando Llueve | MarlonWalksLA",
  desc="¿Llueve en Los Ángeles? Lugares bajo techo para el día, cine y comedia para la noche, y qué hacer si llueve en fin de año."),
}
RAINY = [RAIN[k] for k in ("en", "es")]
