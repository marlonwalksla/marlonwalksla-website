"""First drafts (English) of 5 beach guides, for Marlon to edit. Dec 28, 2026. Same keys as place_words_more.py, plus title (search title).

Nothing here claims to be Marlon's visit or opinion.
Read Dec 28, 2026 (UTC). Official: downtownsm.com (Promenade, parking), santamonica.gov (Palisades Park hours), culture.lacity.gov (Wednesday market), abbotkinneyblvd.com (parking, buses,
First Friday hours), roundhouseaquarium.org (hours, donation), ohp.parks.ca.gov (Manhattan Beach pier), hermosabeach.gov (pier hours, rules, meters), beaches.lacounty.gov (history, Freeth statue),
Beach Cities Transit October 2026 brochure (Line 109), queenmary.com (prices, exhibits), aquariumofpacific.org (prices, hours), longbeach.gov memo of Dec 15, 2026 (garage prices from Jan 1, 2027),
visitlongbeach.com (Passport bus), ridelbt.com (water taxi season).
Other: laconservancy.org (Palisades Park), wikipedia.org (Promenade, both South Bay piers, Lighthouse Cafe, Queen Mary), downtown Manhattan Beach business site (parking prices, copy from October 2026),
classicexperiences.com (Hermosa pier length, missing plaques), funplayworld.com and Yelp (Camera Obscura closed), soldbyaria.com (Abbot Kinney meter plan).
NOT checked, recheck before go-live:
- Queen Mary parking price for day visitors, and Redondo Beach pier parking price: no official page we could read. The guides send people to the signs or the ship's site.
- Queen Mary hours: the price page sells General Admission for 10 AM to 6 PM; its FAQ says most exhibits run 10 AM to 8 PM.
- Whether the Camera Obscura is open again (the city page blocked our tool).
- Saturday market hours; opening hours of the Manhattan Beach and Redondo piers; photo rules on the Queen Mary.
- Abbot Kinney meters: the city was still deciding in the fall of 2026. First Friday in January 2027 falls on New Year's Day.
- Photo tips about angles and light, and the short walks between neighbors, are suggestions nobody has tested on site.
Photos in hand: only the Promenade at night and the sunset from Palisades Park. Everything else is missing.
"""
from place_words_drafts import BEACH, FREE, L


def G(slug, text):
    return f'<a href="/{slug}">{text}</a>'


BUS = "Beach Cities Transit Line 109, $1. It runs from the LAX/Metro Transit Center, every 40 to 60 minutes."

M = [
 dict(slug="third-street-promenade-palisades-park-guide", title="Third Street Promenade and Palisades Park Guide", h1="Third Street Promenade and Palisades Park", sub="Shops and street performers, then sunset on the cliff.", hero=None, knows=True,
  go="Parking and getting there", facts=[("Cost", "Free, both of them."), ("Promenade", "3rd Street, from Broadway to Wilshire. Three blocks, no cars."), ("Park", "Along Ocean Ave. Open 5 AM to midnight."),
   ("Parking", "City Structures 1 to 8. The first 90 minutes are free. The most you pay is $20 on weekdays, $25 on weekends."), ("All day?", "Park on the upper levels. The first two are 3 hours only."),
   ("Metro", "Downtown Santa Monica station (E Line)."), ("Market", "Farmers market on Arizona Ave, Wednesdays 8 AM to 1 PM. Saturdays too."), ("Time", "2 hours, with sunset.")],
  one="Three blocks for walking, and a long green park above the ocean. You can do both in one afternoon.",
  shots=[("santa-monica-05", "Third Street Promenade at night with rainbow lights", "The lights", "Come back after dark, when the street lights up."), (None, "", "The dinosaurs", "Fountains covered in plants. Get the water coming out of the mouth."),
   ("santa-monica-07", "Sunset over the coast from Palisades Park", "Sunset on the cliff", "Get there 30 minutes early and find a spot by the fence."), (None, "", "The pier from above", "From the south end of the park, with the Ferris wheel."),
   (None, "", "The palm trees", "Stand on the path and shoot down the row."), (None, "", "A street performer", "Ask first, and leave a tip.")],
  acts=[(None, "", "Stop for the music", "People play and dance in the middle of the street. Andy Grammer started here."), (None, "", "Eat at the farmers market", "Wednesday or Saturday morning. Buy fruit and take it to the park."),
   (None, "", "Walk the cliff", "The park runs for fourteen blocks. Go as far as you like."), (None, "", "Go down to the pier", "It starts at the south end of the park. " + G("santa-monica-pier-guide", "See the pier guide") + ".")],
  see=[("The dinosaurs", "Six of them, along the Promenade."), ("Saint Monica", "The white statue in the park, where Wilshire ends. She gave the city its name."), ("The rose garden", "Inside the park."),
   ("The Camera Obscura", "An old dark room that shows the street outside, with no electricity. The last we read, the viewer is closed to visitors.")],
  years=[("Late 1800s", "Senator John P. Jones and Arcadia Bandini de Baker give land for the park."), ("1910s", "Race cars fly down Ocean Ave. One turn is called Dead Man's Curve."), ("1934", "The statue of Saint Monica goes up."),
   ("1965", "The city closes 3rd Street to cars."), ("1989", "It reopens as the Third Street Promenade.")],
  end_h="Explore it with Marlon", end_p="The Promenade, the park, the pier, the beach path and sunset in Venice, all on foot.", btn=BEACH, ask="where do you stop on the Promenade, and where do you watch the sunset from?",
  desc="Third Street Promenade and Palisades Park in Santa Monica: free parking for 90 minutes, the farmers market, photo spots and sunset on the cliff."),

 dict(slug="abbot-kinney-guide", title="Abbot Kinney Blvd Guide: Parking, Shops and Photos", h1="Abbot Kinney", sub="Venice's main street for shops, food and coffee.", hero=None, knows=True,
  go="Parking and getting there", facts=[("Cost", "Free to walk around."), ("Where", "Abbot Kinney Blvd in Venice, from Main St to Venice Blvd. About a mile."), ("Street parking", "Some free, some with meters. Usually 2 hours. The city wants to add more meters, so read the sign."),
   ("Lots", "City lots with meters, between Abbot Kinney and Electric Ave."), ("Bus", "From Santa Monica, Big Blue Bus 1."), ("First Friday", "Food trucks on the first Friday of the month, 5 to 9:30 PM. Check the date at " + L("https://www.abbotkinneyblvd.com/", "abbotkinneyblvd.com") + "."),
   ("Restrooms", "On First Fridays, at California Ave and at Palms Blvd."), ("Time", "1 to 2 hours.")],
  one="One long street to walk, eat and look in the windows, a few blocks from the beach.",
  shots=[(None, "", "The street sign", "The name of the man who built Venice."), (None, "", "The walls", "Look for murals on the side streets too."), (None, "", "A shop front", "Stand across the street, so you get the whole front."), (None, "", "First Friday", "The food trucks at night, with their lights on.")],
  acts=[(None, "", "Walk it end to end", "Up one side and back down the other."), (None, "", "Have lunch", "Gjelina, at number 1429, is one of the best-known places here."), (None, "", "Get a coffee", "Blue Bottle is at number 1103."),
   (None, "", "Keep going to the canals", G("venice-canals-guide", "The Venice Canals") + " are on the other side of Venice Blvd, toward the beach.")],
  see=[("The small shops", "Clothes, design and art, many in low old buildings."), ("The side streets", "Venice houses and gardens, one block away."), ("The food trucks", "First Fridays only. The tables at the restaurants are for their own guests.")],
  years=[("1905", "Abbot Kinney opens Venice of America, his beach town with canals. The street has his name now."), ("1929", "Most of his canals are paved over."), ("Today", "A mile of shops, food and art.")],
  end_h="Explore Venice with Marlon", end_p="Walk from Santa Monica to Venice and end at sunset.", btn=BEACH, ask="where do you send guests to eat or get coffee on this street?",
  desc="Abbot Kinney Blvd in Venice: where to park, First Friday food trucks, the bus from Santa Monica, photos to take and how to walk to the canals."),

 dict(slug="manhattan-beach-guide", title="Manhattan Beach Guide: Pier, Parking and Photos", h1="Manhattan Beach", sub="A long pier, volleyball nets and a free aquarium.", hero=None,
  go="Parking and getting there", facts=[("Cost", "The beach and the pier are free."), ("Go to", "The end of Manhattan Beach Blvd. The pier is right there."), ("Parking", "$3.50 an hour in the lots by the pier, up to 5 hours. $2.50 in town, mostly 2 hours."),
   ("Meters", "8 AM to 9 PM in town. By the pier, all day and all night."), ("Bus", BUS), ("Aquarium", "October to March: 2 to 5 PM on weekdays, 10 AM to 5 PM on weekends. April to September, until 7 PM."), ("Time", "2 to 3 hours.")],
  one="A classic beach town, close to the airport.",
  shots=[(None, "", "The pier", "From the sand, with the little round building at the end."), (None, "", "Under the pier", "Line up the columns so they frame the ocean. Watch the waves."), (None, "", "The town from the pier", "Walk out and turn around."), (None, "", "Volleyball", "The nets on the sand, late in the day.")],
  acts=[(None, "", "Walk to the end of the pier", "928 feet over the water."), (None, "", "Touch a sea star", "The Roundhouse Aquarium, at the end of the pier. Free, and they suggest $5 a person."), (None, "", "Walk The Strand", "The path by the beach houses. Hermosa Beach is the next town south."), (None, "", "Watch the surfers", "The pier is a good place to look down at them.")],
  see=[("The Roundhouse", "Sharks, an octopus and moon jellies, in a small building over the ocean."), ("The volleyball plaques", "On the pier, with the winners of the Manhattan Beach Open."), ("Point Break", "Keanu Reeves buys his surfboard here in the movie.")],
  years=[("1902", "A coin toss decides the name: Manhattan."), ("1920", "The concrete pier opens. It's the oldest one of its kind left in Southern California."), ("1920s", "Sand from this beach is shipped to Waikiki, in Hawaii."), ("1995", "The pier becomes a state landmark.")],
  end_h="Explore the beach with Marlon", end_p="Marlon's beach walk goes from Santa Monica to Venice and ends at sunset.", btn=BEACH, ask="do guests ask you about Manhattan Beach, or only Santa Monica and Venice?",
  desc="Manhattan Beach near LAX: parking prices by the pier, the free Roundhouse Aquarium, the $1 bus, the best photo spots and what to do in town."),

 dict(slug="hermosa-redondo-beach-guide", title="Hermosa Beach and Redondo Beach Guide", h1="Hermosa and Redondo Beach", sub="Two piers, live jazz and a path along the sand.", hero=None,
  go="Before you go", facts=[("Cost", "Both piers are free."), ("Hermosa pier", "Open 6 AM to 10 PM, at the end of Pier Ave."), ("Hermosa parking", "Meters $2 an hour, $2.50 after 8 PM. Mostly 2 or 3 hours downtown."), ("Redondo parking", "There's a parking structure at the pier. Check the price on the sign."),
   ("Bus", BUS + " It stops at both piers."), ("Bikes", "8 miles an hour on the Hermosa Strand. Walk your bike when the lights flash, and on the pier."), ("Rules", "No alcohol and no smoking on Hermosa's beach or pier. No dogs on either pier."), ("Time", "Half a day for both.")],
  one="Hermosa is surf, volleyball and bars. Redondo is a big pier with seafood and boats next door.",
  shots=[(None, "", "Hermosa from the pier", "Walk out, turn around and get the whole beach."), (None, "", "Pier Plaza", "The palm trees with the pier behind them."), (None, "", "The Lighthouse", "The front of the jazz club, at night."), (None, "", "The Redondo horseshoe", "The pier curves back on itself. Shoot from one side to the other."), (None, "", "The boats", "King Harbor, next to the Redondo pier.")],
  acts=[(None, "", "Hear live music", "The Lighthouse Cafe, 30 Pier Ave in Hermosa. Check who's playing first."), (None, "", "Ride The Strand", "Rent a bike and follow the beach."), (None, "", "Eat on the Redondo pier", "It's full of restaurants and shops."), (None, "", "Watch people fish", "The Redondo pier is a favorite spot for it.")],
  see=[("The Lighthouse Cafe", "It's in La La Land. Miles Davis and Chet Baker played here in 1953."), ("The surfer plaques", "On the Hermosa pier. Some are missing, and the city took others down to keep them safe."),
   ("George Freeth", "His statue is at the Redondo pier. He came from Hawaii, showed California how to surf and became the area's first lifeguard.")],
  years=[("1904", "Hermosa builds its first pier, out of wood. The waves take part of it."), ("1907", "George Freeth is hired to surf in Redondo, so people come and see it."), ("1949", "Sunday jazz starts at the Lighthouse."), ("1988", "Storms, then a fire, destroy the Redondo pier."), ("1995", "The new one opens, in concrete.")],
  end_h="Explore the beach with Marlon", end_p="Marlon's beach walk goes from Santa Monica to Venice and ends at sunset.", btn=BEACH, ask="have you been to the Lighthouse or the Redondo pier, and would you send guests there?",
  desc="Hermosa Beach and Redondo Beach: pier hours, parking, the $1 bus from LAX, the jazz club from La La Land, photo spots and rules for bikes."),

 dict(slug="long-beach-queen-mary-guide", title="Long Beach and Queen Mary Guide: Tickets and Tips", h1="Long Beach and the Queen Mary", sub="A giant old ship, an aquarium and a walk by the water.", hero=None,
  go="Tickets, parking and getting there", facts=[("Queen Mary", "$45, or $40 for kids, 10 AM to 6 PM. It includes a short tour while there's space."), ("Cheaper", "$15 from 6:30 to 10 AM or from 6 to 10 PM. Fewer exhibits, but the bars and restaurants are open to you."),
   ("Aquarium", "$49.95, or $34.95 for ages 3 to 11. Every day, 9 AM to 6 PM. Closed December 25."), ("Book ahead", "The aquarium needs a reservation on weekends and holidays."), ("Metro", "Downtown Long Beach station (A Line), straight from Downtown LA."),
   ("Free bus", "The Passport goes to the Queen Mary Friday to Sunday, 10 AM to 8 PM. Other days, a city bus is $1.25."), ("Parking", "Aquarium garage: from $4, up to $17 a day, or $9 with an aquarium ticket. For the ship, check " + L("https://www.queenmary.com/", "queenmary.com") + "."), ("Time", "Half a day. A full day with the aquarium.")],
  one="You can walk around, eat and even sleep on a real ocean liner from 1936.",
  shots=[(None, "", "The whole ship", "From across the water, by Shoreline Village."), (None, "", "The red funnels", "On the top deck, looking up."), (None, "", "The bow", "Stand at the front, with the Long Beach skyline behind you."), (None, "", "The old bar", "The Observation Bar, from the 1930s."), (None, "", "The harbor at sunset", "From the deck, looking at the city.")],
  acts=[(None, "", "Go down to the engine room", "Then find the propeller, still under water."), (None, "", "Take a ghost tour", "$75, evenings, ages 13 and up."), (None, "", "Have a drink on board", "The $15 evening ticket gets you to the bars."), (None, "", "See the aquarium", "Sharks, jellies you can touch and a room full of birds."), (None, "", "Walk by the water", "Shoreline Village has food and boats.")],
  see=[("The bridge", "Where the captain stood."), ("The size", "1,019 feet long. That's more than three football fields."), ("The Art Deco", "Wood, metal and glass from the 1930s, all over the ship."), ("The water taxi", "The AquaLink crosses the harbor in season. It comes back in 2027.")],
  years=[("1936", "The Queen Mary makes her first trip across the Atlantic."), ("1940s", "Painted grey for the war, she's called the Grey Ghost. In 1943 she carries 16,683 people at once, still the record."), ("1967", "She sails to Long Beach and stays."), ("1971", "She opens to visitors.")],
  end_h="Explore LA with Marlon", end_p="Take the A Line back and explore Downtown LA on foot with Marlon. It's free to join.", btn=FREE, ask="do guests ask you about Long Beach, and what do you tell them?",
  desc="Long Beach and the Queen Mary from LA: ticket prices, the $15 evening entry, the A Line, the free bus, the aquarium and the photos to take."),
]
