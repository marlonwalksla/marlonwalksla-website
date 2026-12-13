/* LA Guides hub: script. Copied from page-embeds/guides.html by tools/build_guides_hub.py; do not edit by hand. */
(function () {
  'use strict';
  var root = document.getElementById('mwg');
  if (!root || root.getAttribute('data-ready')) return;
  root.setAttribute('data-ready', '1');

  var path = location.pathname.replace(/\/+$/, '') || '/';
  var src = document.querySelector('.mwg-src');
  var ES = /^\/guias(\/|$)/.test(path) || (src && src.getAttribute('data-lang') === 'es') || document.documentElement.lang === 'es';
  if (ES) document.documentElement.lang = 'es';
  var slug = (path.match(/^\/(?:guides|guias)\/([^\/]+)$/) || [])[1] || '';
  var view = slug ? 'guide' : 'hub';

  var prod = /^(www\.)?marlonwalksla\.com$/i.test(location.hostname);
  var REPO = 'marlonwalksla/marlonwalksla-website';
  var MAIN = 'https://cdn.jsdelivr.net/gh/' + REPO + '@main/';
  /* guides.json is new: the test site reads it from branch test, marlonwalksla.com from branch live */
  var DATA_V = '582c2bcc57';
  var DATA = prod ? 'https://cdn.jsdelivr.net/gh/' + REPO + '@live/guides.json?v=' + DATA_V : 'https://raw.githubusercontent.com/' + REPO + '/test/guides.json?v=' + Math.floor(Date.now() / 60000);
  var TOKEN = 'pk.eyJ1IjoibWFybG9ud2Fsa3NsYSIsImEiOiJjbXM5YWhuOGIwbGVjMzRwbTZ0b2I2emZlIn0.UgW7MpYibACH6Axk1WgoSA';
  var ERN = 'https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6ae4300b53389bcda1926254_Pointing%20(Left).avif';
  var HUB = ES ? '/guias' : '/guides';
  var FREE = ES ? '/free-tour-los-angeles-espanol' : '/free-walking-tour-los-angeles';

  var T = ES ? {
    kick: 'Guías de LA', h1: 'Guías de LA gratis, por un local', sub: 'Elige una guía. Explora. Encuentra a Ernesto.',
    note: 'Hechas por Marlon y Ernesto.',
    start: 'Empieza aquí', featT: '¿Primera vez en LA? 12 lugares imperdibles', open: 'Abrir la guía', onMap: 'Se abre en el Mapa de LA',
    more: 'Más guías',
    of: function (d, t) { return d + ' de ' + t + ' visitados'; }, stops: function (n) { return n + ' paradas'; },
    back: '← Todas las guías de LA', by: 'Por Marlon, guía local de LA · ★ 4,9 en 525+ reseñas · Actualizada en diciembre de 2026', guide: 'Guía de LA',
    mapH: 'El mapa de la guía', openMap: 'Abrir el mapa real', laMap: 'Verla en el Mapa de LA', hint: 'Toca un número para ir a esa parada.',
    tip: 'Tip de Marlon:', stampIt: 'Coleccionar', stamped: '¡Coleccionado!', honest: 'Colecciónalo cuando llegues.', got: 'Ya estuviste aquí. Toca ¡Coleccionado! para quitarlo.',
    tabTips: 'Tips', todoH: 'Qué hacer', goodH: 'Bueno saber', getH8: 'Cómo llegar aquí', nearH8: 'Cerca', tabAct: 'Actividades', addrH: 'Dirección', tabTours: 'Tours', ownH: 'Por tu cuenta', tixP: 'Boleto con horario', stTap: 'Toca a Ernesto cuando llegues', stOn: '¡Llegaste!', guidesH: 'Más guías', nPl: function (n) { return n + ' lugares'; }, openG: 'Abrir guía', onMapG: 'En el Mapa de LA', btn: { dir: 'Cómo llegar', audio: 'Audio tour', ex: 'Exhibiciones', tix: 'Boletos', ven: 'Puestos', ig: 'Instagram' }, withH: 'Con Marlon', ask: 'Pregunta el precio', freeTag: 'Gratis', bookT: 'Reservar', askT: 'Inscríbete', here: 'Estoy aquí', hereV: 'Visitado', goal: function (d, t) { return d + '/' + t + ' visitados. Visita los ' + t + ', escríbele a Marlon y recibe tu premio.'; }, goalDone: function (t) { return '¡Visitaste los ' + t + '! Escríbele a Marlon por tu premio.'; }, goalB: 'Escríbele a Marlon', goalMsg: function (d, t, g) { return '¡Hola Marlon! Visité ' + d + ' de ' + t + ' lugares de tu guía ' + g + '.'; }, tapCollect: 'Toca para coleccionar', tallyL: function (n) { return n + ' Ernestos coleccionados'; }, todoAll: '¡Lo hiciste todo! Ernesto está orgulloso.', todoTap: 'Toca para marcar', hereTap8: '¿Ya llegaste? Toca a Ernesto para coleccionarlo y abrir su invitación.', tabGet: 'Cómo llegar', invite: 'Una invitación de Marlon y Ernesto', hereTap: '¿Ya llegaste? Toca a Ernesto para coleccionarlo.', hereOn: '¡Visitado! Ernesto ya está en tu guía.', tabNear: 'Cerca', tabLinks: 'Historia', since: function (y) { return 'Desde ' + y; }, fCost: 'Costo', fTime: 'Tiempo', fBest: 'Mejor', fBook: 'Reserva', fHours: 'Horario', resNone: 'No hace falta', resRec: 'Recomendada', resReq: 'Obligatoria', knowB: 'Antes de ir:', moreT: function (n) { return 'Más tips (' + n + ')'; }, fewerT: 'Menos tips', storyL: 'Lee la historia completa', dir: 'Cómo llegar', onLA: 'En el Mapa de LA', story: 'Leer la historia', free: 'En mi free tour a pie →',
    done: '🎉 ¡Guía completa! Mándale una postal a alguien.', pcH: 'Envía una postal', pcP: 'Tus Ernestos van en la postal. Mándala a alguien que quisieras que estuviera aquí.',
    greet: 'Saludos desde Los Ángeles', to: 'Para', from: 'De', msg: 'Explorando LA con Ernesto. ¡Ojalá estuvieras aquí!',
    noSt: 'Colecciona tu primer Ernesto para ponerlo aquí.', send: 'Enviar mi postal', copied: 'Enlace copiado. Pégalo en un mensaje.',
    shareT: function (d, t, g) { return 'Visité ' + d + ' de ' + t + ' lugares de la guía ' + g + ' de Marlon.'; },
    next: 'Siguiente guía', loadMap: 'Cargando el mapa...', fail: 'No cargó. Intenta de nuevo.', nf: 'No encontramos esta guía.',
    mapAlt: 'Mapa ilustrado con las paradas de la guía',
    sub2: 'A dónde ir, qué se necesita de verdad para moverte y cómo armar tu viaje por LA sin perder medio día en el tráfico.',
    note2: 'LA no es una sola caminata, es un conjunto de barrios. Toca un número del mapa o una parada para ver qué hacer ahí, o únete a un tour a pie por el centro para ubicarte primero.',
    hint2: 'Toca un número o una parada.', moreG: 'Más guías', seeG: 'Ver más guías', dotsL: 'Ir a una parada', prevG: 'Guía anterior', nextG: 'Siguiente guía', gpos: function (i, n) { return 'Guía ' + i + ' de ' + n; }, showAll: 'Ver todo', stopOf: function (i, n) { return i + ' de ' + n; }, moreS: 'Leer más', less: 'Leer menos', viewTours: 'Ver tours', toursHere: 'Cerca de aquí', lfL: 'Mostrar paradas', lfShow: 'Ver:', lfAll: 'Todas', lfLeft: 'Aún no', lfDone: 'Visitados', lfDoneOne: 'Visitado', lfNone: 'Todavía no visitas ninguno. Abre una parada cuando llegues y toca a Ernesto.', lfAllDone: '¡Visitaste los 12! Sigue con la próxima guía.', introB: 'Lee la intro de Marlon', stampTap: 'TOCA CUANDO LLEGUES', stampOn: 'VISITADO ✓ toca para quitar', prevS: 'Anterior', nextS2: 'Siguiente', stampedW: 'visitados', ern: 'Ernestos', etips: 'Tips de Ernesto', getH: 'Cómo llegar', plan: function (t) { return 'Calcula ' + t; }, stopOf2: function (i, n) { return 'Parada ' + i + ' de ' + n; }, close: 'Cerrar', prev: 'Parada anterior', nextS: 'Siguiente parada',
    tourH: 'Explóralo con Marlon', see: 'Ver detalles',
    pcH2: 'Envía una postal desde LA', pcP2: 'Mándale una nota a MarlonWalksLA o guarda un recuerdo de tu viaje.',
    send2: 'Enviar postal', sending: 'Enviando...', sent: '¡Enviada! A Marlon y Ernesto les va a encantar.', share: 'Compártela con alguien', sendFail: 'No se envió. Intenta de nuevo.'
  } : {
    kick: 'LA Guides', h1: 'Free LA Guides from a Local', sub: 'Pick a guide. Explore. Find Ernesto.',
    note: 'Made by Marlon and Ernesto.',
    start: 'Start here', featT: 'First time in LA? 12 must-see places', open: 'Open the guide', onMap: 'Opens on the LA Map',
    more: 'More guides',
    of: function (d, t) { return d + ' of ' + t + ' visited'; }, stops: function (n) { return n + ' stops'; },
    back: '← All LA Guides', by: 'By Marlon, local LA guide · ★ 4.9 from 525+ reviews · Updated December 2026', guide: 'LA Guide',
    mapH: 'The guide map', openMap: 'Open the real map', laMap: 'See it on the LA Map', hint: 'Tap a number to jump to that stop.',
    tip: "Marlon's tip:", stampIt: 'Collect it', stamped: 'Collected!', honest: 'Collect it when you get there.', got: "You've been here. Tap Collected! to undo.",
    tabTips: 'Tips', todoH: 'Things to do', goodH: 'Good to know', getH8: 'How to get here', nearH8: 'Nearby', tabAct: 'Activities', addrH: 'Address', tabTours: 'Tours', ownH: 'On your own', tixP: 'Timed ticket', stTap: 'Tap Ernesto when you get here', stOn: 'You made it!', guidesH: 'More guides', nPl: function (n) { return n + ' places'; }, openG: 'Open guide', onMapG: 'On the LA Map', btn: { dir: 'Directions', audio: 'Audio tour', ex: 'Exhibits', tix: 'Tickets', ven: 'Vendors', ig: 'Instagram' }, withH: 'With Marlon', ask: 'Ask for a price', freeTag: 'Free', bookT: 'Book', askT: 'Sign Up', here: "I'm here", hereV: 'Visited', goal: function (d, t) { return d + '/' + t + ' visited. Visit all ' + t + ', message Marlon and get your reward.'; }, goalDone: function (t) { return 'All ' + t + ' visited! Message Marlon for your reward.'; }, goalB: 'Message Marlon', goalMsg: function (d, t, g) { return 'Hi Marlon! I visited ' + d + ' of ' + t + ' places in your ' + g + ' guide.'; }, tapCollect: 'Tap to collect', tallyL: function (n) { return n + ' Ernestos collected'; }, todoAll: 'You did it all! Ernesto is proud of you.', todoTap: 'Tap to check off', hereTap8: 'Made it here? Tap Ernesto to collect him and open his invitation.', tabGet: 'Directions', invite: 'An invitation from Marlon and Ernesto', hereTap: 'Made it here? Tap Ernesto to collect him.', hereOn: 'Visited! Ernesto is in your guide.', tabNear: 'Nearby', tabLinks: 'History', since: function (y) { return 'Since ' + y; }, fCost: 'Cost', fTime: 'Time', fBest: 'Best', fBook: 'Booking', fHours: 'Hours', resNone: 'Not needed', resRec: 'Recommended', resReq: 'Required', knowB: 'Know before you go:', moreT: function (n) { return 'More tips (' + n + ')'; }, fewerT: 'Fewer tips', storyL: 'Read the full story', dir: 'Directions', onLA: 'On the LA Map', story: 'Read the story', free: 'On my free walking tour →',
    done: '🎉 Guide complete! Send someone a postcard.', pcH: 'Send a postcard', pcP: 'Your Ernestos go on the card. Send it to someone you wish were here.',
    greet: 'Greetings from Los Angeles', to: 'To', from: 'From', msg: 'Exploring LA with Ernesto. Wish you were here!',
    noSt: 'Collect your first Ernesto to put it here.', send: 'Send my postcard', copied: 'Link copied. Paste it in a message.',
    shareT: function (d, t, g) { return 'I visited ' + d + ' of ' + t + " places in Marlon's " + g + ' guide.'; },
    next: 'Next guide', loadMap: 'Loading the map...', fail: "It didn't load. Please try again.", nf: "We couldn't find this guide.",
    mapAlt: "Illustrated map with the guide's stops",
    sub2: 'Where to go, what it actually takes to get around, and how to piece together your LA trip without wasting half your day in traffic.',
    note2: "LA is not a single walk, it is a set of neighborhoods. Tap any numbered pin or stop below to see what to do there, or join a Downtown LA walking tour to get your bearings first.",
    hint2: 'Tap a number or a stop.', moreG: 'More guides', seeG: 'See more guides', dotsL: 'Jump to a stop', prevG: 'Previous guide', nextG: 'Next guide', gpos: function (i, n) { return 'Guide ' + i + ' of ' + n; }, showAll: 'Show all', stopOf: function (i, n) { return i + ' of ' + n; }, moreS: 'Read more', less: 'Read less', viewTours: 'View tours', toursHere: 'Nearby', lfL: 'Show stops', lfShow: 'Show:', lfAll: 'All', lfLeft: 'Not yet', lfDone: 'Visited', lfDoneOne: 'Visited', lfNone: 'Nothing visited yet. Open a stop when you get there and tap Ernesto.', lfAllDone: 'You visited all 12. Time for the next guide!', introB: "Read Marlon's intro", stampTap: "TAP WHEN YOU'RE HERE", stampOn: 'VISITED ✓ tap to undo', prevS: 'Prev', nextS2: 'Next', stampedW: 'visited', ern: 'Ernestos', etips: 'Ernesto tips', getH: 'Getting there', plan: function (t) { return 'Plan ' + t; }, stopOf2: function (i, n) { return 'Stop ' + i + ' of ' + n; }, close: 'Close', prev: 'Previous stop', nextS: 'Next stop',
    tourH: 'Explore it with Marlon', see: 'See details',
    pcH2: 'Send a Postcard from LA', pcP2: 'Send a note to MarlonWalksLA or save a memory from your trip.',
    send2: 'Send Postcard', sending: 'Sending...', sent: 'Sent! Marlon and Ernesto will love it.', share: 'Share it with a friend', sendFail: "It didn't send. Please try again."
  };
  /* Nov 27, 2026 (spec V2): Part 2, the back of the guide: symbols, getting around, sign-off */
  var ICONS = { transit: '🚇', foot: '🚶', park: '🅿️', tour: '🎟️' };
  var P2 = ES ? {
    kick: 'Parte 2 · Antes de salir', keyH: 'Qué significan los símbolos',
    key: [['pin', 'Número con contorno: todavía no lo visitas'], ['pinon', 'Sticker amarillo con ✓: ya lo visitaste'], ['pinsel', 'Número blanco grande: la parada que estás viendo'],
      ['transit', 'Llegas en Metro o shuttle'], ['foot', 'Se disfruta a pie'], ['park', 'Vas en auto: planea dónde estacionarte'], ['tour', 'Parte de un tour con Marlon']],
    planH: 'Planea tus días', plan: 'LA es grande, así que planea por zonas: Hollywood y Griffith un día; Santa Mónica, Venice y el Getty otro; el centro a pie. Deja 30 a 60 minutos entre zonas, y más en hora pico (7 a 10 AM y 3 a 7 PM).',
    gaH: 'Cómo moverte por LA',
    ga: [['🕐', 'Planea por zonas', 'Hollywood y Griffith un día; Santa Monica, Venice y el Getty otro; el centro a pie. Deja 30 a 60 minutos entre zonas, y más en hora pico (7 a 10 AM y 3 a 7 PM).'],
      ['🚇', 'Centro sin auto', 'Metro línea A o E a Grand Av Arts/Bunker Hill para la Sala Disney y The Broad. Civic Center/Grand Park (líneas B y D) queda entre Bunker Hill y la Placita Olvera. Angels Flight baja a Grand Central Market, y Union Station queda junto a la Placita Olvera.'],
      ['🅿️', 'Centro en auto', 'Estaciona una vez en un garaje y camina. Las calles del centro tienen reglas de parquímetro y de horario: lee los letreros.'],
      ['🚌', 'Griffith Observatory', 'El estacionamiento de arriba cobra y se llena cerca del atardecer. El DASH Observatory/Los Feliz de LADOT sube desde la estación Vermont/Sunset (línea B).'],
      ['🎟️', 'Getty Center', 'Entrada gratis con reservación con horario. El estacionamiento se paga abajo y subes en el tranvía. Cerrado los lunes.'],
      ['🌊', 'La playa', 'La línea E del Metro termina en Downtown Santa Monica, a unas cuadras del muelle. Venice queda al sur por el camino junto a la arena.'],
      ['⛰️', 'Letrero de Hollywood', 'No se puede llegar al letrero. Míralo desde Lake Hollywood Park o un sendero marcado, respeta los letreros de estacionamiento y lleva agua.']],
    signH: 'Guía de LA de MarlonWalksLA', signP: '¿Quieres ver LA con un local?', signB: 'Ver las excursiones en Los Ángeles', tours: '/excursiones-los-angeles',
    wa: 'WhatsApp', mail: 'Correo'
  } : {
    kick: 'Part 2 · Before you go', keyH: 'What the symbols mean',
    key: [['pin', 'Outlined number: not visited yet'], ['pinon', 'Yellow sticker with ✓: visited'], ['pinsel', 'Big white number: the stop you are looking at'],
      ['transit', 'Get there by Metro or shuttle'], ['foot', 'Best on foot'], ['park', 'Driving: plan your parking'], ['tour', 'Part of a tour with Marlon']],
    planH: 'Plan your days', plan: 'LA is big, so plan by area: Hollywood and Griffith one day; Santa Monica, Venice and the Getty another; Downtown on foot. Leave 30 to 60 minutes between areas, more at rush hour (7 to 10 AM and 3 to 7 PM).',
    gaH: 'Getting around LA',
    ga: [['🕐', 'Plan by area', 'Hollywood and Griffith one day; Santa Monica, Venice and the Getty another; Downtown on foot. Leave 30 to 60 minutes between areas, more at rush hour (7 to 10 AM and 3 to 7 PM).'],
      ['🚇', 'Downtown without a car', 'Metro A or E line to Grand Av Arts/Bunker Hill for Disney Hall and The Broad. Civic Center/Grand Park (B and D lines) sits between Bunker Hill and Olvera Street. Angels Flight drops you at Grand Central Market, and Union Station is next to Olvera Street.'],
      ['🅿️', 'Downtown by car', 'Park once in a garage and walk. Downtown streets have meter and time rules, so read the signs.'],
      ['🚌', 'Griffith Observatory', 'Hilltop parking is paid and fills up near sunset. The LADOT DASH Observatory/Los Feliz runs up from the Vermont/Sunset Metro station (B line).'],
      ['🎟️', 'Getty Center', 'Free entry with a timed reservation. Parking is paid at the bottom, then a tram takes you up. Closed Mondays.'],
      ['🌊', 'The beach', 'The Metro E line ends at Downtown Santa Monica, a few blocks from the pier. Venice is south along the beach path.'],
      ['⛰️', 'Hollywood Sign', "You can't reach the sign itself. See it from Lake Hollywood Park or a marked trail, follow the parking signs and bring water."]],
    signH: 'An LA Guide by MarlonWalksLA', signP: 'Want to see LA with a local?', signB: 'See Los Angeles Tours', tours: '/los-angeles-tours',
    wa: 'WhatsApp', mail: 'Email'
  };
  var ERNST = 'https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6ae4300b9212a0209aa9528b_Santa%20Monica.avif';
  var LOGO = 'https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6ae4300b0f4f05b22191d298_Circle%20Full.avif';
  /* ---------- Dec 13, 2026: Sunlit guide template (Gemini spec "individual guide pages", round 1). Category colors come from the
     guide's Category CMS field (data-cat on .mwg-src); the id map below is only a fallback. ---------- */
  var ERNX = 'https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6b1cbb3302632ba37dcc29b2_ernesto-santa-monica-204.avif';
  var CATMAP = { 'la-tourist': 'start-here', 'downtown-classic': 'start-here', 'free-la': 'start-here', 'la-tacos': 'food', 'alex-top-100': 'food', 'downtown-la': 'areas-coast', 'beaches': 'areas-coast', 'hollywood': 'areas-coast' };
  var SUN = ES ? {
    back: 'Todas las guías', n: function (k) { return k + ' lugares'; }, cats: { 'start-here': 'Empieza aquí', food: 'Comida', 'areas-coast': 'Barrios y costa', 'local-picks': 'Favoritos' },
    by: function (a) { return 'Por ' + a; }, article: 'Lee su artículo', noteH: 'Nota de Marlon', sig: 'Por Marlon, guía local en LA · 4,9 en más de 525 reseñas', upd: 'Actualizada en diciembre de 2026',
    q: '¿Quieres explorar LA con un local?', b1: 'Explorar tours en LA', u1: '/excursiones-los-angeles', b2: 'Ver más guías de LA', wa: 'WhatsApp a Marlon',
    allH: 'Todos los lugares en esta guía', allS: 'Toca un lugar para verlo en el mapa', more: function (k) { return 'Ver los ' + k + ' lugares'; }, helper: 'Toca un pin en el mapa o abre un lugar abajo', onMap: 'Ver en el mapa', bookFree: 'Reservar el Free Tour', expPriv: 'Explorar tours privados', expTours: 'Explorar tours'
  } : {
    back: 'All LA guides', n: function (k) { return k + ' places'; }, cats: { 'start-here': 'Start here', food: 'Food', 'areas-coast': 'Areas and coast', 'local-picks': 'Local picks' },
    by: function (a) { return 'By ' + a; }, article: 'Read his article', noteH: 'Note from Marlon', sig: 'By Marlon, local LA guide · 4.9 from 525+ reviews', upd: 'Updated December 2026',
    q: 'Want to explore LA with a local?', b1: 'Explore Los Angeles tours', u1: '/los-angeles-tours', b2: 'See more LA guides', wa: 'WhatsApp Marlon',
    allH: 'Every place in this guide', allS: 'Tap a place to open it on the map', more: function (k) { return 'Show all ' + k + ' places'; }, helper: 'Tap any pin on the map, or open a place below', onMap: 'Show on map', bookFree: 'Book the free tour', expPriv: 'Explore private tours', expTours: 'Explore tours'
  };
  var SVG_BACK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>';
  var SVG_PIN = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>';
  var SVG_FORK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3v8M4.5 3v5a2.5 2.5 0 0 0 5 0V3M7 11v10M17 21V3c-2.2 1.2-3.5 3.6-3.5 7v3H17"/></svg>';
  var SVG_TRAIN = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="3" width="14" height="13" rx="3"/><path d="M5 11h14M9 20l-2 2M15 20l2 2M9 16v.01M15 16v.01"/></svg>';
  function sunCat() {
    var c = ((src && src.getAttribute('data-cat')) || '').trim().toLowerCase();
    c = /start|empieza/.test(c) ? 'start-here' : /food|comida/.test(c) ? 'food' : /area|coast|barrio|costa/.test(c) ? 'areas-coast' : /local|favorit/.test(c) ? 'local-picks' : '';
    return c || CATMAP[(G && G.id) || ''] || 'local-picks';
  }
  /* compact header: back link, category pill + place count, title (the CMS h1), subtitle, author row for guest authors */
  function sunHead(author) {
    var tg = G.tagline ? L(G.tagline) : '';
    return '<header class="mws-head"><div class="mws-banner" aria-hidden="true"></div><div class="mws-util"><a class="mws-back" href="' + HUB + '">' + SVG_BACK + '<span>' + esc(SUN.back) + '</span></a>' +
      '<div class="mws-pills"><span class="mws-pill is-cat">' + esc(SUN.cats[sunCat()]) + '</span><span class="mws-pill">' + esc(SUN.n(G.stops.length)) + '</span></div></div>' +
      '<div class="mws-title" id="mwg-h"></div>' + (tg ? '<p class="mws-sub">' + esc(tg) + '</p>' : '') + (author || '') +
      '<div class="mws-ern-slot" hidden></div></header>';
  }
  /* bookend: Explorer Ernesto, Marlon's note, signature, the ask, two buttons, contact row */
  function sunEnd(withNote) {
    return '<section class="mws-end" id="mws-end"><div class="mws-banner" aria-hidden="true"></div>' +
      '<img class="mws-ern" src="' + ERNX + '" alt="" width="204" height="256" decoding="async">' +
      (withNote ? '<div class="mws-note" id="mwg-i"></div>' : '') +
      '<p class="mws-sig">' + esc(SUN.sig) + '</p><p class="mws-upd">' + esc(SUN.upd) + '</p>' +
      '<h2 class="mws-q">' + esc(SUN.q) + '</h2>' +
      '<div class="mws-btns"><a class="mws-btn" data-sign="tours" href="' + SUN.u1 + '">' + esc(SUN.b1) + '</a><a class="mws-btn is-soft" data-sign="guides" href="' + HUB + '">' + esc(SUN.b2) + '</a></div>' +
      '<p class="mws-contact"><a class="mws-wa" data-sign="whatsapp" href="https://wa.me/12692670410" target="_blank" rel="noopener">' + esc(SUN.wa) + '</a>' +
      '<a data-sign="instagram" href="https://www.instagram.com/marlonwalksla/" target="_blank" rel="noopener">Instagram</a>' +
      '<a data-sign="email" href="mailto:marlonwalksla@gmail.com">marlonwalksla@gmail.com</a></p></section>';
  }
  /* page shell: linen canvas, category tokens; the places list and the bookend move under the workbench */
  function sunShell() {
    root.classList.add('mws'); root.setAttribute('data-cat', sunCat());
    /* a11y: Mapbox's attribution "i" button ships with no name */
    try { var fixA = function () { var ab = root.querySelector('.mapboxgl-ctrl-attrib-button'); if (ab) { if (!ab.getAttribute('aria-label')) ab.setAttribute('aria-label', ES ? 'Atribución del mapa' : 'Map data attribution'); return true; } return false; };
      if (!fixA()) { var mo = new MutationObserver(function () { if (fixA()) mo.disconnect(); }); mo.observe(root, { childList: true, subtree: true }); setTimeout(function () { mo.disconnect(); }, 20000); } } catch (e) {}
    document.documentElement.classList.add('mws-page');
    var all = document.querySelector('.mwp-all'), end = document.getElementById('mws-end');
    if (all) { all.classList.add('mws-places'); all.setAttribute('data-cat', sunCat()); }
    if (end && all && all.parentNode) all.parentNode.insertBefore(end, all.nextSibling);
  }
  /* Every place in this guide: Sunlit copy, 20 shown then "Show more places", a "Note from Marlon" card for guest-author guides */
  function sunPlaces(noteEl, openN) {
    var all = document.querySelector('.mwp-all'); if (!all) return;
    var h = all.querySelector('.mwp-h'), sb = all.querySelector('.mwp-sub');
    if (h) h.textContent = SUN.allH; if (sb) sb.textContent = SUN.allS;
    if (noteEl && sb) { var nc = document.createElement('aside'); nc.className = 'mws-mnote'; nc.innerHTML = '<p class="mws-mnote-h">' + esc(SUN.noteH) + '</p>'; nc.appendChild(noteEl); sb.parentNode.insertBefore(nc, sb.nextSibling); }
    var items = [].slice.call(all.querySelectorAll('.w-dyn-item'));
    var onMap = openN || function (n) { openStop(n, 'link'); };
    items.forEach(function (it, ix) {
      var tl = it.querySelector('.mwp-tl'); if (tl) tl.textContent = ES ? 'Tip de Ernesto' : "Ernesto's tip";
      [].forEach.call(it.querySelectorAll('.mwp-know'), function (k) { if (/^(Shares a building|Comparte)/i.test(k.textContent.trim())) k.classList.add('mws-share'); });
      var av = it.querySelector('.mwp-av'); if (av && !av.querySelector('a') && av.textContent.trim()) { var t = av.textContent.trim(); av.innerHTML = '<a href="https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(t) + '" target="_blank" rel="noopener">' + esc(t) + '</a>'; }
      var hb = it.querySelector('.mwp-hl button'); if (hb && !hb.querySelector('svg')) hb.insertAdjacentHTML('beforeend', '<svg class="mws-chev" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>');
      /* Dec 13, 2026 accordion: the full copy stays in the page HTML; JS only folds it. Row = native button (number, title, neighborhood, chevron). */
      var pl = it.querySelector('.mwp-pl'), top = it.querySelector('.mwp-top'), meta = it.querySelector('.mwp-meta'); if (!pl || !top) return;
      var num = (top.querySelector('.mwp-num') || {}).textContent || String(ix + 1), nm = top.querySelector('.mwp-name'), nlink = nm && nm.querySelector('a');
      var hood = (pl.getAttribute('data-hood') || '').trim() || ((meta && meta.querySelector('.mwp-hood')) || {}).textContent || ((meta && meta.querySelector('.mwp-cat')) || {}).textContent || '';
      var pid = 'mws-acc-' + (ix + 1), body = document.createElement('div'); body.className = 'mws-acc-b'; body.id = pid + '-p'; body.setAttribute('role', 'region'); body.setAttribute('aria-labelledby', pid); body.hidden = true;
      var keep = [].slice.call(pl.children).filter(function (c) { return c !== top && c !== meta && !c.classList.contains('mwp-imgsrc'); });
      keep.forEach(function (c) { body.appendChild(c); });
      var n = +(nlink && (nlink.getAttribute('href') || '').replace(/\D/g, '')) || (ix + 1);
      var mp = document.createElement('div'); mp.className = 'mws-onmap'; mp.innerHTML = '<button type="button" class="mws-onmap-b">' + esc(SUN.onMap) + '</button>';
      mp.firstChild.addEventListener('click', function () { onMap(n); ga('guide_place_on_map', { guide: G.id, n: n }); });
      body.appendChild(mp);
      var hd = document.createElement('h3'); hd.className = 'mws-acc-h';
      hd.innerHTML = '<button type="button" class="mws-acc" id="' + pid + '" aria-expanded="false" aria-controls="' + pid + '-p"><span class="mws-acc-n" aria-hidden="true">' + esc(num) + '</span><span class="mws-acc-t"><span class="mws-acc-name">' + esc(nm ? nm.textContent.trim() : '') + '</span><span class="mws-acc-hood">' + esc(String(hood).trim()) + '</span></span>' + '<svg class="mws-acc-c" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>';
      top.classList.add('mws-acc-orig'); if (meta) meta.classList.add('mws-acc-orig');
      pl.insertBefore(hd, top); pl.appendChild(body); pl.classList.add('mws-acc-on');
      hd.firstChild.addEventListener('click', function () {
        var b = hd.firstChild, open = b.getAttribute('aria-expanded') !== 'true';
        items.forEach(function (o) { var ob = o.querySelector('.mws-acc'); if (ob && ob !== b && ob.getAttribute('aria-expanded') === 'true') { ob.setAttribute('aria-expanded', 'false'); o.querySelector('.mws-acc-b').hidden = true; o.querySelector('.mwp-pl').classList.remove('is-open'); } });
        b.setAttribute('aria-expanded', open ? 'true' : 'false'); body.hidden = !open; pl.classList.toggle('is-open', open);
        if (open) ga('guide_place_open', { guide: G.id, n: n });
      });
    });
    /* long guides: first 10 rows, everything stays in the HTML */
    if (items.length > 12) {
      items.slice(10).forEach(function (it) { it.classList.add('mws-more-x'); });
      var wrap = document.createElement('div'); wrap.className = 'mws-morewrap';
      wrap.innerHTML = '<button type="button" class="mws-more">' + esc(SUN.more(items.length)) + '</button>';
      (all.querySelector('.w-dyn-list') || all).appendChild(wrap);
      wrap.firstChild.addEventListener('click', function () { items.forEach(function (it) { it.classList.remove('mws-more-x'); }); wrap.remove(); ga('guide_places_more', { guide: G.id }); var f = items[10] && items[10].querySelector('.mws-acc'); if (f) f.focus(); });
    }
    if (openN) all.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('.mwp-name a'); if (!a) return;
      var m = (a.getAttribute('href') || '').match(/stop=(\d+)/); if (!m) return; e.preventDefault(); e.stopImmediatePropagation(); openN(+m[1]);
    }, true);
  }
  /* Tours a stop links to (keys come from guides.json "tours"; the first is the main button) */
  var TOURS = ES ? {
    free: ['Free tour a pie por el centro', '/free-tour-los-angeles-espanol'], foodwalk: ['Ruta de comida en el centro', '/excursiones-los-angeles#group-tour'],
    sunset: ['Letrero de Hollywood y atardecer', '/excursiones-los-angeles#private-inquiry'], beach: ['Día de playa', '/excursiones-los-angeles#private-inquiry'],
    getty: ['Salida en familia al Getty', '/excursiones-los-angeles#private-inquiry'], build: ['Arma tu propio día', '/excursiones-los-angeles#private-inquiry']
  } : {
    free: ['Free Downtown Walking Tour', '/free-walking-tour-los-angeles'], foodwalk: ['Downtown Food Walk', '/los-angeles-tours?tour=foodwalk#book-group'],
    sunset: ['Hollywood Sign and Sunset Hike', '/los-angeles-tours?tour=sunset#book-private'], beach: ['Beach Day', '/los-angeles-tours?tour=beach#book-private'],
    getty: ['Family Outing at the Getty', '/los-angeles-tours?tour=getty#book-private'], build: ['Build your own day', '/los-angeles-tours?tour=build#book-private']
  };

  /* Nov 28, 2026: card buttons say the action; one benefit line per tour (Marlon's words) */
  var BOOK = ES ? { free: 'Únete al Free Tour', foodwalk: 'Únete a la Ruta de Comida', sunset: 'Únete al Sunset Hike', beach: 'Únete al Día de Playa', getty: 'Únete al Día en el Getty', build: 'Planea tu día con nosotros' }
    : { free: 'Join the Free Tour', foodwalk: 'Join the Food Walk', sunset: 'Join the Sunset Hike', beach: 'Join the Beach Day', getty: 'Join the Getty Day', build: 'Plan your day with us' };
  var PERK = ES ? { sunset: 'Vistas inolvidables con un guía local y fotógrafo.', free: 'A propinas · 2,5 horas · en español o inglés' }
    : { sunset: 'Unforgettable views with a local guide and photographer.', free: 'Tip-based · 2.5 hours · English or Spanish' };
  function L(o) { return !o ? '' : typeof o === 'string' ? o : (ES ? (o.es || o.en) : (o.en || o.es)) || ''; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function ga(ev, p) { try { if (window.gtag) gtag('event', ev, Object.assign({ lang: ES ? 'es' : 'en' }, p || {})); } catch (e) {} }

  /* ---------- stamps (same rules as passport.js: write both the pin id and the old name) ---------- */
  var mem = { v: [], s: [] };
  function rd(k) { try { var a = JSON.parse(localStorage.getItem(k) || '[]'); return Array.isArray(a) ? a : []; } catch (e) { return []; } }
  function wr(k, a) { try { localStorage.setItem(k, JSON.stringify(a)); } catch (e) {} }
  function key(s) { return s.mapId ? 'marlon_visited_spots' : 'marlon_stamps'; }
  function ids(s) { var a = [s.mapId || s.id]; if (s.legacyKey && a.indexOf(s.legacyKey) < 0) a.push(s.legacyKey); return a; }
  function has(s) { var k = key(s), a = rd(k), m = k === 'marlon_visited_spots' ? mem.v : mem.s; return ids(s).some(function (i) { return a.indexOf(i) > -1 || m.indexOf(i) > -1; }); }
  function set(s, on) {
    var k = key(s), a = rd(k), m = k === 'marlon_visited_spots' ? mem.v : mem.s;
    [a, m].forEach(function (arr) { ids(s).forEach(function (i) { var x = arr.indexOf(i); if (on && x < 0) arr.push(i); if (!on && x > -1) arr.splice(x, 1); }); });
    wr(k, a);
  }
  function prog(g) { var d = g.stops.filter(has).length; return { d: d, t: g.stops.length }; }
  function bar(p) { return ''; } /* Dec 13, 2026: Ernesto counts removed */ function barOld(p) { return '<div class="mwg-prog"><span class="mwg-bar"><i style="width:' + (p.t ? Math.round(100 * p.d / p.t) : 0) + '%"></i></span><span>' + esc(T.of(p.d, p.t)) + '</span></div>'; }

  function stampSvg(s, uid) { try { return MWStamp.svg({ uid: uid, top: L(s.top), bottom: L(s.bottom), icon: s.icon, year: s.year, ink: s.ink, rot: s.rot, seed: s.seed }); } catch (e) { return ''; } }
  function pageUrl(g) { return g.page ? HUB + '/' + L(g.slug) : HUB + '/' + L(g.slug); }

  /* ---------- illustrated map, drawn from the real coordinates ---------- */
  var COAST = [[-118.80, 34.03], [-118.68, 34.035], [-118.60, 34.04], [-118.54, 34.036], [-118.52, 34.03], [-118.498, 34.008], [-118.482, 33.99], [-118.47, 33.978], [-118.455, 33.965], [-118.445, 33.955], [-118.43, 33.92], [-118.41, 33.885], [-118.395, 33.84], [-118.40, 33.78]];
  var HILLS = [[-118.80, 34.20], [-118.80, 34.06], [-118.62, 34.06], [-118.54, 34.055], [-118.49, 34.072], [-118.45, 34.088], [-118.40, 34.095], [-118.365, 34.103], [-118.33, 34.108], [-118.30, 34.112], [-118.275, 34.12], [-118.26, 34.135], [-118.25, 34.20]];
  var ROADS = [
    [[-118.49, 34.017], [-118.44, 34.03], [-118.37, 34.036], [-118.30, 34.036], [-118.26, 34.036], [-118.22, 34.05], [-118.10, 34.07]],
    [[-118.235, 34.055], [-118.27, 34.067], [-118.30, 34.085], [-118.33, 34.10], [-118.34, 34.12], [-118.37, 34.145], [-118.40, 34.16]],
    [[-118.39, 33.90], [-118.40, 33.98], [-118.43, 34.02], [-118.45, 34.06], [-118.475, 34.10], [-118.48, 34.16]],
    [[-118.248, 34.052], [-118.27, 34.00], [-118.28, 33.92]],
    [[-118.50, 34.07], [-118.44, 34.075], [-118.40, 34.082], [-118.36, 34.09], [-118.32, 34.098], [-118.28, 34.09], [-118.25, 34.075]]
  ];
  var LABELS = [[-118.62, 33.98, 'Pacific Ocean', 'Océano Pacífico', 1], [-118.49, 34.022, 'Santa Monica', 'Santa Mónica'], [-118.465, 33.99, 'Venice', 'Venice'],
    [-118.40, 34.07, 'Beverly Hills', 'Beverly Hills'], [-118.33, 34.093, 'Hollywood', 'Hollywood'], [-118.245, 34.045, 'Downtown LA', 'Centro de LA']];

  function mapSvg(g, W, H, opt) {
    opt = opt || {};
    var pts = g.stops.filter(function (s) { return s.coords; });
    if (!pts.length) return '';
    var lat0 = 34.05, kx = Math.cos(lat0 * Math.PI / 180);
    var xs = pts.map(function (s) { return s.coords[0] * kx; }), ys = pts.map(function (s) { return s.coords[1]; });
    var x0 = Math.min.apply(0, xs), x1 = Math.max.apply(0, xs), y0 = Math.min.apply(0, ys), y1 = Math.max.apply(0, ys);
    var w = Math.max(x1 - x0, 0.02), h = Math.max(y1 - y0, 0.012), pad = 0.16;
    x0 -= w * pad; x1 += w * pad; y0 -= h * pad * 1.4; y1 += h * pad * 1.4; w = x1 - x0; h = y1 - y0;
    if (w / h > W / H) { var nh = w * H / W; y0 -= (nh - h) / 2; h = nh; } else { var nw = h * W / H; x0 -= (nw - w) / 2; w = nw; }
    var sc = W / w;
    function P(c) { return [(c[0] * kx - x0) * sc, (y0 + h - c[1]) * sc]; }
    function path(a, close) { return a.map(function (c, i) { var p = P(c); return (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1); }).join(' ') + (close ? 'Z' : ''); }
    var ocean = path([[-119.5, 34.5]].concat(COAST).concat([[-119.5, 33.5]]), true);
    var beach = path(COAST, false);
    var o = '<svg class="mwg-svg" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(T.mapAlt) + '" xmlns="http://www.w3.org/2000/svg">';
    o += '<defs><pattern id="mwgGrid' + (opt.uid || '') + '" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#EDE5D3" stroke-width="1.2"/></pattern></defs>';
    o += '<rect width="' + W + '" height="' + H + '" fill="#FFFDF8"/><rect width="' + W + '" height="' + H + '" fill="url(#mwgGrid' + (opt.uid || '') + ')"/>';
    o += '<path d="' + path(HILLS, true) + '" fill="#D6EDC6"/>';
    o += '<path d="' + ocean + '" fill="#BFE3F2"/><path d="' + beach + '" fill="none" stroke="#F6E3B5" stroke-width="9" stroke-linejoin="round"/><path d="' + beach + '" fill="none" stroke="#8ECFEA" stroke-width="2.5"/>';
    ROADS.forEach(function (r) { o += '<path d="' + path(r) + '" fill="none" stroke="#F4B942" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>'; });
    /* Dec 12, 2026: small cards on the guides overview page: one dot per location, no numbers (green when visited) */
    if (opt.dots) {
      pts.forEach(function (s) { var p = P(s.coords); o += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + (opt.r || 5) + '" fill="' + (has(s) ? '#2E9E57' : g.ink) + '" stroke="#fff" stroke-width="2"/>'; });
      return o + '</svg>';
    }
    /* pins: push apart the ones that overlap (Downtown and Hollywood stops sit close together) */
    var R = opt.r || 14, nodes = pts.map(function (s) { var p = P(s.coords); return { s: s, x: p[0], y: p[1], ox: p[0], oy: p[1] }; });
    for (var it = 0; it < 120; it++) {
      for (var i = 0; i < nodes.length; i++) for (var j = i + 1; j < nodes.length; j++) {
        var a = nodes[i], b = nodes[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.sqrt(dx * dx + dy * dy) || 0.01, min = R * 2 + 3;
        if (d < min) { var m = (min - d) / 2, ux = dx / d, uy = dy / d; a.x -= ux * m; a.y -= uy * m; b.x += ux * m; b.y += uy * m; }
      }
      nodes.forEach(function (n) { n.x = Math.max(R + 2, Math.min(W - R - 2, n.x)); n.y = Math.max(R + 2, Math.min(H - R - 2, n.y)); });
    }
    LABELS.forEach(function (l) { var p = P([l[0], l[1]]), txt = ES ? l[3] : l[2], hw = txt.length * 3.9 + 4;
      if (p[0] - hw < 4 || p[0] + hw > W - 4 || p[1] < 14 || p[1] > H - 8) return;
      if (nodes.some(function (n) { return Math.abs(n.x - p[0]) < hw + R && n.y > p[1] - 12 - R && n.y < p[1] + 4 + R; })) return;
      o += '<text x="' + p[0].toFixed(0) + '" y="' + p[1].toFixed(0) + '" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="600" font-size="' + (l[4] ? 13 : 14) + '" fill="' + (l[4] ? '#2C7FA3' : '#5B6663') + '" stroke="#FFFDF8" stroke-width="4" paint-order="stroke">' + esc(txt) + '</text>'; });
    nodes.forEach(function (n) { if (Math.abs(n.x - n.ox) + Math.abs(n.y - n.oy) > 4) o += '<line x1="' + n.ox.toFixed(1) + '" y1="' + n.oy.toFixed(1) + '" x2="' + n.x.toFixed(1) + '" y2="' + n.y.toFixed(1) + '" stroke="#27302E" stroke-width="1.5" opacity=".5"/><circle cx="' + n.ox.toFixed(1) + '" cy="' + n.oy.toFixed(1) + '" r="2.5" fill="#27302E"/>'; });
    nodes.forEach(function (n, ni) {
      var on = has(n.s), ink = g.ink, nn = n.s.n || (ni + 1);
      o += '<g class="mwg-pin" data-n="' + nn + '" tabindex="' + (opt.static ? -1 : 0) + '" role="link" aria-label="' + esc(nn + '. ' + L(n.s.name)) + '"><circle cx="' + n.x.toFixed(1) + '" cy="' + n.y.toFixed(1) + '" r="' + (R + 13) + '" fill="transparent"/><circle class="pc" cx="' + n.x.toFixed(1) + '" cy="' + n.y.toFixed(1) + '" r="' + R + '" fill="' + (on ? ink : '#fff') + '" stroke="' + ink + '" stroke-width="3"/>' +
        '<text x="' + n.x.toFixed(1) + '" y="' + (n.y + R * 0.38).toFixed(1) + '" text-anchor="middle" font-family="Lilita One, sans-serif" font-size="' + Math.round(R * 1.05) + '" fill="' + (on ? '#fff' : ink) + '">' + (on ? '✓' : nn) + '</text></g>';
    });
    return o + '</svg>';
  }

  /* ---------- loading ---------- */
  function getJSON(u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  function loadLib() {
    return new Promise(function (res, rej) {
      if (window.MWStamp) return res();
      var sc = document.createElement('script'); sc.src = MAIN + 'stamp-lib.js'; sc.onload = res; sc.onerror = rej; document.head.appendChild(sc);
    }).then(function () { return MWStamp.load(MAIN); });
  }
  /* Dec 12, 2026: the tours list lives here so the page no longer needs guides.json (it is only the fallback for map-only data now) */
  var TOURS_DATA = {"free":{"en":"Free Downtown Walking Tour","es":"Free tour a pie por el centro","price":{"en":"Tip-based","es":"A propinas"},"len":{"en":"2.5 hrs","es":"2.5 h"},"note":{"en":"Learn LA's history","es":"Aprende la historia de LA"},"free":true,"u":{"en":"/free-walking-tour-los-angeles","es":"/free-tour-los-angeles-espanol"},"book":true},"foodwalk":{"en":"Downtown Food Walk","es":"Ruta de comida en el centro","len":{"en":"5 hrs","es":"5 h"},"note":{"en":"Groups up to 35","es":"Grupos de hasta 35"},"u":{"en":"/los-angeles-tours?tour=foodwalk#book-group","es":"/excursiones-los-angeles#group-tour"},"book":true},"sunset":{"en":"Hollywood Sign and Sunset Hike","es":"Letrero de Hollywood y atardecer","note":{"en":"Private, hotel pickup","es":"Privado, te recojo en tu hotel"},"u":{"en":"/los-angeles-tours?tour=sunset#book-private","es":"/excursiones-los-angeles#private-inquiry"}},"beach":{"en":"Beach Day","es":"Día de playa","note":{"en":"Private, hotel pickup","es":"Privado, te recojo en tu hotel"},"u":{"en":"/los-angeles-tours?tour=beach#book-private","es":"/excursiones-los-angeles#private-inquiry"}},"getty":{"en":"Family Outing at the Getty","es":"Salida en familia al Getty","note":{"en":"Private, hotel pickup","es":"Privado, te recojo en tu hotel"},"u":{"en":"/los-angeles-tours?tour=getty#book-private","es":"/excursiones-los-angeles#private-inquiry"}},"date":{"en":"Date Night","es":"Noche de cita","note":{"en":"Private, for two","es":"Privado, para dos"},"u":{"en":"/los-angeles-tours?tour=date#book-private","es":"/excursiones-los-angeles#private-inquiry"}},"build":{"en":"Build your own day","es":"Arma tu propio día","note":{"en":"Private, you pick the places","es":"Privado, tú eliges los lugares"},"u":{"en":"/los-angeles-tours?tour=build#book-private","es":"/excursiones-los-angeles#private-inquiry"}}};
  var D = null;
  Promise.all([Promise.resolve({ version: 1, guides: [] }), loadLib()]).then(function (r) {
    D = r[0]; if (!D.tours) D.tours = TOURS_DATA; if (!D.guides) D.guides = [];
    if (view === 'hub') renderHub(); else renderGuide();
  }).catch(function (e) { console.error('[guides]', e); root.innerHTML = '<p class="mwg-load">' + esc(T.fail) + '</p>'; });

  /* ---------- hub ---------- */
  /* Dec 12, 2026: the hub also reads the CMS. The hub page holds a hidden Collection List (Guides, or Guides (ES) on /guias) whose
     .mwg-cg items carry each guide's fields as data-* attributes. A guide in the CMS gets a page link, its name, tagline and color from
     there; a guide that only exists in guides.json (map-only guides) stays as it was. A new CMS guide with no guides.json entry is added. */
  function cmsHub() {
    var els = [].slice.call(document.querySelectorAll('.mwg-cg[data-gid]'));
    els.sort(function (a, b) { return (+a.getAttribute('data-order') || 99) - (+b.getAttribute('data-order') || 99); });
    els.forEach(function (el) {
      var at = function (k) { return (el.getAttribute('data-' + k) || '').trim(); }, id = at('gid'), sl = at('slug'); if (!id || !sl) return;
      var g = D.guides.filter(function (x) { return x.id === id; })[0];
      if (!g) { g = { id: id, slug: {}, page: true, areas: [], stops: [] }; if (at('gtype') === 'List') g.mode = 'list'; D.guides.push(g); }
      g.page = true; g.enOnly = false; g.slug = g.slug || {}; g.slug[ES ? 'es' : 'en'] = sl; if (!g.slug.en) g.slug.en = sl; if (!g.slug.es) g.slug.es = sl;
      var nm = at('gname'), tg = at('tagline'), ink = at('ink');
      g.name = g.name || {}; if (nm) g.name[ES ? 'es' : 'en'] = nm;
      g.tagline = g.tagline || {}; if (tg) g.tagline[ES ? 'es' : 'en'] = tg;
      if (/^#[0-9a-f]{3,8}$/i.test(ink)) g.ink = ink; else if (!g.ink) g.ink = '#1D6F8F';
      /* Dec 12, 2026: the guide's "Location summary" field, one line per location: slug|mapId|lat,lng|icon. */
      var locs = cmsRows(at('locs'));
      if (locs.length) {
        var old = {}; (g.stops || []).forEach(function (o) { old[o.id] = o; });
        g.stops = locs.map(function (r) {
          var p = r.split('|'), o = old[p[0]] || {}, st = { id: p[0], icon: p[3] || o.icon || 'pin' };
          if (p[1]) st.mapId = p[1]; else if (o.mapId) st.mapId = o.mapId;
          if (o.legacyKey) st.legacyKey = o.legacyKey;
          var c = (p[2] || '').split(',').map(parseFloat);
          if (c.length === 2 && isFinite(c[0]) && isFinite(c[1])) st.coords = [c[1], c[0]]; else if (o.coords) st.coords = o.coords;
          return st;
        });
      }
    });
  }
  function renderHub() {
    try { cmsHub(); } catch (e) { console.error('[guides] cms hub', e); }
    var gs = D.guides.filter(function (g) { return !(ES && g.enOnly); }), f = gs[0], rest = gs.slice(1), h = '<div class="mwg-wrap">';
    h += '<section class="mwg-pc" style="--pc:#FFFDF8"><div class="mwg-hubhead"><div><p class="mwg-kick">' + esc(T.kick) + '</p><h1>' + esc(T.h1) + '</h1><p class="mwg-sub">' + esc(T.sub) + '</p><p class="mwg-body">' + esc(T.note) + '</p></div>' +
      '<img class="mwg-ern" src="' + ERN + '" alt="' + (ES ? 'Ernesto, el burrito de piñata' : 'Ernesto the piñata donkey') + '" width="541" height="800" loading="lazy"></div></section>';
    h += '<section class="mwg-pc" style="--pc:#E0F1F8;--ink:' + f.ink + '"><div class="mwg-feat"><div><p class="mwg-kick">' + esc(T.start) + ' · ' + esc(L(f.name)) + '</p><h2 class="mwg-h1">' + esc(T.featT) + '</h2>' +
      '<p class="mwg-body">' + esc(L(f.tagline)) + '</p>' + bar(prog(f)) + '<div class="mwg-row"><a class="mwg-btn" data-g="' + f.id + '" href="' + pageUrl(f) + '">' + esc(T.open) + '</a></div></div>' +
      '<a class="mwg-featmap" data-g="' + f.id + '" href="' + pageUrl(f) + '" tabindex="-1" aria-hidden="true">' + mapSvg(f, 600, 380, { uid: 'f', static: 1, r: 12 }) + '</a></div></section>';
    h += '<section class="mwg-pc" style="--pc:#FFFDF8;--edge1:#E8742A;--edge2:#2890B6"><h2 class="mwg-h2">' + esc(T.more) + '</h2><div class="mwg-grid">';
    var BG = ['#FFE6EF', '#E8F6DF', '#FFE9D9', '#F0E8F8', '#FFF6D6', '#E0F1F8'];
    rest.forEach(function (g, i) {
      var p = prog(g);
      h += '<a class="mwg-card" data-g="' + g.id + '" href="' + pageUrl(g) + '" style="--bg:' + BG[i % BG.length] + ';--ink:' + g.ink + '"><span class="art" aria-hidden="true">' + mapSvg(g, 300, 170, { uid: 'c' + i, static: 1, dots: 1, r: g.stops.length > 30 ? 3.5 : 6 }) + '</span>' +
        '<span class="nm">' + esc(L(g.name)) + '</span><span class="tg">' + esc(L(g.tagline)) + '</span>' +
        '<span class="ft">' + (g.page ? '' : '<small>' + esc(T.onMap) + '</small>') + '</span></a>';
    });
    h += '</div></section>';
    root.innerHTML = h + '</div>';
    root.querySelectorAll('[data-g]').forEach(function (a) { a.addEventListener('click', function () { ga('guides_hub_click', { guide: a.getAttribute('data-g') }); }); });
  }

  /* ---------- guide page (Nov 27, 2026, round 5: rebuilt on the /maps layout) ----------
     Part 1 = one "envelope" card: guide bar (‹ guide · count ›), the real map, the stop list.
     Tapping a pin or a stop: the screen holds the map + that stop's card (list hides). "More" opens the details and the map shrinks.
     ‹ › on the card step through the stops. Part 2 (intro, symbols, getting around, postcard, sign-off) follows. */
  var G = null, selectedStopId = null, histPushed = false, expanded = false, listFilter = 'all', cardTab = 'links', moreTips = false, justOn = 0;
  var mbMap = null, mbMarkers = [], mbReady = false;
  /* Dec 12, 2026: guide data from the Webflow CMS. The guide page template binds each Guide Place's fields to data-* attributes
     on a hidden .mwp-pl item (and the guide's own fields on .mwg-src). When they are there, they win over guides.json, so a new
     guide is CMS data entry. guides.json stays as the fallback (photos, icons, stamp art, legacy keys, Top 100 data). */
  function cmsRows(t) { return (t || '').split('\n').map(function (r) { return r.trim(); }).filter(Boolean); }
  function cmsParts(r) { var a = r.split(' | ').map(function (x) { return x.trim(); }); while (a.length < 4) a.push(''); return a; }
  function cmsDual(v) { return { en: v, es: v }; }
  function cmsGuide(old, gid) {
    var gidA = src && src.getAttribute('data-gid');
    if (!gidA) return null;
    var items = [].slice.call(document.querySelectorAll('.mwp-pl[data-order]'));
    var g = old || { id: gidA, slug: { en: slug, es: slug }, page: true, areas: [], stops: [] };
    var nm = src.getAttribute('data-gname'), ink = (src.getAttribute('data-ink') || '').trim(), tg = src.getAttribute('data-tagline'), ty = src.getAttribute('data-gtype');
    if (nm) g.name = cmsDual(nm);
    if (slug) { g.slug = g.slug || {}; g.slug[ES ? 'es' : 'en'] = slug; if (!g.slug.en) g.slug.en = slug; if (!g.slug.es) g.slug.es = slug; }
    if (/^#[0-9a-f]{3,8}$/i.test(ink)) g.ink = ink; else if (!g.ink) g.ink = '#1D6F8F';
    if (tg) g.tagline = cmsDual(tg);
    if (ty === 'List' && !old) g.mode = 'list';
    var cr = src.getAttribute('data-credit'), cu = src.getAttribute('data-credit-url');
    if (cr && !g.credit) g.credit = { name: cr.replace(/^(List by|Lista de) /i, ''), url: cu || '' };
    if (!items.length) return g;
    if (g.mode === 'list') {
      /* Dec 12, 2026: list guides read their places from the CMS too (one Guide Places item per restaurant) */
      var seen = {}; (g.stops || []).forEach(function (x) { seen[x.id] = x; });
      var ls = items.sort(function (a, b) { return +a.getAttribute('data-order') - +b.getAttribute('data-order'); }).map(function (el, i) {
        var a = function (k) { return (el.getAttribute('data-' + k) || '').trim(); }, o = seen[el.id] || {}, nmx = a('name') || L(o.name);
        var st = { id: el.id, n: +a('order') || i + 1, name: cmsDual(nmx), icon: o.icon || 'pin', addr: a('addr'), price: a('price'), grp: a('grp'), ig: a('ig'), down: a('down').toLowerCase() === 'yes', note: a('know'), coords: null, metro: null };
        st.hood = cmsDual(a('hood')); st.cat = cmsDual(a('cat'));
        var ps = a('pos').split(',').map(function (x) { return parseFloat(x); });
        if (ps.length === 2 && isFinite(ps[0]) && isFinite(ps[1])) st.coords = [ps[1], ps[0]];
        st.maps = a('maps') || ('https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(nmx + ' ' + (st.addr || 'Los Angeles')));
        var mt = a('metro').split('|').map(function (x) { return x.trim(); });
        if (mt.length >= 3 && mt[0] && isFinite(parseFloat(mt[2]))) st.metro = { st: mt[0], ln: mt[1].split(',').map(function (x) { return x.trim(); }).filter(Boolean), mi: parseFloat(mt[2]) };
        return st;
      });
      if (ls.length) g.stops = ls;
      return g;
    }
    var old2 = {}; (g.stops || []).forEach(function (x) { old2[x.id] = x; });
    var stops = items.sort(function (a, b) { return +a.getAttribute('data-order') - +b.getAttribute('data-order'); }).map(function (el, i) {
      var id = el.id, at = function (k) { return (el.getAttribute('data-' + k) || '').trim(); }, o = old2[id] || {};
      var st = Object.assign({ id: id, mapId: null, legacyKey: null, icon: 'pin', year: '', ink: g.ink, rot: -6, seed: (i * 7 + 3) % 11, draft: false, free: false, history: null, tours: [] }, o);
      st.n = i + 1; st.ink = o.ink || g.ink;
      var name = at('name'); if (name) { st.name = cmsDual(name); if (!o.top) { st.top = name; st.bottom = ''; } }
      var pos = at('pos').split(',').map(function (x) { return parseFloat(x); });
      if (pos.length === 2 && isFinite(pos[0]) && isFinite(pos[1])) st.coords = [pos[1], pos[0]];
      ['line', 'hood', 'time', 'cat', 'cost', 'best', 'hours', 'know', 'pitch', 'dirnote'].forEach(function (k) { var v = at(k); if (v) st[k] = cmsDual(v); });
      var ad = at('addr'); if (ad) st.addr = ad;
      var im = function (k) { var i = el.querySelector('img[data-k="' + k + '"]'), u = i && (i.getAttribute('src') || '').trim(); return u && /^https?:/.test(u) ? u : ''; };
      var ph = im('photo'); if (ph) st.photo = ph;
      var ar = im('art'); if (ar) st.art = ar;
      var rs = at('res'); if (rs) st.res = rs;
      var bk = at('booking'); if (bk) st.book = bk;
      var tr = at('tour'); if (tr && !(o.tours && o.tours.length)) st.tours = [tr];
      var mi = at('mapid'); if (mi) st.mapId = mi;
      var lk2 = at('legacy'); if (lk2) st.legacyKey = lk2;
      var ic = at('icon'); if (ic) st.icon = ic;
      var yr = at('year'); if (yr) st.year = yr;
      var tk = at('tkeys').split(',').map(function (x) { return x.trim(); }).filter(function (k) { return TOURS[k]; }); if (tk.length) st.tours = tk;
      var tp = cmsRows(at('tips')); if (tp.length) st.tips = cmsDual(tp);
      var hi = cmsRows(at('hist')); if (hi.length) st.hist = cmsDual(hi);
      if (!(o.todo)) { var td = cmsRows(at('todo')).map(function (r) { return cmsParts(r)[0]; }); if (td.length) st.todo = cmsDual(td); }
      var gt = cmsRows(at('get')).map(function (r) { var a = cmsParts(r); return { t: a[0], u: /^http/.test(a[1]) ? a[1] : '' }; });
      if (gt.length) st.get2 = cmsDual(gt);
      var area = L(st.hood) || 'Los Angeles';
      var nr = cmsRows(at('near')).map(function (r) {
        var a = cmsParts(r); if (/^http/.test(a[1])) a = [a[0], '', a[1], a[2]];
        var q = (a[0] + ', ' + area).replace(/ /g, '+').replace(/&/g, '%26');
        var x = { n: a[0], d: a[1], m: 'https://www.google.com/maps/search/?api=1&query=' + q };
        if (a[2] && a[3]) { x.u = a[2]; x.ul = a[3]; } else if (a[2]) x.m = a[2];
        return x;
      });
      if (nr.length) st.near2 = cmsDual(nr);
      return st;
    });
    if (stops.length) g.stops = stops;
    return g;
  }
  function cmsOverlay(G0, gid) {
    var g = cmsGuide(G0, gid);
    if (g && !G0) D.guides.push(g);
    return g;
  }
  /* Dec 12, 2026: author links (Instagram, TikTok, YouTube, LinkedIn, website) from the guide's CMS author fields */
  function authorLinks() {
    var a = function (k) { return ((src && src.getAttribute('data-a-' + k)) || '').trim(); };
    var at = function (v, pre) { return /^https?:/i.test(v) ? v : pre + v.replace(/^@/, ''); };
    return [['ig', 'Instagram', 'https://www.instagram.com/'], ['tt', 'TikTok', 'https://www.tiktok.com/@'], ['yt', 'YouTube', 'https://www.youtube.com/@'], ['li', 'LinkedIn', 'https://www.linkedin.com/in/'], ['web', ES ? 'Sitio web' : 'Website', '']].map(function (x) {
      var v = a(x[0]); return v ? '<a href="' + esc(x[2] ? at(v, x[2]) : (/^https?:/i.test(v) ? v : 'https://' + v)) + '" target="_blank" rel="noopener" data-au="' + x[0] + '">' + esc(x[1]) + '</a>' : '';
    }).filter(Boolean).join(' · ');
  }
  function renderGuide() {
    var gid = src && src.getAttribute('data-guide');
    G = D.guides.filter(function (g) { return (g.id === gid || L(g.slug) === slug) && !(ES && g.enOnly && !(src && src.getAttribute('data-gid'))); })[0];
    try { G = cmsOverlay(G, gid) || G; } catch (e) { console.error('[guides] cms overlay', e); }
    if (!G) { root.innerHTML = '<div class="mwg-wrap"><p class="mwg-load">' + esc(T.nf) + ' <a href="' + HUB + '">' + esc(T.back) + '</a></p></div>'; return; }
    root.style.setProperty('--ink', G.ink);
    if (G.mode === 'list') return renderList();
    [['en', '/guides/' + G.slug.en], ['es', '/guias/' + G.slug.es], ['x-default', '/guides/' + G.slug.en]].forEach(function (x) {
      var l = document.createElement('link'); l.rel = 'alternate'; l.hreflang = x[0]; l.href = 'https://www.marlonwalksla.com' + x[1]; document.head.appendChild(l);
    });
    var hen = document.getElementById('mwhd-en'), hes = document.getElementById('mwhd-es');
    if (hen && hes) { hen.href = '/guides/' + G.slug.en; hes.href = '/guias/' + G.slug.es; hen.setAttribute('data-mw-pair', '1'); hes.setAttribute('data-mw-pair', '1'); hen.setAttribute('aria-current', ES ? 'false' : 'true'); hes.setAttribute('aria-current', ES ? 'true' : 'false'); }
    var i0 = D.guides.indexOf(G), n0 = D.guides.length, pv = D.guides[(i0 - 1 + n0) % n0], nx = D.guides[(i0 + 1) % n0];
    /* Nov 28, 2026: schema for search engines: the 12 places (TouristAttraction) + breadcrumbs. No ratings (never invent them). */
    try {
      var base = 'https://www.marlonwalksla.com', pageU = base + (ES ? '/guias/' : '/guides/') + L(G.slug);
      var ld = [{ '@context': 'https://schema.org', '@type': 'ItemList', name: L(G.name) + (ES ? ': guía de Los Ángeles' : ': Los Angeles guide'), url: pageU, numberOfItems: G.stops.length,
        itemListElement: G.stops.map(function (x) {
          var it = { '@type': 'TouristAttraction', name: L(x.name), url: pageU + '?stop=' + x.n };
          if (x.line) it.description = L(x.line);
          if (x.photo) it.image = x.photo;
          if (x.coords) it.geo = { '@type': 'GeoCoordinates', latitude: x.coords[1], longitude: x.coords[0] };
          if (x.addr) it.address = { '@type': 'PostalAddress', streetAddress: x.addr, addressRegion: 'CA', addressCountry: 'US' };
          return { '@type': 'ListItem', position: x.n, item: it };
        }) },
        { '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: [
          { '@type': 'ListItem', position: 1, name: ES ? 'Inicio' : 'Home', item: base + (ES ? '/es' : '/') },
          { '@type': 'ListItem', position: 2, name: ES ? 'Guías de LA' : 'LA Guides', item: base + (ES ? '/guias' : '/guides') },
          { '@type': 'ListItem', position: 3, name: L(G.name), item: pageU }] }];
      var sc = document.createElement('script'); sc.type = 'application/ld+json'; sc.id = 'mwg-ld'; sc.textContent = JSON.stringify(ld); document.head.appendChild(sc);
    } catch (e) {}
    var h = '<div class="mwg-wrap mwg-v5">' + sunHead('');
    h += '<section class="mwg-env mws-bench" id="mwg-env">' +
      '<div class="mwg-mapwrap" id="mwg-mapwrap"><div class="mwg-map5" id="mwg-map"></div><button type="button" class="mwg-showall" id="mwg-all">' + esc(T.showAll) + '</button></div>' +
      '<p class="mws-helper">' + esc(SUN.helper) + '</p><div class="mwg-cardslot" id="mwg-card" hidden></div>' +
      '<div class="mwg-list5" id="mwg-list"></div></section>';
    /* Part 2: the back of the guide */
    /* Nov 29, 2026 (Marlon): Part 2 merged into the sign-off: his intro sits inside it; no symbol key, no travel notes, no Plan your days */
    /* Nov 28, 2026 (Marlon): postcard removed from the guide page */
    h += sunEnd(true);
    root.innerHTML = h + '</div>';
    var hh = src && src.querySelector('h1'), ii = src && src.querySelector('.w-richtext, [class*="rich"]') || (src && src.children[1]);
    if (hh && hh.textContent.trim()) document.getElementById('mwg-h').appendChild(hh); else document.getElementById('mwg-h').innerHTML = '<h1>' + esc(L(G.name)) + '</h1>';
    if (ii) document.getElementById('mwg-i').appendChild(ii);
    sunShell(); sunPlaces(null, null);
    drawMap(); drawList(); drawProgress(); drawPostcard();
    document.getElementById('mwg-all').addEventListener('click', function () { ga('guide_show_all', { guide: G.id }); if (selectedStopId !== null) closeStop('showall'); else fitAll(true); });
    document.querySelectorAll('[data-gsw]').forEach(function (a) { a.addEventListener('click', function () { ga('guide_switch', { from: G.id, dir: a.getAttribute('data-gsw') }); }); });
    document.querySelectorAll('[data-sign]').forEach(function (a) { a.addEventListener('click', function () { ga('guide_signoff_click', { guide: G.id, link: a.getAttribute('data-sign') }); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && selectedStopId !== null) closeStop('esc'); });
    window.addEventListener('popstate', function () {
      var st = history.state && history.state.mwgStop;
      if (st) { openStop(st, 'back', true); return; }
      if (selectedStopId !== null) { histPushed = false; hideCard('back'); }
    });
    loadMapbox().then(mountMapbox).catch(function () {});
    var qs = new URLSearchParams(location.search), sk = qs.get('spot'), sp = sk ? G.stops.filter(function (x) { return ids(x).indexOf(sk) > -1 || x.id === sk; })[0] : null;
    var q = qs.get('stop') || (sp ? String(sp.n) : ''), hm = (location.hash.match(/^#stop-(\d+)$/) || [])[1], dn = +(q || hm || 0);
    if (dn && G.stops[dn - 1]) { history.replaceState(null, '', location.pathname); setTimeout(function () { openStop(dn, 'link'); }, 150); }
  }

  /* ---------- Dec 1, 2026: list-style guide (G.mode === 'list'): a light checklist for a long list, with filters, a map and an addresses view ---------- */
  function renderList() {
    var LT = { kick: 'LA Guide', credit: 'This list was made by', article: 'Read his article', ern: 'visited', of: function (d, t) { return d + ' of ' + t + ' visited'; }, mine: 'My list', want: 'Want to go', been: 'Been there', mineEmpty: 'Nothing here yet. Tap the bookmark on places you want to try, and the check on places you have been.', vis: 'Mark as visited', visOn: 'Visited. Tap to undo.', 
      places: 'places', byL: 'List by', byP: 'The 100 are in A to Z order, not a ranking. His favorite dish at each place is in his article. Think he missed one? Tell him on Instagram at @deliboyswag.', tourN: 'Exploring Downtown? Join my free walking tour', vList: 'List', vMap: 'Map', vAddr: 'Addresses', search: 'Search by name', area: 'Area', cuisine: 'Cuisine', price: 'Price', metro: 'Metro', metroAny: 'Near any Metro', metroLn: function (l) { return 'Near the ' + l + ' Line'; }, metroNear: 'Nearest Metro', nearMe: 'Near me', nearOn: 'Near me', nearWait: 'Finding you...', nearNo: 'Could not get your location. Check your location settings.', fromYou: function (d) { return d + ' mi from you'; }, signQ: 'Want to explore more of LA?', signP: 'Read my other LA guides, or walk Los Angeles with me on a tour.', signG: 'See more LA guides', signT: 'See Los Angeles Tours',
      all: 'All', bm: 'Bookmark', bmOn: 'Bookmarked. Tap to remove.', showing: function (n, t) { return 'Showing ' + n + ' of ' + t; }, clear: 'Clear filters', none: 'No places match. Try clearing a filter.',
      collect: 'Tap Ernesto when you get there', collected: 'Collected. Tap to undo.', dir: 'Directions', pop: 'Pop-up, no fixed address', nopin: 'No pin (pop-up)',
      mapHint: 'Tap a pin for details. Bookmark = want to go, check = visited.', shares: 'Shares a building with' };
    if (ES) LT = {
      kick: 'Guía de LA', credit: 'Esta lista la armó', article: 'Lee su artículo', ern: 'visitado', of: function (d, t) { return d + ' de ' + t + ' visitados'; }, mine: 'Mi lista', want: 'Quiero ir', been: 'Ya fui', mineEmpty: 'Aún no hay nada aquí. Toca el marcador en los lugares que quieres probar y la palomita en los que ya visitaste.', vis: 'Marcar como visitado', visOn: 'Visitado. Toca para deshacer.',
      places: 'lugares', byL: 'Lista de', byP: 'Los 100 están en orden alfabético, no es un ranking. Su plato favorito de cada lugar está en su artículo. ¿Crees que se le olvidó uno? Díselo en Instagram a @deliboyswag.', tourN: '¿Vas a explorar el Centro? Únete a mi tour a pie', vList: 'Lista', vMap: 'Mapa', vAddr: 'Direcciones', search: 'Buscar por nombre', area: 'Zona', cuisine: 'Comida', price: 'Precio', metro: 'Metro', metroAny: 'Cerca de cualquier Metro', metroLn: function (l) { return 'Cerca de la línea ' + l; }, metroNear: 'Metro más cercano', nearMe: 'Cerca de mí', nearOn: 'Cerca de mí', nearWait: 'Buscándote...', nearNo: 'No pudimos obtener tu ubicación. Revisa la configuración de ubicación.', fromYou: function (d) { return d + ' mi de ti'; }, signQ: '¿Quieres explorar más de LA?', signP: 'Lee mis otras guías de LA, o recorre Los Ángeles conmigo en un tour.', signG: 'Ver más guías de LA', signT: 'Ver tours en Los Ángeles',
      all: 'Todos', bm: 'Guardar', bmOn: 'Guardado. Toca para quitar.', showing: function (n, t) { return 'Mostrando ' + n + ' de ' + t; }, clear: 'Quitar filtros', none: 'Ningún lugar coincide. Prueba quitar un filtro.',
      collect: 'Toca a Ernesto cuando llegues', collected: 'Coleccionado. Toca para deshacer.', dir: 'Cómo llegar', pop: 'Pop-up, sin dirección fija', nopin: 'Sin pin (pop-up)',
      mapHint: 'Toca un pin para ver detalles. Marcador = quiero ir, palomita = ya fui.', shares: 'Comparte edificio con' };
    function authorHtml() {
      var nm = ((src && src.getAttribute('data-a-name')) || '').trim(), bio = ((src && src.getAttribute('data-a-bio')) || '').trim(), ln = authorLinks(); if (!nm) return '';
      return '<p class="mwl-by mwl-au"><b>' + (ES ? 'Por ' : 'By ') + esc(nm) + '</b>' + (bio ? ' ' + esc(bio) : '') + (ln ? ' ' + ln : '') + '</p>';
    }
    var GL = ES ? { 'American & French': 'Estadounidense y francesa', 'BBQ & Burgers': 'Barbacoa y hamburguesas', 'Caribbean, Latin & more': 'Caribe, Latinoamérica y más', 'Chinese & Taiwanese': 'China y taiwanesa', 'Delis, Bakeries & Cafes': 'Delis, panaderías y cafés', 'Italian & Pizza': 'Italiana y pizza', 'Korean': 'Coreana', 'Middle Eastern & Mediterranean': 'Medio Oriente y Mediterráneo', 'Seafood': 'Mariscos', 'Sushi & Japanese': 'Sushi y japonesa', 'Tacos & Mexican': 'Tacos y mexicana', 'Thai & Southeast Asian': 'Tailandesa y del sudeste asiático' } : {};
    var base = 'https://www.marlonwalksla.com', pageU = base + (ES ? '/guias/' : '/guides/') + L(G.slug);
    [['en', '/guides/' + G.slug.en], ['es', '/guias/' + G.slug.es], ['x-default', '/guides/' + G.slug.en]].forEach(function (x) {
      if (document.querySelector('link[rel=alternate][hreflang="' + x[0] + '"]')) return;
      var l = document.createElement('link'); l.rel = 'alternate'; l.hreflang = x[0]; l.href = base + x[1]; document.head.appendChild(l);
    });
    var hen0 = document.getElementById('mwhd-en'), hes0 = document.getElementById('mwhd-es');
    if (hen0 && hes0) { hen0.href = '/guides/' + G.slug.en; hes0.href = '/guias/' + G.slug.es; hen0.setAttribute('data-mw-pair', '1'); hes0.setAttribute('data-mw-pair', '1'); hen0.setAttribute('aria-current', ES ? 'false' : 'true'); hes0.setAttribute('aria-current', ES ? 'true' : 'false'); }
    var BMK = 'marlon_guide_bookmarks', cred = G.credit || {}, mp = null, mpMk = [], picked = null, vw = 'map', stay = {};
    var F = { q: '', area: '', cuisine: '', price: '', metro: '', st: 'all' }, ME = null, WALK = 0.5, LNS = G.lines || {}, LNK = Object.keys(LNS).sort();
    var AREAS = [], CUIS = [];
    G.stops.forEach(function (s) { var a = L(s.hood), c = s.grp; if (AREAS.indexOf(a) < 0) AREAS.push(a); if (c && CUIS.indexOf(c) < 0) CUIS.push(c); });
    var DT = ES ? 'Centro y Chinatown' : 'Downtown & Chinatown';
    AREAS.sort(function (a, b) { return a === DT ? -1 : b === DT ? 1 : /^Pop-up/.test(a) ? 1 : /^Pop-up/.test(b) ? -1 : a.localeCompare(b); });
    CUIS.sort(function (a, b) { return /more$/.test(a) ? 1 : /more$/.test(b) ? -1 : a.localeCompare(b); });
    function bmList() { return rd(BMK); }
    function isBm(s) { return bmList().indexOf(s.id) > -1; }
    function setBm(s, on) { var a = bmList(), i = a.indexOf(s.id); if (on && i < 0) a.push(s.id); if (!on && i > -1) a.splice(i, 1); wr(BMK, a); }
    function sPlain(s) { return L(s.name).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); }
    function match(s) {
      if (F.q && sPlain(s).indexOf(F.q.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')) < 0) return false;
      if (F.area && L(s.hood) !== F.area) return false;
      if (F.cuisine && s.grp !== F.cuisine) return false;
      if (F.price && s.price !== F.price) return false;
      if (F.st !== 'all' && !stay[s.id] && !(has(s) || isBm(s))) return false;
      return true;
    }
    function anyF1() { return !!(F.q || F.area || F.cuisine || F.price || F.metro); }
    function anyF() { return !!(F.q || F.area || F.cuisine || F.price || F.metro || F.st !== 'all'); }
    function miles(a, b) { var r = Math.PI / 180, dp = (b[1] - a[1]) * r, dl = (b[0] - a[0]) * r, x = Math.sin(dp / 2) * Math.sin(dp / 2) + Math.cos(a[1] * r) * Math.cos(b[1] * r) * Math.sin(dl / 2) * Math.sin(dl / 2); return 3958.8 * 2 * Math.asin(Math.sqrt(x)); }
    function far(s) { return ME && s.coords ? miles(ME, s.coords) : 1e9; }
    function shown() { var a = G.stops.filter(match); if (ME) a.sort(function (x, y) { return far(x) - far(y); }); return a; }
    function lnB(l) { return '<i class="mwl-ln" style="background:' + (LNS[l] || '#27302E') + '">' + esc(l) + '</i>'; }
    function metroHtml(s) { var m = s.metro; if (!m || m.mi > WALK) return ''; return '<small class="mwl-mt"><span class="mwl-mti" aria-hidden="true">' + SVG_TRAIN + '</span> ' + esc(m.st) + ' <span class="mwl-lns">' + m.ln.map(lnB).join('') + '</span> · ' + (m.mi < 0.1 ? '&lt; 0.1' : m.mi) + ' mi</small>'; }
    function addrText(s) { return s.addr ? s.addr.replace(/,\s*(Los Angeles|CA)[^,]*$/i, '').replace(/,\s*CA\s*\d{5}$/i, '') : ''; }
    var ICON = { 'Tacos & Mexican': '🌮', 'Sushi & Japanese': '🍣', 'Italian & Pizza': '🍕', 'Korean': '🥘', 'Chinese & Taiwanese': '🥟', 'Thai & Southeast Asian': '🍜', 'Middle Eastern & Mediterranean': '🥙', 'BBQ & Burgers': '🍔', 'Delis, Bakeries & Cafes': '🥯', 'Seafood': '🦞', 'American & French': '🍽️', 'Caribbean, Latin & more': '🌴' };
    function ico(s) { return SVG_FORK; }
    function meta(s) { return [L(s.cat), s.price].filter(Boolean).join(' · '); }

    try {
      var ld = [{ '@context': 'https://schema.org', '@type': 'ItemList', name: L(G.name) + (ES ? ': restaurantes de Los Ángeles' : ': Los Angeles restaurants'), url: pageU, numberOfItems: G.stops.length,
        itemListElement: G.stops.map(function (x) {
          var it = { '@type': 'Restaurant', name: L(x.name), servesCuisine: L(x.cat) };
          if (x.price) it.priceRange = x.price;
          if (x.coords) it.geo = { '@type': 'GeoCoordinates', latitude: x.coords[1], longitude: x.coords[0] };
          if (x.addr) it.address = x.addr;
          return { '@type': 'ListItem', position: x.n, item: it };
        }) },
        { '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: [
          { '@type': 'ListItem', position: 1, name: 'Home', item: base + '/' },
          { '@type': 'ListItem', position: 2, name: ES ? 'Guías de LA' : 'LA Guides', item: base + (ES ? '/guias' : '/guides') },
          { '@type': 'ListItem', position: 3, name: L(G.name), item: pageU }] }];
      var sc = document.createElement('script'); sc.type = 'application/ld+json'; sc.id = 'mwg-ld'; sc.textContent = JSON.stringify(ld); document.head.appendChild(sc);
      var l = document.createElement('link'); l.rel = 'canonical'; l.href = pageU; if (!document.querySelector('link[rel=canonical]')) document.head.appendChild(l);
    } catch (e) {}

    function opt(list, all, val) { return '<option value="">' + esc(all) + '</option>' + list.map(function (x) { return '<option value="' + esc(x) + '"' + (x === val ? ' selected' : '') + '>' + esc(GL[x] || x) + '</option>'; }).join(''); }
    var anm = ((src && src.getAttribute('data-a-name')) || '').trim() || (cred.name || '');
    var aRow = '<div class="mws-au">' + (anm ? '<b>' + esc(SUN.by(anm)) + '</b>' : '') + (authorLinks() ? '<span class="mws-au-l">' + authorLinks().split(' · ').join('') + '</span>' : '') + (cred.url ? '<a class="mws-art" href="' + esc(cred.url) + '" target="_blank" rel="noopener" data-cr="article2">' + esc(SUN.article) + '</a>' : '') + '</div><p class="mws-aunote">' + esc(LT.byP) + '</p>';
    var h = '<div class="mwl">' + sunHead(aRow) + '<section class="mwl-env mws-bench" id="mwl-env">' +
      '<div class="mwl-main v-map" id="mwl-main"><div class="mwl-tabrow"><div class="mwl-tabs" role="group" aria-label="View">' + [['list', LT.vList], ['map', LT.vMap]].map(function (x) { return '<button type="button" data-v="' + x[0] + '" aria-pressed="' + (x[0] === 'map') + '">' + esc(x[1]) + '</button>'; }).join('') + '</div>' +
      '<div class="mwl-tabs mwl-tabs2" role="group" aria-label="Show">' + [['all', LT.all], ['mine', LT.mine]].map(function (x) { return '<button type="button" data-st="' + x[0] + '" aria-pressed="' + (x[0] === 'all') + '">' + esc(x[1]) + ' <b></b></button>'; }).join('') + '</div></div>' +
      '<div class="mwl-f mwl-fbox"><input class="wide" type="search" id="mwl-q" placeholder="' + esc(LT.search) + '" aria-label="' + esc(LT.search) + '" autocomplete="off">' +
      '<select id="mwl-area" aria-label="Area">' + opt(AREAS, LT.area, '') + '</select><select id="mwl-cu" aria-label="Cuisine">' + opt(CUIS, LT.cuisine, '') + '</select>' +
      '<select id="mwl-pr" aria-label="Price">' + opt(['$', '$$', '$$$', '$$$$'], LT.price, '') + '</select>' +
      '<button type="button" class="mwl-near wide" id="mwl-near" aria-pressed="false">' + SVG_PIN + '<span>' + esc(LT.nearMe) + '</span></button>' +
      '</div>' +
      '<div class="mwl-res"><span id="mwl-n"></span><button type="button" id="mwl-clr" hidden>' + esc(LT.clear) + '</button></div>' +
      '<p class="mwl-tour" id="mwl-tour" hidden><a data-tour-nudge href="' + FREE + '">' + esc(LT.tourN) + '</a></p>' +
      '<div id="mwl-mapcol"><div class="mwl-map"><div id="mwl-map"></div></div><p class="mwl-hint">' + esc(LT.mapHint) + '</p></div><div id="mwl-body"></div></div></section>' +
      '</div>' + sunEnd(false);
    root.innerHTML = h;
    root.style.setProperty('--ink', G.ink);
    var hh = src && src.querySelector('h1'), ii = src && src.querySelector('.w-richtext, [class*="rich"]') || (src && src.children[1]);
    var hbox = document.getElementById('mwg-h');
    if (hh && hh.textContent.trim()) hbox.appendChild(hh); else hbox.innerHTML = '<h1>' + esc(L(G.name)) + '</h1>';
    sunShell(); sunPlaces(ii || null, function (n) { var s = G.stops[n - 1]; if (!s) return; setView('map'); var e = document.getElementById('mwl-env'); if (e) e.scrollIntoView({ behavior: 'smooth', block: 'start' }); var t = setInterval(function () { if (mp && mp.loaded()) { clearInterval(t); if (s.coords) openPop(s); } }, 150); setTimeout(function () { clearInterval(t); }, 8000); });


    function prog2() {
      var p = prog(G);
      var b = root.querySelectorAll('.mwl-tabs2 b'); if (b.length) { b[0].textContent = p.t; b[1].textContent = G.stops.filter(function (s) { return has(s) || isBm(s); }).length; }
    }
    function toggleBm(s) { var on = !isBm(s); setBm(s, on); stay[s.id] = true; ga('list_bookmark', { guide: G.id, stop: s.id, on: on ? 1 : 0 }); }
    function toggle(s) { var on = !has(s); set(s, on); stay[s.id] = true; ga('list_collect', { guide: G.id, stop: s.id, on: on ? 1 : 0 }); return on; }
    function rowHtml(s) {
      var on = has(s), ad = addrText(s), bm = isBm(s);
      return '<li class="mwl-row' + (on ? ' on' : '') + '"><div class="mwl-tx"><b><span>' + s.n + '.</span>' + esc(L(s.name)) + '</b><small><span class="ic" aria-hidden="true">' + ico(s) + '</span>' + esc(meta(s)) + '</small><small>' + esc(L(s.hood)) + (ME && s.coords ? ' · <b class="mwl-me">' + esc(LT.fromYou(far(s).toFixed(1))) + '</b>' : '') + '</small>' + metroHtml(s) +
        (ad ? '<a class="ad" target="_blank" rel="noopener" data-go="' + esc(s.id) + '" href="' + esc(s.maps) + '">' + esc(ad) + '</a>' : '<small>' + esc(LT.pop) + '</small>') + '</div>' +
        '<div class="mwl-act"><button type="button" class="mwl-bm' + (bm ? ' on' : '') + '" data-bm="' + esc(s.id) + '" aria-pressed="' + bm + '" aria-label="' + esc(L(s.name) + ': ' + (bm ? LT.bmOn : LT.bm)) + '"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4.5L5 21V4a1 1 0 0 1 1-1z"/></svg></button>' +
        '<button type="button" class="mwl-ern' + (on ? ' on' : '') + '" data-ern="' + esc(s.id) + '" aria-pressed="' + on + '" aria-label="' + esc(L(s.name) + ': ' + (on ? LT.visOn : LT.vis)) + '"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></button></div></li>';
    }
    function bindErn(box) {
      box.querySelectorAll('[data-ern]').forEach(function (b) {
        b.addEventListener('click', function () {
          var id = b.getAttribute('data-ern'), s = G.stops.filter(function (x) { return x.id === id; })[0]; var on = toggle(s); drawBody(); drawMarks(); refreshPop();
          var nb = root.querySelector('[data-ern="' + id + '"]');
          if (nb) { nb.focus(); if (on) { nb.classList.add('pop'); try { if (window.MWStamp) MWStamp.burst(nb, ['#1F8A43', '#FFD43B', '#E8742A', '#27302E']); } catch (e) {} } }
        });
      });
      box.querySelectorAll('[data-bm]').forEach(function (b) {
        b.addEventListener('click', function () {
          var id = b.getAttribute('data-bm'), s = G.stops.filter(function (x) { return x.id === id; })[0]; toggleBm(s); drawBody(); drawMarks(); refreshPop();
          var nb = root.querySelector('[data-bm="' + id + '"]'); if (nb) nb.focus();
        });
      });
      box.querySelectorAll('[data-go]').forEach(function (a) { a.addEventListener('click', function () { ga('list_directions', { guide: G.id, stop: a.getAttribute('data-go') }); }); });
    }
    function drawBody() {
      var rows = shown(), box = document.getElementById('mwl-body'), n = document.getElementById('mwl-n'), cl = document.getElementById('mwl-clr');
      n.textContent = LT.showing(rows.length, G.stops.length); cl.hidden = !anyF(); prog2();
      var tn = document.getElementById('mwl-tour'); if (tn) tn.hidden = F.area !== 'Downtown & Chinatown';
      if (!rows.length) { box.innerHTML = '<p class="mwl-empty">' + esc(F.st === 'mine' && !anyF1() ? LT.mineEmpty : LT.none) + '</p>'; return; }
      if (F.st === 'mine') {
        var wnt = rows.filter(function (s) { return !has(s); }), bn = rows.filter(has);
        box.innerHTML = [[LT.want, wnt], [LT.been, bn]].filter(function (x) { return x[1].length; }).map(function (x) { return '<h2 class="mwl-ah">' + esc(x[0]) + '<small>' + x[1].length + '</small></h2><ol class="mwl-rows">' + x[1].map(rowHtml).join('') + '</ol>'; }).join('');
        bindErn(box); return;
      }
      box.innerHTML = '<ol class="mwl-rows">' + rows.map(rowHtml).join('') + '</ol>'; bindErn(box);
    }
    /* ----- map view (Mapbox loads only when the person opens it) ----- */
    function drawPick() {
    }
    var pop = null;
    function closePop() { if (pop) { var p0 = pop; pop = null; p0.remove(); } }
    function refreshPop() {
      if (!pop || !picked) return;
      var s = G.stops.filter(function (x) { return x.id === picked; })[0]; if (!s) return;
      pop.setHTML('<ol class="mwl-rows" style="grid-template-columns:1fr">' + rowHtml(s) + '</ol>'); bindErn(pop.getElement());
    }
    function openPop(s) {
      closePop(); picked = s.id;
      var me = new mapboxgl.Popup({ className: 'mwl-pop', closeButton: false, closeOnClick: true, focusAfterOpen: false, anchor: 'bottom', offset: 24, maxWidth: Math.min(300, document.getElementById('mwl-map').clientWidth - 24) + 'px' }).setLngLat(s.coords).addTo(mp);
      pop = me;
      me.on('close', function () { if (pop === me) { pop = null; picked = null; drawMarks(); } });
      refreshPop(); drawMarks();
      /* Dec 6, 2026: center the pin AND its card together. Old fixed offset (28% of the map) parked the pin near the bottom edge. */
      var mh = document.getElementById('mwl-map').clientHeight, ph = (me.getElement() && me.getElement().offsetHeight) || 140;
      mp.easeTo({ center: s.coords, offset: [0, Math.max(0, Math.min(Math.round((ph + 24) / 2), Math.round(mh / 2 - 40)))], duration: 400 });
    }
    /* pins: same idea as /maps. Far out they group into numbered circles (a map layer); zoom in and the cuisine icons appear. */
    function fc() { return { type: 'FeatureCollection', features: shown().filter(function (s) { return s.coords; }).map(function (s) { return { type: 'Feature', properties: { id: s.id }, geometry: { type: 'Point', coordinates: s.coords } }; }) }; }
    function updateVis(spread) {
      if (!mp || !mp.getLayer('mwl-helper')) return;
      var ids = {}; mp.queryRenderedFeatures({ layers: ['mwl-helper'] }).forEach(function (f) { ids[f.properties.id] = 1; });
      var vis = [];
      mpMk.forEach(function (m) { if (m.me) return; var on = !!(ids[m.id] || m.id === picked); m.el.style.display = on ? '' : 'none'; if (on) vis.push(m); });
      if (spread) spreadPins(vis);
    }
    /* zoomed in, pins that would sit on top of each other fan out in a small circle so every one can be tapped */
    function spreadPins(vis) {
      var off = {}, left = vis.map(function (m) { var pt = mp.project(m.mk.getLngLat()); return { m: m, x: pt.x, y: pt.y }; });
      if (mp.getZoom() > 12) {
        while (left.length) {
          var a = left.shift(), grp = [a], rest = [];
          left.forEach(function (o) { (Math.hypot(o.x - a.x, o.y - a.y) < 34 ? grp : rest).push(o); });
          left = rest;
          if (grp.length < 2) continue;
          var n = grp.length, cx = 0, cy = 0; grp.forEach(function (g) { cx += g.x / n; cy += g.y / n; });
          var r = Math.max(22, 19 / Math.sin(Math.PI / n) + 2), a0 = n === 2 ? Math.PI : -Math.PI / 2;
          grp.forEach(function (g, i) { var an = a0 + 2 * Math.PI * i / n; off[g.m.id] = [Math.round(cx + r * Math.cos(an) - g.x), Math.round(cy + r * Math.sin(an) - g.y)]; });
        }
      }
      mpMk.forEach(function (m) { var o = off[m.id] || [0, 0], k = o[0] + ',' + o[1]; if (m.off !== k) { m.off = k; m.mk.setOffset(o); } });
    }
    var needFit = false;
    function drawMarks(fit) {
      if (!mp) return;
      if (fit && !mp.getContainer().clientWidth) { needFit = true; fit = false; }
      mpMk.forEach(function (m) { m.mk.remove(); }); mpMk = [];
      var b = new mapboxgl.LngLatBounds(), k = 0;
      shown().forEach(function (s) {
        if (!s.coords) return; k++; b.extend(s.coords);
        var on = has(s), bm = isBm(s), el = document.createElement('div'), bt = document.createElement('button'); bt.type = 'button';
        bt.className = 'mwl-mk' + (on ? ' on' : '') + (bm && !on ? ' bm' : '') + (s.id === picked ? ' sel' : ''); bt.setAttribute('aria-label', L(s.name) + ', ' + s.grp + (on ? ', visited' : bm ? ', bookmarked' : '')); bt.innerHTML = ico(s);
        if (on) bt.setAttribute('data-b', '✓'); else if (bm) bt.setAttribute('data-b', '');
        bt.addEventListener('click', function (e) { e.stopPropagation(); ga('list_pin', { guide: G.id, stop: s.id }); openPop(s); });
        el.appendChild(bt); el.style.display = 'none'; if (s.id === picked) el.style.zIndex = '20';
        mpMk.push({ id: s.id, el: el, mk: new mapboxgl.Marker({ element: el }).setLngLat(s.coords).addTo(mp) });
      });
      if (ME) { var me = document.createElement('div'); me.className = 'mwl-you'; me.setAttribute('aria-label', 'You are here'); mpMk.push({ id: '__me', el: me, mk: new mapboxgl.Marker({ element: me }).setLngLat(ME).addTo(mp), me: 1 }); }
      var src = mp.getSource('mwl'); if (src) src.setData(fc());
      if (fit && k && ME) { var nb2 = new mapboxgl.LngLatBounds(ME, ME); shown().filter(function (s) { return s.coords; }).slice(0, 5).forEach(function (s) { nb2.extend(s.coords); }); try { mp.fitBounds(nb2, { padding: 50, maxZoom: 15, duration: 0 }); } catch (e) {} fit = false; }
      if (fit && k) { try { mp.fitBounds(b, { padding: 40, maxZoom: 14, duration: 0 }); } catch (e) {} }
      updateVis(true);
    }
    function metroLayer() {
      getJSON(DATA.replace('guides.json', 'metro-lines.json')).then(function (g) {
        if (!mp || mp.getSource('mwl-metro')) return;
        var first = mp.getLayer('mwl-clusters') ? 'mwl-clusters' : undefined;
        mp.addSource('mwl-metro', { type: 'geojson', data: g });
        mp.addLayer({ id: 'mwl-metro-casing', type: 'line', source: 'mwl-metro', filter: ['has', 'l'], layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': '#ffffff', 'line-width': ['interpolate', ['linear'], ['zoom'], 9, 3, 14, 7], 'line-opacity': 0.9 } }, first);
        mp.addLayer({ id: 'mwl-metro-line', type: 'line', source: 'mwl-metro', filter: ['has', 'l'], layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': ['get', 'c'], 'line-width': ['interpolate', ['linear'], ['zoom'], 9, 1.6, 14, 4], 'line-opacity': 0.75 } }, first);
        mp.addLayer({ id: 'mwl-metro-st', type: 'circle', source: 'mwl-metro', filter: ['has', 'n'], minzoom: 11, paint: { 'circle-radius': ['interpolate', ['linear'], ['zoom'], 11, 2.5, 15, 5], 'circle-color': '#ffffff', 'circle-stroke-color': ['get', 'c'], 'circle-stroke-width': 2 } }, first);
        mp.addLayer({ id: 'mwl-metro-name', type: 'symbol', source: 'mwl-metro', filter: ['has', 'n'], minzoom: 13, layout: { 'text-field': ['get', 'n'], 'text-size': 11, 'text-offset': [0, 1.1], 'text-anchor': 'top', 'text-font': ['DIN Offc Pro Medium', 'Arial Unicode MS Bold'], 'text-optional': true }, paint: { 'text-color': '#27302E', 'text-halo-color': '#ffffff', 'text-halo-width': 1.5 } }, first);
      }).catch(function () {});
    }
    function mapLayers() {
      mp.addSource('mwl', { type: 'geojson', data: fc(), cluster: true, clusterMaxZoom: 12, clusterMinPoints: 4, clusterRadius: 46 });
      mp.addLayer({ id: 'mwl-clusters', type: 'circle', source: 'mwl', filter: ['has', 'point_count'], paint: { 'circle-color': '#9E442C', 'circle-radius': ['step', ['get', 'point_count'], 17, 8, 21, 20, 26], 'circle-stroke-width': 3, 'circle-stroke-color': '#ffffff', 'circle-opacity': 0.95 } });
      mp.addLayer({ id: 'mwl-count', type: 'symbol', source: 'mwl', filter: ['has', 'point_count'], layout: { 'text-field': '{point_count_abbreviated}', 'text-font': ['DIN Offc Pro Medium', 'Arial Unicode MS Bold'], 'text-size': 14, 'text-allow-overlap': true }, paint: { 'text-color': '#ffffff' } });
      mp.addLayer({ id: 'mwl-helper', type: 'circle', source: 'mwl', filter: ['!', ['has', 'point_count']], paint: { 'circle-radius': 0, 'circle-opacity': 0 } });
      mp.on('click', 'mwl-clusters', function (e) {
        var f = mp.queryRenderedFeatures(e.point, { layers: ['mwl-clusters'] })[0]; if (!f) return; closePop();
        mp.getSource('mwl').getClusterExpansionZoom(f.properties.cluster_id, function (err, z) { if (!err) mp.easeTo({ center: f.geometry.coordinates, zoom: z + 0.6, duration: 500 }); });
      });
      mp.on('mouseenter', 'mwl-clusters', function () { mp.getCanvas().style.cursor = 'pointer'; });
      mp.on('mouseleave', 'mwl-clusters', function () { mp.getCanvas().style.cursor = ''; });
      mp.on('move', function () { updateVis(false); }); mp.on('idle', function () { updateVis(true); }); mp.on('moveend', function () { setTimeout(function () { updateVis(true); }, 60); });
      mp.on('sourcedata', function (e) { if (e.sourceId === 'mwl' && e.isSourceLoaded) updateVis(false); });
    }
    function mountMap() {
      var el = document.getElementById('mwl-map'); if (!el) return; mp = null;
      loadMapbox().then(function () {
        if (!document.getElementById('mwl-map')) return;
        mapboxgl.accessToken = TOKEN;
        mp = new mapboxgl.Map({ container: 'mwl-map', style: 'mapbox://styles/mapbox/streets-v12', center: [-118.3, 34.05], zoom: 9.6, attributionControl: true, tapDragZoom: false, touchPitch: false });
        mp.touchZoomRotate.disableRotation();
        mp.addControl(new mapboxgl.NavigationControl({ showCompass: false }), 'top-right');
        mp.addControl(new mapboxgl.GeolocateControl({ positionOptions: { enableHighAccuracy: true }, trackUserLocation: true }), 'top-right');
        mp.on('load', function () { mp.resize(); mapLayers(); metroLayer(); drawMarks(true); });
      }).catch(function () { var b = document.getElementById('mwl-body'); if (b) b.insertAdjacentHTML('afterbegin', '<p class="mwl-empty">' + esc(T.fail) + '</p>'); });
    }
    function setView(v) {
      vw = v; var mn = document.getElementById('mwl-main'); if (mn) mn.className = 'mwl-main v-' + v;
      root.querySelectorAll('[data-v]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-v') === v)); });
      ga('list_view', { guide: G.id, view: v }); if (v === 'map' && mp) setTimeout(function () { mp.resize(); if (needFit) { needFit = false; drawMarks(true); } else updateVis(true); }, 30);
    }
    function changed(keep) { stay = {}; drawBody(); if (mp) { closePop(); picked = null; drawMarks(!keep); } }
    root.querySelectorAll('[data-v]').forEach(function (b) { b.addEventListener('click', function () { setView(b.getAttribute('data-v')); }); });
    var tq = null;
    document.getElementById('mwl-q').addEventListener('input', function (e) { F.q = e.target.value.trim(); clearTimeout(tq); tq = setTimeout(function () { ga('list_search', { guide: G.id }); }, 800); changed(); });
    [['mwl-area', 'area'], ['mwl-cu', 'cuisine'], ['mwl-pr', 'price']].forEach(function (x) { document.getElementById(x[0]).addEventListener('change', function (e) { F[x[1]] = e.target.value; ga('list_filter', { guide: G.id, f: x[1], v: e.target.value }); changed(); }); });
    root.querySelectorAll('[data-st]').forEach(function (b) { b.addEventListener('click', function () { F.st = b.getAttribute('data-st'); root.querySelectorAll('[data-st]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); ga('list_filter', { guide: G.id, f: 'visit', v: F.st }); changed(F.st === 'all'); }); });
    document.getElementById('mwl-clr').addEventListener('click', function () {
      F = { q: '', area: '', cuisine: '', price: '', metro: '', st: 'all' };
      document.getElementById('mwl-q').value = ''; ['mwl-area', 'mwl-cu', 'mwl-pr'].forEach(function (i) { document.getElementById(i).value = ''; });
      root.querySelectorAll('[data-st]').forEach(function (x) { x.setAttribute('aria-pressed', String(x.getAttribute('data-st') === 'all')); }); changed();
    });
    var nb = document.getElementById('mwl-near');
    function nearLabel(txt, on) { nb.innerHTML = SVG_PIN + '<span>' + esc(txt) + '</span>'; nb.setAttribute('aria-pressed', String(!!on)); }
    nb.addEventListener('click', function () {
      if (ME) { ME = null; nearLabel(LT.nearMe, false); ga('list_near_me', { guide: G.id, on: 0 }); changed(); return; }
      if (!navigator.geolocation) { alertNear(); return; }
      nearLabel(LT.nearWait, false);
      navigator.geolocation.getCurrentPosition(function (p) {
        ME = [p.coords.longitude, p.coords.latitude]; nearLabel(LT.nearOn, true); ga('list_near_me', { guide: G.id, on: 1 }); changed();
        if (mp) { var c = shown().filter(function (s) { return s.coords; }).slice(0, 5), bb = new mapboxgl.LngLatBounds(ME, ME); c.forEach(function (s) { bb.extend(s.coords); }); try { mp.fitBounds(bb, { padding: 50, maxZoom: 15, duration: 600 }); } catch (e) {} }
      }, function () { alertNear(); }, { enableHighAccuracy: false, timeout: 12000, maximumAge: 300000 });
    });
    function alertNear() { nearLabel(LT.nearMe, false); var n = document.getElementById('mwl-n'); if (n) n.textContent = LT.nearNo; }
    var tl = root.querySelector('[data-tour-nudge]'); if (tl) tl.addEventListener('click', function () { ga('list_tour_nudge', { guide: G.id, area: F.area }); });
    root.querySelectorAll('[data-sign]').forEach(function (a) { a.addEventListener('click', function () { ga('guide_signoff_click', { guide: G.id, link: a.getAttribute('data-sign') }); }); });
    root.querySelectorAll('[data-cr]').forEach(function (a) { a.addEventListener('click', function () { ga('list_credit_click', { guide: G.id, link: a.getAttribute('data-cr') }); }); });
    drawBody(); mountMap();
  }

  /* ---------- map: drawn map first (instant), then the real Mapbox map ---------- */
  function drawMap() {
    if (mbReady) return drawMarkers();
    var m = document.getElementById('mwg-map');
    m.innerHTML = mapSvg(G, 600, 420, { uid: 'g' });
    m.querySelectorAll('.mwg-pin').forEach(function (p) {
      var pn = +p.getAttribute('data-n');
      if (pn === selectedStopId) p.classList.add('sel');
      function go() { ga('guide_pin_select', { guide: G.id, stop: G.stops[pn - 1].id, n: pn, map: 'drawn' }); openStop(pn, 'pin'); }
      p.addEventListener('click', go); p.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } });
    });
  }
  function loadMapbox() {
    if (window.mapboxgl) return Promise.resolve();
    return new Promise(function (res, rej) {
      var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://api.mapbox.com/mapbox-gl-js/v3.1.2/mapbox-gl.css'; document.head.appendChild(l);
      var s = document.createElement('script'); s.src = 'https://api.mapbox.com/mapbox-gl-js/v3.1.2/mapbox-gl.js'; s.onload = res; s.onerror = rej; document.head.appendChild(s);
    });
  }
  /* padding scales with the map box, so a short phone map still frames the 12 stops tightly (Show all button top left, zoom buttons top right) */
  function padding() {
    var el = document.getElementById('mwg-mapwrap'), w = el ? el.clientWidth : 360, h = el ? el.clientHeight : 240;
    return { top: Math.min(54, Math.round(h * 0.2)), bottom: Math.min(30, Math.round(h * 0.1)), left: Math.min(30, Math.round(w * 0.07)), right: Math.min(50, Math.round(w * 0.12)) };
  }
  function fitAll(anim) {
    if (!mbMap) return;
    mbMap.resize(); mbMap.setPadding({ top: 0, bottom: 0, left: 0, right: 0 });
    var b = new mapboxgl.LngLatBounds(); G.stops.forEach(function (s) { if (s.coords) b.extend(s.coords); });
    mbMap.fitBounds(b, { padding: padding(), maxZoom: 14, duration: anim ? 600 : 0 });
  }
  function mountMapbox() {
    var m = document.getElementById('mwg-map'), keep = m.innerHTML;
    m.innerHTML = '<div class="mwg-mb5" id="mwg-mb"></div>';
    try {
      mapboxgl.accessToken = TOKEN;
      mbMap = new mapboxgl.Map({ container: 'mwg-mb', style: 'mapbox://styles/mapbox/streets-v12', center: [-118.35, 34.07], zoom: 9.6, cooperativeGestures: window.innerWidth < 900, attributionControl: true });
      mbMap.addControl(new mapboxgl.NavigationControl({ showCompass: false }), 'top-right');
      mbMap.addControl(new mapboxgl.GeolocateControl({ positionOptions: { enableHighAccuracy: true }, trackUserLocation: true }), 'top-right');
      mbReady = true; fitAll(false); drawMarkers();
      if (selectedStopId !== null) focusStop(false);
      ga('guide_map_ready', { guide: G.id });
    } catch (e) { mbReady = false; mbMap = null; m.innerHTML = keep; drawMap(); }
  }
  function drawMarkers() {
    if (!mbMap) return;
    mbMarkers.forEach(function (x) { x.remove(); }); mbMarkers = [];
    G.stops.forEach(function (s) {
      if (!s.coords) return;
      var el = document.createElement('button');
      el.type = 'button'; el.className = 'mwg-mk' + (s.n === selectedStopId ? ' sel' : '');
      el.setAttribute('aria-label', s.n + '. ' + L(s.name)); el.textContent = s.n;
      el.addEventListener('click', function (e) { e.stopPropagation(); ga('guide_pin_select', { guide: G.id, stop: s.id, n: s.n, map: 'mapbox' }); openStop(s.n, 'pin'); });
      mbMarkers.push(new mapboxgl.Marker({ element: el }).setLngLat(s.coords).addTo(mbMap));
    });
  }
  function focusStop(anim) {
    var s = G.stops[selectedStopId - 1]; if (!mbMap || !s || !s.coords) return;
    mbMap.easeTo({ center: s.coords, zoom: Math.max(mbMap.getZoom(), 13), duration: anim ? 600 : 0 });
  }
  function resizeMap() { if (mbMap) { mbMap.resize(); setTimeout(function () { mbMap.resize(); if (selectedStopId !== null) focusStop(true); }, 280); } }

  /* ---------- list: simple rows like /maps (number box, name, area and time) ---------- */
  function meta(s) { return [L(s.hood), L(s.time)].filter(Boolean).join(' · '); }
  function dirUrl(s) { return s.coords ? 'https://www.google.com/maps/dir/?api=1&destination=' + s.coords[1] + ',' + s.coords[0] : 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(L(s.name) + ' Los Angeles'); }
  function drawList() {
    var pg = prog(G), box = document.getElementById('mwg-list');
    var h = '<div class="mwg-seg" role="group" aria-label="' + esc(T.lfL) + '"><div class="trk">' + [['all', T.lfAll, pg.t], ['left', T.lfLeft, pg.t - pg.d], ['done', T.lfDone, pg.d]].map(function (x) {
      return '<button type="button" data-lf="' + x[0] + '" aria-pressed="' + (listFilter === x[0]) + '">' + esc(x[1]) + ' <b>' + x[2] + '</b></button>'; }).join('') + '</div></div>';
    var rows = G.stops;
    h += rows.length ? '<ol class="mwg-rows5 mwg-cap">' + rows.map(function (s) {
      return '<li><button type="button" class="mwg-r5" id="stop-' + s.n + '" data-stop="' + s.n + '"><span class="n" aria-hidden="true">' + s.n + '</span>' +
        '<span class="tx"><b>' + esc(L(s.name)) + '</b> <small>' + esc([L(s.cat), L(s.hood)].filter(Boolean).join(' · ')) + '</small></span></button></li>';
    }).join('') + '</ol>' : '<p class="mwg-lf-empty">' + esc(listFilter === 'done' ? T.lfNone : T.lfAllDone) + '</p>';
    box.innerHTML = h;
    box.querySelectorAll('[data-stop]').forEach(function (b) { b.addEventListener('click', function () { openStop(+b.getAttribute('data-stop'), 'list'); }); });
    box.querySelectorAll('[data-lf]').forEach(function (b) { b.addEventListener('click', function () { listFilter = b.getAttribute('data-lf'); ga('guide_list_filter', { guide: G.id, filter: listFilter }); drawList(); var f = box.querySelector('[data-lf="' + listFilter + '"]'); if (f) f.focus(); }); });
  }
  function drawProgress() { var p = prog(G), e = document.getElementById('mwg-gc'); if (e) e.innerHTML = '<b>' + p.d + '</b>/' + p.t + ' ' + esc(T.ern) + '<span class="sr">' + esc(T.of(p.d, p.t)) + '</span>';
    var g = document.getElementById('mwg-goal'); if (g) { var all = p.d >= p.t; g.className = 'mwg-goal9' + (all ? ' done' : ''); g.innerHTML = '<p>' + esc(all ? T.goalDone(p.t) : T.goal(p.d, p.t)) + '</p>' + (p.d ? '<a class="mwg-gb9" target="_blank" rel="noopener" data-goal href="https://wa.me/12692670410?text=' + encodeURIComponent(T.goalMsg(p.d, p.t, L(G.name))) + '">' + esc(T.goalB) + '</a>' : ''); var a = g.querySelector('[data-goal]'); if (a) a.addEventListener('click', function () { ga('guide_goal_message', { guide: G.id, visited: p.d, total: p.t }); }); } }

  /* ---------- the stop card (selectedStopId: null = map + list, a number = map + that stop) ---------- */
  function openStop(n, source, fromHistory) {
    var s = G.stops[n - 1]; if (!s) return;
    var was = selectedStopId; selectedStopId = n;
    if (!fromHistory) {
      if (histPushed) history.replaceState({ mwgStop: n }, '', '?stop=' + n);
      else { history.pushState({ mwgStop: n }, '', '?stop=' + n); histPushed = true; }
    } else histPushed = true;
    var env = document.getElementById('mwg-env');
    env.classList.add('has-card');
    document.getElementById('mwg-list').hidden = true;
    renderCard();
    document.getElementById('mwg-card').hidden = false;
    drawMap(); markSel(); resizeMap(); focusStop(true);
    /* the screen holds the map + the card: slide the page so the map sits right under the site header */
    var mt = document.getElementById('mwg-mapwrap').getBoundingClientRect().top;
    if (source !== 'arrow' && Math.abs(mt - 70) > 12) {
      var tgt = Math.round(window.scrollY + mt - 70);
      requestAnimationFrame(function () { window.scrollTo({ top: tgt, behavior: source === 'link' ? 'auto' : 'smooth' }); });
      /* some phones cancel the smooth scroll while the map resizes: make sure we get there */
      setTimeout(function () { if (Math.abs(window.scrollY - tgt) > 4) window.scrollTo(0, tgt); }, 450);
    }
    if (was === null || source !== 'arrow') ga('guide_stop_sheet_open', { guide: G.id, stop: s.id, n: n, source: source });
  }
  function closeStop(how) {
    if (selectedStopId === null) return;
    if (histPushed && history.state && history.state.mwgStop) { history.replaceState(null, '', location.pathname + location.hash); histPushed = false; }
    hideCard(how);
  }
  function hideCard(how) {
    var s = G.stops[selectedStopId - 1], n = selectedStopId;
    ga('guide_stop_sheet_close', { guide: G.id, stop: s ? s.id : '', how: how });
    selectedStopId = null; histPushed = false; expanded = false; cardTab = 'links'; moreTips = false;
    var env = document.getElementById('mwg-env'); env.classList.remove('has-card', 'is-exp');
    document.getElementById('mwg-card').hidden = true;
    document.getElementById('mwg-list').hidden = false;
    drawMap(); markSel(); resizeMap(); setTimeout(function () { fitAll(true); }, 320);
    var row = document.getElementById('stop-' + n); if (row && how !== 'back') row.focus({ preventScroll: true });
  }
  function markSel() {
    document.querySelectorAll('#mwg-map .mwg-pin').forEach(function (p) { p.classList.toggle('sel', +p.getAttribute('data-n') === selectedStopId); });
    if (mbMap) drawMarkers();
  }
  function renderCard() {
    var s = G.stops[selectedStopId - 1], on = has(s), tours = (s.tours || []).filter(function (k) { return TOURS[k]; }), t0 = tours[0] && TOURS[tours[0]];
    var lg = ES ? 'es' : 'en', todo = (s.todo && s.todo[lg]) || [], tips = (s.tips && s.tips[lg]) || (s.tip ? [L(s.tip)] : []), gets = (s.get2 && s.get2[lg]) || (s.get || []).map(function (g) { return { t: L(g), u: '' }; }),
      nears = (s.near2 && s.near2[lg]) || (s.near || []).map(function (x) { return { n: L(x), d: '', u: '' }; }), story = s.history && L(s.history);
    var TC = (D && D.tours) || {}, tl = (s.tours || []).filter(function (k) { return TC[k]; });
    var og = [];
    var tabs = [['links', T.tabLinks, (s.hist && s.hist[lg] && s.hist[lg].length) ? 1 : 0], ['get', T.tabGet, 1], ['tours', T.tabTours, og.length + tl.length]].filter(function (t) { return t[2]; });
    if (cardTab === 'near') cardTab = 'get'; if (cardTab === 'tips') cardTab = 'tours';
    if (!tabs.some(function (t) { return t[0] === cardTab; })) cardTab = tabs.length ? tabs[0][0] : 'tips';
    var res = { None: T.resNone, Recommended: T.resRec, Required: T.resReq }[s.res] || '';
    var facts = [[T.fCost, esc(L(s.cost))], [T.fTime, esc(L(s.time))], [T.fBest, esc(L(s.best))], [T.fBook, s.res === 'None' || !res ? '–' : (s.book ? '<a href="' + esc(s.book) + '" target="_blank" rel="noopener" data-out>' + esc(res) + ' ↗</a>' : esc(res))]].filter(function (f) { return f[1]; });
    function lk(u, txt) { return u ? '<a href="' + esc(u) + '" target="_blank" rel="noopener" data-out>' + esc(txt) + ' ↗</a>' : esc(txt); }
    var panel = '';
    var good = (L(s.know) ? [L(s.know)] : []).concat(tips);
    if (cardTab === 'tours') {
      var dn = todoDone(s.id);
      panel = (tl.length ? '<h3 class="mwg-sh8">' + esc(T.withH) + '</h3><ul class="mwg-tr9">' + tl.map(function (k) { var x = TC[k], pr = x.price ? L(x.price) : '', meta = [pr || (x.book ? '' : T.ask), x.len ? L(x.len) : '', x.note ? L(x.note) : ''].filter(Boolean).join(' · ');
          return '<li><div class="i"><b>' + esc(x[lg] || x.en) + '' + '</b><span>' + esc(meta) + '</span></div><a class="mwg-tb9" data-tour="' + k + '" href="' + esc(L(x.u)) + '">' + esc(x.free ? SUN.bookFree : /^Priv/.test(L(x.note) || '') ? SUN.expPriv : SUN.expTours) + '</a></li>'; }).join('') + '</ul>' : '') +
        (og.length ? '<h3 class="mwg-sh8">' + esc(T.guidesH) + '</h3><ul class="mwg-tr9 own">' + og.map(function (g) {
          return '<li><div class="i"><b>' + esc(L(g.name)) + '</b><span>' + esc([T.nPl((g.stops || []).length), g.tagline ? L(g.tagline) : ''].filter(Boolean).join(' · ')) + '</span></div><a class="mwg-tb9 own" data-oguide="' + g.id + '" href="' + pageUrl(g) + '">' + esc(T.openG) + '</a></li>'; }).join('') + '</ul>' : '');
    } else if (cardTab === 'get') {
      var secs = [], by = {};
      gets.forEach(function (g) { var m = g.t.match(/^([^:]{2,24}):\s*(.*)$/), h = m ? m[1] : '', t = m ? m[2] : g.t; if (!by[h]) { by[h] = []; secs.push(h); } by[h].push(lk(g.u, t)); });
      panel = (L(s.dirnote) ? '<p class="mwg-dn8">' + esc(L(s.dirnote)) + '</p>' : '') + '<h3 class="mwg-sh8">' + esc(T.addrH) + '</h3><ul class="mwg-good8 mwg-dir8"><li class="mwg-ad8"><a data-dir target="_blank" rel="noopener" href="' + dirUrl(s) + '">' + esc((s.addr || L(s.hood)).replace(/,\s*Los Angeles$/, '')) + ' ↗</a></li></ul>' +
        secs.map(function (h) { return (h ? '<h3 class="mwg-sh8">' + esc(h) + '</h3>' : '') + '<ul class="mwg-good8 mwg-dir8">' + by[h].map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>'; }).join('') +
        (good.length ? '<h3 class="mwg-sh8">' + esc(T.goodH) + '</h3><ul class="mwg-good8">' + good.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul>' : '') +
        (nears.length ? '<h3 class="mwg-sh8">' + esc(T.nearH8) + '</h3><ul class="mwg-near8">' + nears.map(function (x) { return '<li><b>' + (x.m ? lk(x.m, x.n) : esc(x.n)) + '</b>' + (x.d || x.u ? '<span>' + esc(x.d || '') + (x.u ? (x.d ? ' · ' : '') + lk(x.u, x.ul || x.u) : '') + '</span>' : '') + '</li>'; }).join('') + '</ul>' : '');
    } else {
      var hl = (s.hist && s.hist[lg]) || [];
      panel = (s.year ? '<p class="mwg-yr8">' + esc(T.since(s.year)) + '</p>' : '') + (hl.length ? '<ul class="mwg-get8">' + hl.map(function (h) { return '<li>' + esc(h) + '</li>'; }).join('') + '</ul>' : '') +
        (story ? '<p class="mwg-st8"><a href="' + esc(story) + '">' + esc(T.storyL) + '</a></p>' : '');
    }
    var c = '<div class="mwg-c7 mwg-c8">' +
      '<div class="mwg-c7top mwg-top8"><h2 class="mwg-c7h" id="mwg-c5h">' + esc(L(s.name)) + '</h2><button type="button" class="mwg-x" data-close aria-label="' + esc(T.close) + '"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>' +
      '<div class="mwg-ph9">' + (s.photo ? '<div class="mwg-ph8 top"><img src="' + esc(s.photo) + '" alt="' + esc((ES ? 'Foto instantánea de ' : 'Instant photo of ') + L(s.name)) + '" loading="lazy"></div>' : '') + (s.photo ? '<div class="mwg-pl9 on-ph">' + (L(s.cost) ? '<span class="mwg-pill9">' + esc(L(s.cost)) + '</span>' : '') + (s.res === 'Required' ? (s.book ? '<a class="mwg-pill9 tk" data-out target="_blank" rel="noopener" href="' + esc(s.book) + '">' + esc(T.tixP) + ' ↗</a>' : '<span class="mwg-pill9 tk">' + esc(T.tixP) + '</span>') : '') + '</div>' : '') + '</div>' +
      '<div class="mwg-nav8"><button type="button" class="mwg-step7 mwg-hn8" data-go="' + (selectedStopId > 1 ? selectedStopId - 1 : G.stops.length) + '" aria-label="' + esc(T.prev) + '"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><span>' + esc(T.stopOf2(selectedStopId, G.stops.length)) + '</span><button type="button" class="mwg-step7 mwg-hn8" data-go="' + (selectedStopId < G.stops.length ? selectedStopId + 1 : 1) + '" aria-label="' + esc(T.nextS) + '"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>' +
      '<div class="mwg-c7in">' + (s.photo ? '' : '<div class="mwg-pl9 in">' + (L(s.cost) ? '<span class="mwg-pill9">' + esc(L(s.cost)) + '</span>' : '') + (s.res === 'Required' ? (s.book ? '<a class="mwg-pill9 tk" data-out target="_blank" rel="noopener" href="' + esc(s.book) + '">' + esc(T.tixP) + ' ↗</a>' : '<span class="mwg-pill9 tk">' + esc(T.tixP) + '</span>') : '') + '</div>') + (s.line ? '<p class="mwg-line">' + esc(L(s.line)) + '</p>' : '') +
      (tabs.length ? '<div class="mwg-tabs8" role="tablist">' + tabs.map(function (t) { return '<button type="button" role="tab" class="mwg-tab8" data-tab="' + t[0] + '" aria-selected="' + (t[0] === cardTab) + '">' + esc(t[1]) + '</button>'; }).join('') + '</div>' +
        '<div class="mwg-pan8" role="tabpanel" data-pan="' + cardTab + '">' + panel + '</div>' : '') +
      '</div>' +
      '<div class="mwg-c7bot mwg-bot8">' +
      '<div class="mwg-dots" role="group" aria-label="' + esc(T.dotsL) + '">' + G.stops.map(function (x) {
        var cur = x.n === selectedStopId;
        return '<button type="button" class="mwg-dot' + (cur ? ' cur' : '') + '" data-go="' + x.n + '" aria-label="' + esc(x.n + '. ' + L(x.name)) + '"' + (cur ? ' aria-current="true"' : '') + '>' + x.n + '</button>';
      }).join('') + '</div></div></div>';
    var box = document.getElementById('mwg-card'); box.innerHTML = c;
    box.querySelector('[data-close]').addEventListener('click', function () { closeStop('x'); });
    box.querySelectorAll('[data-go]').forEach(function (b) { b.addEventListener('click', function () { var n = +b.getAttribute('data-go'); if (n !== selectedStopId && G.stops[n - 1]) { cardTab = 'links'; moreTips = false; ga(b.classList.contains('mwg-step7') ? 'guide_step' : 'guide_dot_select', { guide: G.id, n: n }); openStop(n, 'arrow'); } }); });
    var tl9 = box.querySelector('.mwg-tile9'); if (tl9) tl9.addEventListener('click', function () { toggle(s.n); });
    box.querySelectorAll('[data-tab]').forEach(function (b) { b.addEventListener('click', function () { cardTab = b.getAttribute('data-tab'); ga('guide_card_tab', { guide: G.id, stop: s.id, tab: cardTab }); renderCard(); var nb = document.querySelector('#mwg-card [data-tab="' + cardTab + '"]'); if (nb) nb.focus(); resizeMap(); }); });
    var mb = box.querySelector('[data-more]'); if (mb) mb.addEventListener('click', function () { moreTips = !moreTips; ga('guide_more_tips', { guide: G.id, stop: s.id, open: moreTips ? 1 : 0 }); renderCard(); resizeMap(); });
    box.querySelectorAll('[data-todo]').forEach(function (b) { b.addEventListener('click', function () {
      var i = +b.getAttribute('data-todo'), d = todoDone(s.id), k = d.indexOf(i), on2 = k < 0;
      if (on2) d.push(i); else d.splice(k, 1); todoSave(s.id, d);
      b.classList.toggle('on', on2); b.setAttribute('aria-pressed', on2); b.querySelector('i').textContent = on2 ? '✓' : '';
      var all = box.querySelector('.mwg-all8'), n = box.querySelectorAll('[data-todo]').length, done = d.length >= n; if (all) all.hidden = !done;
      ga('guide_todo_check', { guide: G.id, stop: s.id, item: i + 1, on: on2 ? 1 : 0, all: done ? 1 : 0 });
      if (on2 && window.MWStamp) { try { MWStamp.burst(b.querySelector('i'), done ? [G.ink, '#FFD43B', '#E8742A', '#2E9E57'] : ['#FFD43B', '#E8742A']); if (done && all) MWStamp.burst(all, [G.ink, '#FFD43B', '#E8742A', '#2E9E57']); } catch (e) {} }
    }); });
    var dd = box.querySelector('[data-dir]'); if (dd) dd.addEventListener('click', function () { ga('guide_directions_click', { guide: G.id, stop: s.id }); });
    box.querySelectorAll('[data-out]').forEach(function (a) { a.addEventListener('click', function () { ga('guide_card_link', { guide: G.id, stop: s.id, tab: cardTab, url: a.href }); }); });
    box.querySelectorAll('[data-oguide]').forEach(function (a) { a.addEventListener('click', function () { ga('guide_other_guide_click', { guide: G.id, stop: s.id, to: a.getAttribute('data-oguide') }); }); });
    box.querySelectorAll('[data-tour]').forEach(function (a) { a.addEventListener('click', function () { ga('guide_tour_cta_click', { guide: G.id, stop: s.id, tour: a.getAttribute('data-tour') }); }); });
  }
  function renderSheet() { if (selectedStopId !== null) renderCard(); }
  function todoDone(id) { try { var o = JSON.parse(localStorage.getItem('mwg-todo') || '{}'); return Array.isArray(o[id]) ? o[id] : []; } catch (e) { return (window.__mwgTodo || {})[id] || []; } }
  function todoSave(id, d) { try { var o = JSON.parse(localStorage.getItem('mwg-todo') || '{}'); o[id] = d; localStorage.setItem('mwg-todo', JSON.stringify(o)); } catch (e) { (window.__mwgTodo = window.__mwgTodo || {})[id] = d; } }
  function toggle(n) {
    var s = G.stops[n - 1]; if (!s) return;
    var on = !has(s); set(s, on); justOn = on ? n : 0;
    var ev = { guide: G.id, stop: s.id, on: on ? 1 : 0 };
    ga('guide_stamp_toggle', ev); ga('guide_stamp', ev);
    drawList(); drawMap(); drawProgress(); drawPostcard();
    if (selectedStopId === n) {
      renderCard(); justOn = 0;
      var b = document.querySelector('#mwg-card .mwg-tile9'); if (b) b.focus();
      if (on && window.MWStamp && b) { var sv = b.querySelector('.sv'); try { MWStamp.press(sv); MWStamp.burst(sv, [G.ink, '#FFD43B', '#27302E']); } catch (e) {} }
    }
  }

  /* ---------- postcard ---------- */
  function drawPostcard() {
    var got = G.stops.filter(has), box = document.getElementById('mwg-pst');
    if (!box) return;
    box.innerHTML = got.length ? got.slice(-6).map(function (s) { return stampSvg(s, 'mwgp' + s.n); }).join('') : '<p>' + esc(T.noSt) + '</p>';
  }
  function cardText() {
    var p = prog(G), msg = document.getElementById('mwg-msg').value.trim(), to = document.getElementById('mwg-to').value.trim(), fr = document.getElementById('mwg-from').value.trim();
    return { p: p, msg: msg, to: to, fr: fr, text: (to ? (ES ? 'Para ' : 'To ') + to + ': ' : '') + msg + ' ' + T.shareT(p.d, p.t, L(G.name)) + (fr ? ' ' + (ES ? 'De ' : 'From ') + fr + '.' : '') };
  }
  /* Nov 27, 2026: "Send Postcard" submits the hidden native Webflow form "Guide Postcard" (on the guide template), so the note reaches Marlon. */
  function sendCard() {
    var c = cardText(), f = document.getElementById('mwg-pcform'), btn = document.getElementById('mwg-send'), ok = document.getElementById('mwg-ok'), out = document.getElementById('mwg-sent');
    if (!f) { shareCard(); return; }
    function val(id, v) { var e = document.getElementById(id); if (e) e.value = v; }
    val('mwg-f-from', c.fr); val('mwg-f-to', c.to); val('mwg-f-msg', c.msg);
    val('mwg-f-guide', L(G.name) + ' (' + (ES ? 'ES' : 'EN') + ')');
    val('mwg-f-stamps', c.p.d + '/' + c.p.t + ': ' + G.stops.filter(has).map(function (s) { return L(s.name); }).join(', '));
    btn.disabled = true; btn.textContent = T.sending; out.textContent = '';
    var wrap = f.closest('.w-form'), done = wrap && wrap.querySelector('.w-form-done'), fail = wrap && wrap.querySelector('.w-form-fail'), t0 = Date.now();
    var sub = f.querySelector('[type="submit"]');
    if (sub) sub.click(); else f.requestSubmit ? f.requestSubmit() : f.submit();
    (function wait() {
      var isOk = done && getComputedStyle(done).display !== 'none', isBad = fail && getComputedStyle(fail).display !== 'none';
      if (isOk) {
        ok.textContent = T.sent; ok.classList.add('show'); btn.hidden = true; document.getElementById('mwg-share').hidden = false;
        ga('guide_postcard_submit', { guide: G.id, stamps: c.p.d });
        return;
      }
      if (isBad || Date.now() - t0 > 15000) { btn.disabled = false; btn.textContent = '✉️ ' + T.send2; out.textContent = T.sendFail; return; }
      setTimeout(wait, 250);
    })();
  }
  function shareCard() {
    var c = cardText(), url = location.origin + location.pathname, out = document.getElementById('mwg-sent');
    ga('guide_postcard_share', { guide: G.id, stamps: c.p.d });
    if (navigator.share) { navigator.share({ title: T.greet, text: c.text, url: url }).catch(function () {}); return; }
    var all = c.text + ' ' + url;
    (navigator.clipboard ? navigator.clipboard.writeText(all) : Promise.reject()).then(function () { out.textContent = T.copied; }, function () { out.textContent = all; });
  }

  window.addEventListener('storage', function (e) { if (G && (e.key === 'marlon_visited_spots' || e.key === 'marlon_stamps')) { drawList(); drawMap(); drawProgress(); drawPostcard(); if (selectedStopId !== null) renderSheet(); } });
})();
