"""First drafts (English) of 6 place guides: Pasadena, the Eastside and Watts. Dec 28, 2026, for Marlon to edit. Same shape as place_words_more.py.

Facts read Dec 28, 2026 (UTC). Official: oldpasadena.org (garages, meters), visitpasadena.com (Old Pasadena, Castle Green, flea market, tour times), rgcshows.com (flea market parking, entry),
dodgerstadiumtours.com (tours, gate, parking lot), mlb.com (bags, parking, shuttle, stadium history), wheelfunrentals.com (boats), culture.lacity.gov and wattstowers.org (Watts tours, prices, parking,
renovation), discoverlosangeles.com (Boyle Heights places). Not official: pasadenanow.com (Rose Bowl tour price, gate; garage rates), coloradoboulevard.net (last Friday tours),
wikipedia.org (dates for all six, Watts Towers heights, Echo Park Lake films, Mariachi Plaza).
RECHECK before go-live:
- Dodger Stadium tour price (about $42): from thebettervacation.com, Aug 2026. The official page shows no price to our tools. 2027 game parking and shuttle too.
- Rose Bowl tour price ($22.19): from one July 2026 tour. Work for the 2028 Olympics can change the route.
- Watts Towers: the campus is under renovation until spring 2028. Its own pages disagree on tour days (Thu to Sat used here) and on the price for ages 13 to 17.
- Flea market prices ($15.83 and $23.21) can change in 2027.
NOT source-checked: the photo angles and best light in every guide, the walks between stops, Echo Park Lake's park hours (left out), when the lotus blooms (only the July festival is confirmed),
the best days to find mariachis and how to hire them, Dodger Dogs, the families who lived on the Dodger Stadium land, the Chinatown rowing scene,
the birds at Echo Park Lake, why the city tested the Watts Towers, which mural walls are up now. The Colorado Street Bridge was left out: we could not confirm what is open to walkers.
Photos: none in place-img/. Webflow has three of Echo Park Lake (guest-echo-park-lake-01, place-echo-park-lake-02 and -03).
-02 (6ad92a15bb9f2b81fb009b26, palms, water and Downtown) fits the hero and The skyline; -03 (6ad92fd00bb99231ec104ab0) is the fountain at sunset; -01 is a couple's instant photo. Team names in text only: no logos, no team art.
"""
from place_words_drafts import FREE, L

DTLA = "Explore Downtown LA on foot with Marlon. It's free to join."

M = [
 dict(slug="old-pasadena-guide", title="Old Pasadena: What to Do, Parking and Photos", h1="Old Pasadena", sub="Brick buildings, back alleys, shops and dinner, a train ride from Downtown.", hero=None,
  go="Parking and getting there", facts=[("Cost", "Free to walk around."), ("Start", "Colorado Blvd and Fair Oaks Ave, the center of it all."), ("Metro", "Memorial Park or Del Mar station (A Line). Under 30 minutes from Union Station."),
   ("Parking", "$1 for the first 2 hours, then $2 an hour, up to $12 a day. City garages: 45 S De Lacey Ave, 33 E Green St and 171 N Raymond Ave."), ("Meters", "$1.25 an hour on the main streets, until 8 PM. Friday and Saturday until 2 AM."),
   ("Avoid", "January 1, unless you came for the Rose Parade. It goes down Colorado Blvd."), ("Time", "2 to 3 hours, with a meal.")],
  one="22 blocks of old Pasadena that you can do without a car.",
  shots=[(None, "", "Colorado Blvd", "The old brick fronts, from across the street. Late afternoon."), (None, "", "The alleys", "Look for them between the buildings, behind the main street."),
   (None, "", "The Pasadena mural", "Greetings from Pasadena, at Arroyo Pkwy and Colorado Blvd."), (None, "", "Castle Green", "The domes and arches, from the sidewalk.")],
  acts=[(None, "", "Leave the main street", "Cut through the alleys. That's where the patios are."), (None, "", "Play an old arcade game", "The Neon Retro Arcade is right here."),
   (None, "", "See great art nearby", "The Norton Simon Museum is on the same boulevard, just west."), (None, "", "Stay for dinner", "The streets fill up at night. Come by train and forget about parking.")],
  see=[("Castle Green", "Built in 1898. You can go inside only on tour days, twice a year. The outside is always there."), ("The old brick", "Some fronts are newer than they look. The street got wider in 1929 and many buildings lost their faces."),
   ("Central Park", "Pasadena has one too. It's next to Castle Green."), ("The Armory", "The Armory Center for the Arts shows new art.")],
  years=[("1898", "Castle Green goes up."), ("1929", "Colorado Street gets 14 feet wider."), ("1940s", "The area falls on hard times: cheap hotels, dive bars and pawn shops."), ("1983", "It joins the National Register of Historic Places. The shops and restaurants come back after that.")],
  end_h="Explore LA with Marlon", end_p=DTLA, btn=FREE, ask="have you taken guests to Pasadena? Where did you eat?",
  desc="Old Pasadena guide: how to get there by Metro, garages from $1, where to take photos, Castle Green, the alleys and what to do in one afternoon."),

 dict(slug="rose-bowl-guide", title="Rose Bowl Stadium: Tours, Flea Market and Photos", h1="Rose Bowl", sub="Stadium tours, the giant flea market and how to plan your visit.", hero=None,
  go="Before you go", facts=[("Tour", "From about $22, 2 hours. Most run on the last Friday of the month, at 10:30 AM and 12:30 PM. Dates at " + L("https://www.rosebowlstadium.com/tours", "rosebowlstadium.com") + "."),
   ("Tour parking", "Lot F. Meet at Gate A, 15 minutes early."), ("Flea market", "Second Sunday of every month, rain or shine. $15.83 from 9 AM, $23.21 from 5 AM. Under 12 free. Tickets at " + L("https://rgcshows.com/direct-buy-tickets/", "rgcshows.com") + "."),
   ("Market parking", "There are free lots. Closer spots cost extra."), ("Where", "1001 Rose Bowl Dr, Pasadena."), ("Getting there", "It's in a valley below Old Pasadena, with no train station next to it. Drive or get a ride."), ("Any other day", "You only see it from outside.")],
  one="Come on a tour day or a flea market Sunday. Other days there isn't much to do here.",
  shots=[(None, "", "The big rose", "The sign on the front of the stadium. Stand back to fit all of it."), (None, "", "From the field", "On the tour. Turn around and get all the seats."), (None, "", "The 1922 locker room", "Also on the tour."), (None, "", "Flea market finds", "Old signs, jackets and records. Ask the seller first.")],
  acts=[(None, "", "Take the tour", "Locker rooms, the press box and the field. Parts are outside, so bring a hat."), (None, "", "Hunt at the flea market", "Over 2,500 sellers. Bring cash. Not everybody is set up before 9 AM."),
   (None, "", "Walk the loop", "A 3.3-mile path goes around the stadium. It's free."), (None, "", "Eat in Old Pasadena", "A short drive up the hill. " + '<a href="/old-pasadena-guide">See the Old Pasadena guide</a>')],
  see=[("The first locker room", "It's from 1922."), ("The Court of Champions", "The stop for football fans, outside the stadium."), ("The bowl", "The field sits low and the seats go up all around it."), ("The mountains", "The San Gabriels, right behind.")],
  years=[("1922", "The stadium opens in October."), ("1923", "USC beats Penn State in the first Rose Bowl Game played here."), ("1994", "Brazil wins the World Cup here, on penalties."), ("1999", "The US women win their World Cup here, also on penalties."), ("2028", "Both Olympic soccer finals will be here.")],
  end_h="Explore LA with Marlon", end_p=DTLA, btn=FREE, ask="have you been to the flea market? What's worth looking for?",
  desc="Rose Bowl Stadium guide: public tours from about $22, flea market dates and prices, where to park, the photos to take and World Cup history."),

 dict(slug="echo-park-lake-guide", title="Echo Park Lake: Swan Boats, Prices and Photos", h1="Echo Park Lake", sub="Swan boats, lotus flowers and the Downtown skyline.", hero=("echo-park-lake-02", "Echo Park Lake with palm trees and the Downtown skyline", "50% 50%"), knows=True,
  go="Boats and parking", facts=[("Cost", "The park is free."), ("Swan boats", "$13 for adults, $7.50 for 17 and under, for one hour. Up to 5 people in a big one."), ("Book", "Online only, no walk-ups. " + L("https://wheelfunrentals.com/ca/los-angeles/echo-park/", "wheelfunrentals.com")),
   ("Boat hours", "9 AM to 10 PM, and to 11 PM from March 6 to September 6. The last boat leaves an hour before."), ("Bring", "A photo ID. One adult has to sign."), ("Where", "751 Echo Park Ave."), ("Parking", "It's hard. Try Laguna Ave, or the small paid lot at 1149 Echo Park Ave."), ("Time", "1 to 2 hours.")],
  one="A small lake with a big view. The swan boats are as fun as they look.",
  shots=[("echo-park-lake-02", "Echo Park Lake with palm trees and the Downtown skyline", "The skyline", "From the north end, with the water, the palm trees and Downtown behind."), (None, "", "In a swan", "Have a friend shoot you from the path."), (None, "", "The lotus", "In summer. Get low, by the edge."), ("echo-park-lake-03", "The Echo Park Lake fountain and the skyline at sunset", "The fountain at sunset", "Get the water and the sky in one shot."), (None, "", "Swans at night", "They light up after sunset.")],
  acts=[(None, "", "Ride a swan at sunset", "Book the hour when the sun goes down. You get the day and the lights."), (None, "", "Walk around the lake", "It's flat and short. Good with kids or a stroller."), (None, "", "Bring a picnic", "Sit on the grass with the skyline in front of you."), (None, "", "Bring the dog", "Friendly dogs on a leash can ride the boats too.")],
  see=[("The Lady of the Lake", "A statue from the 1930s. Her real name is Our Queen of the Angels."), ("The lotus beds", "The Lotus Festival is here every July."), ("The birds", "Ducks, geese and turtles live here all year."), ("Chinatown", "Jack Nicholson rows on this lake in the movie.")],
  years=[("1868", "It starts as a reservoir, for drinking water."), ("1890s", "The city turns it into a park."), ("1914", "Charlie Chaplin films here."), ("2013", "It reopens after a $45 million cleanup, with new lotus.")],
  end_h="Explore LA with Marlon", end_p="Downtown is the skyline behind the lake. " + DTLA, btn=FREE, ask="you've been here with guests: where do you stand for the photo?",
  desc="Echo Park Lake guide: swan boat prices and hours, how to book, where to park, the best skyline photo spots and when to see the lotus flowers."),

 dict(slug="dodger-stadium-guide", title="Dodger Stadium: Tours, Parking and Game Day Tips", h1="Dodger Stadium", sub="Take a tour or see a game. Here's how to do both.", hero=None,
  go="Before you go", facts=[("Tour", "About $42 for adults, 75 minutes. Check the price at " + L("https://www.dodgerstadiumtours.com/", "dodgerstadiumtours.com") + "."), ("Tour hours", "10 AM to 3 PM. On most game days, until 1 PM."), ("In Spanish", "Saturdays."),
   ("Tour parking", "Lot P. Go in by the Sunset Gate (Gate A), then check in at the Top of the Park store."), ("Game parking", "$40 if you pay ahead, $45 at the gate. No cash."), ("No car", "On game days a free bus leaves from Union Station, starting 2.5 hours before."),
   ("Bags", "Backpacks can't go in. A clear bag up to 12 x 12 x 6 inches can."), ("Season", "Games run from spring to fall.")],
  one="On a tour you get the field and the dugout. At a game you get the noise.",
  pick=("Tour or game?", "Tour or game?", [("Stadium tour", "About $42 · 75 minutes", "The field, the dugout, the press box and the trophies. Pick this one if you're here in winter."),
   ("Pregame tour", "Game days · 45 minutes", "Get in early and watch batting practice."),
   ("A game", "The price changes with the team and the day", "Gates open about 2 hours before. Come early, traffic is real.")]),
  shots=[(None, "", "The whole park", "From the top deck: the field, the palm trees and the mountains."), (None, "", "Downtown", "From the top of the park, on the other side."), (None, "", "In the dugout", "On the tour. Sit on the bench."), (None, "", "The statues", "Jackie Robinson and Sandy Koufax, in Centerfield Plaza.")],
  acts=[(None, "", "Take the free bus", "You skip paying for stadium parking."), (None, "", "Bring your own food", "It's allowed, in a clear bag. No glass and no coolers."), (None, "", "Get a Dodger Dog", "It's the classic. There's also a potato full of carne asada."), (None, "", "Get there for sunset", "At a night game, the sky goes pink behind the hills.")],
  see=[("The trophies", "World Series trophies and Gold Gloves, on the tour."), ("The press box", "Named for Vin Scully, the voice of the team."), ("The 1962 lockers", "In the Club Level museum."), ("The bobbleheads", "A whole display, at section 51.")],
  years=[("1958", "The Dodgers come from Brooklyn. They play their first four seasons at the Coliseum."), ("1962", "The stadium opens on April 10, on land where Mexican American families used to live."), ("1963", "They win the World Series here."), ("2028", "Olympic baseball will be here.")],
  end_h="Explore LA with Marlon", end_p="Downtown is just down the hill. " + DTLA, btn=FREE, ask="do guests ask you about games? What do you tell them about getting there?",
  desc="Dodger Stadium guide: tour prices and hours, tours in Spanish, game parking, the free bus from Union Station, bag rules and photo spots."),

 dict(slug="boyle-heights-mariachi-plaza-guide", title="Boyle Heights and Mariachi Plaza: What to Do", h1="Boyle Heights and Mariachi Plaza", sub="Mariachis, murals and some of the best Mexican food in LA.", hero=None, knows=True,
  go="Before you go", facts=[("Cost", "Free."), ("Start", "Mariachi Plaza, 1817 E 1st St."), ("Metro", "Mariachi Plaza station (E Line). It comes up right in the plaza."), ("Parking", "Meters and side streets. Read the signs."), ("Best time", "Late in the week, when more parties need a band."),
   ("Hire them", "Agree on the price and the number of songs first."), ("Time", "2 hours, with tacos.")],
  one="Mariachis in suits, waiting to play for parties. Come and listen.",
  shots=[(None, "", "The kiosk", "The stone bandstand in the middle. It came from Jalisco."), (None, "", "A mariachi", "Ask first. If they play for you, tip them."), (None, "", "The station roof", "Glass diamonds in a big canopy. Look up when you come out."), (None, "", "The murals", "They're all around the plaza and along 1st St.")],
  acts=[(None, "", "Ask for a song", "Pay for it, and pick one you can sing."), (None, "", "Eat tacos at Guisados", "2100 E Cesar E Chavez Ave. Stews on handmade tortillas, since 2010."), (None, "", "Try the shrimp tacos", "Mariscos Jalisco, the truck at 3040 E Olympic Blvd. You'll need a car."),
   (None, "", "Walk 1st Street", "Espacio 1839 for books and shirts. Libros Schmibros, in the plaza, lends books.")],
  see=[("Lucha Reyes", "Her statue is behind the kiosk. They call her the mother of ranchera music."), ("The iron benches", "A gift from Jalisco."), ("El Mercado", "Three floors at 3425 E 1st St, open since 1968."), ("Candelas Guitars", "They've made guitars since 1928, and here since 1947."), ("Santa Cecilia", "In November the mariachis march for their patron saint.")],
  years=[("1930s", "Musicians start to meet on this corner to find work."), ("1950s", "Mariachis rent cheap rooms nearby and bring their friends."), ("1998", "The state of Jalisco sends the stone kiosk."), ("2009", "The Metro station opens.")],
  end_h="Explore LA with Marlon", end_p="Boyle Heights is just across the river from Downtown. " + DTLA, btn=FREE, ask="where do you eat in Boyle Heights, and what day do you see the most mariachis?",
  desc="Boyle Heights and Mariachi Plaza guide: how to get there by Metro, how to ask for a song, where to eat tacos, the photos to take and what to see."),

 dict(slug="watts-towers-guide", title="Watts Towers: Tours, Tickets, Hours and Photos", h1="Watts Towers", sub="One man built them by hand. It took him 33 years.", hero=None,
  go="Tickets, hours and getting there", facts=[("Tour", "$12. Ages 62 and up and college students $6. Kids are free."), ("Pay", "Cash or check only."), ("Days", "Thursday, Friday and Saturday."), ("Times", "11 AM, 11:30, noon, 2 PM, 2:30 and 3 PM. About 30 minutes, 20 people at most."),
   ("Book", "You can't. First come, first served at the Arts Center office."), ("Rain", "No tours. Call (213) 847-4646 first."), ("Where", "1727 E 107th St."), ("Parking", "Free, at 10624 Graham Ave."), ("Metro", "103rd St/Watts Towers station (A Line), then a short walk."), ("Good to know", "The campus is being renovated until spring 2028. Call before you come.")],
  one="Nothing else in LA looks like this. You need the tour to go inside the gate.",
  shots=[(None, "", "The whole thing", "From outside the fence. Step back, the tallest is almost 100 feet."), (None, "", "Straight up", "Inside, on the tour. Stand under a tower."), (None, "", "The little pieces", "Get close: bottles, plates, tiles and shells."), (None, "", "Against the sky", "Late in the day the towers turn into black lines.")],
  acts=[(None, "", "Take the tour", "It's the only way in, and you hear the whole story."), (None, "", "Get there at 11", "Tours are small and nobody can reserve."), (None, "", "See the Arts Center", "Art by the community, next to the towers. Wednesday to Saturday, 10 AM to 4 PM."), (None, "", "Come in September", "Free jazz and drum festivals, on one weekend.")],
  see=[("The bottles", "Green, blue and brown glass, pressed into the cement."), ("The shells", "He used thousands of small things that other people threw away."), ("The walls", "They're covered too. Walk around the outside."), ("17 pieces", "Towers, walls and sculptures, all connected.")],
  years=[("1921", "Simon Rodia, an immigrant from Italy, starts building in his yard."), ("1954", "He finishes. The next year he gives the place to a neighbor and moves away."), ("1959", "The city says it isn't safe. They pull on it with 10,000 pounds of force and it holds."), ("1990", "It becomes a National Historic Landmark.")],
  end_h="Explore LA with Marlon", end_p=DTLA, btn=FREE, ask="have you been? What do you tell guests who want to go?",
  desc="Watts Towers guide: $12 tours, days and times, free parking, how to get there by Metro, the photos to take and the story of Simon Rodia."),
]
