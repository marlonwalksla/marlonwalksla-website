"""First drafts (English) of six guides to big attractions Marlon doesn't know as a tourist (asked for Dec 27, 2026).

Marlon edits the words in the same document as the 11 place drafts; edits come back here. Built by tools/build_place_drafts.py.
Nothing here claims to be Marlon's visit or opinion. Disney and Universal by name in text only: no characters, no logos.
Facts read Dec 28, 2026 (UTC) on: disneyland.disney.go.com (tickets, parking, Lightning Lane, bus, picture spots, park rules), wbstudiotour.com,
paramountstudiotour.com, sonypicturesstudiostours.com, bigbustours.com, starlinetours.com, academymuseum.org, lacma.org, nhm.org, petersen.org,
lucasmuseum.org, getty.edu (Villa), beverlyhills.org (Greystone), lovebeverlyhills.com (Witch's House), codelibrary.amlegal.com (loudspeaker rule).
Universal's own pages don't show their text to our tools: its prices come from two guides that read them in Nov and Dec 2026
(classicexperiences.com, themeparknetwork.com) and the Studio Tour from blog.discoveruniversal.com. CHECK AGAIN before go-live.
Endeavour: laist.com. "Hidden behind gates and hedges": Tripadvisor reviews of an open-air van tour. Slippers, shark and Oscar gallery: carlyforniadreaming.com (updated Dec 16, 2026).
Optional keys: pick = (heading, jump label, [(name, small line, text)]), shows a comparison and takes the "Things to do" jump button;
end_h = heading of the last section. A photo with file None and a tip shows a red box and keeps the tip.
"""
from place_words_drafts import DATE, FREE, L

PARK_END = "Doing the park one day? Spend another one on foot, exploring Downtown LA with Marlon."

A = [
 dict(slug="universal-studios-hollywood-guide", h1="Universal Studios Hollywood", sub="Tickets, parking, the Studio Tour and what to do first.", hero=None,
  go="Tickets, parking and getting there", facts=[
   ("Tickets", "From about $100 for one day. The price changes with the date. Buy on " + L("https://www.universalstudioshollywood.com/", "Universal's site") + "."),
   ("Kids", "2 and under get in free. Ages 3 to 9 pay a little less."),
   ("Skip lines", "Universal Express, from about $190 with your ticket. It doesn't cover the new Fast & Furious coaster."),
   ("Metro", "Universal City/Studio City station (B Line), 27 minutes from Union Station. A free shuttle goes up to the park."),
   ("Parking", "$40 before 5 PM, $10 after."), ("Hours", "They change by day. Check the park's calendar."), ("Time", "All day.")],
  one="A theme park and a working movie studio in one place. The Studio Tour comes with your ticket.",
  shots=[(None, "", "The big globe", "At the entrance. Go before the park opens, or after dark."), (None, "", "From the tram", "On the Studio Tour. Sit on the edge of the row."),
   (None, "", "The valley below", "From the top of the Starway, the long escalators."), (None, "", "CityWalk at night", "The neon, on your way out. You don't need a park ticket.")],
  acts=[(None, "", "Take the Studio Tour", "About 60 minutes on a tram, through real movie sets. Check the app for the last one. Some tours are in Spanish."),
   (None, "", "Go down early", "The park has two levels. Super Nintendo World and Jurassic World are on the lower one."), (None, "", "Check heights first", "Most big rides start at 40 to 48 inches. The new coaster starts at 51."),
   (None, "", "End at CityWalk", "Food, shops and a movie theater, right outside the gate.")],
  see=[("The Bates Motel", "The house from Psycho, on the Studio Tour."), ("Courthouse Square", "The town from Back to the Future, also on the tour."), ("The plane crash", "The set from War of the Worlds. A whole plane, in pieces."),
   ("The Wizarding World", "The village and the castle from Harry Potter, on the upper level."), ("Hollywood Drift", "The Fast & Furious coaster. It opened September 16, 2026.")],
  years=[("1915", "Universal lets people in to watch movies being made. It costs 25 cents."), ("1964", "The tram tour starts."), ("1976", "The shark from Jaws joins the tour."), ("2026", "The Fast & Furious coaster opens.")],
  end_h="Explore LA with Marlon", end_p=PARK_END, btn=FREE, ask="what do guests tell you after a day here?",
  desc="Universal Studios Hollywood: ticket prices, $40 parking, how to get there by Metro, what is on the Studio Tour and what to do first."),

 dict(slug="disneyland-guide", h1="Disneyland", sub="Tickets, parking, how to get there from LA and where to take photos.", hero=None,
  go="Tickets, parking and getting there", facts=[
   ("Where", "Anaheim, about 30 miles from Downtown LA. It's not in Los Angeles."),
   ("Tickets", "$104 to $224 for one day in one park. The price changes with the date. Two days cost $335. Buy at " + L("https://disneyland.disney.go.com/admission/tickets/", "disneyland.com") + "."),
   ("Kids", "2 and under get in free. Ages 3 to 9 pay a little less."), ("Reserve", "Ages 3 and up need a ticket and a park reservation for the same day."),
   ("Skip lines", "Lightning Lane Multi Pass, from $35 a person per day."), ("Parking", "$40 a car. It opens an hour before the first park."),
   ("No car", "Metro bus 460 runs from Downtown LA. Or take a train to Anaheim (ARTIC), then a local bus."), ("Time", "All day. Two days if you want both parks.")],
  one="Two parks, side by side. Pick one if you only have a day.",
  pick=("Which park?", "Which park?", [("Disneyland Park", "Opened in 1955 · 9 lands", "The original, with the castle. Pick this one if it's your first time."),
   ("Disney California Adventure", "Opened in 2001 · 8 lands", "Cars Land, Pixar Pier and Avengers Campus. Pick this one if you've done the first."),
   ("Both in one day", "Park Hopper ticket", "You can walk from one to the other. It costs more, and it's a lot for one day.")]),
  shots=[(None, "", "The castle", "From Central Plaza, by the statue. Go when the park opens."), (None, "", "Main Street", "Look back at it from the castle."),
   (None, "", "The big wheel", "In California Adventure, from across the water."), (None, "", "Cars Land at sunset", "Stay for the neon. It comes on at dusk.")],
  acts=[(None, "", "Get there before it opens", "The parking lots open an hour early. The first hour has the shortest lines."), (None, "", "Order food on your phone", "You skip the line at the counter."),
   (None, "", "Ask for Single Rider", "Some rides have a faster line if your group is okay sitting apart."), (None, "", "Leave these at home", "Selfie sticks, big tripods and glass. Costumes are only for kids 13 and under.")],
  see=[("Galaxy's Edge", "The Star Wars land, in Disneyland Park."), ("New Orleans Square", "Home of the Haunted Mansion."), ("Cars Land", "The desert town from Cars, in California Adventure."), ("Downtown Disney", "Shops and food outside the parks. You don't need a ticket.")],
  years=[("1954", "Work starts on 160 acres of orange groves."), ("1955", "Disneyland opens on July 17. Thousands get in with fake invitations."), ("2001", "California Adventure opens next door."), ("2019", "The Star Wars land opens.")],
  end_h="Explore LA with Marlon", end_p=PARK_END, btn=FREE, ask="do guests ask you whether to pick Disneyland or Universal? What do you tell them?",
  desc="Disneyland from Los Angeles: ticket prices, $40 parking, how to get there without a car, which park to pick and where to take photos."),

 dict(slug="hollywood-studio-tours-guide", h1="Hollywood Studio Tours", sub="Warner Bros, Paramount, Sony or Universal. Which one is for you?", hero=None,
  go="Before you book", facts=[("Cost", "$55 to $79 for the regular tours."), ("Time", "2 to 3 hours."), ("Weekends", "Warner Bros and Paramount. Sony runs Monday to Friday only."),
   ("Kids", "Warner Bros takes ages 5 and up, Paramount over 10, Sony 12 and up."), ("Bring", "A photo ID if you're 18 or older. Your passport works."), ("Photos", "Only where the guide says so. No video."), ("Stars?", "You might see one. Nobody can promise it.")],
  one="These are real studios at work, so the route changes every day.",
  pick=("Pick your studio", "Pick your studio", [
   ("Warner Bros", "$79, or $68 ages 5 to 10 · about 3 hours · Burbank", "For fans of Friends, Harry Potter and DC. About an hour with a guide, then two on your own. Tours start from 8:30 AM to 3:30 PM. Parking $30. " + L("https://www.wbstudiotour.com/", "wbstudiotour.com")),
   ("Paramount", "$71 · 2 hours · Hollywood", "For old Hollywood. You ride a cart past the famous gate, the New York street and the prop warehouse. Parking $20. " + L("https://www.paramountstudiotour.com/", "paramountstudiotour.com")),
   ("Sony", "$55 · 2 hours · Culver City", "For game show fans. A walking tour of the stages of The Wizard of Oz, Jeopardy! and Wheel of Fortune. Parking is free. " + L("https://www.sonypicturesstudiostours.com/", "sonypicturesstudiostours.com")),
   ("Universal", "With a park ticket · 60 minutes · Universal City", "For families who also want rides. A tram through the sets, with a few scares. " + '<a href="/universal-studios-hollywood-guide">See the Universal guide</a>')]),
  shots=[(None, "", "The Friends couch", "At Warner Bros, in Stage 48."), (None, "", "The Paramount gate", "You can see it from Melrose Ave too."), (None, "", "A New York street", "Warner Bros and Paramount both have one. Ask your guide to stop."),],
  acts=[(None, "", "Book ahead", "Sony only takes reservations. The others can sell out."), (None, "", "Get there 30 minutes early", "There's a security check at the door."), (None, "", "Tell your guide what you watch", "They pick stops along the way."),
   (None, "", "See a taping", "Some shows give away free audience tickets. It's a different way to get in.")],
  see=[("The water tower", "The famous one is at Warner Bros. You can see it from the street."), ("The prop house", "Rooms full of lamps, phones and chairs you've seen on screen."), ("The sound stages", "Huge empty boxes. Each one has a list of what was filmed inside."), ("The rainbow", "On the Sony lot, for The Wizard of Oz.")],
  years=[("1915", "Two studios open: Universal, and the lot in Culver City that Sony has now."), ("1926", "Paramount buys its lot on Melrose. It's still there."), ("1964", "Universal starts its tram tour."), ("1973", "Warner Bros opens its lot to the public. Tickets are $3.")],
  end_h="Explore Hollywood with Marlon", end_p="Marlon can take you to the Walk of Fame, the Chinese Theatre and the Hollywood Sign on a private tour.", btn=("See the Sunset Hike", "/hollywood-sign-sunset-hike"),
  ask="which studio do guests ask you about the most?",
  desc="Compare the studio tours in Los Angeles: Warner Bros, Paramount, Sony and Universal. Prices, length, minimum ages, parking and which one to pick."),

 dict(slug="celebrity-homes-tour-guide", h1="Celebrity Homes and Tour Buses", sub="What you really see, what it costs and what you can do for free.", hero=("rodeo4", "A sports car and palm trees on Rodeo Drive at night", "50% 60%"),
  go="Before you buy a ticket", facts=[("Cost", "About $25 to $65."), ("Time", "About 2 hours. Traffic can make it longer."), ("Start", "Most leave from Hollywood Blvd, near the Chinese Theatre."), ("Will I see a star?", "Probably not."),
   ("Will I see the house?", "Sometimes. Many are behind gates and hedges."), ("Sound", "Open-top buses can't use loudspeakers in LA, so you get headphones."), ("Spanish", "StarLine has a separate tour in Spanish. Ask before you pay.")],
  one="You go for the stories and the ride. A lot of the houses are behind gates.",
  pick=("Pick your ride", "Pick your ride", [
   ("Celebrity homes van", "Big Bus · from $39, or $29 ages 3 to 12 · about 2 hours", "An open-top minibus with a guide. Leaves 6763 Hollywood Blvd at 11 AM, 1:30 PM and 4 PM. " + L("https://www.bigbustours.com/en/los-angeles/celebrity-homes-tour", "bigbustours.com")),
   ("The original", "StarLine · about 2 hours", "They've done it since 1935. Leaves from in front of the Dolby Theatre. " + L("https://starlinetours.com/en/celebrity-homes-tour-from-hollywood", "starlinetours.com")),
   ("TMZ tour", "From $49, or $39 ages 3 to 12 · 2 hours", "Less about houses, more about gossip and where it happened. " + L("https://www.bigbustours.com/en/los-angeles/tmz-celebrity-tour", "Tickets")),
   ("Hop-on hop-off bus", "Big Bus · from about $50 a day", "Not a homes tour. A loop around Hollywood, plus a bus to Santa Monica. The beach bus only runs 5 or 6 times a day.")]),
  shots=[("beverly-hills-02", "The Beverly Hills sign reflected in the pond at night", "The Beverly Hills sign", "Get low by the pond and catch the reflection."), ("rodeo0", "The corner of Rodeo Drive lit up at night", "Rodeo Drive", "From across the street, at night."),
   (None, "", "The Witch's House", "From the sidewalk at 516 N Walden Dr. People live there, so stay out of the yard."), (None, "", "Greystone Mansion", "The terraces, with the city behind.")],
  acts=[(None, "", "Walk into a real mansion's garden", "Greystone, 905 Loma Vista Dr. Free entry and free parking, 10 AM to 5 PM in winter and 6 PM the rest of the year. You've seen it in a lot of movies."),
   (None, "", "Drive the hills yourself", "Sunset Blvd, then up to Mulholland Drive for the view."), (None, "", "Skip the star maps", "They often don't match each other, and many are out of date."), (None, "", "Check who you're buying from", "Lots of people sell tours on Hollywood Blvd. Read the reviews and the length first.")],
  see=[("The Sunset Strip", "Clubs, billboards and rock history."), ("The Beverly Hills Hotel", "The pink one. Open since 1912."), ("Mulholland Drive", "The road along the top, with the city on one side and the valley on the other."), ("The palm streets", "The flat part of Beverly Hills, just north of Santa Monica Blvd.")],
  years=[("1919", "Mary Pickford and Douglas Fairbanks build Pickfair in Beverly Hills. Other stars follow."), ("1924", "There is already a map with the homes of 65 stars."), ("1935", "The first movie stars' homes tour starts, with three limousines."), ("2018", "LA bans loudspeakers on open-top tour buses. The neighbors had enough.")],
  end_h="Explore Beverly Hills with Marlon", end_p="The Beverly Hills sign, Rodeo Drive, then Urban Light or The Grove. Marlon picks you up.", btn=DATE,
  ask="would you add any stars' homes to a private tour, or keep it to the sign and Rodeo Drive?",
  desc="Celebrity homes tours and tour buses in Los Angeles: prices, what you really see, where they leave from and what you can visit for free."),

 dict(slug="academy-museum-guide", h1="Academy Museum", sub="The movie museum: tickets, parking and what to see.", hero=None,
  go="Tickets, hours and parking", facts=[("Cost", "$25. Ages 62 and up $19, students $15, 17 and under free."), ("Save", "$18 after 4:30 PM. $2 off with a TAP card at the door."), ("Open", "10 AM to 6 PM."), ("Closed", "Tuesdays."),
   ("Where", "6067 Wilshire Blvd, next to LACMA."), ("Metro", "Wilshire/Fairfax station (D Line), across the street."), ("Parking", "$10 on weekends at 6100 Wilshire if the museum validates you. $24 at LACMA."), ("Tickets", "At " + L("https://www.academymuseum.org/tickets", "academymuseum.org") + ".")],
  one="The museum of the people who give the Oscars. The view from the top is part of the ticket.",
  shots=[(None, "", "Hold an Oscar", "The Oscars Experience. $10 more, and you go home with the video."), (None, "", "Under the glass dome", "The terrace on top of the round building. You can see the Hollywood Sign on a clear day."),
   (None, "", "The shark", "The one from Jaws hangs over the escalators. Shoot it from below."), (None, "", "The gold corner", "Outside, at Wilshire and Fairfax. Best in the afternoon sun.")],
  acts=[(None, "", "Go up to the terrace first", "Then work your way down."), (None, "", "Watch a movie", "$10, and you don't need a museum ticket."), (None, "", "Walk to Urban Light", "The lamp posts at LACMA, next door. Free, and best after dark."),],
  see=[("The Oscars", "A room with 20 real ones, including the first ever given."), ("The ruby slippers", "The museum has a pair from The Wizard of Oz. Ask if they're out that day."), ("Marilyn Monroe", "Until February 28, 2027."), ("Ponyo", "Rooms about Studio Ghibli's movie. Until March 21, 2027."),
   ("The Horror Show", "Until July 25, 2027."), ("Hollywoodland", "The Jewish founders who built the studios. Always on.")],
  years=[("1939", "The May Company department store opens, with its gold corner."), ("1992", "The city makes it a landmark."), ("2021", "It reopens as the Academy Museum, with a round building by Renzo Piano behind it.")],
  end_h="Explore LA with Marlon", end_p="Love movies? Marlon can take you to the Walk of Fame, the Chinese Theatre and the Hollywood Sign.", btn=("See the Sunset Hike", "/hollywood-sign-sunset-hike"),
  ask="have you been? Which part would you send a movie fan to first?",
  desc="The Academy Museum in Los Angeles: $25 tickets, cheaper after 4:30 PM, parking, Metro, the Oscars Experience and what to see right now."),

 dict(slug="los-angeles-museums-guide", h1="LA Museums", sub="Which one to pick, what it costs and what day it's closed.", hero=("lacma-urban-light-01", "The lamp posts of Urban Light glowing at night", "50% 50%"),
  go="Which day are you going?", facts=[("Monday", "The Broad and the Getty Center are closed."), ("Tuesday", "The Academy Museum, the Lucas Museum and the Getty Villa are closed."), ("Wednesday", "LACMA is closed."), ("Any day", "The Science Center and the Petersen open every day but a few holidays. The Natural History Museum closes some first Tuesdays."),
   ("Free", "The Broad, the Getty Villa, the Getty Center and the Science Center. The Gettys charge for parking."), ("Easy pairs", "The Academy Museum, LACMA and the Petersen share a corner. The Science Center, the Lucas and Natural History share a park."), ("Metro", "D Line to Wilshire/Fairfax, or E Line to Expo Park/USC.")],
  one="Pick one part of town and see two museums there.",
  pick=("Pick your museum", "Pick your museum", [
   ("For movies: Academy Museum", "$25 · 17 and under free · closed Tuesdays", '<a href="/academy-museum-guide">See the Academy Museum guide</a>'),
   ("For space: California Science Center", "Free · 10 AM to 5 PM", "Space shuttle Endeavour stands up like it's about to launch. Book a time for $4 at " + L("https://californiasciencecenter.org/visit/get-reservations-tickets", "californiasciencecenter.org") + "."),
   ("For Star Wars and comics: Lucas Museum", "$25 · 17 and under free · closed Tuesdays", "New since September 2026. Paintings, comics and the Star Wars vehicles. Book a time at " + L("https://lucasmuseum.org/plan-your-visit", "lucasmuseum.org") + ". Parking $20."),
   ("For dinosaurs: Natural History Museum", "$18 · ages 3 to 12 $7 · 9:30 AM to 5 PM", "A T. rex at three ages, and a green dinosaur over 75 feet long. " + L("https://nhm.org/plan-your-visit", "nhm.org")),
   ("For art: LACMA", "$30 · ages 3 to 17 $15 · closed Wednesdays", "The biggest art museum in town, in a new building since 2026. Free for everyone the second Tuesday of the month. " + L("https://www.lacma.org/visit/plan-your-visit/tickets", "lacma.org")),
   ("For cars: Petersen", "$21 · ages 4 to 11 $12 · 10 AM to 6 PM", "Movie cars, race cars and a vault with 250 more downstairs. With the vault it's $49. " + L("https://petersen.org/pages/get-tickets", "petersen.org")),
   ("For the ocean and ancient Rome: Getty Villa", "Free with a reservation · parking $25 · closed Tuesdays", "A Roman house and gardens above the beach, on PCH. " + L("https://www.getty.edu/visit/villa/", "getty.edu")),
   ("For the view: Getty Center", "Free with a reservation · closed Mondays", 'It closes March 15, 2027 until spring 2028. <a href="/getty-center-guide">See the Getty Center guide</a>'),
   ("For modern art: The Broad", "Free with a ticket · closed Mondays", 'Downtown, with the mirror room. <a href="/the-broad-guide">See The Broad guide</a>')]),
  shots=[("lacma-urban-light-04", "A guest between the lamp posts of Urban Light at night", "Urban Light", "At LACMA. Stand in the middle of a row. It's outside, so it's free."), (None, "", "Endeavour", "At the Science Center. Stand at the bottom and shoot up."),
   (None, "", "The red ribbons", "The outside of the Petersen, from across Fairfax."), (None, "", "The long pool", "The garden at the Getty Villa.")],
  acts=[(None, "", "Smell the roses", "The Rose Garden in Exposition Park. 20,000 bushes, free, between the museums."), (None, "", "See the tar bubble", "The La Brea Tar Pits park is open and free. Its museum is closed until 2028."), (None, "", "Bring your TAP card", "It takes $2 off at LACMA and at the Academy Museum.")],
  see=[("The boulder", "A 340-ton rock you walk under, outside LACMA. Sunrise to sunset."), ("The whale", "A 63-foot skeleton at the Natural History Museum."), ("The new building", "The Lucas Museum looks like a spaceship landed in the park."), ("The gold corner", "The Academy Museum, at Wilshire and Fairfax.")],
  years=[("1913", "The Natural History Museum opens in Exposition Park."), ("1965", "LACMA opens on Wilshire."), ("1997", "The Getty Center opens on its hill."), ("2026", "A big year: LACMA's new building, the Lucas Museum and Endeavour's new home all open.")],
  end_h="Explore Downtown with Marlon", end_p="The free walking tour of Downtown LA goes by The Broad and Walt Disney Concert Hall.", btn=FREE,
  ask="which of these have you been to? Those get your own line first.",
  desc="Los Angeles museums compared: prices, free museums, which day each one is closed, how to get there by Metro and which one to pick."),
]
