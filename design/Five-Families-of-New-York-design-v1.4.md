# Five Families of New York

**Game design document, draft 1.4, 23 December 2026, revised 28 December 2026.** Single-player.

*Five Families of New York* is a strategy game about the New York Mafia from 1931 into the 1970s and beyond. You start with nothing and nobody, as a newcomer in Jersey City or a man of honor from Sicily held on Ellis Island, and climb from associate to Don by earning respect, loyalty and money, or stay outside the families and even found a sixth. It plays like a city builder and a grand-strategy game with a rank ladder: early on you do every job yourself; by the end you run a family, trade with the other four, build the city and sit on the Commission, while real history changes the rules under you.

**How to read this.** Historical claims link to their sources, listed in Appendix B; everything else is design, with the deliberate departures from history in §2.5. Appendix A is the timeline the story runs on: 188 real events, each checked against a source. Numbers are starting values for playtests, the economy's set and checked by simulations of the whole city from 1931 to 1999, recorded in a separate economy simulation report (§7.14). Open items appear only in §15.

## At a glance

1. **July 1931, New Jersey** (§3.3). Prohibition is in force, the Depression is on, and Maranzano has made himself boss of bosses. You get off a bus in Jersey City with nothing but the name you gave the passenger beside you, and build a small racket until the Newark family muscles in. On 10 September Luciano's people need a face nobody in New York knows for the killing of Maranzano, and that face is yours (§3.4).
2. **Five routes and two ways to win** (§3.2, §3.12):
   - rise in the Staten Island family that hides you after the job, in a sandbox cut off from the rest of the city;
   - once made, take Manhattan's offer, a harder road that can make you acting boss in 1936 and Don in 1938;
   - turn the job down and choose your own family, or stay independent with a business of your own;
   - start on Ellis Island as Francesco D'Angelo, a man of honor sent from Sicily to Brooklyn, and go where you were sent or choose another family;
   - or, from Ellis Island, found a sixth family in New Jersey, against all five (§3.9).

   You win by taking the chair of the Commission or by being the last Don left, before age catches up with you.
3. **History is the plot** (§4). Laws, mayors, bridges and the war come on their real dates, every market turns from black to white on its date (§4.3), and gun shops change with each gun law (§7.10). The Mafia's own history plays out as recorded until you are a capo, and then is yours to change (§4.2). Each mechanic arrives with the history that made it matter (§3.1).
4. **Every rank is earned, and every rank has power** (§5): citizen, associate, soldier, capo, underboss and Don, won with respect, loyalty, earnings and succession, with ten grades of soldier, five of capo and two of underboss. Each family starts with six capos, each controlling a neighborhood with twelve soldiers in six roles, and hires as many associates as it can pay (§5.4).
5. **Exact odds, no hidden dice** (§6.3): skill and rank decide jobs and fights alike, rank weighs more each act, and losses stay survivable (§6.4).
6. **Five families that need each other** (§11). Each borough lacks what another imports, so rivals must trade, over land crossings each must keep open and through docks where one of Anastasia's men runs each pier and Staten Island sets the tax (§7.2). Each family's leverage peaks in a different era.
7. **The law grows as you do**: the precinct, then City Hall, then federal pressure that adds a layer each era (§8).
8. **A top-down city you drive** (§12), at one of three speeds, getaways included. Fights and raids are commanded from above, and you can join one; inside a building the view turns first or third person.
9. **The first version** (§14): the whole game at level 1, both storylines complete with every setting.

## Contents

1. The game
2. The world in 1931
3. Story
4. Time and history
5. People
6. Jobs and odds
7. Economy
8. Law and heat
9. Conflict
10. Building
11. Strategy and AI
12. Presentation
13. Platform and production
14. The first version (MVP)
15. What's still missing

- Appendix A. Timeline of real events
- Appendix B. Sources

## 1. The game

### 1.1 The core loop

| Rank | What you do | What it feeds |
|---|---|---|
| **Citizen** | Jobs: steal, sell, run liquor, recruit | Cash, street rep and an offer from a family, or a business of your own |
| **Associate** | The family's orders, and hustles on the side | Respect and loyalty towards being made; a better home, car and clothes |
| **Soldier** | Contracts | Respect and loyalty towards a crew |
| **Capo** | A crew of twelve soldiers, fronts, raids, laundering, recruiting | Earnings towards an underboss's seat |
| **Underboss** | A neighborhood: construction, bribes, factories | Earnings and support towards the Don's seat |
| **Don** | The family, the city and the Commission | Family respect, the chair of the Commission and a legacy |

Under every rank runs the same economy: earn dirty money, launder it, kick up, keep heat down, and move into legal business as the markets turn white.

### 1.2 Lessons from Five Families

This design draws on research into Kabam's browser strategy game *The Godfather: Five Families* (2011).

| In *The Godfather: Five Families* | In this game |
|---|---|
| Rank was a leaderboard slot money could buy, and the Don had almost no power | Rank is earned through respect, loyalty, earnings and succession, and every rank gains real authority (§5) |
| Neighborhoods were private copies nobody could fight over | Every storefront, singleton and special interest can be contested (§7, §9) |
| The combat formula was hidden, and years of complaints about bugs followed | The exact odds and their formula are shown (§6.3) |
| Losses were softened by jail and bail, a protected warehouse floor, a hidden stance and upkeep instead of desertion. This worked | Kept: lawyers and bail, the warehouse stash floor, a lie-low stance, and wages, where unpaid men stop working rather than vanish (§6.4) |
| New units were stacked as upgrades | A fixed counter triangle, with new units added sideways (§9.5) |
| The consigliere was a nameless job list | A named guide who changes with your route and rank (§5.8) |
| Landmarks were king-of-the-hill prestige | Special interests held by ready troops and built over time (§7.6) |
| Fixed teams snowballed | Leverage that rotates by era, coalitions, federal heat that scales with size, and the Commission (§11.4) |

## 2. The world in 1931

### 2.1 The five families

In July 1931 Maranzano rules as boss of bosses over five families he reorganized after Masseria's murder in April ([Carlo Gambino](https://en.wikipedia.org/wiki/Carlo_Gambino)). The job of 10 September ends that: Luciano abolishes the title and sets up the Commission, "giving equal stature to all Mafia families" ([Castellammarese War](https://en.wikipedia.org/wiki/Castellammarese_War)). The five Dons are then Luciano, Gagliano, Bonanno, Profaci and Mangano. Today's family names, Genovese, Lucchese, Bonanno, Colombo and Gambino, are those of the bosses when Valachi testified in 1963 ([Five Families](https://en.wikipedia.org/wiki/Five_Families)), so the newspapers can rename your family after you once you are its Don.

Each family holds one borough and one special interest (§7.6), and in the historical set imports one building resource and one cash cow (§7.2); the Ellis Island settings can deal each borough one to three imports instead (§3.2).

| Borough | Don in 1931 (later name) | Home ground and rackets | Imports | Special interest |
|---|---|---|---|---|
| **Manhattan** | Charles "Lucky" Luciano (Genovese) | Luciano grew up on the Lower East Side in the Five Points Gang. The family "controlled the Manhattan Waterfront, garbage hauling, construction, Garment District businesses, and trucking"; Costello ran 25,000 slot machines and held a hidden stake in the Copacabana ([Lucky Luciano](https://en.wikipedia.org/wiki/Lucky_Luciano); [Frank Costello](https://en.wikipedia.org/wiki/Frank_Costello); [Copacabana](https://en.wikipedia.org/wiki/Copacabana_%28nightclub%29)) | **Steel**, for the towers: the Empire State Building opened on 1 May 1931 ([Empire State Building](https://en.wikipedia.org/wiki/Empire_State_Building)). **Cocaine** | Wall Street |
| **Bronx** | Tommaso "Tommy" Gagliano (Lucchese) | Reina's old family, Gagliano's from 1930, held "The Bronx and parts of East Harlem" and "a monopoly over the ice box distribution in The Bronx". Gagliano ran lathing and hoisting companies, and Bronx and Harlem numbers was one of the era's biggest rackets ([Gaetano Reina](https://en.wikipedia.org/wiki/Gaetano_Reina); [Tommy Gagliano](https://en.wikipedia.org/wiki/Tommy_Gagliano)) | **Wood**, for the building trades. **Gamblers** | Bronx Zoo |
| **Queens** | Salvatore Maranzano, then from September 1931 Joseph Bonanno (Bonanno) | The Castellammarese clan of Williamsburg, Brooklyn, later led from Maspeth, Queens, which with the Sicilian Mafia "orchestrated the importation of billions of dollars' worth of heroin" ([Bonanno family](https://en.wikipedia.org/wiki/Bonanno_crime_family); [Joseph Massino](https://en.wikipedia.org/wiki/Joseph_Massino)) | **Cement**. **Heroin** | The airport |
| **Brooklyn** | Joseph Profaci (Colombo) | Profaci, of Bensonhurst, by 1930 controlled "numbers, prostitution, loansharking, and narcotics trafficking in Brooklyn", imported olive oil as the "Olive Oil King", partly as cover against tax charges, and took a $25 monthly tithe from every member, "an old Sicilian gang custom" ([Joe Profaci](https://en.wikipedia.org/wiki/Joe_Profaci)) | **Food**. **Weed** | Atlantic Avenue |
| **Staten Island** | Vincent Mangano (Gambino) | In 1931 a Brooklyn waterfront family that "made the waterfront his family's main income producer" through ILA Local 1814. Its Staten Island ties come later: Castellano's Todt Hill mansion, his son's near monopoly on the island's concrete, and boss Frank Cali, killed outside his Staten Island home in 2019 ([Vincent Mangano](https://en.wikipedia.org/wiki/Vincent_Mangano); [Paul Castellano](https://en.wikipedia.org/wiki/Paul_Castellano); [Gambino family](https://en.wikipedia.org/wiki/Gambino_crime_family)) | No building resource; **garbage** and landfill capacity instead. **Nightworkers** | The Ferry |
| **New Jersey** (neutral) | No family holds it | Newark's Zwillman and Boiardo fought the "Newark bootleg wars", and Zwillman was "a longtime friend and associate" of Luciano and Lansky ([Abner Zwillman](https://en.wikipedia.org/wiki/Abner_Zwillman)). Newark's and Elizabeth's small Mafia families work there too (§2.3) | **Citizens and soldiers**: recruits and hired soldiers | Port Newark |

**The men at the top.** Each family's Don and senior underboss are the real men, changing on their real dates (§3.11), and so are consiglieri where the record names them. The other three underboss seats and most capos and soldiers are invented, but a few real ones hold the seats the record gives them. From the time you are a capo, history is flexible (§4.2), and a real man's seat can go to an invented one.

| Family | Senior underboss | Consigliere | Real capos and soldiers |
|---|---|---|---|
| **Manhattan** | Vito Genovese 1931–36; Anthony Strollo, acting, 1936–37; Willie Moretti 1937–51, murdered; Genovese again 1951–57; Gerardo Catena 1957–70; Thomas Eboli 1970–72 | Frank Costello 1931–37; Alessandro Pandolfo 1937–57; Michele Miranda 1957–72 | Capos: Strollo, who runs gambling in Greenwich Village and Lower Manhattan, and from 1937 Richard Boiardo, who runs the Newark crew. Soldier: Joseph Valachi, who joins Strollo's crew in 1931 |
| **Bronx** | Tommy Lucchese 1931–51; Stefano LaSalle 1951–73 | LaSalle 1931–53; Vincenzo Rao 1953–77 | Capo: from 1937 Settimo Accardi, once of Newark's family, who runs the Jersey crew |
| **Queens** | Angelo Caruso 1931–32; Frank Garofalo 1932–56; Giovanni Bonventre 1957–62; Johnny Morales 1962–68; Natale Evola 1968–71 | Frank Italiano, then Phillipe Rapa to 1939; John Tartamella 1940–64 | Capo: from 1937 Antonio Riela, who runs the Newark crew |
| **Brooklyn** | Joseph Magliocco 1931–62; Salvatore Musacchio and John Misuraca 1962–63; Sonny Franzese 1963–67; Salvatore Mineo 1967–73 | Salvatore Profaci 1931–54; Giuseppe Buffa 1954–59; Calogero LoCicero, acting, 1959–64 | Capo: from 1937 Salvatore Lombardino, who runs the New Jersey crew. Soldiers: the Gallo brothers, who form a crew of their own in the 1950s |
| **Staten Island** | Albert Anastasia 1931–51; Frank Scalice 1951–57, murdered; Carlo Gambino 1957; Joseph Biondo 1957–65; Aniello Dellacroce 1965–85 | Scalice 1931–51; Joseph Riccobono 1957–67; Joseph N. Gallo 1967–87 | Capo: from 1937 Antonio Paterno, once of Newark's family, who runs the Newark crew. Soldier: Carlo Gambino, from 1931. On the piers: Anthony Anastasio, who takes Brooklyn Local 1814 in 1932 |

Seats and dates follow each family's list of its leaders, and the capos and soldiers their own records ([Genovese crime family](https://en.wikipedia.org/wiki/Genovese_crime_family); [Lucchese crime family](https://en.wikipedia.org/wiki/Lucchese_crime_family); [Bonanno crime family](https://en.wikipedia.org/wiki/Bonanno_crime_family); [Colombo crime family](https://en.wikipedia.org/wiki/Colombo_crime_family); [Gambino crime family](https://en.wikipedia.org/wiki/Gambino_crime_family); [Anthony Strollo](https://en.wikipedia.org/wiki/Anthony_Strollo); [Joseph Valachi](https://en.wikipedia.org/wiki/Joseph_Valachi); [Joe Gallo](https://en.wikipedia.org/wiki/Joe_Gallo); [Frank Scalice](https://en.wikipedia.org/wiki/Frank_Scalice); [Albert Anastasia](https://en.wikipedia.org/wiki/Albert_Anastasia); [Anthony Anastasio](https://en.wikipedia.org/wiki/Anthony_Anastasio); [DeCavalcante crime family](https://en.wikipedia.org/wiki/DeCavalcante_crime_family)), with two departures. For Staten Island in 1951–57 the game follows the pages on Scalice and Anastasia, and a history of Anastasia, which make Scalice his underboss, and gives the consigliere's seat to an invented man; the list's underboss, Salvatore Chiri, sat at Apalachin in 1957 as a capo ([American Mafia history: Albert Anastasia](https://mafiahistory.us/a009/f_albertanastasia.html); [Apalachin meeting](https://en.wikipedia.org/wiki/Apalachin_meeting)). For Queens it follows the Bonannos' own accounts: Garofalo was still underboss in October 1956 and retired to Sicily soon after, and Bonventre, back in Sicily from 1950 but still crossing to New York, was then a capo, so his term begins in 1957, not 1955 ([A Sicilian Message: the 1956 Commission meeting](https://asicilianmessage.substack.com/p/the-1956-commission-meeting); [Giovanni Bonventre](https://en.wikipedia.org/wiki/Giovanni_Bonventre)).

### 2.2 Who stands with whom

**The war that made the five (1930–31).** Masseria's faction included Luciano, Anastasia, Vito Genovese, Adonis and Costello; Maranzano's Castellammarese faction Bonanno, Magaddino, Profaci and Aiello. Masseria had his ally Reina killed in February 1930, and Reina's family swung to Maranzano. Luciano had Masseria killed in April 1931 and Maranzano in September ([Castellammarese War](https://en.wikipedia.org/wiki/Castellammarese_War)).

**At the start.** Maranzano is on top. Luciano, nominally his second-in-command, is about to be marked for death, and Gagliano's man Lucchese, his ally, warns him ([Salvatore Maranzano](https://en.wikipedia.org/wiki/Salvatore_Maranzano)).

**After the job.** Profaci "attempted to stay neutral" in the war, and he and Bonanno "had been close allies for over 30 years" ([Joseph Magliocco](https://en.wikipedia.org/wiki/Joseph_Magliocco)). Mangano "resented Anastasia's close ties to Luciano and Costello", though Anastasia was nominally his own underboss ([Vincent Mangano](https://en.wikipedia.org/wiki/Vincent_Mangano)).

**Starting relationships, from September 1931** (§5.2):

| | Manhattan | Bronx | Queens | Brooklyn | Staten Island |
|---|---|---|---|---|---|
| **Manhattan** | — | Allied (Lucchese helped kill Maranzano) | Distant (the job killed Bonanno's mentor) | Distant | Split: the Don is Distant, the underboss is Friendly |
| **Bronx** | | — | Neutral | Neutral | Split: the Don is Neutral, the underboss is Friendly |
| **Queens** | | | — | **Allied** (a 30-year alliance) | Neutral |
| **Brooklyn** | | | | — | Neutral |

So there are two blocs: **the Luciano bloc** (Manhattan, the Bronx and Staten Island's underboss faction) and **the Castellammarese pair** (Queens and Brooklyn). The New Jersey start puts you in the first and the Ellis Island start usually in the second, so the same city plays differently from each.

### 2.3 Other powers

| Faction | In 1931 | In the game |
|---|---|---|
| **Dutch Schultz** | Bronx bootlegger and numbers boss, killed in 1935 on the Commission's orders ([Dutch Schultz](https://en.wikipedia.org/wiki/Dutch_Schultz)) | The rival for Bronx and Harlem gambling in Acts I and II |
| **Stephanie St. Clair** | Harlem's "Queen of the Policy Rackets" ([Stephanie St. Clair](https://en.wikipedia.org/wiki/Stephanie_St._Clair)) | A numbers ally or rival in upper Manhattan |
| **Owney Madden** | Ran the Cotton Club ([Owney Madden](https://en.wikipedia.org/wiki/Owney_Madden)) | A nightlife partner or rival in Manhattan |
| **Mad Dog Coll** | Gunman hired by Maranzano to kill Luciano; shot dead in February 1932 ([Mad Dog Coll](https://en.wikipedia.org/wiki/Mad_Dog_Coll)) | The man on the stairs (§3.4) |
| **Murder, Inc.** | Contract killers from Brownsville, East New York and Ocean Hill working for the syndicate, with 400 to 1,000 killings, exposed in 1940–41 ([Murder, Inc.](https://en.wikipedia.org/wiki/Murder,_Inc.)) | The hit bureau in the market for hired soldiers (§5.6); its exposure is a market shock |
| **The waterfront** | The longshoremen's locals. Anastasia "controlled New York City's waterfront for most of his criminal career, mainly through dockworker unions"; his brother Anthony Anastasio led ILA Local 1814, the largest, and Mangano's cousin Emil Camarda "took over six Brooklyn longshore locals" ([Albert Anastasia](https://en.wikipedia.org/wiki/Albert_Anastasia); [International Longshoremen's Association](https://en.wikipedia.org/wiki/International_Longshoremen%27s_Association)) | An AI faction inside the Staten Island family under Anastasia, its senior underboss. Each family guards its own dock, but the waterfront's foremen work every one and Staten Island taxes the trade (§7.2) |
| **Zwillman and Boiardo**, Newark | Rival bootleggers ([Abner Zwillman](https://en.wikipedia.org/wiki/Abner_Zwillman); [DeCavalcante family](https://en.wikipedia.org/wiki/DeCavalcante_crime_family)) | Contacts in the New Jersey prologue, never rivals there. From 1937 Boiardo is Manhattan's capo in Newark (§2.1) |
| **The Newark and Elizabeth families** | Maranzano made Stefano Badami Newark's boss in April 1931; three days after Maranzano's murder Badami's underboss and a top member were found in Newark Bay and the family broke apart, and in 1937 the Commission divided what was left among five Newark crews. Elizabeth's family, Sicilians from Ribera, was based in Peterstown ([DeCavalcante crime family](https://en.wikipedia.org/wiki/DeCavalcante_crime_family); [Gaspare D'Amico](https://en.wikipedia.org/wiki/Gaspare_D%27Amico)) | The men who squeeze your racket in the prologue (§3.3); New Jersey's neutral politics and the five Newark crews; the history behind the sixth family (§3.9) |
| **The old country** | The Mafia in Sicily; Profaci and Newark's D'Amico were both born in Villabate ([Joe Profaci](https://en.wikipedia.org/wiki/Joe_Profaci); [Gaspare D'Amico](https://en.wikipedia.org/wiki/Gaspare_D%27Amico)) | The family that made you on the Ellis Island start, which takes a kick-up from you or hunts you if you found your own (§3.8, §3.9) |
| **Meyer Lansky** | Luciano's financier, a "financial organizer and intermediary" between Jewish and Italian-American gambling figures, moving money to Swiss accounts "as early as 1932" ([Meyer Lansky](https://en.wikipedia.org/wiki/Meyer_Lansky)); not Italian, so an associate | Every Don's money man: he works with all five families, upgrades laundering (§7.8) and brings them the casino ventures in Havana, Las Vegas and Atlantic City (§3.12) |
| **Lepke Buchalter** | Labor racketeer, indicted in 1937 for smuggling heroin ([Lepke Buchalter](https://en.wikipedia.org/wiki/Lepke_Buchalter)) | A union and narcotics rival |
| **The Philadelphia family** | South Jersey and Atlantic City ([Philadelphia crime family](https://en.wikipedia.org/wiki/Philadelphia_crime_family)) | The model for the invented Atlantic City family, which moves on New Jersey in the casino years (§3.12) |

**What the factions own** from the first day, on the same plots and under the same taxes as everyone (§2.4), each holding open to purchase, protection, raids or seizure (§10.4):

- **Schultz:** his headquarters on East 149th Street, the Bronx speakeasies his beer trucks supply, and the Harlem numbers banks he squeezes, where he was "the first to move in, beating and killing numbers operators who would not pay him protection" ([Dutch Schultz](https://en.wikipedia.org/wiki/Dutch_Schultz); [Stephanie St. Clair](https://en.wikipedia.org/wiki/Stephanie_St._Clair)).
- **St. Clair:** her Harlem numbers bank, founded with $10,000 of her own in 1917 ([Stephanie St. Clair](https://en.wikipedia.org/wiki/Stephanie_St._Clair)).
- **Madden:** the Cotton Club, bought as the Club Deluxe from Jack Johnson, a piece of the Stork Club, and "ownership in more than twenty night clubs" ([Owney Madden](https://en.wikipedia.org/wiki/Owney_Madden)).
- **Murder, Inc.:** "Rosie Gold's candy store at the corner of Saratoga and Livonia Ave in Brooklyn" ([Murder, Inc.](https://en.wikipedia.org/wiki/Murder,_Inc.)).
- **Boiardo:** the Newark restaurants he used to court politicians ([Richard Boiardo](https://en.wikipedia.org/wiki/Richard_Boiardo)).
- **The waterfront:** the locals' halls on every borough's piers (§7.2). **The dock owner:** Port Newark's terminals (§7.6). **The Elizabeth family:** its businesses in Peterstown.
- **Lepke** owns nothing: his rackets ride on the trucking, baking and garment trades ([Lepke Buchalter](https://en.wikipedia.org/wiki/Lepke_Buchalter)), so he is fought through the unions (§9.3). **Lansky** owns only his stakes (§3.12).

A fallen faction's property comes up for whoever holds the ground or can take it, and its heirs sell what nobody takes.

### 2.4 The map

- **The city:** five boroughs of five neighborhoods each, plus New Jersey as a neutral sixth area with four, 29 in all, and two neutral nodes on the harbor:
  - **Ellis Island**, where the Ellis Island start opens and the families recruit, Brooklyn most of all (§3.8), under heavy federal presence until it closes in 1954. On the New Jersey start its ferry is closed to everyone, so no family recruits there. A 1998 Supreme Court ruling found most of the island lies in New Jersey, which suits its neutral status ([Ellis Island](https://en.wikipedia.org/wiki/Ellis_Island)).
  - **Port Newark**, New Jersey's special interest and the only bulk source of illegal guns (§7.10).
- **Each borough** has a compound neighborhood (the Don's), four underboss neighborhoods, one of each singleton (§7.5) and a special interest (§7.6). Each neighborhood has storefront slots (§7.4), housing plots and room for factories, farms and the rest.
- **Plots** are the build grid. Each has a zoning density (low, medium or high), an owner (a family, a faction, a citizen or the city), a state (empty, slum, built or under construction) and one of five uses: **housing**, **commercial** (storefronts and singletons), **family buildings** (§10.1), **production** (farms, factories and racket sites) or **city property**. **Every plot but the city's pays property tax** each quarter (§7.14). A citizen whose business loses money for a year sells, and a plot whose tax goes unpaid for a year is seized by the city; a family can carry a losing business on its other income (§7.4).
- **City buildings** can't be owned or taken: a **precinct house** in each neighborhood, a **post office** in each borough (federal, where guns could be ordered by mail until 1968, §7.10), City Hall and the courts in Manhattan, and the bridges, tunnels, ferry terminals, incinerators (§7.11), schools and parks. You visit them, bribe the people inside and fund them, and anything done openly on them draws city heat (§8.1). **City land** is different: the city owns the vacant plots and the slums it seizes over the years, and sells both (§7.4); citizens sell plots too, most often where the holder is falling or its precinct hot (§10.4).
- **Hospitals,** one in each borough and one in New Jersey, are neutral while a citizen or a faction owns one, and a family's once it buys it (§8.3).

| Borough | Compound neighborhood | Four underboss neighborhoods | Notes |
|---|---|---|---|
| Manhattan | Lower East Side and Little Italy | Financial District (Wall Street), Midtown and Times Square (Broadway, nightlife), Hell's Kitchen (West Side docks), East Harlem (numbers) | The Fulton Fish Market in the Financial District, run by Lanza's union racket from 1923 to 1968 ([Joseph Lanza](https://en.wikipedia.org/wiki/Joseph_Lanza)) |
| Bronx | Belmont and Arthur Avenue | Fordham and Bronx Park (the zoo), Hunts Point, Morrisania, Riverdale (timber land) | The Bronx Terminal Market, scene of the 1935 artichoke ban |
| Queens | Ridgewood and Maspeth | Long Island City (factories, cement), Corona and Flushing Meadows (ash dumps, then the World's Fair), North Beach and East Elmhurst (the airport), Ozone Park and Howard Beach (Aqueduct; Idlewild from 1948) | ([Aqueduct Racetrack](https://en.wikipedia.org/wiki/Aqueduct_Racetrack)) |
| Brooklyn | Bensonhurst | Red Hook (the piers), Downtown and Atlantic Avenue, Williamsburg (Castellammarese roots), Brownsville (Murder, Inc.'s turf) | Atlantic Avenue runs "from the Brooklyn waterfront … to Jamaica, Queens" ([Atlantic Avenue](https://en.wikipedia.org/wiki/Atlantic_Avenue_%28New_York_City%29)) |
| Staten Island | Todt Hill | St. George (the Ferry terminal), Port Richmond (the Bayonne Bridge landing), Tottenville (the Outerbridge landing), Fresh Kills (marsh, then the landfill from 1948) | ([Todt Hill](https://en.wikipedia.org/wiki/Todt_Hill)) |
| New Jersey | None, or Newark if a sixth family is founded | **Jersey City**, with Bayonne (the bus depot, the chop shop, the dealership, the Holland Tunnel, and from November 1931 the Bayonne Bridge to Staten Island); **Hoboken**, with Weehawken (the Lincoln Tunnel from 1937, the road from the George Washington Bridge at Fort Lee, and the Hudson ferry landing, §8.5); **Newark** (the bootleggers' town, with Port Newark beside it); **Elizabeth** (the Elizabeth family's Peterstown, the Goethals Bridge, and the road to Perth Amboy and the Outerbridge Crossing) | Neutral unless a sixth family is founded (§3.9), which then holds nearly as much ground as one of the five ([Bayonne](https://en.wikipedia.org/wiki/Bayonne,_New_Jersey); [Weehawken](https://en.wikipedia.org/wiki/Weehawken,_New_Jersey); [Fort Lee](https://en.wikipedia.org/wiki/Fort_Lee,_New_Jersey); [Elizabeth](https://en.wikipedia.org/wiki/Elizabeth,_New_Jersey); [Perth Amboy](https://en.wikipedia.org/wiki/Perth_Amboy,_New_Jersey)) |

### 2.5 Deliberate liberties

1. **One family per borough.** Real families overlapped in every borough, each with a home base.
2. **Four underbosses per family**, where history had one: neighborhood bosses under the Don, the senior seat the real underboss's (§2.1).
3. **Two imports per borough** in the historical set, an abstraction echoing Profaci's food imports, steel for Manhattan's towers, Bronx and Harlem numbers, Bonanno heroin and Fresh Kills garbage; the real freight lines carried mostly food and fuel (§7.2).
4. **The Queens and Staten Island families' homes.** Both were Brooklyn families in 1931. Their Dons start with houses in Brooklyn, and their ground is put in their later strongholds.
5. **Staten Island's garbage role from 1931**, which historically begins with Fresh Kills in 1948; its capacity grows in steps, Fresh Kills the big one.
6. **Port Newark as the only bulk source of illegal guns**, where criminals really used many channels (§7.10).
7. **Six crews of twelve soldiers per family at the start, with associates hired outside them** (§5.4). Real crews varied and took in associates: DeMeo's was about 20 associates, and the Gambino family ran 23 crews in the Gotti era ([Roy DeMeo](https://en.wikipedia.org/wiki/Roy_DeMeo); [Gambino family](https://en.wikipedia.org/wiki/Gambino_crime_family)).
8. **Wood as the scarcest resource** (§7.13).
9. **New Jersey as neutral ground**, until a sixth family shows itself there (§3.9) or the Atlantic City family moves on it (§3.12). The real Newark and Elizabeth families stay as factions, and from 1937 the five families' Newark crews work there without holding ground (§2.3). The Atlantic City family is invented; its model, the Philadelphia family, held Atlantic City, and its consigliere ran a "North Jersey gambling operation" ([Philadelphia crime family](https://en.wikipedia.org/wiki/Philadelphia_crime_family)).
10. **Ellis Island as a place to work and recruit**, where historically it was a federal detention station.
11. **A fast climb**, to Don within about 5 to 25 game years. Bonanno, born in 1905, became a boss in 1931 at 26 ([Joseph Bonanno](https://en.wikipedia.org/wiki/Joseph_Bonanno)).
12. **Taxi medallions held by borough**, where the city issued them citywide from 1937.
13. **One waterfront, with a dock in every borough.** The real waterfront was held through the locals by allied men: Anastasia and his brother in Brooklyn (§2.3), and on Manhattan's West Side Eddie McGrath, who "controlled the docks on the West Side of Manhattan in the 1930s and 1940s", an ally of Adonis, Anastasia and Lansky ([International Longshoremen's Association](https://en.wikipedia.org/wiki/International_Longshoremen%27s_Association)). The game makes them one faction under Anastasia, with one of his men on every borough's dock (§7.2), and adds the dock table, where the dock-holding families vote rates and sanctions. The record names no one for the Bronx and Queens waterfronts, which served industry: Port Morris was a factory district, and Newtown Creek one of the port's busiest waterways ([Port Morris, Bronx](https://en.wikipedia.org/wiki/Port_Morris%2C_Bronx); [Newtown Creek](https://en.wikipedia.org/wiki/Newtown_Creek)).
14. **Only cars cross the Hudson.** The game leaves out the Hudson ferries, running from 1811–12 ([Hoboken](https://en.wikipedia.org/wiki/Hoboken,_New_Jersey); [Jersey City](https://en.wikipedia.org/wiki/Jersey_City,_New_Jersey)), the Hudson & Manhattan tubes of 1908–09 ([Holland Tunnel](https://en.wikipedia.org/wiki/Holland_Tunnel)) and the Pennsylvania Railroad's tunnels of 1910 ([North River Tunnels](https://en.wikipedia.org/wiki/North_River_Tunnels)), and counts the car-float freight as dock trade (§7.2), so every way out of New Jersey passes a police post, until one Hudson ferry is put out to bid in 1946 (§8.5). History sets its term: the last railroad ferry, Hoboken to lower Manhattan, "ended on November 22, 1967", and NY Waterway opened Weehawken to Midtown in 1986, when a second franchise is bid ([Hoboken Terminal](https://en.wikipedia.org/wiki/Hoboken_Terminal); [NY Waterway](https://en.wikipedia.org/wiki/NY_Waterway)).
15. **You on the 1931 job**, as the wheelman or the lobby lookout beside the four gunmen and Lucchese the record names (§3.4).
16. **Made men changing families**, by a transfer between two Dons, rare and dear (Manhattan's offer, §3.6, and the Ellis Island transfer market, §5.6), or by defecting to a capo's seat another family offers. The record has men moving when a boss fell: after Maranzano's murder Valachi "became a soldier in the family headed by Luciano" ([Joseph Valachi](https://en.wikipedia.org/wiki/Joseph_Valachi)).
17. **Soldiers' killings answered in kind.** A hit on a made man "must be approved by the leadership of his family, or retaliatory hits would be made, possibly inciting a war" ([American Mafia](https://en.wikipedia.org/wiki/American_Mafia)); the game keeps the retaliation for soldiers and saves the risk of war for capos and above (§9.1).
18. **A sixth family founded by a newcomer.** Newark had its own family until 1937 (§3.9); that a newly arrived man of honor, and only he, can found one is a game rule.
19. **A Don on the ballot.** Real officeholders hold their offices on their dates (§4.2), and campaign money buys influence, never elections (§8.6). The sixth family's Don may run once he holds the chair, and a win puts him in a real officeholder's seat from the next election.

### 2.6 Real names

- **Families and places are real**, with the five families' 1931 names.
- **The leaders are real, at a distance.** The real men of §2.1 hold their seats on their dates and act through them, in votes, orders, promotions and the waterfront's rates, and in newspapers, cutscenes and event cards built from documented events. The characters you deal with face to face are invented, Anastasia aside (§3.1).
- **History becomes flexible once you have power** (from capo, §4.2): real men leave their seats when the record says or earlier, and invented successors take over, which keeps invented words and crimes out of real people's mouths for most of the game.
- **No living people** and no portrayals of descendants, and a legal review before release (§13.3).

## 3. Story

History supplies the plot and your choices decide where you stand in it: two starts, five routes and one calendar they share.

### 3.1 How the story works

- **History is the plot.** The events in Appendix A happen on their real dates. Laws, mayors, bridges, the war and the market changes are fixed. Mafia events (killings, convictions, successions) play out as recorded until you are a capo, and after that the world and your actions decide them (§4.2).
- **Four kinds of beat carry it:**
  1. **Scripted beats**, only in the openings: the New Jersey prologue and the job (§3.3, §3.4) and the Ellis Island detention (§3.8). They teach the basics one at a time.
  2. **Rank beats.** Each promotion opens a chapter with a short newsreel, a new voice in the guide panel, new orders and new tools (§5.1).
  3. **History beats**: newspaper front pages, radio bulletins and event cards. Each that changes the rules says how in one line, for example *Repeal: bars can now go legal.*
  4. **Offers**, where the story branches: a family, a capo or the Commission makes you an offer with a deadline. No dialogue tree decides history.
- **Learning through the story.** Each mechanic arrives at the beat where history makes it matter: laundering with the clean car in 1931, the black-to-white market with Repeal in 1933, gun supply with the 1934 gun act, wiretaps with Title III in 1968. The beat tables say what each beat teaches, and whoever you report to voices it (§5.8).
- **Between beats it is a sandbox.** Nothing waits for you, and the calendar keeps moving.

**The cast.** The characters you deal with face to face are invented, but for one: on the New Jersey start Albert Anastasia scouts you himself. The other real leaders hold their seats above you (§2.1, §2.6).

| Character | Who he is | Where you meet him |
|---|---|---|
| **Your friend** | A mechanic at a Jersey City chop shop, and New Jersey's fence | Your first contact and guide, and your fence for anything that isn't a car (§7.7) |
| **The scout** | Albert Anastasia, Staten Island's underboss and the waterfront's leader (§2.3), who works with Luciano's people | Meets you at Port Newark, brings you Manhattan's contract for the job, hides you afterwards and later sponsors you to be made |
| **The consigliere** | Each family's advisor, who speaks for the Don | Your guide from capo on |
| **Your Manhattan contact** | The Manhattan capo who planned the job with Luciano's people | Briefs you for the job, and makes Manhattan's offer once you are made (§3.6) |
| **The dock owner** | The neutral owner of the docks at Port Newark | Sells guns in bulk (§7.10) |
| **The foreman** | Anastasia's man on each borough's pier, who picks the gangs at the shape-up; a family that takes the pier puts one of its capos in his place | Lands your cargo for Staten Island's tax, or refuses it (§7.2) |
| **The recruiter** | The Brooklyn family's capo in Red Hook | Offers to pay your way off Ellis Island (§3.8), and is your capo if you take the offer |
| **The island contact** | A fellow detainee whose cousin is connected with the New Jersey families | Your first guide on Ellis Island. He tells you the New Jersey families are at odds with the five, an opening a family of your own could use (§3.9) |
| **The emissary** | A man of honor from Villabate, sent by the family in Sicily that made you | Carries the old country's demands on the Ellis Island start, and hunts you if you found a family (§3.9) |

### 3.2 Starts and routes

| Start | Who you are | First chapter | How guided |
|---|---|---|---|
| **New Jersey** (the story) | About 20 and of Italian descent, just off a long-distance bus, with the name you gave the passenger beside you (§3.3). Nobody in New York knows your face | July to 10 September 1931 in Jersey City | Closely: a scripted prologue and the job, then a route |
| **Ellis Island** (the open start) | Francesco D'Angelo, about 20, a man of honor made in Villabate, Sicily, and sent to serve the Brooklyn family. Held on the island | Summer 1931 on the island | Loosely: one scripted chapter, then your family's events and the calendar |

**Settings.** The Ellis Island start opens the advanced settings: the difficulty, or each of its modifiers; your two traits, chosen or random (§5.5); the closed books of 1957–76 (§5.3); Ironman (§13.2); each borough's imports (below); each family's values, set or random (§7.12); the transfer market, off by default (§5.6); and which staples can come up early, those under invented names or all (§7.4). The New Jersey story fixes them so it plays as written: Normal difficulty, the story's traits, the closed books as history had them, Ironman off, the historical imports and values, no transfer market, and early sales only for invented staples. On either start, as Don you choose your own family's values.

**Skipping the openings.** Once finished, an opening can be skipped: the New Jersey start can begin at the briefing for the job (§3.4), so you can still turn it down, or the morning after it with the outcome you pick; the Ellis Island start can begin off the island on the route you choose (§3.8).

**Choosing the imports.** The advanced settings can deal the historical set (§2.1) differently:

- **The ten that can move:** food, wood, steel, cement, weed, cocaine, heroin, gamblers, nightworkers and garbage.
- **Two rules:** garbage stays with Staten Island, the only borough that can take it, and Manhattan can't import food.
- **Otherwise open:** each borough takes one to three; an import can go to two boroughs, and one nobody takes is made at full cost everywhere (§11.3).
- **What moves with an import:** its discount, the citizen mix for gamblers and nightworkers (§7.3) and the family's bargaining position (§11.1). New Jersey's recruits and hired soldiers don't move; history and, unless set otherwise, family values stay as recorded, so Brooklyn still forbids dealing on its own streets (§7.12).
- **The AI plays the deal it is dealt:** each family's priorities and build order follow its imports and singletons (§11.5, §11.6), its personality how it trades.
- **A balance check** scores each family's trading position before the game and warns of a deal that leaves a family with almost nothing others need, or gives one most of the leverage (§11.1).

**Five routes:**

| Route | How you get on it | Family | First realistic Don seat | Difficulty | What it is about |
|---|---|---|---|---|---|
| **1. Staten Island**, the sandbox rise (§3.5) | Take the job; the family that hides you takes you in | Staten Island | 1951 or 1957, or earlier by your own coup | Standard | An island cut off from the city, which you build into its landfill and its hinge |
| **2. Manhattan**, the hard road (§3.6) | Once made, take Manhattan's offer before you become a Staten Island underboss | Manhattan | Acting boss in June 1936 or January 1937, Don in October 1938 | Hard | The richest family, in the reformers' sights |
| **3. Free agent** (§3.7) | Turn the job down | Any family that makes you an offer | That family's seats (§3.11) | Standard | Choosing a family from neutral ground |
| **4. Ellis Island** (§3.8) | Start on Ellis Island; go where you were sent, or pay your own way and take any family's offer | Brooklyn, or any family | Brooklyn in 1962 or 1963; others as in §3.11 | Standard, loosely guided | An immigrant's climb, from the side that loses the 1931 war |
| **5. The sixth family** (§3.9) | Start on Ellis Island, pay your own way, join no family and found your own in Newark | Your own | You are its Don from your first made man | Hard | A family of your own across the river, and the five that turn on it |

### 3.3 Prologue: New Jersey, July to September 1931

Nobody in New York knows your face. For ten weeks that is just a fact; on 10 September it is why you are hired.

| # | When | Beat | Teaches |
|---|---|---|---|
| 1 | Early July 1931 | **Cutscene.** A long-distance bus comes through the Holland Tunnel to the Jersey City depot. The passenger beside you asks your name, and the one you give is yours for the game. The newspaper on the seat says Capone has been indicted for tax evasion (5 June) and the Empire State Building has opened (1 May) | Naming your character; the setting; the tax lesson, which returns in October |
| 2 | Day 1 | **Your friend at the chop shop**, your first contact and guide | Contacts; the guide panel |
| 3 | Week 1 | **Steal a car**, and your friend pays you to sell it to the chop shop | Jobs, the odds panel, heat and game time; goods feed businesses |
| 4 | Week 1 | **Your first apartment** | A home, a stash, rest and healing; rent as upkeep |
| 5 | Weeks 2–4 | **Liquor runs**, driving cases from a rum-row landing on the Jersey shore to speakeasies. The New Jersey coast had "by far the largest" rum row ([Rum row](https://en.wikipedia.org/wiki/Rum_row)) | Goods and routes; hijackers and police; the first black market |
| 6 | Weeks 3–5 | **Your first gun**, bought at a gun counter: a shotgun over it, or a pistol or a Thompson from under it. The Thompson cost about $200 and hardware stores sold it to anyone ([Thompson](https://en.wikipedia.org/wiki/Thompson_submachine_gun)), but since 1927 New Jersey has required a licence for machine guns and a police permit for a pistol, which a newcomer doesn't have (§7.10) | Equipment changes the odds; the counter and what is under it; gun shops are the best source until June 1934 |
| 7 | Weeks 4–6 | **Another car**, which your friend sells on to a Jersey City dealership | The car chain: chop shop, then dealership |
| 8 | Weeks 5–8 | **Your own little racket.** Bring in two friends and run car and liquor jobs in parallel; your friend fences whatever isn't a car | Managing people; offloading goods (§7.7) |
| 9 | Mid-August | **The racket goes south.** Men from the Newark family, whose boss Stefano Badami holds his seat from Maranzano (§2.3), hijack a load, beat one of your friends and demand a cut of everything. New Jersey is neutral, so no family stands behind you. Pay, fight at long odds or shut it down: none of them saves it | The cost of standing alone: anyone can hurt you and nobody avenges you (§5.1) |
| 10 | Late August | **The scout.** Your friend sends you to Port Newark with a car for a buyer on the piers. Anastasia is there on the waterfront's business, and word of you has reached him through a contact at the dealership. He has a contract from Manhattan: they need someone nobody in New York has seen, who can drive and keep his nerve | Offers and street rep; an unknown face as an asset |
| 11 | Late August | **A clean car.** There is no bus, train or ferry out of New Jersey, and your friend warns that a stolen car is too hot to take into New York. You buy one with clean money, from wages at the garage or cash your friend runs through the dealership's books for a fee, or he lends you the difference, to be repaid with a fifth on top | Clean and dirty money; your first laundering (§7.8) |
| 12 | Early September | **The test.** Drive a package across the Goethals Bridge or the Outerbridge Crossing to Staten Island, and come back | Crossings and the map; Staten Island's only roads lead to New Jersey |

Police watch every crossing (§8.5). In a stolen car the odds panel shows a 50% chance of a stop, which costs you the car, everything you carry and a federal charge under the Dyer Act, which made taking a stolen car across a state line a federal crime ([Leonidas C. Dyer](https://en.wikipedia.org/wiki/Leonidas_C._Dyer)). The Hudson's ferries and rail tubes are left out (§2.5).

### 3.4 The job: 10 September 1931

**What happened.** By September 1931 Maranzano saw Luciano as a threat and hired Mad Dog Coll to kill him. Tommy Lucchese warned Luciano. On 10 September Maranzano summoned Luciano, Genovese and Costello to his office in the New York Central Building, now the Helmsley Building, at 230 Park Avenue. Luciano struck first with four gunmen "whose faces were unknown to Maranzano's people", found with the help of Lansky, Siegel and Gambino. Disguised as government agents, two disarmed the bodyguards and two, with Lucchese there to point him out, killed Maranzano. Coll arrived the same day to do his own job and, by Valachi's later testimony, met them leaving, learned that Maranzano was dead and left ([Salvatore Maranzano](https://en.wikipedia.org/wiki/Salvatore_Maranzano); [Mad Dog Coll](https://en.wikipedia.org/wiki/Mad_Dog_Coll)).

**What followed.** Valachi's testimony seemed to confirm a nationwide purge, the "Night of the Sicilian Vespers", but "a later study found no signs of such massive violence" ([Castellammarese War](https://en.wikipedia.org/wiki/Castellammarese_War)). That study, Humbert Nelli's of 1976, counted three killings around New York likely linked to Maranzano's, Vincenzo LePore's and those of Newark's Sam Monaco and Louis Russo, and one possible case in twelve other cities ([American Mafia history: the 1931 purge](https://mafiahistory.us/a052/f_purge.html)). The game follows it: the job ends one man's reign, not a night of killings, and its echo in New Jersey is the Newark family's collapse (§3.7).

**Your part.** You take a fifth place the record leaves open (§2.5); the four gunmen and Lucchese do what the record says.

| # | When | Beat | Teaches |
|---|---|---|---|
| 13 | 9 September | **The briefing**, by your Manhattan contact. Choose your place: the **wheelman** waiting on Park Avenue (driving), or the **lookout** in the lobby who stops anyone going up (muscle) | Story jobs; slots and roles; choosing people by skill |
| 14 | 10 September | **The job.** The odds panel shows how you come out of it: clean, seen or hurt. Maranzano dies whatever happens, upstairs and off camera: the job can't change history, only your part in it | The exact odds; fixed history |
| 15 | 10 September | **Coll** arrives as the team comes down. As the lookout you meet him at the stairs; as the wheelman you watch his car pull up. He learns Maranzano is dead and leaves | Nerve; not every encounter is a fight |
| 16 | 10 September | **The drive**, back through the Holland Tunnel and across the Goethals: the only road from Manhattan to Staten Island runs through New Jersey | The map; lying low |
| 17 | September | **Staten Island.** The scout puts you up in a house on the island, and his family takes you in as an associate. Its Don resents you: his underboss's men lent you to Manhattan without asking him | Relationship and influence; family politics |
| 18 | Late September | **The Commission.** Luciano abolishes the boss of bosses and sets up the Commission, and Bonanno, aged 26, takes over most of Maranzano's family ([Joseph Bonanno](https://en.wikipedia.org/wiki/Joseph_Bonanno)). Manhattan now owes you a marker | Markers; the Commission |

| Outcome | Effect |
|---|---|
| **Clean** | The full marker with Manhattan. You lie low until the new year |
| **Seen** | A Maranzano man saw your face. The Queens family, Maranzano's own, starts out Hostile to you (§5.2), the heat takes longer to cool and Manhattan's offer comes later (§3.6) |
| **Hurt** | Weeks of healing on Staten Island. The marker still counts |

The Don's resentment echoes Mangano's at Anastasia's closeness to Luciano and Costello, "particularly the fact that they had obtained Anastasia's services without first seeking Mangano's permission" ([Vincent Mangano](https://en.wikipedia.org/wiki/Vincent_Mangano)). The scout's part echoes Gambino, who helped find the gunmen and became a soldier in Mangano's family after Masseria's death ([Carlo Gambino](https://en.wikipedia.org/wiki/Carlo_Gambino)).

### 3.5 Staten Island: the sandbox rise (route 1)

Staten Island in 1931 is part of the city but cut off from it. Its road bridges, the Goethals, the Outerbridge (1928) and the Bayonne (from 15 November 1931), all lead to New Jersey; Manhattan and Brooklyn (at 39th and 69th Streets) are reached by ferry until the Verrazzano Bridge opens on 21 November 1964 ([Verrazzano–Narrows Bridge](https://en.wikipedia.org/wiki/Verrazzano%E2%80%93Narrows_Bridge)). Rivals reach you only by ferry or through New Jersey, so you grow at your own pace. Nothing is scripted after the job: the guide suggests goals (get made, take a crew, win the Ferry, hold Fresh Kills) and the calendar supplies the pressure.

**Three threads run through the route:**

1. **The family is split at the top.** Its Don resents you, and its senior underboss's faction, the waterfront, brought you in. The waterfront's tax on every borough's dock trade (§7.2) gives the underboss money and men of his own, and the island leverage over every family long before Fresh Kills. Historically Anastasia was "nominally the underboss" under Mangano, and is believed to have had him killed in 1951 ([Vincent Mangano](https://en.wikipedia.org/wiki/Vincent_Mangano); [Albert Anastasia](https://en.wikipedia.org/wiki/Albert_Anastasia)). From soldier on both sides court you, and helping one costs you with the other. If the split hasn't broken before, it breaks in April 1951, and your side decides whether you rise or are purged.
2. **The family starts poor.** With no building material of its own it trades for everything (§11.1), on money from cars, nightlife and the waterfront's kick-up.
3. **Garbage becomes leverage.** From 1948 Fresh Kills makes the island the city's landfill, and every borough buys dumping space from you (§7.11).

| When | Beat | Typical rank | Teaches |
|---|---|---|---|
| Autumn 1931 | **Lying low.** Orders from any of the family's capos, and hustles on the side | Associate | Orders and hustles; associates work family-wide (§5.1) |
| Oct 1931 | **Capone is convicted of tax evasion.** The guide explains why you pay for your home and car in clean money | Associate | The lifestyle ceiling; clean money (§5.9) |
| 15 Nov 1931 | **The Bayonne Bridge opens**, a third road to New Jersey through Port Richmond | Associate | Routes change with history |
| 1932–33 | **Liquor landings at the island's dock; collections; your first arrest** and first lawyer | Associate | Heat; bail and trial; the hospital (§8.3) |
| 1933 | **Made.** The scout sponsors you; once the job's heat has cooled, Manhattan's offer follows (§3.6) | Soldier | Making; contracts; the protection rule (§9.1) |
| 5 Dec 1933 | **Repeal.** The family's speakeasies go legal or become numbers spots | Soldier | Black market to white; legal and front modes (§7.4) |
| About 1935 | **Your own crew** of twelve soldiers, a social club and storefronts in one neighborhood; hiring associates and recruiting at the bus station | Capo | Crews and roles (§5.4); fronts; laundering; raids |
| 1935 on | **The Ferry.** Whoever holds the St. George terminal controls who crosses | Capo | Special interests and ready strength (§7.6) |
| About 1939 | **A neighborhood seat**, a mansion and a barracks in the compound. Manhattan's offer closes | Underboss | Construction; precinct bribes; the compound (§10) |
| 1942–45 | **The war.** Chop shops and butcher shops boom, and dock cooperation with the Navy buys relief from waterfront heat | Underboss | Wartime black markets |
| Apr 1948 | **Fresh Kills opens** | Underboss or Don | Leverage and hold-up (§11.3) |
| 19 Apr 1951 | **The Don disappears**, historically on his underboss's orders. Back the underboss, claim the seat or defend the Don. If the underboss takes it, the waterfront and its tax merge into the family | Underboss | Succession and coups (§5.7) |
| 1953 | **The Waterfront Commission** licenses every man on the piers, and the waterfront loses its grip on the docks | Underboss or Don | Dock heat; a dock without the union (§7.2) |
| 25 Oct 1957 | **The new Don is killed** (historically Anastasia, succeeded by Gambino): a second chance at the seat | Underboss or Don | Coups; the Commission's sanction |
| 21 Nov 1964 | **The Verrazzano Bridge opens**: a road to Brooklyn, so the Ferry loses value, land booms and rivals can drive in | Don | The map changes leverage |
| 1996 | **The city takes on the carting cartel**, and garbage loses its black-market value | Don or heir | Diversify before reform comes |

### 3.6 Manhattan: the hard road (route 2)

The richest family, the Commission's founder and the reformers' main target: the harder route to the top, and the fastest.

**The offer:**

- **Who and when:** your Manhattan contact, once you are made and the job's heat has cooled, whichever is later; if you were seen on the job, perhaps not until you are a capo.
- **How long:** until the day you become a Staten Island underboss, or until Manhattan's Don stops being Friendly towards you (§5.2).
- **A sanctioned transfer.** A made man belongs to his family for life, so Manhattan's Don asks for you and Staten Island's agrees for a price Manhattan pays, and holds it against you: another of his men gone to Luciano. You keep your rank, soldier or capo; your crew, fronts, property and stash stay on Staten Island; your loyalty starts from zero, and half your respect comes with you. On the New Jersey story it is the only transfer there is (§2.5, §5.6).

**Climbing in Manhattan** follows the usual ladder (§5.3), but:

- **Heat.** Manhattan is La Guardia's and Dewey's main target from 1934 to 1937, with the city's highest city heat and bribe prices, and Dewey's investigations can take its capos and underbosses off the board, which also opens seats.
- **The tournament.** Its capos are the city's top earners, so its underboss seats take the most money.
- **No shelter.** Four families border Manhattan, so raids and ambushes are more common than on Staten Island.
- **The prize.** Steel, Wall Street, City Hall and the chair, and a seat some fifteen years before the Staten Island route's.

| Date | What happened | In the game |
|---|---|---|
| 7 Jun 1936 | Luciano is convicted of compulsory prostitution ([Lucky Luciano](https://en.wikipedia.org/wiki/Lucky_Luciano)) | Manhattan's Don is going to prison |
| 18 Jun 1936 | He is sentenced to 30 to 50 years and runs the family from prison through an acting boss, Genovese ([Vito Genovese](https://en.wikipedia.org/wiki/Vito_Genovese); [Frank Costello](https://en.wikipedia.org/wiki/Frank_Costello)) | The jailed Don picks an acting boss from his underbosses by claim score (§5.7). If it is you, you run Manhattan with a Don's powers, but he takes a share of the family's income and can veto your Commission votes |
| 10 Jan 1937 | Genovese flees to Italy, fearing a murder prosecution, and Luciano names his consigliere, Costello, acting boss | If the acting boss isn't you, the seat opens again; if it is, your strongest rival has just left the country |
| Oct 1938 | The Supreme Court refuses to review Luciano's case and Costello becomes boss, Luciano still powerful from prison | The acting boss becomes Don: if you, at about 27 |

**What it takes.** To be in the running on 18 June 1936 you must already be the Manhattan underboss with the highest claim score: made early, the offer taken as soon as it comes, capo by about 1934, which takes the full head start of street rep and every job played in person (§4.1, §5.3), and underboss by the spring of 1936 (§2.5).

**The trial is yours to shape.** From capo on the 1936 prosecution is flexible (§4.2): loyalty says help the Don's lawyers, ambition says let Dewey win. If the Don is acquitted, no seat opens.

**If you miss it,** you stay under Costello until the next seat opens, in 1957 at the earliest (§3.11), or make your own chance (§5.7).

### 3.7 Turning the job down (route 3)

- History goes ahead without you: four strangers do the job.
- **The Newark family is still on your racket.** Pay its cut, fight it alone or give up the racket. On 13 September Badami's underboss and a top member are found in Newark Bay and his family breaks apart, so a racket that held on is yours again ([DeCavalcante crime family](https://en.wikipedia.org/wiki/DeCavalcante_crime_family)).
- More New Jersey jobs introduce each family through its contacts, Bronx numbers runners, Queens cement haulers, Brooklyn pier men, Manhattan car buyers and the dealership's man from Staten Island, and each can end in an offer.
- With your clean car you can cross when you like, but no family stands behind you over there. Without the marker there is no Manhattan offer, though an ordinary offer from Manhattan can still come.
- **Or stay independent.** Outside the families you can buy the Jersey City dealership, run cabs in any borough until the medallions of 1937 (§7.5), buy property, and build a house, a mansion and in the end a compound of your own (§10.2). On their ground the families take protection, from about a tenth of your earnings for one business to about three tenths for an empire, and the bigger you get, the more they want you in, or gone: once your earnings pass a capo's, the family on whose ground you earn most makes you an offer, and if you refuse it squeezes you with raids, a price war and the police, and may in the end put out a contract (§9.1). If you join later you start as an associate with your street rep as a head start, and your businesses come with you, kicking up like any associate's and from capo making you an outsized earner (§5.3). All the while you keep the citizen's slow clock, so the whole city of the early 1930s is yours to play (§4.1).

### 3.8 Ellis Island: the open start (route 4)

You were made in Villabate and sent to serve the Brooklyn family, whose Don comes from the same town: Profaci was born there in 1897, and his family "may have belonged to the Villabate Mafia" ([Joe Profaci](https://en.wikipedia.org/wiki/Joe_Profaci)). After one scripted chapter your family's events (§3.11) and the calendar (§3.10) carry the story, and the guide suggests goals rather than steps.

| # | When | Beat | Teaches |
|---|---|---|---|
| 1 | Summer 1931 | **Cutscene.** A steamship in the harbor, the ferry to the island, inspection, and you are **held** over your papers or a record back home. After the 1924 Immigration Act, Ellis Island was mainly a detention station ([Ellis Island](https://en.wikipedia.org/wiki/Ellis_Island)) | The setting |
| 2 | Weeks 1–6 | **Work your way off the island.** Run messages, trade cigarettes, settle a dormitory dispute with your fists, translate for officials, help a detainee whose cousin is connected with the New Jersey families. Recruiters work the island, Brooklyn's most of all | Jobs, odds and respect, under heavy federal heat |
| 3 | 10 Sep 1931 | **The news reaches the island**: the boss of bosses has been killed by men dressed as government agents. On an island full of real ones, the recruiters change their tune | History beats; the Commission |
| 4 | Autumn 1931 | **Brooklyn comes for you.** The family's capo in Red Hook has your name from the old country and comes himself, offering to pay your way off (a lawyer's fee, your bond and your passage) and take you to Brooklyn. Profaci himself arrived in New York on 4 September 1921 ([Joe Profaci](https://en.wikipedia.org/wiki/Joe_Profaci)) | Offers; what a debt costs |
| 5a | | **Go where you were sent:** a Brooklyn associate owing the family a marker. The old country vouches for you, so Brooklyn can make you without waiting out the loyalty time (§5.3) | Markers |
| 5b | | **Pay your own way:** more island jobs, then the ferry to the Battery and any borough. You owe nobody, but the old country takes it as a slight and Brooklyn remembers it | Choosing a family |
| 6 | | **A free agent** until you accept an offer, taking jobs from every family; once you join one, switching costs loyalty time. While you join none, you can found your own (§3.9) | Playing every side |
| 7 | | **Naturalization**, a quest line. Until it is done a conviction can get you deported (§8.3). It is also where you can take an American name, Frank DeAngelo: the island's officials used the names on the ship's manifest, and immigrants changed their names themselves later, which from 1906 had to be documented ([Ellis Island](https://en.wikipedia.org/wiki/Ellis_Island)) | Legal status; an American name |

**Brooklyn's events**, if you take its offer:

| When | Beat | Teaches |
|---|---|---|
| 1931–33 | The olive-oil imports are your cover; every member pays a tithe of $25 a month; liquor runs | Food imports; the kick-up floor; loyalty |
| 1937 | Profaci orders an attempt on Newark's boss, and the Commission divides Newark | Why New Jersey stays neutral |
| 1940–41 | Murder, Inc. is exposed in your own borough | A shock to the market for hired soldiers |
| 1942–45 | Rationing; the Brooklyn Navy Yard grows to 75,000 workers | Food at its peak |
| 1950s | A marriage alliance with Queens: Profaci's niece marries the Bonanno boss's son | Alliances through the chapel (§10.2) |
| 1961–63 | The Gallo brothers revolt over the tithe and a murdered captain | A capo revolt |
| 6 Jun 1962 | Profaci dies; Magliocco succeeds him, then Colombo in 1963 | Succession |
| 1963–68 | Bonanno and Magliocco plot against the Commission and Colombo exposes the plot (1963); the Banana War follows (1964–68) | Plot, expose or stay out |

### 3.9 The sixth family (route 5)

You know how a family works from the inside, and nobody in America saw you take your oath. On this route you use both to found a family across the river, on ground none of the five may hold: the hardest road in the game, with the five, Brooklyn first, and the old country all against you.

**The history behind it.** D'Amico, also born in Villabate, "ran his own family based in Newark". A former Maranzano associate who plotted to take it over was murdered in 1935, and in 1937 D'Amico fled the country after an attempt on his life ordered by Profaci, and the Commission divided his territory "among the five families and the Badami's Elizabeth family" ([Gaspare D'Amico](https://en.wikipedia.org/wiki/Gaspare_D%27Amico)). Today the DeCavalcante family of New Jersey is considered by some to be the "sixth family" ([DeCavalcante crime family](https://en.wikipedia.org/wiki/DeCavalcante_crime_family)).

**How it opens:**

1. **Join no family.** The route stays open only while you have never been anyone's associate.
2. **Build your own operation** in New Jersey, as any independent can (§3.7), with associates you hire yourself (§5.6).
3. **Found the family** in Newark. As a man of honor you can make your own men, and no one else can found a family. From your first made man you are a Don, your street rep becomes your respect (§5.3), and the clock follows your family's size (§4.1).

**Building it:** your first made men are your own associates of Italian descent, or hired soldiers, who pass the usual tests (§5.3, §5.6) with you as sponsor. Until you name a capo you lead your soldiers yourself; with two pairs you can name a capo, and with two capos an underboss, up to the five's size (§5.4). Your family holds what its men can cover in New Jersey's four neighborhoods (§7.3), against the five families' crews.

**What it is about:**

- **Port Newark.** The port stays the dock owner's (§7.6), but whoever protects it decides who uses it. Win his protection contract and you can cut the five off from the only bulk source of illegal guns, or tax every shipment they take.
- **New Jersey stops being neutral when the five see your family.** Making men in secret doesn't give you away; showing them does. The day you take a whole neighborhood, hold more than about six storefronts, a capo's worth and more than an independent could, or take a storefront from one of the five, they know you have made men. From then any family may hold ground there, all five turn on you, and the Commission treats yours as an outlaw family, under the coalition rule from that day (§11.3).
- **Brooklyn leads the attacks.** You were sent to it and didn't come, and its Don takes that personally, as Profaci went after D'Amico.
- **The old country hunts you.** The hunt's level, on the old country's card, rises each season you don't pay and as your family grows, and each level is worse: the emissary's letters and demands, then a man sent to turn your recruits with hometown ties (§5.5), then money and gunmen behind Brooklyn's attacks, then the emissary himself. You can pay a tribute, pay it off for good, give it a share (a heroin channel through your dock, §7.2) or fight it. Its reach follows its fortunes at home: Mussolini's prefect Cesare Mori hit the Sicilian Mafia hard in 1925–29, and it re-established itself only after the Allied invasion of 1943 brought down the Fascist regime ([Cesare Mori](https://en.wikipedia.org/wiki/Cesare_Mori)), so until then the hunt can't pass its second level.
- **The tribute is a kick-up, and a trap.** As Don of the sixth family you pay the old country a kick-up from everything you make, as a Don takes one from his capos, and you can start before it asks, from the day you pay your way off the island. While you pay, the hunt cools and it leans on Brooklyn, so attacks from both come less often and with fewer men, but neither stops, and if you stop paying the hunt comes back as it was.
- **Ending the tribute takes business in the old country,** either way dearer than years of tribute. **Pay it off:** a lump sum buys the family that made you out of your affairs; its attacks stop for good, and Brooklyn's fall further, since Brooklyn loses Sicily's money and men, though they never stop. **Break it:** send money and men to take the family on in Sicily. Once you start winning there Brooklyn's attention at home rises, because its Don guards his family's claims on both sides of the ocean (§2.3); win and the kick-up ends. The old-country expansion makes Sicily a place to play (§3.12); without it, the business there is an operation you fund and follow through event cards.
- **The Atlantic City family comes north through your ground** in the casino years, Elizabeth first and then Newark, so you meet it before any of the five (§3.12).
- **The way out is recognition.** With the votes of three of the five Dons, won with favors, markers, fear or a share of the port, the Commission recognizes yours as the sixth family and gives it a seat. Recognition gives you a vote, makes a hit on your capos or underbosses a matter for the Commission (§9.1), ends your outlaw status, so the coalition rule judges you only by your power, and lets you stand for the chair. The old country's hunt goes on until the tribute ends.

| When | Beat | Teaches |
|---|---|---|
| Autumn 1931 | **You don't go to Brooklyn.** You pay your own way off the island and cross to Jersey City | Independence; the cost of a slight |
| Autumn 1931 | **The tribute.** Before the old country asks, you can start paying it a monthly share, which becomes its kick-up once you are a Don | What backing costs |
| 1931–36 | **An independent in New Jersey:** hustles, the fence, property, the dealership, cabs before the medallions | Legal money; the citizen's slow clock |
| Any time | **The emissary's first letter**, then his first visit | The hunt begins |
| When you are ready | **Your first associates in Newark**, then your first made man | Founding a family |
| When you show yourself | **New Jersey is no longer neutral** | Everyone turns on you |
| 1937 | **The partition.** If your family exists, the five families and the Elizabeth family move to divide it, as the Commission divided Newark's. If not, Newark is divided as recorded, the five families' Newark crews arrive under their real capos (§2.1), and you found yours among them | Surviving a coalition |
| Later | **Recognition, or ruin** | Diplomacy under siege |
| From 1978 | **The Atlantic City family moves north** (§3.12) | A second enemy on your own ground |
| After the chair | **The ballot**: you may run for office in New Jersey (§8.6) | A Don in the open |

### 3.10 The acts: one calendar for every route

Each act opens with a newsreel. Appendix A has every dated event; this table has the turning points.

| Act | Turning points | What changes in play | What opens up | Where the routes usually stand |
|---|---|---|---|---|
| **I. Last Call** (July 1931 – 1933) | The boss of bosses falls and the Commission is set up (September 1931). The GWB and Bayonne Bridge open, and Capone is convicted (October–November 1931). Mayor Walker resigns (1932). Beer is legal from April 1933; Repeal comes on 5 December 1933 | Liquor is a black market and every bar a speakeasy. Heat is mostly local; federal pressure comes from the Treasury and interstate laws. Gun shops sell everything, Thompsons included | Jobs, the car chain and liquor runs; the Associate and Soldier ranks | New Jersey: citizen, then a Staten Island associate, made around 1933, when Manhattan's offer follows. Ellis Island: off the island by the autumn |
| **II. The Reformers** (1934–1938) | La Guardia dumps the slot machines (1934), bans artichoke sales to break a racket (1935) and closes burlesque (1937). The gun act (June 1934). Dewey: Schultz is killed (1935) and Luciano convicted (1936). The Triborough Bridge (1936); the Lincoln Tunnel, taxi medallions, work on LaGuardia and the Marihuana Tax Act (1937); Newark divided (1937); gun dealers licensed (1938) | City Hall is harder and dearer to bribe, and city heat matters. Automatic weapons leave the gun counter for Port Newark. Taxi medallions go by borough. Weed is federal. From 1938 every gun sale is recorded | Capo: crews, fronts, raids and recruiting; legal bars | Staten Island: capo around 1935. Manhattan: the seat, June 1936 to October 1938. The sixth family: the partition (1937) |
| **III. World of Tomorrow** (1939–1945) | The Whitestone Bridge and the World's Fair (April 1939), LaGuardia (December 1939), the Queens–Midtown Tunnel (1940). Murder, Inc. exposed (1940–41). Rationing (1942–45), Operation Underworld, the Navy Yard at 75,000 workers | Rationing puts premiums on food, meat, gasoline, tires and cars, and no new civilian cars are sold from 1942. Steel goes to the war. Dock cooperation buys relief. The market for hired soldiers shrinks | Underboss: a neighborhood, a mansion and barracks, construction, precinct bribes and factories. The airport opens as a special interest | Staten Island: underboss around 1939, and Manhattan's offer has closed. Manhattan: Don |
| **IV. The Boom** (1946–1957) | Rationing ends and Luciano is deported (1946). Fresh Kills and Idlewild (1948). The Housing Act (1949). The Kefauver hearings (1950–51). Two Don seats change in 1951. The Waterfront Commission (1953). Ellis Island closes (1954). Containers at Port Newark and the Highway Act (1956). Costello shot, Anastasia killed and the Apalachin raid (1957) | Construction drives cement and steel. Garbage capacity becomes critical. Recruiting moves to the airport. Dock heat rises and the waterfront loses its grip on the piers. The FBI enters in 1957. With the optional closed books, nobody is made from November 1957 | Don, through a seat: the Estate, city contracts, a Commission seat, plots in other boroughs, the licensed arms factory, the Hudson ferry (§8.5) | Staten Island: Don in 1951 or 1957, or earlier by coup |
| **V. The Commission** (1958–1970) | The Dodgers leave (1958). Genovese convicted (1959). The Gallo revolt (1961–63). Profaci dies (1962). Valachi testifies (1963). The Verrazzano Bridge (1964). The Banana War (1964–68). The Hart–Celler Act (1965). The state lottery and Lucchese's death (1967). Title III and the Gun Control Act (1968). Genovese dies (1969). RICO, the Bank Secrecy Act and the Controlled Substances Act (1970) | The lottery squeezes numbers. Wiretaps make phone orders risky. RICO makes a Don liable for his crews' crimes. Banks report cash over $10,000. Guns cross state lines only through licensed dealers | The full city-builder layer; Commission diplomacy; a newspaper reading of your standing in 1970 (§3.12) | Every route: Don, or fighting for a seat |
| **VI. Empire** (1971 on) | Off-track betting and Colombo's shooting (1971). The fiscal crisis (1975). Gambino dies (1976). Casinos in Atlantic City (vote 1976, first casino 1978). The Lufthansa heist (1978). Galante killed (1979). Crack (mid-1980s). The Commission Trial and Castellano's murder (1985–86). Laundering made a crime (1986). Gotti convicted (1992). Times Square revives (from 1993). Background checks and the assault weapons ban (1994). Carting reform (1996) | Cocaine peaks. Laundering is a crime. Garbage is regulated. Shipping moves to the container docks of Staten Island and New Jersey. White markets dominate. From 1978 the Atlantic City family moves on New Jersey, which stops being neutral (§3.12) | Heirs; the expansions' storylines (§3.12) | Don, then your heir on the Ellis Island start |

**The Empire act** has fewer dated events, and the systems fill the years: successions as the AI Dons age as you do (§5.7), federal cases that build for years against the most visible family once RICO is law (§8.4), the white markets opening one by one, property cheap in the fiscal crisis and dear after it, and the cocaine trade. When a seat opens with no recorded successor, the claim scores choose an invented one (§2.6).

### 3.11 When each Don's seat opens

The dates seats opened historically (§4.2). From capo on, each is a contest decided by the claim scores of every underboss in that family, yours included (§5.7), and you can open one early by a coup, a prosecution or a rival's hit. Sources are in Appendix A.

| Family | When | What happened | Historical successor |
|---|---|---|---|
| Queens | 10 Sep 1931 | Maranzano is killed: the job | Bonanno |
| Manhattan | 18 Jun 1936 | Luciano goes to prison | Genovese, as acting boss |
| Manhattan | 10 Jan 1937 | Genovese flees to Italy | Costello, as acting boss |
| Manhattan | Oct 1938 | Luciano's appeal ends | Costello, as boss |
| Bronx | Feb 1951 | Gagliano dies | Lucchese |
| Staten Island | 19 Apr 1951 | Mangano disappears | Anastasia |
| Manhattan | 2 May 1957 | Costello is shot and steps down | Genovese |
| Staten Island | 25 Oct 1957 | Anastasia is killed | Gambino |
| Manhattan | 1959 | Genovese is convicted and runs the family from prison | An acting boss |
| Brooklyn | 6 Jun 1962 | Profaci dies | Magliocco |
| Brooklyn | 1963 | The Commission forces Magliocco to retire after his plot is exposed | Colombo |
| Queens | 1964–68 | Bonanno vanishes and the Commission replaces him; the family splits until he retires in 1968 | The Commission's choice |
| Bronx | 13 Jul 1967 | Lucchese dies | Corallo |
| Manhattan | 14 Feb 1969 | Genovese dies in prison | — |
| Brooklyn | 28 Jun 1971 | Colombo is shot | — |
| Staten Island | 15 Oct 1976 | Gambino dies | Castellano |
| Queens | 12 Jul 1979 | Galante is killed | — |
| Staten Island | 16 Dec 1985 | Castellano is killed | Gotti |

**Between seats.** The record holds few family events for the Bronx and Queens after the job, so each gets invented event chains built on its trades: for the Bronx, a war over a numbers bank or an election in a building-trades local; for Queens, a seized heroin shipment or a cargo-theft ring at the airport. Every family has some, so no stretch of years is empty, and none is presented as history (§15.5).

### 3.12 Endings

**How a storyline is won.** Each start is a storyline, won either way at any time:

- **The chair.** The Commission elects you chairman: you must be the Don of an intact family with the most family respect, and a majority of the Dons at the table must vote for you. The table counts Dons, not families, so a Don who holds two families has one voice. Allies and satellite families win the chair (§9.7).
- **The last Don.** Every other family is taken over or destroyed, and the Commission dissolves. Each conquest frightens the Dons who remain, and fear splits them: most vote together against you (§11.3), but a Don who fears you more than he trusts the others may seek an alliance. Which way each goes depends on the board (whose border you reach next, who is winning) and on your work on him: markers and favors pull him your way, and a show of force sends a weak Don to your side and a strong one into the coalition (§9.4). So conquest is a road you commit to, and the table can still turn your way.

**How it is lost.** You die before you win. Health events begin at about 60 (§5.7); from 80 any Commission meeting or sit-down you attend can be the one where rivals take advantage of an old man, and at 90 you die of old age. Prison with no heir, deportation and the destruction of your family also end it. **The witness** is the other way out: facing a long sentence you testify, as Valachi did in 1963, and from 1971 Witness Protection can hide you. It ends the storyline without a win.

**Your heir,** one of your underbosses, named once you are Don, takes over when you die (§5.7). On the New Jersey start you must win before you die, and the epilogue says whether he held the family; on the Ellis Island start you play on as your heir, with his own age, traits and skills, if he survives the takeover, and if he is killed your line and the storyline end.

**The epilogue** is a newspaper reading of the city when the storyline ends: your family, your heir, the families you made satellites or took, and how each real man's seat turned out. When RICO becomes law in 1970, a newspaper also reads your standing so far (a Don, a kingmaker who put a Don in his seat, or still climbing) without ending anything.

**After a win** the city builder plays on without a goal: Broadway, Wall Street and real estate, the garbage reforms and the cocaine years, and a waste-to-energy plant of your own (§7.11), until you die on the New Jersey start and through your heirs on the Ellis Island start. The sixth family's Don, once he has won the chair, can also run for office (§8.6).

**Expansions.** Each opens from a thread of the base storyline, and owning it turns that thread into a place to play (§13.3). Lansky brings the casino ones to every Don: as every family's money man he "had broader power in cities along the Atlantic Seaboard" ([Havana Conference](https://en.wikipedia.org/wiki/Havana_Conference)), and offers stakes in Havana from the 1930s, in Las Vegas from 1946 and in Atlantic City's casinos from 1978, once the Atlantic City family allows it or is beaten.

**Each needs a large investment, and men to hold it.** The Don takes the family's seat in a venue, and from Act III its capos and underbosses buy the venue's parts with their own money, up to four a venue, each paid back in proportion to what he put in. A part costs a year of the family's earnings in Havana, two in Las Vegas and four in Atlantic City, as the casinos grew dearer: the Flamingo, planned as a $1 million resort, cost $6 million, and sold for $10.5 million in 1960 ([Flamingo Las Vegas](https://en.wikipedia.org/wiki/Flamingo_Las_Vegas)). A part buys a share and a say more than a profit. It returns little while its venue lasts, and it can be lost: Havana's with the revolution in 1959, and Las Vegas's in 1979, when Operation Strawman, "an FBI investigation into hidden mob interests in Las Vegas casinos", exposes the skim at the Tropicana ([Tropicana Las Vegas](https://en.wikipedia.org/wiki/Tropicana_Las_Vegas)). Every venue also needs a capo and his crew posted there, out of the city. They live at the venue, not at the compound, so they leave the family's capo slots for its ground at home, and the family makes or hires men to fill their places (§5.4). So, after the running costs (§7.9), the expansions are the game's largest sink (§7.1), and a family that expands too fast spreads itself thin: fewer men hold its neighborhoods, compound and dock, rivals see the gap (§11.3), and its money is far away when a war comes (§9.4).

| Expansion | The thread that opens it | What it adds |
|---|---|---|
| **Atlantic City** | Nucky Johnson's resort town, run by "the political machine that controlled Atlantic City" until 1941 ([Enoch L. Johnson](https://en.wikipedia.org/wiki/Enoch_L._Johnson)); then the casino vote, when New Jersey "legalized casino gambling in Atlantic City in 1976, and the first casino opened two years later" ([Atlantic City](https://en.wikipedia.org/wiki/Atlantic_City,_New_Jersey)); then the Atlantic City family's march on New Jersey (below) | The casinos, and the Atlantic City family on its own ground. Its model, the Philadelphia family, was run by Bruno from 1959 until he was killed in 1980, amid claims on its territory by New York's Genovese family ([Philadelphia crime family](https://en.wikipedia.org/wiki/Philadelphia_crime_family)), and the man Bruno sent to oversee Atlantic City had a concrete company that "received business as developers built new casinos in the city" ([Nicodemo Scarfo](https://en.wikipedia.org/wiki/Nicodemo_Scarfo)) |
| **Havana** | Luciano's deportation (1946) and the conference held in Havana "during the week of December 22, 1946" ([Havana Conference](https://en.wikipedia.org/wiki/Havana_Conference)). "By 1936, Lansky had established gambling operations in Florida and Cuba" ([Meyer Lansky](https://en.wikipedia.org/wiki/Meyer_Lansky)) | Hotel casinos, until the 1959 revolution, when Lansky's businesses there were "nationalized and shut down" ([Meyer Lansky](https://en.wikipedia.org/wiki/Meyer_Lansky)) |
| **Las Vegas** | In 1946 Lansky "convinced the Italian-American Mafia to put Siegel in charge of Las Vegas" ([Meyer Lansky](https://en.wikipedia.org/wiki/Meyer_Lansky)), and the Flamingo's casino "opened on December 26, 1946" ([Flamingo Las Vegas](https://en.wikipedia.org/wiki/Flamingo_Las_Vegas)) | The Strip, and the investors behind it, such as Moe Dalitz at the Desert Inn ([Moe Dalitz](https://en.wikipedia.org/wiki/Moe_Dalitz)) |
| **Hollywood** | The studio shakedown: Bioff used his union to "extort millions of dollars from Hollywood film studios" ([William Morris Bioff](https://en.wikipedia.org/wiki/William_Morris_Bioff)) | Unions, studios and the Los Angeles family, which "reached its peak strength in the 1940s and early 1950s under Jack Dragna" ([Los Angeles crime family](https://en.wikipedia.org/wiki/Los_Angeles_crime_family)) |
| **Upstate New York** | Saratoga's racing season, and the Apalachin meeting of 1957 | Six places (below), and horse racing in depth: stables, jockeys and fixed races, beyond the base game's betting (§7.6) |
| **The old country** (Ellis Island only) | Founding the sixth family, and the tribute's trap (§3.9); on the Brooklyn route, the Palermo meetings of 1957 (below) | Sicily, and the family that made you |

**The Atlantic City family moves on New Jersey.** History leaves the trigger in place: under "longstanding Mafia rules, the Five Families could only come into Atlantic City with the Philadelphia family's permission", which Bruno would not give, and the dispute ended with his murder on 21 March 1980 ([Philadelphia crime family](https://en.wikipedia.org/wiki/Philadelphia_crime_family)). The game turns the question round. From the season after the first casino opens in 1978, rich on casino-era concrete, the Atlantic City family comes north by the same three stages as any family (§10.4): Elizabeth, then Newark, Jersey City and Hoboken. The day it opens its first hideout there, New Jersey stops being neutral and any family may hold ground in it (§11.3). A family can fight it, deal with it (its permission is the price of an Atlantic City stake) or let it come. In the base game the contest plays out in New Jersey's four neighborhoods; the expansion carries it south.

**How each storyline meets them.** Every Don gets Lansky's stakes and Siegel's thread: Siegel left New York for California in 1936, sent "with developing syndicate-sanctioned gambling rackets with Los Angeles family boss Jack Dragna" ([Bugsy Siegel](https://en.wikipedia.org/wiki/Bugsy_Siegel)), which opens Hollywood to whoever backs him. Each route also meets some first:

| Storyline | Its first threads |
|---|---|
| **Staten Island** (route 1) | **Upstate:** after Anastasia is killed in October 1957, the Apalachin meeting is "held to discuss … dividing the illegal operations controlled by the recently murdered Albert Anastasia" ([Apalachin meeting](https://en.wikipedia.org/wiki/Apalachin_meeting)), so your family's rackets are on the table, and Barbara's country opens with the meeting |
| **Manhattan** (route 2) | **Havana:** Luciano "reportedly convened" the conference ([Havana Conference](https://en.wikipedia.org/wiki/Havana_Conference)), so Manhattan's Don is called first. **Las Vegas:** Costello's slot partner Kastel supervised the building of the Tropicana until the Gaming Control Board's suspicions made him sell his interest early in 1957, and a month after it opened a note of its earnings was found on the wounded Costello ([Frank Costello](https://en.wikipedia.org/wiki/Frank_Costello); [Tropicana Las Vegas](https://en.wikipedia.org/wiki/Tropicana_Las_Vegas)). **Upstate:** Luciano's Chicago Club at Saratoga. **Atlantic City:** the Genovese family's claims on Philadelphia's ground |
| **Free agent** (route 3) | The threads of the family you join. **Atlantic City**, if you stay independent: the march north reaches the New Jersey businesses you own |
| **Brooklyn on the Ellis Island start** (route 4) | **The old country:** the family that made you calls on you in October 1957, when "top American and Sicilian mafiosi" met in Palermo and Bonanno and Luciano suggested that the Sicilians form a Commission of their own ([Sicilian Mafia Commission](https://en.wikipedia.org/wiki/Sicilian_Mafia_Commission)); a capo or better goes as Brooklyn's man. **Upstate:** the Catskills, where the exposure of your own borough's Murder, Inc. brought murder indictments (below) |
| **The sixth family** (route 5) | **The old country:** the tribute's trap (§3.9). **Atlantic City:** the march north reaches your ground first |

Joining Queens brings its own: its Don's cousin Magaddino ran Buffalo ([Salvatore Bonanno](https://en.wikipedia.org/wiki/Salvatore_Bonanno)), so Buffalo and Niagara Falls are its first Upstate places. A family occasion can bring any thread forward (§5.11).

**Upstate New York, six places:**

| Place | Why |
|---|---|
| **Saratoga Springs** | The racing capital and a casino town. Rothstein opened the Arrowhead Inn in 1917, and in the 1930s and 1940s Luciano ran the Chicago Club and Lansky the Piping Rock Club ([Saratoga Springs](https://en.wikipedia.org/wiki/Saratoga_Springs,_New_York)). The track's "first parimutuel betting machines were installed in 1940" ([Saratoga Race Course](https://en.wikipedia.org/wiki/Saratoga_Race_Course)) |
| **Albany** | The state capital and a political machine: Dan O'Connell, the "longtime leader of the Democratic Party political machine in Albany County", won the city for his party in 1921 ([Daniel P. O'Connell](https://en.wikipedia.org/wiki/Daniel_P._O%27Connell)). Legs Diamond was shot dead there in December 1931, after trials in Catskill ([Legs Diamond](https://en.wikipedia.org/wiki/Legs_Diamond)) |
| **The Catskills** | The resorts of the Borscht Belt, and Murder, Inc.'s country: its exposure brought murder indictments "in upstate Sullivan County (Catskills)" ([Borscht Belt](https://en.wikipedia.org/wiki/Borscht_Belt); [Murder, Inc.](https://en.wikipedia.org/wiki/Murder,_Inc.)) |
| **Binghamton and Apalachin** | Joseph Barbara, "caporegime of the Southern New York Tier territory of the Buffalo crime family", hosted the 1957 meeting at his home ([Joseph Barbara (mobster)](https://en.wikipedia.org/wiki/Joseph_Barbara_%28mobster%29); [Apalachin meeting](https://en.wikipedia.org/wiki/Apalachin_meeting)) |
| **Utica** | Three Utica mafiosi were reported at Apalachin, and the Journal American called the city the "Sin City of the East" ([Utica](https://en.wikipedia.org/wiki/Utica,_New_York)) |
| **Buffalo and Niagara Falls** | Magaddino's family: he was an original member of the Commission in 1931, which gave his family Ontario, so the border is its smuggling route ([Buffalo crime family](https://en.wikipedia.org/wiki/Buffalo_crime_family)) |

## 4. Time and history

### 4.1 The clock

**Real time with pause,** at ×1, ×2 and ×4. A job you play in person runs at ×1, and ×2 and ×4 speed up the time between jobs and any job you leave to run automated (§6.1). The game pauses itself for offers, arrests, attacks and major events.

**The clock follows your standing.** A citizen lives day to day and a Don thinks in years. Inside a family your standing is your rank, and each promotion speeds the clock up. Outside one it is what you run: alone, you keep the citizen's clock however rich you get, and a family of your own moves up the same scale as it grows, to the capo's speed with your first crew, the underboss's with capos under you and the Don's with underbosses (§3.9). A short newsreel marks each change.

| Rank | One game day at ×1 | Typical span on the Staten Island route | Real time at ×1 (rough) |
|---|---|---|---|
| Citizen | 100 s | July to 10 September 1931 | 2 h |
| Associate | 30 s | September 1931 to late 1933 | 6–7 h |
| Soldier | 20 s | 1934 to the spring of 1936 | 5 h |
| Capo | 10 s (a week in about 70 s) | 1936–39 | 3–4 h |
| Underboss | 5 s (a month in about 2.5 min) | 1939 to the early 1950s | 6 h |
| Don | 3 s (a month in about 1.5 min) | to 1970, then the Empire act until the storyline ends | 6 h, then about 3 h a decade |

The campaign runs about 29 hours to 1970 at ×1 and about three more each decade after, less at the faster speeds. **The acts follow the calendar and the chapters follow your rank,** so a quick climber reaches each rank earlier in history and a slow one later. The Manhattan route (§3.6) needs a fast climb and then spends more time at the Don's speed, so it runs shorter.

**The best case** (design values, from a simulation of 400 players for each way of playing, §13.1). The table's spans are a typical player's, who plays about seven jobs in ten in person. Playing every job in person and planning month to month, you are made about a year sooner, in late 1932, and reach capo in early 1935, after about 10 hours; with the full head start of street rep (§5.3), capo comes in mid-1934, in time for Manhattan's arc (§3.6). Leaving every job to run automated puts capo in early 1938, after about 6 hours of real time at ×4.

**How you plan follows your rank.** A citizen, an associate and a soldier plan month to month: an associate's month is 15 minutes at ×1, about three orders played, and a soldier's 10 minutes, one or two contracts. A capo plans week to week, a week in about 70 seconds, as his pairs come back and his kick-ups fall due (§5.4, §7.9). An underboss and a Don plan month to month and season to season, and leave most of their crews' work to run automated, to make the most of the family's industries (§6.1). At every rank time is what you spend most carefully: the same score twice in a month draws more heat each time (§8.1), so a month is best spent on different jobs in different places, each worth its minutes.

**The four seasons are New York's:** winter from 1 December, spring from 1 March, summer from 1 June and fall from 1 September, 13 weeks each. Everything the game counts by the season or the quarter, such as tax heat and the property tax (§2.4, §8.4), turns with them, and so does the weather on the roads (§12.4).

**Time and progress move together.** The citizen's day is the slowest on purpose: an independent who reaches everything a citizen can own (§3.7) has spent only a few game years doing it, so the whole city of the early 1930s, Prohibition's last years included, can be played before the clock moves on.

### 4.2 Fixed and flexible history

- **Fixed: the world's rules,** on their real dates whatever you do: laws (Repeal, the gun acts, the Marihuana Tax Act, wiretap orders, RICO, the Bank Secrecy Act); mayors and reforms; bridges, tunnels, airports and other openings; the war and rationing; legal gambling (the lottery, off-track betting, Atlantic City); garbage and the port (the city's incinerators, Fresh Kills in 1948, containers at Port Newark in 1956).
- **Flexible: people.** Mafia events (convictions, killings, coups, successions and wars between families) are scheduled on their real dates as *pressures*. Until you are a capo they play out as recorded; after that their outcome depends on the world and on you. The 1936 prosecution of Manhattan's Don, for example, succeeds or fails by Manhattan's heat, its lawyers and witnesses, and what you do (§3.6). Each Don's seat opens on its historical date unless something opens it sooner (§3.11).
- **Background:** context that changes no rule, such as Luciano's death in Naples in 1962, arrives as news.
- **Built on schedule, profit up for grabs.** The city opens each new special interest (an airport, the landfill) on its historical date; who wins the contracts, controls the site and takes the bonus is open (§10.1).
- **Rumors.** City Hall contacts leak upcoming projects early, so a well-connected underboss can buy land around a future airport or fairground before the announcement.

### 4.3 Black market to white market

Every market follows its real legal history, dated in Appendix A; what each is worth to you in each era is design (§11.1).

| Market | In July 1931 | What changes, and when | In the game |
|---|---|---|---|
| **Liquor** | Illegal. National Prohibition has been in force since 17 January 1920, and rum row lies offshore | 7 April 1933: beer and light wine become legal. 5 December 1933: Repeal. 1934: the State Liquor Authority licenses bars and distributors | The first black market. From Repeal it is white, sold through licensed bars, and licences can be bribed for |
| **Numbers** | Illegal | Never legalized. The state lottery (1967) and off-track betting (8 April 1971) compete with it | Black throughout; demand falls in 1967 and again in 1971 |
| **Slot machines** | Illegal but everywhere: Costello ran 25,000 | 1934: La Guardia seizes them and dumps them in the river | Contraband in the city from 1934 |
| **Bookmaking** | Illegal | 8 April 1971: off-track betting opens in New York City. 2018: the Supreme Court strikes down the federal ban on sports betting | Black throughout; off-track betting takes much of the horse trade from 1971 |
| **Casinos** | Illegal backroom games | 2 November 1976: New Jersey votes for casinos in Atlantic City. 26 May 1978: the first one opens | Black in New York; white in Atlantic City from 1978 (§3.12) |
| **Nightwork** | Illegal. Taking women across a state line for it is a federal crime (Mann Act, 1910). Dancing in a bar or club needs a city cabaret licence (1926) | 1937: burlesque loses its licences. 1940–67: performers and staff need police cabaret cards. 1960s to the early 1990s: Times Square's seediest years. From 1993: its revival | Always black. The legal nightlife around it needs licences and cards, which are bribe points |
| **Weed** | Illegal under state law since 1927 | 1937: federal control (Marihuana Tax Act). 1970: the Controlled Substances Act. 1977: New York decriminalizes small amounts. 2021: New York legalizes it | Black throughout the campaign; demand rises from the 1960s |
| **Heroin** | Illegal (Harrison Act, 1914) | The French Connection from the 1930s, peaking in the 1960s. The Pizza Connection, 1975–84 | Black throughout; peaks in the 1960s |
| **Cocaine** | Illegal (Harrison Act, 1914) | Crack from the mid-1980s | Black throughout; peaks in the 1980s |
| **Garbage** | A legal trade run as a cartel | 1948: Fresh Kills. 1996: the city's Trade Waste Commission takes on the carting cartel | White on paper, black in practice, until 1996 |
| **Stolen cars** | Illegal. Taking one across a state line is a federal crime (Dyer Act, 1919) | 1942–45: no new civilian cars | Black; worth most in the war |
| **Ration stamps** | — | 1942–45: rationing of food, tires, gasoline and cars | A wartime black market |
| **Taxis** | Legal, open competition, with up to 30,000 drivers in the Depression | 1937: the Haas Act creates medallions and caps the licences | White. Open to anyone until 1937, then scarce (§7.5) |
| **Guns** | Legal at retail, Thompsons included. New York requires a licence for any gun small enough to conceal (Sullivan Act, 1911) | 1934: machine guns, sawn-off guns and silencers taxed and registered. 1938: dealers licensed, with customer records. 1968, 1986, 1994: further limits | Gun shops evolve rather than vanish, and the black market grows beside them (§7.10) |
| **Laundering** | Not a crime | 1932: Lansky's Swiss accounts. 1970: banks report cash over $10,000. 1986: laundering becomes a federal crime | Short of capacity early, and on Staten Island until 1958; dearer from 1970 and a crime from 1986 (§7.8) |

What this does to the game:

1. **Every family gets a golden age:** the Bronx early (numbers, wood), Brooklyn in the war (food), Queens and Staten Island in the middle years (cement, heroin, garbage) and Manhattan late (steel, Wall Street, cocaine), so the game doesn't settle on one winner.
2. **Your portfolio has to change.** Repeal (1933), the lottery (1967), off-track betting (1971), Atlantic City (1978) and carting reform (1996) each turn a black market white or shrink it, and a family that never moves into legal business slowly starves.
3. **The law grows with you,** from precinct cops to the Treasury, the FBI, wiretaps and RICO (§8.4), so the late game never coasts.
4. **The map changes leverage.** Bridges, airports, the landfill and container shipping change who controls which route, and when.
5. **Aging makes succession real.** A protagonist of about 20 in 1931 is about 59 in 1970, so grooming an heir is a late-game system (§5.7).

### 4.4 The timeline

Appendix A lists 188 dated events from 1910 to 2021, grouped by act, each with its kind (§4.2), what happened, what it does in the game and its source. Each becomes a newspaper front page, a radio bulletin or an event card on its date.

- **How it was checked.** Every event cites at least one saved source, and a script confirms that the source states its key facts: the date, the names and the numbers. All 188 pass.
- **The invented beats** were read against the same record for plausibility: who held each place and racket in 1931, the laws then in force, and how far each faction could reach in its years (§3.3, §3.9, §7.10).
- **What it doesn't cover:** design choices with no dated source, such as transfers of made men between Dons (§2.5).

## 5. People

### 5.1 The ladder

| Rank | How you get it | What you do yourself | Who you command | Protection and switching | Kick-up |
|---|---|---|---|---|---|
| **Citizen** | Start in New Jersey or on Ellis Island | Jobs for cash and goods, mostly turning resources into money: selling, stealing, recruiting. Outside a family you can also buy property and businesses (§3.7) | Nobody, unless you hire associates of your own (§5.6) | Unaffiliated: anyone can hurt you and nobody avenges you | None |
| **Associate** | Accept a family's offer | **Orders** from the family (paid upfront; the goods go to the family) and optional **hustles** (§5.9): car theft, collections, deliveries, numbers, selling, recruiting. Associates work **family-wide**: any capo, underboss or the Don can give you an order | Nobody | **Not protected.** **You can't refuse an order**: a refusal costs loyalty and respect, and repeated refusals get you cut loose or worse. You can change families, at a cost in loyalty time. **Moonlighting** for another family costs loyalty and respect if caught | On every hustle |
| **Soldier** (made) | Respect and loyalty thresholds, a sponsor and the induction (§5.3) | **Contracts**, which are also orders: guard duty, collections, hijacking, racketeering, bribe deliveries, intimidation, arson, hits. Optional hustles | Associates you bring onto a contract | **Made for life.** Killing you is a grievance your family answers in kind or takes to the Commission, not a war (§9.1). You change families only by a transfer between Dons or by defecting to a capo's seat another family offers (§5.6) | On every hustle |
| **Capo** | Respect and loyalty, and the Don's approval | **Controls a neighborhood** from your social club, the crew's headquarters (§5.4). Runs fronts and legal businesses as an **independent earner**, protects the turf, raids rival fronts **inside your own territory**, and recruits at the hubs (§5.6) | A **crew of twelve soldiers** in six slots (§5.4), the associates he hires, and the family's associates for single jobs | Killing you risks war (§9.1). You change families only by a transfer between Dons | Weekly |
| **Underboss** | Out-earn the other capos, plus the Don's appointment when a seat opens; in a conquered borough, the Don's choice (§10.4) | Expands fronts, buys businesses, builds and demolishes, builds farms, fisheries and factories, bribes the local precinct, and sets up the supply chains that feed the neighborhood (§7.2). Gets a compound mansion and a barracks | One neighborhood and its one or two capos (§5.4) | Killing you risks war. Can't change families. Can **flip on the Don** (a coup) | Weekly |
| *Consigliere* | Appointed by the Don; an AI character, not a rank you can hold | Advises the Don and relays his orders | — | — | — |
| **Don** | A succession contest (§5.7) | Appoints every position and names an heir, sets kick-up floors and family values (§7.12), wages war and orders every raid outside the family's ground (§9.1), runs espionage and sabotage, conducts diplomacy, funds campaigns (§8.6), wins city contracts, builds housing and upgrades the family's buildings (§10.6), **buys plots in other boroughs** (§10.4), **makes satellites of other families or takes them over** (§9.7), handles the authorities. Gets the Estate | The whole family | Killing you demands an answer at the Commission (§9.1) | Receives |

**Capos are independent earners.** A capo chooses his own rackets, fronts and crew jobs, and takes orders only in a war. His underboss can ask for help, such as a raid or extra guards; saying yes builds trust and lowers suspicion, but promotion comes only from earnings.

**Rank caps the work.** Your rank sets the highest job tier you can take (§6.2). Low-tier orders go to associates, and by custom made men don't do associate work, so promoting your best car thief costs you a car thief.

**Grades.** Each made rank has grades: soldier I to X, capo I to V, underboss I and II, and the Don one, the top. A promotion starts a man at the first grade of his new rank. He is eligible for the next on respect and loyalty: 125 respect earned on the family's work, done or led, since his last raise for each grade he already holds, about ten contracts a grade (125 from soldier I to II, 1,125 from IX to X), and at least a season served at his grade. For grades his respect counts by his age, from ×0.75 under 25 to ×1.5 from 45, and ×1.25 on his role's best work (§5.4) and again on work his traits help (§5.5); hustles earn none. The man above him decides: a capo raises his soldiers, the Don his capos and underbosses. Steady work takes a soldier from I to X in about fifteen years. Hired soldiers hold soldier grades too, raised by their capo; associates and citizens have none. A grade counts in the odds of every job a man works or leads, and for more each act (§6.3, §6.7), so late in the game a family keeps its odds up by raising the right men, with the traits the work needs. Each grade adds a twentieth to a man's pay for each contract and standing post, or to a hired soldier's wage (§7.9).

### 5.2 Stats

The player and every unit use the same model.

| Stat | Scope | Earned or lost by | Used for |
|---|---|---|---|
| **Street rep** (0–100) | You, and anyone outside a family | Jobs, hustles and visible success outside a family; frozen while you are in one | Family offers; outside a family, recruiting and diplomacy; a head start on joining or founding a family (§5.3) |
| **Relationship** (five bands, below) | Every leader and party with every other | Who the party is; acts such as an alliance or a war; influence | What a party will do for you or against you |
| **Influence** (0–100) | Each person you deal with: each family's Don, underbosses and capos, the waterfront's boss and each dock's foreman, the dock owner, each precinct captain, City Hall, the police commissioner, judges and district attorneys, politicians, federal agents, each hospital's owner and, on the Ellis Island start, the old country | Raised by favors, gifts, bribes, campaign money (§8.6), markers kept, jobs done for him, shared rackets and low dock rates; lowered by harm; fades each season if untended | Prices, favors, votes, permits, the police's pace, arrests, trials, takeovers (§9.7), whose cargo each dock lands (§7.2) and who guards you at an occasion (§5.11) |
| **Respect** | Each man, within his family | To soldier: each order completed, weighted by its **difficulty** (§6.7). From capo up: each season, his kick-ups against his peers', the jobs he leads and the responsibilities of his seat. As Don: his acts (§7.1). Hustles don't count | Promotion to soldier and capo; claims to the Don's seat; family respect |
| **Loyalty** | Your family | Each order **completed for the family** (a count) and time served; drops when you work for another family. Hustles don't count | Promotion to soldier and capo; your bosses' trust |
| **Earnings** | Rolling 13 weeks | Net earnings plus kick-ups, ranked against your peers | Promotion to underboss; claims to the Don's seat |
| **Family respect** | The family | Set by the Don's respect, less a small deduction for each made man below his rank's line (§7.1) | Commission votes and the chair, diplomacy, recruiting, deterring attacks at an occasion (§5.11) |
| **Morale** (0–100) | The family, in a war only | Jobs against the enemy and ground taken; men lost, high kick-ups, raids lost, attacks on its property (§9.4) | Strength in a fight and the war's attrition (§9.4) |
| **Public perception** (−100 to +100) | Each family in each borough where it is active | Harm to citizens and gouging; peace, fair dealing and good deeds (below); its citizens' contentment (§7.3), the borough's newspaper (§7.5) and goodwill such as the Bronx Zoo (§7.6) | Bribe prices for the precincts and the city's police (§8.2) |
| **Heat** | You, the neighborhood, the family | Violence, visible crime, unexplained wealth (§8) | Arrest and raid odds; bribe prices |
| **Skills and grade** | Each unit | Skills rise with every job, hustle, fight and drive (§5.5); grades as in §5.1 | Odds and speed; command (§6.3) |
| **Health, legal status, age, origin** | Each unit | Wounds and healing; arrests, convictions and naturalization; the years; where he came from | Odds and outcomes; starting loyalty (§5.5) |

**AI men** earn respect and grades by the same rules, and one with a past, at the start or arriving mid-game, starts in the middle of his rank's range for both.

**Relationships** come in five bands. Each party starts in one by who it is, and a family's leaders share its band unless history splits them (§2.2):

| Band | Who, by default | What it means |
|---|---|---|
| **Allied** | Your own family; families and factions allied to it; its satellites (§9.7) | Backing, votes, warnings and favors |
| **Friendly** | Associates and hired soldiers in your pay; anyone your influence has won | Good prices; a friend for a takeover (§9.7) |
| **Neutral** | Most citizens; families with no tie to yours | Business as usual |
| **Distant** | City Hall and the police, unless history ties them to the family; families at odds with it | Dearer prices; no favors |
| **Hostile** | Enemies at war; anyone betrayed | Refuses deals; tips off rivals or the police; sets ambushes |

- **Only acts make a party Allied or Hostile:** joining a family, an alliance, a marriage or a satellite; a war or a betrayal. A peace ends Hostile.
- **Influence warms the rest:** 40 makes a party at least Neutral, and 60, the friendship threshold, at least Friendly. As influence fades, the band cools again.
- **History sets the exceptions.** Manhattan's family starts Neutral with City Hall, whose ear it has (§7.14).

**Influence** is your weight with a person, from 0 with a stranger to 100. What you do to a man moves your influence with him in full, with the people around him (his family's leaders and allies, or an official's office) a quarter as far, and with those against him a quarter as far the other way. Every leader, AI or not, holds a relationship and influence with every other, so the AI families' diplomacy runs on the same numbers as yours (§11.5).

**Public perception** is how a borough's citizens see a family, and exists only where the family is active. Its first activity there (a business, a hideout, a plot or its crews' jobs) makes a first impression of about −10, unless it has counters lined up: a friendly newspaper, gifts to the neighborhood, or jobs for its people. If the family leaves, its perception there fades over a few years. A family can court it in the open: in 1970 Colombo's Italian-American Civil Rights League drew 50,000 people to its first Italian Unity Day rally in Columbus Circle ([Italian-American Civil Rights League](https://en.wikipedia.org/wiki/Italian-American_Civil_Rights_League)), and Gotti became known as "the Dapper Don" for his clothes and his outspoken manner "in front of news cameras" ([John Gotti](https://en.wikipedia.org/wiki/John_Gotti)). What moves it (design values):

- **Harm lowers it:** 2 for each citizen hurt in a fight, raid or hit, doubled in broad daylight (§12.3); 4 for any violence at a restaurant, where families eat; 2 for each truck driver a hijack crew hurts, to hurry him or for nothing (§6.6); 1 a season for shops priced well above the market.
- **Fair dealing and good deeds raise it:** 1 a season for the family's shops priced at the market or below; 1 for each plot or business bought from a citizen at a fair price or better; 2 a season for selling below the market in hard times such as rationing; 1 for each load of spare food given to the poor of the slums, up to 5 a season in a neighborhood (§7.2); and gifts to the parish and its feasts (§5.11).
- **The newspaper steers it:** the family that owns a borough's paper can raise its own perception there by 2 a season, or lower a rival's by 2 (§7.5).

What good deeds and the newspaper win fades by half over a year; harm fades half as fast.

### 5.3 Promotion

| Step | Rule | Test (design values) |
|---|---|---|
| Citizen → Associate | Enough street rep that a family makes an offer | Street rep of at least 20 and a contact link to that family; in the main story the job itself is the link (§3.4) |
| Associate → Soldier | Respect (job difficulty) plus loyalty (job count) | Respect of at least 100 and loyalty of at least 25 orders or 6 months; a sponsor; an open place; Italian descent. On the Ellis Island start Brooklyn waives the loyalty test, because the old country vouches for you. With the optional closed books, nobody is made between November 1957 and 1976 |
| Soldier → Capo | Respect plus loyalty | Respect of at least 400 and loyalty of at least 60 contracts or 2 years; the Don's approval; a free crew |
| Capo → Underboss | Money: out-earn your peers | One of the top two capos by 13-week earnings and kick-ups; an underboss seat opening through death, prison, promotion or demotion; the Don's appointment |
| Underboss → Don | Money plus succession | A seat opens (§3.11) and your claim score is the highest (§5.7). Rivals can contest it in a succession war |
| Grade to grade | Successes at your grade, and the say of the man above you | As in §5.1 |

**Street rep from before you joined.** On joining a family, half your street rep becomes respect and a tenth becomes orders of loyalty, at most 50 of the soldier test's 100 respect and 10 of its 25 orders: the street can vouch for you but can't serve for you. Your street rep is then frozen, and comes back where it stood if you leave or are cut loose. Founding a family turns all of it into your respect as its Don (§3.9). An independent who joins still climbs from associate, but his businesses count as his earnings, so from capo the earnings test favors him (§3.7).

**The out-earn-the-boss twist.** Out-earning your peers gets you promoted. Out-earning the Don's own take makes him suspicious, unless your kick-ups are generous, and high suspicion brings reassignment, surveillance or worse.

### 5.4 Crews and roles

- **Six capos per family at the start**, posted by neighborhood, at most two to one. A capo **controls** his neighborhood from his social club there, his crew's headquarters (§10.5): his crew collects its protection, runs its rackets and answers its raids, under its underboss. One goes to each of the four underboss neighborhoods; a fifth to the special-interest neighborhood, for the ready strength control takes (§7.6); a sixth to the compound's neighborhood as the **garrison**, since the compound must always be held by at least one capo and his crew (§10.2). In a war the garrison is the Don's flex, sent where a second capo is needed, once another crew holds the compound. **Every capo keeps his headquarters** and can be stationed wherever his underboss or the Don needs him: another neighborhood, the dock, a special interest, a venue, or one of the compound's buildings, some of which work better with a capo stationed there (§10.2).
- **A neighborhood without its capo**, killed, jailed or moved, is **unguarded** (design values): its protection and rackets pay half until a capo takes it, and a rival leaning on its locals does so twice as fast (§10.4).
- **More crews need more room.** Every crew is quartered at the compound, two to a barracks (§10.2), so the four barracks hold eight. A seventh and an eighth capo come with ground to hold: a neighborhood taken, run by a capo until the whole borough is taken (§10.4); a dock (§7.2); or the family's crew outside its borough (from 1937 its Newark crew, §2.3). A crew posted at an expansion's venue lives there instead (§3.12). Beyond eight, new wings make room for more barracks, and a conquered borough's compound quarters crews of its own (§10.2). A new crew starts with whatever men the family can make or hire, at low grades, so a family that grows faster than it can raise men spreads itself thin (§7.1).
- **Twelve soldiers per crew,** in six slots of two, each a **soldier pair**: 36 slots and **72 soldiers** for a full family. Each slot has a role: its men train together, usually take their contracts together and fill a job's places together, where their traits combine (§5.5). A crew starts with a pair in each role, made soldiers, hired soldiers (§5.6) or one of each.
- **Two men is the smallest assignment,** so soldiers go out in pairs (design values): a one-place contract takes the pair, the partner as its lookout (+5 power, §6.7) and both paid; two places take one pair; three, a pair and an associate or a hired soldier; four, two pairs. A pair down to one man is made whole by making an associate or recruiting a soldier at a hub, or, where it suits, by hiring one (§5.6).
- **Losses thin a slot rather than empty it.** A man killed, wounded, jailed or arrested leaves his slot short, and it works at reduced strength until he is back or replaced (§5.6). When the books are closed only a hired soldier can replace him, so a family's made men dwindle (§5.3). So a war wears a family down over seasons instead of ending in one fight.
- **Each capo trains his own men,** and can retrain a slot into another role at his barracks, in a season and for money, so a crew can lean towards what its ground needs, keeping at least two roles.
- **Associates are hired, not made.** They hold no crew slot and don't count in family respect. Whoever runs an operation hires as many as he needs and can pay (§5.6): a capo for his fronts and rackets, an underboss for his neighborhood's production, warehouses and trucks, the Don for the family's supply chain. They run fronts and production, staff the warehouses, drive the trucks and deliveries, work numbers and the street rackets, and take the family's associate-tier orders, such as scouting and recruiting (§6.5). They are Friendly while paid (§5.2), and harming one needs no sanction. Associates sent out together take an order as one unit, as Burke's did, under the strongest of them (§5.5). Soldiers fight and associates work, so a family's strength is its made men and its reach the associates it can pay.
- **Three cars to an assignment.** A capo sends at most three cars, four men to a car, on one assignment: his whole crew. A bigger battle takes several capos, under an underboss or the Don. In fights and raids every man in the cars fights; other jobs use their places. The cars come from the family garage (§10.2): a better one adds to its men's power and turns some arrests into getaways, an armored one cuts casualties (§6.3), and a stolen one can't be traced to the family but is stopped half the time at a crossing (§8.5).

| Role | Best at | Prefers (§7.10) | In a street fight (§9.5) |
|---|---|---|---|
| **Muscle** | Collections, protection, guard duty, intimidation | Melee, shotguns | **Holds the door:** beats Wheelmen, and a post or front he guards loses fewer men |
| **Shooters** | Hits, war, raids | Rifles, pistols | **Marksmen:** beat Muscle, and are better than average with every gun |
| **Wheelmen** | Car theft, smuggling, getaways, drive-bys | Machine guns, explosives | **Drive-by:** beat Shooters; the first round from a moving car is theirs, and some arrests become getaways |
| **Earners** | Bookmaking, numbers, loansharking, front revenue | Pistols, melee | Half strength. **Hidden cash:** a robbery of a front he runs takes half as much |
| **Fixers** | Bribes, licences, legal runners, intelligence | Shotguns, machine guns | Half strength. **Eyes:** an intelligence bonus |
| **Specialists** | Safecracking, arson and bombing, forgery, the cutting labs | Explosives, rifles | Half strength. **Demolition:** their explosives cancel cover and do double damage to property and cars |

**Who is best at what:**

| Work | Best role | Next best | Who usually does it | Traits that help (§5.5) |
|---|---|---|---|---|
| Car theft, liquor runs, deliveries, smuggling | Wheelmen | Muscle | Associates; a Smuggler's crew | Steady, Smart |
| Getaways, pursuits and drive-bys (§12.4) | Wheelmen | Shooters | A soldier pair; you, at the wheel | Steady, Hothead |
| Collections, protection and guard duty | Muscle | Shooters | A soldier pair; an Enforcer's crew | Hothead, Family man |
| Hits, raids and war | Shooters | Muscle, Wheelmen | A soldier pair; a War captain's crew; hired gunmen | Hothead, Family man, Smart |
| Hijacks | Wheelmen and Shooters together | Muscle | A soldier pair, with associates for the load | Hothead, Ambitious |
| Numbers, bookmaking, loansharking and fronts | Earners | Fixers | Associates on the street; a capo's fronts; an Earner's crew | Ambitious, Greedy |
| Bribes, licences, union locals and intelligence | Fixers | Earners | A soldier pair; a Fixer's crew; the underboss at the precinct; the Don at City Hall | Smart, Steady |
| Arson, safecracking, forgery and the cutting labs | Specialists | None | A soldier pair; a Specialist's crew | Smart, Steady |
| Recruiting | Fixers | Earners | Associates locally; capos at the hubs (§5.6) | Family man, Ambitious |

The balancing harness (§13.1) holds each role to being the best choice for about one job in six, and each trait to helping at least two kinds of work.

### 5.5 Units

Every man, you included, uses the same model; rank changes what his role and traits act on, his own jobs as a soldier, his crew's as a capo. Each attribute shows its effect on his line in the odds panel (§6.3).

- **Attributes:** skill in six areas (muscle, shooting, driving, earning, fixing and specialist work); grade, speed, loyalty and ambition; health and heat; origin, age and legal status; two traits; and equipment: a primary and a secondary weapon, an explosive slot of two charges, armor and a car (§7.10).

| Unit | What sets his type | What it does |
|---|---|---|
| **Associate** | Nothing fixed: his skills | Any job of his tier, and the operations he is hired to run (§5.4). A strong associate can lead others on an order, as one unit |
| **Soldier**, made or hired | A **role**, one of the six (§5.4), shared with his partner, from his best skill when he joins a crew | His odds in that role's slots (§6.3) and his place in the counter triangle (§9.5) |
| **Capo** | A **specialty**, from the role he held as a soldier | A bonus for his whole crew, and one ability of his own (below) |
| **Underboss** | The specialty he held as a capo | The same bonus for the crews posted in his neighborhood |
| **Don** | His specialty | The same bonus for every crew in the family, at half strength |

| Role as a soldier | Specialty | Crew bonus | Ability |
|---|---|---|---|
| Muscle | **Enforcer** | Collections, protection and guard duty | **Shakedown:** brings an independent shop onto protection in one visit (§7.4) |
| Shooters | **War captain** | Hits and raids | **Strike first:** one raid or hit a week needs no planning time, and rivals raid his ground less often |
| Wheelmen | **Smuggler** | Hijacks, smuggling and getaways; faster travel | **Back roads:** his crew's loads are stopped less often at the crossings (§8.5), and its cars count one tier better |
| Earners | **Earner** | Front revenue, books and loansharking | **Clean books:** his fronts can launder more before going over capacity (§7.8) |
| Fixers | **Fixer** | Cheaper bribes; intelligence | **Fix a case:** better trial odds, or a halt to a deportation, for one of his men each season (§8.3) |
| Specialists | **Specialist** | Arson, safecracking, forgery and the labs | **Master craft:** one racket site under him produces more (§10.1) |

**Traits.** Every citizen is born with two, from one list, and they never change, so a recruit already has his (§5.6). Each ranks the man for **earning** (his take from earning jobs and fronts) and for **fighting and protection** (his strength in street fights, raids, hits and guard duty, §9.5), and each has a cost (design values). From capo up they also act on the men under him:

| Trait | Earning | Fighting and protection | On the man himself | As a capo or above |
|---|---|---|---|---|
| **Ambitious** | 1st | 5th | Wants promotion; loses loyalty if passed over, and listens to a rival's offer of a capo seat (§5.6). Leaves at 1.4% a season, against 0.4% for most men | Drives his crew to earn; a coup risk as an underboss |
| **Greedy** | 2nd | 4th | Skims a tenth of the cash he brings in and a twentieth of the goods, against 3% and 1% for most men (§6.5); a rival who spends on it can buy him (§9.3), and once arrested he is 1.5 times as likely to flip | His crew skims too |
| **Smart** | 3rd | 3rd | Keeps omertà, so is less likely to flip. Turns down an order he judges a long-odds bet | His crew is less likely to flip |
| **Steady** | 4th | 6th | Never skims, draws the least heat, and leaves half as often. Happy to stay a specialist; it may not pay to promote him | Keeps his men; slow to grow |
| **Hothead** | 5th | 1st | Draws 1.5 times the heat, with an incident of unsanctioned violence one season in four | His crew's jobs draw more heat, and he retaliates fast |
| **Family man** | 6th | 2nd | Loyal if his family is looked after, about a tenth of his take, and open to pressure through it; leaves half as often | His crew is more loyal; weddings and funerals weigh more with him (§11.3) |

- **The ranks are steps** of 5 points, from +15% for the first to −10% for the last, and a man's two traits add up. An Ambitious Hothead earns and fights at +10%; a Steady Family man earns at −10% and fights at par, but never skims, draws little heat and rarely flips.
- **Each trait pays for its strength:** the two best earners are the likeliest to leave or be bought, the best fighter draws the most heat, the next best can be squeezed through his family, and the steadiest man is the weakest in a fight.
- **No trait wins everywhere.** A simulation of one slot over 40 seasons, for every pair of traits in earning, balanced and war play, puts the Smart man first for earning and balanced play and the Family man first in war; every trait reaches the top three in at least one, and each trait's average across the three stays within about 6% of the others', with the costs above. The balancing harness (§13.1) repeats the check on the real job tables.
- **Pairs share their traits.** The same trait twice doubles its good and its bad. A Steady partner halves the pair's heat, and a Smart partner its risk of flipping, so a capo builds pairs as well as crews.
- **Some get into the product.** A capo or soldier whose crew deals cocaine or heroin can start using it, the Greedy and the Hotheads most often. It shows in his scenes, and it never helps: he earns less and skims more, draws more heat and is twice as likely to flip, since the police can squeeze a user. A sit-down, a stretch away from the drug trade or a demotion can stop it (§13.2).
- **Descent.** Only units of Italian descent can be made, so the protagonist is of Italian descent on either start. Associates and hired soldiers can be anyone. Precedent for an associate leading others: Lucchese associate James Burke reputedly planned the 1978 Lufthansa heist, which was "carried out by several associates" ([Lufthansa heist](https://en.wikipedia.org/wiki/Lufthansa_heist)).
- **Skills** rise with every job, hustle, fight and drive that uses them, a success in full and a failure a little, with diminishing returns, and shorten job times. A man's grade (§5.1) counts in the odds alongside his skill, and a leader's counts again as command (§6.3).
- **Health** multiplies a man's power (§6.3). Below half he is twice as likely to be killed rather than wounded.
- **Age.** Men fight best under 30 and about a tenth weaker each decade after, while grades come faster with age: young men fight, older men learn and lead. You age too, from about 20 in 1931.
- **Legal status**, one of four: **clean**; **known**, with a record: likelier to be the one held, dearer bail, and from 1938 no purchase at a gun shop's counter (§7.10); **on parole:** no bail, and back to serve his term if arrested; **non-citizen:** deportable on conviction. Deportation is federal, so precinct influence and bail don't stop it; only a lawyer, a judge or a Fixer capo's Fix a case can (§8.3). Arrests fall on each type of unit in proportion to its numbers (§9.5); legal status decides which men of a type are taken.
- **Origin** sets a man's starting loyalty and any tie to another family. One from the Don's hometown starts higher, one from a rival's lower, and he may spy; hired soldiers start low (§5.6). **New Jersey recruits** have no old-country ties, so no prior loyalty elsewhere and no risk of deportation, but start slower and less skilled. **Ellis Island recruits** (until 1954, then from the airport, with a new wave after 1965) are faster and more skilled, but may carry hometown ties to another family, a risk of spying or defection, and as non-citizens can be deported.
- **The market.** Rival families make offers to skilled associates and hired soldiers, and one whose loyalty is below an offer's pull may leave; a made man moves only by a transfer between Dons or for a capo's seat (§5.6). Building loyalty is what keeps your best people.

### 5.6 Recruiting and hired soldiers

- **The pipeline:** citizens become associates, then soldiers, capos and underbosses.
  - **Capos recruit at the hubs:** the New Jersey bus station and, on the Ellis Island start, the Ellis Island ferry until 1954, then the Queens airport, where whoever controls it gets first pick. Every family recruits at the hubs, so pay and family respect win the best recruits.
  - **Associates recruit locally:** citizens as associates, nightworkers, gamblers, and **construction workers** for the borough's construction company (§7.5).
  - **A drive takes time,** about 4 hours locally and 3 days at a hub, and ends with one recruit for each rank of the man leading it, from one for an associate to five for a Don. Each recruit is shown with his traits, age, origin and legal status, so recruiting is picking men, and the best at a hub are worth competing for.
  - **Associates are hired,** as many as the man running an operation can pay (§5.4), on a weekly wage or for a share of their hustles (§7.9); an independent, or the sixth family in its first days, hires them too (§3.7, §3.9).
  - **The associates' market.** For each job you choose the associates from the market, each shown with his skill, traits and price: a green man asks three quarters of an order's usual pay, and the best one and a half times it (design values). Hiring the same man again builds a relationship: his price falls, he answers your call first, and the best of them turn your rivals down. The market grows with the borough's citizens, with hard times and with every family's recruiting, and shrinks with war, the draft and arrests, so the more associates it holds, the bigger the operations every family can run (§7.3).
  - **Associate work is paid for.** Every order, recruiting and car theft included, is paid upfront (§6.7), so a family that works its ground well pays for a great many, one of its steady costs (§7.1). In a war recruits cost double, just when the family needs more to replace its losses (§9.4).
- **Hired soldiers** are the game's mercenaries, hired into a crew as soldiers without being made, of two kinds: **Italian citizens**, unaffiliated men of Italian descent who can be made later under the usual tests (§5.3); and **unaffiliated soldiers**, fighters of no family, such as freelance gunmen, men from broken outfits like Newark's in 1937, and a hit bureau of Jewish and Italian gunmen modelled on Murder, Inc. (1931–41), of whom only the Italians can ever be made.
  - **Where:** mostly New Jersey, whose bus station supplies soldiers as well as recruits, and the hit bureau in Brooklyn until its exposure in 1940–41.
  - **Terms:** mostly a fee per contract, for the job a hired man does best: a safecracker for a heist, a wheelman for a getaway, the bureau's gunmen for a hit or a war's raids. A weekly wage instead puts him in a place in a pair, to do soldier work (§5.4), worth it where a crew is short of men or his traits complete a pair.
  - **Protection:** none; harming one needs no sanction.
  - **Loyalty:** low at first, growing with each contract and season served at half a made man's pace. Rivals can hire them away.
  - **Deniability:** an attack carried out by hired soldiers costs less influence, but a captured one may talk.
- **The market moves with history.** Newark's partition in 1937 floods it with men, and the exposure of Murder, Inc. dries it up. With the closed books (1957–76), hired soldiers are how crews stay full. Wages follow the supply.
- **Defection to a capo's seat.** A family with an open capo seat can offer it to another family's senior soldier who has been passed over, and Ambitious soldiers listen hardest (§5.5). If he takes it, his old family has a grievance: it can demand him back at the Commission or come for him, and since he is now a capo, killing him risks war (§9.1). As a passed-over soldier you can receive such offers too.
- **Informants.** Short of a defection, a rival can only buy a made man's information, which is espionage (§9.3); exposed, it is a grievance for the Commission.
- **The transfer market** is an advanced setting of the Ellis Island start, off by default; the New Jersey story has none (§3.2). With it on, a Don can sell a made man's place to another Don, or buy one, rarely and dearly:
  - **Rare:** an AI Don lists a man only when he has more men than places, needs cash or wants a troublemaker gone, so a few soldiers come up each year, and a capo seldom.
  - **Dear:** the buyer pays a fee scaled to the man's earnings and respect, about a year of a soldier's earnings, and several times that for a capo.
  - **Agreed:** both Dons sign, the Commission is told and the man must accept. He keeps his rank, traits and skills; his loyalty starts from zero, and half his respect comes with him, as with Manhattan's offer (§3.6).
  - **The old crew feels it:** a sale breaks a pair, so the partner left behind loses loyalty, and so does his capo if he wasn't asked. Underbosses and Dons are never on the market, and a sale between living Dons is a game rule (§2.5).

### 5.7 Loyalty, flipping, succession and fail states

| Raises loyalty | Lowers it |
|---|---|
| A kick-up rate close to the floor | Kick-ups far above the floor |
| Wages paid on time | Late or missed wages |
| Promotions and respect shown | Being passed over (especially Ambitious units) |
| Family wins, a war going well, and rising family respect | Casualties, and wars that stall or are lost |
| Supporting jailed men's families (Murder, Inc.'s families "received monetary benefits", per [Murder, Inc.](https://en.wikipedia.org/wiki/Murder,_Inc.)) | Favoritism among underbosses; rivals' bribes; the Don's suspicion |

**Flipping comes in two kinds:**

- **A coup inside the family.** Risk = ambition × (1 − loyalty) × the underboss's power relative to the Don's guard × opportunity (a meeting, a sit-down, a drive, §5.10). Precedents: Luciano over Masseria and Maranzano (1931), Anastasia over Mangano (1951), Genovese and Gambino over Anastasia (1957), Gotti's faction over Castellano (1985). As Don you get warnings from the consigliere, espionage and the guard house, and can answer by reshuffling, buying loyalty or striking first.
- **An informant to the government.** An arrested unit facing a long sentence may cooperate. Risk = (1 − loyalty) × sentence severity (much higher after RICO) × the strength of the evidence, lowered by the Smart trait, good lawyers and family support. Precedents: Valachi (1963) and Massino, the first boss of one of the five families to become a government witness (2004).

**Removing a Don,** five routes, each with precedent:

| Route | Precedent | Trigger in the game |
|---|---|---|
| A rival or outside gang | Schultz, killed on the Commission's orders (1935) | War, or another family's hit, sanctioned or not |
| A coup | Mangano (1951), Castellano (1985) | An underboss's coup (above) |
| A meeting that goes wrong | Masseria at a restaurant and Maranzano in his own office (1931); Castellano outside a Manhattan steakhouse (1985) | Sit-downs, Commission meetings, ambushes on the road |
| Prosecution | Luciano (1936); the Commission Trial (1985–86) | Heat leads to indictment and trial (§8) |
| A takeover | Genovese and Anastasia's own underboss, Gambino (1957); Colombo, given his boss's family for exposing a plot (1963) | Another Don wins over the family's underbosses and brings a case to the Commission (§9.7) |

**Succession.** When a seat opens (§3.11), the family's underbosses are the claimants, each with a **claim score** (design values) in which earnings count for half, so the richest claimant always has the edge:

| Part | Weight | What counts |
|---|---|---|
| Earnings | 50% | His 13-week earnings and kick-ups against the other claimants' (§5.2) |
| Respect | 25% | His respect within the family |
| Support | 25% | The share of the family's other underbosses and its capos who back him, an underboss counting twice |

- **Who backs whom.** Each leader backs the claimant he stands best with (§5.2), moved by markers, promises (§9.7) and the old Don's wishes: a named heir starts with the backing of the men most loyal to the Don. Traits lean too: Ambitious men back whoever offers most, Family men the heir, Hotheads the strongest (§5.5).
- **The seat** goes to the highest score, and the Commission recognizes him at its next meeting (§9.4).
- **A contest.** A runner-up within a tenth of the winner's claim, or holding a third of the support, can refuse the result. The winner can buy him off with an underboss seat for his man, a neighborhood or a cut; if he refuses, it is a **succession war** (§9.4): the capos fight for the claimants they back, and each side's fronts become targets. It ends when a claimant is dead, jailed or gone, when his backers fall below a fifth of the family and come over, or when the Commission settles it at a sit-down and names the Don. A settlement holds only if the family accepts it: in the Banana War the Commission named DiGregorio, which "led to a divide in the family between loyalists to Bill Bonanno and loyalists to DiGregorio" ([Bonanno family](https://en.wikipedia.org/wiki/Bonanno_crime_family)), and the war ran on until 1968 (§3.11). The winner forgives the losing capos, who stay resentful, or purges them, which costs men.

**A jailed Don** can rule from prison through an **acting boss**, whom he names or the claim scores choose, as Manhattan was run from 1936 to 1938 (§3.6); Lucchese boss Amuso "continues to rule the family from prison" today ([Lucchese family](https://en.wikipedia.org/wiki/Lucchese_crime_family)).

- **His powers** are the Don's to grant. He always runs the rackets, the fronts and the wars; making men and ordering hits on his own authority are granted or held back. Persico granted Orena both, "two prerogatives rarely granted to an acting boss" ([Colombo family](https://en.wikipedia.org/wiki/Colombo_crime_family)).
- **The jailed Don** keeps half of what the kick-ups bring the Don, and a veto on Commission votes. His orders reach the family through visits and lawyers, one a week.
- **When they disagree,** the acting boss can obey, stall, which costs him the Don's trust, or defy him, which starts a succession war. The Colombo family's third war began in 1991 "when Orena tried to seize power from the imprisoned Persico" and ended in 1993 with Orena in prison and Persico the victor ([Colombo family](https://en.wikipedia.org/wiki/Colombo_crime_family)).
- **Replacing him.** The jailed Don can replace his acting boss at any visit, unless the family backs the acting boss over him, which is a succession war, or name a **ruling panel** of three, as Persico did before he named Orena: slower to act, and harder for any one man to turn.
- **The seat** passes to the acting boss when the Don steps down or dies, or when his appeals end, unless he keeps enough backing to rule on from prison.
- **Playing either side.** In prison you give one order a week, and your acting boss does the rest by his traits. As acting boss you run the family, and the Don's orders come to you as requests to obey, stall or defy.

**Your fail states:**

| What happens | Below Don | As Don |
|---|---|---|
| **Death** | Reload the autosave. In Ironman, the game ends | Your heir takes over, and whether he survives the takeover depends on his influence and yours with the family's leaders (below). On the Ellis Island start you play on as him, Ironman or not; on the New Jersey start the storyline ends and the epilogue tells what became of him (§3.12) |
| **Prison** | Serve the sentence as a time skip and come back a rank lower with part of your respect, or beat the charge with bail and lawyers | Rule from prison through an acting boss, or step down to your heir |
| **Deportation** (the Ellis Island start, before naturalization) | Game over, unless your lawyer or a bought judge saves you. Precedent: Luciano was deported in 1946 | The same |
| **Aging** | — | Health events from about 60; from 80 any meeting can be fatal, and at 90 you die of old age (§3.12) |

**Your heir.** As Don you name one of your underbosses (§3.12), and can change your mind at a price: the man passed over loses loyalty, and an Ambitious one starts counting his backers.

- **Raising him.** An heir grows by doing a Don's work: running the family as acting boss while you are in prison, speaking for you at a sit-down, leading a war. Each test raises his respect and shows how his traits hold up.
- **The takeover roll.** His odds of holding the seat when you die are on his card all along. They rise with his claim score, his influence and yours with the family's leaders, the family's respect and the years since you named him, and fall with a strong runner-up, a war in progress, and a violent death rather than old age. If the roll fails, he is killed or pushed aside and the seat goes to the runner-up.
- **What he inherits:** the seat, the family's holdings and values, your home and car, every marker you owe, half of each marker owed to you, and half your influence with each leader. Each satellite must be held again (§9.7).
- **The Don's choice can split the family.** Gambino "appointed Paul Castellano to succeed him over his underboss Dellacroce", and although Dellacroce accepted it, "the deal effectively split the Gambino family into two rival factions" ([Aniello Dellacroce](https://en.wikipedia.org/wiki/Aniello_Dellacroce)), a split that ended with Castellano's murder in 1985. Naming an heir over a stronger claimant does the same.

### 5.8 The guide

- **One advisor panel, voiced by whoever you report to:**
  - **New Jersey:** your friend at the chop shop while you are a citizen, then the scout, who brought you in and sponsors you, then the **consigliere** from capo on.
  - **On the Manhattan road:** your Manhattan contact, then Manhattan's consigliere from capo on.
  - **Ellis Island:** Brooklyn's recruiter if you take his offer, or your island contact until you join a family; then your sponsor and capo, then the consigliere from capo on, through whom the Don speaks to you. On route 5 your island contact stays at your side until you name a consigliere of your own.
- **What it does:** introduces each story beat and suggests goals (§3.1) and jobs, explains the odds and the heat, warns of coups, raids and federal attention, relays the Don's orders and summarizes the weekly ledger.
- **How to build it.** Up to soldier the guide is rule-based: a state machine plus written lines, enough while the choices are simple. From capo the consigliere is an AI that reads the situation (the ledger, the threats, the odds and your goals) and gives you a how-to when you ask or need one. It runs on a hosted language model, within four rules:
  - **It knows what you know.** Each time it speaks it is handed the game's state as data (the ledger, the odds the engine computed, the threats and what your intelligence shows, §9.3), and quotes numbers only from that state, never its own; a check holds every answer to those numbers.
  - **It talks only about the game:** your jobs, allies, votes and risks, what the odds and heat mean, and the history behind an event as the game tells it (§3.1).
  - **It never** gives advice about crime in the real world (§13.2), reveals what your intelligence doesn't show, or promises an outcome the dice decide. It turns anything else aside in character.
  - **It has a budget** for cost and waiting time: it is called when you ask or when the rules flag a crisis (a coup warning, a raid), up to a cap per game day, with a smaller model for routine summaries and cached answers for situations that repeat. Offline, the written lines take over.

### 5.9 Lifestyle: what hustles buy

Hustles are optional single jobs you do alone, outside the family's work (§6.1): a way to grind for a better life without rising, up to a ceiling set by your rank.

- **What hustles give:** money and skill, and street rep outside a family, but **no respect, loyalty or grades**, so they never get you promoted.
- **What the money buys:** three possessions, each with five tiers.

  | Possession | What a better one does | From tier 1 to tier 5 |
  |---|---|---|
  | **Home** | A bigger stash; faster healing; less risk of an ambush at your door | A room or small apartment, a better apartment or the family's house, a house of your own, a bigger house, a mansion |
  | **Car** | Faster travel and more cargo; better getaway odds; safer at speed and in bad weather (§12.4) | A used car, two sedans, a luxury car and a limousine, the real models of each act (below), each with upgrades such as tires and a tuned engine; the workshop can armor the limousine (§10.2) |
  | **Clothes** | More street rep from each job outside a family, and more influence from each meeting inside one; better recruits and offers | Work clothes up to tailored suits |

- **Equipment.** Your own weapons and armor, bought where the era sells them (§7.10): at first the gun counter, which sells the Thompson until June 1934; after that, automatic weapons only from the fence at a markup or, once you are made, the family's armory, which equips each man for his role. Equipment has no rank ceiling: the era, your money and your record decide what you can buy.
- **Cars by act.** Each act sells five cars, one to a tier, real models of their day, and the next act replaces some and keeps others. A car launched partway through an act arrives in its launch year, and until then its tier keeps the last act's car. No new civilian cars are sold from 1942 to 1945 (§10.3). The family's garage (§10.2) and the dealerships (§7.5) deal in the same cars, so a crew's three cars are of their act too. **Cars age between the acts:** a model leaves the dealers when the next model of its tier arrives, but the ones already sold stay on the road, bought and sold used for less each year, until each becomes an antique 25 years after it was built (below).

  | Act | Tier 1 (used) | Tier 2 | Tier 3 | Tier 4 | Tier 5 |
  |---|---|---|---|---|---|
  | I (1931–33) | [Ford Model T](https://en.wikipedia.org/wiki/Ford_Model_T) | [Ford Model A](https://en.wikipedia.org/wiki/Ford_Model_A_%281927%E2%80%931932%29) | [Studebaker President](https://en.wikipedia.org/wiki/Studebaker_President) | [Packard Eight](https://en.wikipedia.org/wiki/Packard_Eight) | [Cadillac V-16](https://en.wikipedia.org/wiki/Cadillac_V-16) |
  | II (1934–38) | Ford Model A | [Chevrolet Master](https://en.wikipedia.org/wiki/Chevrolet_Master) | [Buick Roadmaster](https://en.wikipedia.org/wiki/Buick_Roadmaster) (1936) | [Packard Twelve](https://en.wikipedia.org/wiki/Packard_Twelve) | [Cadillac Series 75](https://en.wikipedia.org/wiki/Cadillac_Series_70) (1936) |
  | III (1939–45) | [1932 Ford](https://en.wikipedia.org/wiki/1932_Ford) | [1941 Ford](https://en.wikipedia.org/wiki/1941_Ford) (1941) | [Mercury Eight](https://en.wikipedia.org/wiki/Mercury_Eight) | [Cadillac Sixty Special](https://en.wikipedia.org/wiki/Cadillac_Sixty_Special) | Cadillac Series 75 |
  | IV (1946–57) | 1941 Ford | [Chevrolet Bel Air](https://en.wikipedia.org/wiki/Chevrolet_Bel_Air) (1950) | [Hudson Hornet](https://en.wikipedia.org/wiki/Hudson_Hornet) (1951) | [Cadillac Eldorado](https://en.wikipedia.org/wiki/Cadillac_Eldorado) (1953) | Cadillac Series 75 |
  | V (1958–70) | Chevrolet Bel Air | [Chevrolet Impala](https://en.wikipedia.org/wiki/Chevrolet_Impala) | [Pontiac Bonneville](https://en.wikipedia.org/wiki/Pontiac_Bonneville) | [Lincoln Continental](https://en.wikipedia.org/wiki/Lincoln_Continental) (1961) | Cadillac Series 75 |
  | VI (1971 on) | Chevrolet Impala | [Chevrolet Caprice](https://en.wikipedia.org/wiki/Chevrolet_Caprice) | [Chevrolet Monte Carlo](https://en.wikipedia.org/wiki/Chevrolet_Monte_Carlo) | [Mercedes-Benz S-Class](https://en.wikipedia.org/wiki/Mercedes-Benz_S-Class) (1972), an import landed at a dock (§7.2) | [Lincoln Town Car](https://en.wikipedia.org/wiki/Lincoln_Town_Car) (1981) |

  The Series 75 was Cadillac's factory-built limousine from 1936 until its "final appearance in the 1987 model year", so it holds the top tier for four acts. The makes and models are trademarks, cleared or renamed before release (§13.3).
- **Antiques.** A car becomes an antique 25 years after it was built, as the Antique Automobile Club of America counts them, with "a rolling forward definition of cars 25 years and older" ([Classic car](https://en.wikipedia.org/wiki/Classic_car)): a 1930 V-16 is one from 1955. Old guns become antiques the same way (§7.10). An antique is kept for show, not work: **shown off** in the Don's garage it adds to his prestige, as decoration does (§10.2), and driven to a meeting to your influence, as good clothes do; **entered at a car show** (§5.11), a win adds street rep or respect; **dealt**, it is bought from citizens, restored at the workshop and sold to collectors for more each year it ages, a legal trade with clean profits (§7.8).
- **The ceiling.** Inside a family each rank caps your tiers: Associate 2, Soldier 3, Capo 4, Underboss and Don 5, so the grind is real but bounded. Your home follows where you live as you rise (§10.2): the family provides some homes, and you pay for the others. **Outside a family** only money caps you: an independent can reach tier 5 and build a house, a mansion or a compound of their own (§10.2), as long as they pay clean.
- **Pay clean.** Dirty cash spent on your lifestyle, or spending more than your declared income can explain, raises the family's tax heat (§8.4). The tax tactic used against Capone charged "obviously wealthy crime figures" on the basis of "their luxurious lifestyles" ([Al Capone](https://en.wikipedia.org/wiki/Al_Capone)). Clean money comes from legal work and laundering (§7.8).
- **Don't show off after a score.** After the 1978 Lufthansa heist, one of the crew bought his wife a pink Cadillac "against Burke's orders" and drove it to a meeting a few blocks from the airport while the FBI was still investigating ([Lufthansa heist](https://en.wikipedia.org/wiki/Lufthansa_heist)). In the game, a big purchase within a week of a heist adds heat and your boss's suspicion.

### 5.10 Your driver and bodyguards

Who rides with you depends on your rank, and every seat in your car is a test of loyalty.

| Rank | Who travels with you |
|---|---|
| Citizen | Nobody: you walk, or drive yourself |
| Associate and soldier | Whoever the job puts in the car |
| Capo | One of your soldiers, as driver and bodyguard |
| Underboss | A driver and a bodyguard: one capo and one soldier |
| Don | A driver and two bodyguards, at least one of them a capo |

- **What they do.** They fight beside you in an ambush or a raid you join (§9.2), add their strength to yours through rival ground (§12.4), and show your strength wherever you arrive (§11.3).
- **The risk.** The men closest to you are the easiest for a rival to reach: a soldier in one of those seats is a bigger risk than a capo, and a hired soldier (§5.6) a bigger one still. A rival turns one like any informant (§9.3), and a Greedy man with low loyalty comes cheapest; a hired soldier can simply be hired away. A bought man reports your movements, so ambushes find you more often, walks away when you need him, or drives you to the men waiting. On the morning Anastasia was shot in 1957, his driver "parked the car in an underground garage and then took a walk outside, leaving him unprotected" ([Albert Anastasia](https://en.wikipedia.org/wiki/Albert_Anastasia)).
- **The warning signs** (new money, missed days, a changed route) show up for a sweep, the guard house or a sharp consigliere, and a wrong turn can be seen in time if you are watching the road.

### 5.11 Family occasions

Occasions are where the families meet in the open: weddings, christenings and funerals, the neighborhood's feasts and parades, and the meetings of the bosses. Most come from history, on their dates; the rest from the families' own lives. Each invitation shows what going is worth and what it risks.

| Occasion | When | Who goes | What it gives |
|---|---|---|---|
| **The Feast of San Gennaro** | Every September on Mulberry Street, from 1926 ([Feast of San Gennaro](https://en.wikipedia.org/wiki/Feast_of_San_Gennaro)) | Manhattan's family, and any family with ground in Manhattan | Influence with the neighborhood and the parish. The devoted pinned offerings to the saint's statue, and the money "was then distributed to poorer people in the neighborhood", so a family's gift raises its public perception (§5.2) |
| **The Columbus Day parade** | Each year on Fifth Avenue, from 1929; official from 1945 ([Columbus Citizens Foundation](https://en.wikipedia.org/wiki/Columbus_Citizens_Foundation)) | The Dons, City Hall and the politicians on the stand | Influence with City Hall and with politicians (§8.6) |
| **A wedding** | The families' own; and history's, such as Bonanno's son's to Profaci's niece on 18 August 1956, meant "to cement an alliance between the two crime families", which had 3,000 guests ([Salvatore Bonanno](https://en.wikipedia.org/wiki/Salvatore_Bonanno)), and Boiardo's son's in 1950, attended by "more than a thousand invitees", Newark's mayor among them ([Richard Boiardo](https://en.wikipedia.org/wiki/Richard_Boiardo)) | The families invited, and their officials | A marriage alliance between two families (§10.2); influence with the host and every guest; a guest list that shows who stands with whom |
| **A christening or a funeral** | A made man's child; a made man's death | His family, and at a funeral his friends in other families | Loyalty from his crew; at a funeral, respect for honoring him, and a chance to see who stays away |
| **A family dinner** | Each season, at the kitchen and mess (§10.2) | The family's leaders | Loyalty, and in a war, morale (§9.4) |
| **A car show** | Once antiques exist (§5.9) | Anyone with an antique | Street rep or respect for a winner |
| **A meeting of the bosses** | History's: Havana (December 1946), Palermo (October 1957) and Apalachin (November 1957) (§3.12) | The Dons, or the men they send | Votes, and the threads of the expansions (§3.12). Federal agents watch the big ones, and Apalachin was raided (§11.3) |
| **A rally** | Italian Unity Day in Columbus Circle, 29 June 1970 and 28 June 1971 (§5.2) | Any family courting the public | Public perception; at the second, Colombo "was shot three times" ([Italian-American Civil Rights League](https://en.wikipedia.org/wiki/Italian-American_Civil_Rights_League)) |

**Going costs time and gives standing.** It takes the day of a wedding, christening or funeral, and the weekend of a feast, a parade or a meeting, so its price is the jobs you would have done, plus a gift scaled to the host's rank. In return you gain respect within your family for showing its face, loyalty from the host's men, and influence with the host and, a quarter as much, every guest (§5.2). Staying away gives offense: your influence with the host falls by as much as going would have raised it.

**Hosting** costs the hall, the food and the drink, the food from the family's own stores where it has them (§7.2), and gives the Don respect and the family loyalty. From 1957 every gathering of the bosses draws federal heat (§8.1).

**Work at the table.** A guest may offer you work above the going rate: a contract from your own capo, an order from another family's capo, which is moonlighting (§5.1), or a city contract from an official (§10.1). A meeting of the bosses, or a wedding that joins two families, can bring an expansion's thread forward for whoever is there (§3.12).

**Who sets an ambush, and when.** An occasion puts you and your guard in one known place (§5.10). Only a man with a motive strikes there: an enemy at war with your family or Hostile to you (§5.2), or a plotter inside it (§5.7). Left alone he tries at about one occasion in five, moved by three things a real boss would weigh, each shown on the invitation (design values):

- **Who would answer for it: the host.** An attack offends the host and every family at the table, and the more influence you have with him, the closer his men watch the doors: a Friendly host halves the chance and an Allied one quarters it, a Distant host looks away and doubles it, and a Hostile host's occasion may be the trap itself.
- **Who would avenge it: deterrence.** The chance scales with the plotter's family respect against yours, from half to double.
- **Whether the Dons would let it stand: the Commission.** Under a peace the Commission made, an attack breaks its ruling and brings sanctions, so the chance falls to a quarter; where it has ruled against you, by a sanction or by upholding a grievance, you are fair game and it doubles (§9.4).

So you can court the host, raise your family's respect, or go to the Commission first; your guard, espionage that uncovers the plot (§9.3) and a gift sent in your place do the rest.

## 6. Jobs and odds

### 6.1 One job system

Every action in the game is a **job**: stealing a car, a hit, building a factory or bribing a judge. Each has a **tier**, the lowest rank that can take it; a location; a base duration and difficulty; the **slots** it needs, each with a role and a skill; **inputs** (cars, guns, cash for bribes); **outputs** (dirty or clean cash, goods, resources, respect, street rep or influence, intelligence); **risks** (arrest, injury, death, heat); its legality, by era (§4.3); and a **pay rule**. An **order** (an associate's job or a soldier's contract) is paid upfront and its goods go to the family; a **hustle**, which you start yourself, pays your take minus a kick-up (§5.9), and is always one job, done alone, whose haul you offload yourself: steal a car, then find it a buyer.

**Anyone you command can do a job.** Each promotion turns the jobs you did yourself into orders you give, so the citizen's systems stay alive to Don. You do one job at a time in person, and your people run theirs in parallel, in real time.

**Played or automated.** Every job has its own length in real minutes (§6.7): at most 5 for a hustle or an order and 10 for a contract or a raid. Before you start one, the game shows how long it takes played in person and automated (§6.3). Automated, it takes its minutes × (2 + 2 × its chance of failing): 2.1 times as long at the 95% cap and 3.9 times at the 5% floor, so a long shot takes longest. Your people's jobs, and the AI families', always run automated (design values).

**Your own work keeps pace with the calendar.** On the street a job's minutes run at the citizen's clock, five minutes to three game days. Up to soldier the clock runs at your rank's speed while you play (§4.1), so five minutes of play cover three game days for a citizen, ten for an associate and fifteen for a soldier, and each order, contract or hustle you do yourself pays times the clock's step up from the citizen's speed, 3.3 for an associate and 5 for a soldier, while respect and loyalty count it once. Automated, the same job takes 2 to 4 times the minutes and the calendar for the same pay: it saves your time at ×4 and costs you game time. Without the step an associate's own income would be about $6 a game week and a soldier's about $13; with it, about $19 and $65 when you play every job, and about half that when you leave them all automated (§4.1). From capo up your income comes from crews and buildings, which run on the calendar, and while you play a job in person the clock drops to the street's pace, so a raid takes its own six days rather than two months of a capo's clock. Your crews and buildings run on beside it, and each job you play adds its minutes to the campaign's real time.

**Story jobs** (§3.4) use the same system, but their outcomes can change only what happens to you, never history.

### 6.2 Jobs by tier

Examples, not the full list:

| Tier | Examples |
|---|---|
| **0 Citizen** | Steal a car; sell it to the chop shop; buy a gun at a gun shop; fence goods; run numbers slips; a **liquor run** from the Jersey shore to speakeasies (until Repeal in December 1933); burglary; recruit a citizen for a contact; sell weed; recruit nightworkers for a cabaret (kept abstract); collect a debt for a friend; **outside a family**, hire associates and buy property, a cab company (until 1937) or the Jersey City dealership (§3.7) |
| **1 Associate** | Car theft for the family; collections; deliveries; numbers running; street dealing; recruiting associates, nightworkers, gamblers and construction workers; lookout; scouting a store or a delivery for a tip (§6.5); truck hijacks with soldiers; buying guns for the family through a gun shop; selling ration stamps (1942–45); servicing the family's **coin machines**, the vending machines, jukeboxes and pinball machines in its bars and shops (pinball was banned in the city from the early 1940s until 1976, [Pinball](https://en.wikipedia.org/wiki/Pinball)); passing counterfeit bills; **impersonating a toll collector** on a bridge to pocket the city's tolls, 50 cents a car at the George Washington Bridge in 1931 ([George Washington Bridge](https://en.wikipedia.org/wiki/George_Washington_Bridge)) |
| **2 Soldier contracts** | Guard duty (a storefront, the compound, a special interest); big collections; racketeering (protection) and union locals; cargo hijacks (trucks, docks, airport; §6.6); jewelry heists; **bribe deliveries** (police, officials, inspectors); intimidating witnesses or jurors (a juror draws the most federal heat); arson and bombing; **sanctioned hits**; printing **counterfeit bills**, an old trade: Lupo and Terranova's brother Giuseppe were "sent to prison on counterfeiting charges" ([Ciro Terranova](https://en.wikipedia.org/wiki/Ciro_Terranova)); **a blockade** of a bridge or tunnel by several soldiers at once, to stop a rival's trucks, done openly on city property and so drawing city heat (§8.1) |
| **3 Capo operations** | Run a front (legal or front mode, a manager, its inputs); open or upgrade a storefront; a recruiting drive at a hub; hire associates and soldiers (§5.6); protect turf (patrol, guard or lie low); **raid a rival front inside your territory** (damage, robbery or seizing the manager, §9.1); **racketeer independent shops** for protection (§7.4); run a book (loansharking, bookmaking); **place coin machines** in the neighborhood's shops, as Adonis bought "vending machines by the hundreds" and stocked them "with stolen cigarettes" ([Joe Adonis](https://en.wikipedia.org/wiki/Joe_Adonis)), and the Gallo brothers ran "vending machine and jukebox operations" in Brooklyn ([Joe Gallo](https://en.wikipedia.org/wiki/Joe_Gallo)); **bust out** a debtor's business, running up its credit and selling off its goods until it fails, one of the "bankruptcy and mail fraud" rackets of the [Colombo family](https://en.wikipedia.org/wiki/Colombo_crime_family); train your crew, and retrain a slot (§5.4); sell the take (§6.5) |
| **4 Underboss projects** | Expand fronts; buy a commercial business; **construction** in your own neighborhood through the borough's construction company (build or demolish fronts, housing, infrastructure); build farms, fisheries, markets and factories (steel, cement, cars, garbage carting); cut timber or demolish a slum for wood; **bribe the precinct**; trade deals with other families' underbosses; buy guns when stocks run low; decide which crews take which jobs, and whether each returns cash or goods (§6.5); set up the supply chains that feed the neighborhood, on the family's trucks or hired ones (§7.2); from 1983, a **gasoline-tax scheme** through a wholesaler, selling its gasoline without the taxes owed on it, since gas tax fraud was among "the most lucrative gains for the Mafia" ([American Mafia](https://en.wikipedia.org/wiki/American_Mafia)), and a Colombo scheme begun in March 1983 "scammed hundreds of millions of dollars" ([Colombo family](https://en.wikipedia.org/wiki/Colombo_crime_family)) |
| **5 Don strategies** | Appointments and your heir; the chain of command, down to any job (§6.5); kick-up floors; family values (§7.12); war and peace; espionage; sabotage campaigns; **making a satellite of another family, or taking it over** (§9.7); buying and selling made men, where the transfer market is on (§5.6); delegations and sit-downs; Commission votes; **city contracts** (slums, infrastructure, special interests, the Hudson ferry); cultivating City Hall, the police commissioner, judges and federal agents; funding political campaigns (§8.6); buying or funding a hospital (§8.3); the dock owner; **the waterfront:** befriending Anastasia, removing him, or taking a dock, and a seat at the dock table (§7.2); the casino (§7.12); a stake in Lansky's ventures beyond the city (§3.12) |

### 6.3 The odds, shown exactly

Before every job the game shows the **success %**, the **clean failure %** (nothing gained, nothing lost), the **disaster %** split into **arrest**, **injury** and **death**, and the **time to complete** and **heat added**.

**The formula:**

- **Slots.** A hijack, for example, needs a Wheelman (driving), Muscle (muscle) and a Shooter (shooting).
- **Power** = the sum over the assigned men of (their skill for the slot × role fit × health × age × gear × their traits' step for earning or fighting, §5.5) plus their **rank**, plus **command**, **intelligence** and **planning**, minus a **heat** penalty.
  - Role fit is 1.0 for the slot's own role and 0.7 for an adjacent one. The three fighting roles (Shooters, Muscle, Wheelmen) are adjacent to each other, and so are the other three (Earners, Fixers, Specialists); any other pairing is the wrong role, at 0.4.
  - Age counts only in fighting slots: 1.0 under 30, and about a tenth less each decade after (§5.5).
  - Gear is what the slot uses: in a fighting slot, his weapon's attack × his fit with it × its fit to the range (§7.10); in a driving slot, the car's tier; otherwise 1.
  - **Rank** adds each made or hired man's grade in rank points (§5.1): 1 to 10 for soldier I to X, 11 to 15 for capo I to V, 16 and 17 for underboss I and II, and 18 for the Don, times the act's weight, 1.0 in Act I and a tenth more each act, to 1.5 in Act VI. Associates and citizens add none.
  - **Command** adds the leader's rank points, times the act's weight, when he stands a tier above the job, and half as much again for each tier beyond. You can't take jobs above your tier at all.
- **Difficulty** = the job's base difficulty × (1 + opposition + target heat). For raids and hits, opposition comes from the defenders' power, guards and posture. **Target heat** is the police presence your earlier jobs against the same company, shipment or route have drawn (§8.1).
- **Success** = 1 / (1 + e^(−(power − difficulty) / 15)), held between **5% and 95%**. Equal power gives 50%, a 15-point edge 73% and a 30-point edge 88%.
- **The rest is failure**, clean or a disaster. **Arrest** rises with the neighborhood's heat and falls with your influence with the precinct, a better car turns some arrests into getaways, and legal status decides which men are held (§5.5). **Injury and death** rise with the job's violence and the opposition and fall with armor and an armored car; a man below half health is twice as likely to be killed, and a better hospital turns some deaths into injuries.
- **Time** is shown both ways: played, the job's own minutes (§6.7); automated, those minutes × (2 + 2 × the chance of failure), shortened by the men's skill, short travel and a better car.
- **No hidden modifiers.** The roll is made against the numbers shown, which avoids the complaints about combat bugs that dogged Five Families (§1.2).

**What wins a job.** Skill and rank decide the odds together, and you set both by choosing who goes: every grade counts, once for the man who holds it and again when he leads, and each act weighs rank more as the work gets harder (§6.7). A scouted or easy target, a senior leader and men in the right roles make a job close to certain; green men sent blind into the wrong roles make it a long shot. A leader shares his men's risks, so the higher the man you send, the more a failure costs (§6.4). A fight is decided the same way, round by round (§9.5).

**An example** (illustrative numbers): *hijacking a bootleg truck in Red Hook with three men, led by a capo; health, age and gear at par.*

```
 +62  Sal   Wheelman slot: a Wheelman (right role), driving 62 × 1.0
 +35  Tony  Shooter slot: a Muscle (adjacent role), shooting 50 × 0.7
 +12  Joey  Muscle slot: an Earner (wrong role), muscle 30 × 0.4
 +11  Rank: Sal soldier VI, Tony IV, Joey I, in Act I
 +13  Command: a capo III (13 rank points), one tier above this soldier contract
  +8  Intelligence: scouted yesterday
  −9  Heat: Red Hook at 42, influence with the precinct low
 = 132 power vs 108 difficulty (base 90 × 1.2 for the armed driver)
Success 83% · Clean failure 10% · Arrest 5% · Injury 1% · Death 1%
Time 5 min played, 12 min automated · Heat +6
```

Check: 132 − 108 = 24, and 1 / (1 + e^(−24/15)) = 83%; the four failure outcomes make up the remaining 17%. A Muscle with muscle 50 and Tony's grade in Joey's slot reaches the 95% cap; the same three unscouted under a soldier fall to 55%. In Act VI the same job is 15% harder (§6.7) and rank counts half as much again: 144 power against 124 difficulty, 79%. Raise Sal to IX, Tony to VII and Joey to IV and put a capo V in charge, and they are back to 92%: the late game's work is raising the right men.

### 6.4 Outcomes, and keeping losses survivable

| Outcome | What happens |
|---|---|
| **Success** | You get the outputs. The doers gain skill, a success toward their next grade (§5.1) and respect, or street rep outside a family, and the kick-up is paid |
| **Clean failure** | Time is lost; the doers gain a little skill |
| **Arrest** | The unit is jailed. Bail and a lawyer set the trial odds, influence with the precinct lowers the charges, and his legal status sets his bail (§5.5). Long sentences raise the risk of informing (§5.7, §8.3) |
| **Injury** | The unit is out for some days. The level of the hospital that treats him, your contributions to it and what it owes you (§8.3) set how fast he recovers and whether critical injuries are survived |
| **Death** | Permanent. The crew loses loyalty unless the family supports the dead man's family |

Losses stay survivable through a **warehouse stash floor** that raids can't touch, a **lie-low** stance for units and fronts to shed heat, **lawyers and bail**, and **wages** as upkeep: unpaid men stop working rather than vanish.

### 6.5 From tip to sale

A big score is a chain of jobs, each with its own odds (§6.3), and the family decides who works each link:

1. **The tip.** Associates scout a target, such as a jewelry store, or find out about a delivery. A scouting that runs its course, interruptions and all, brings back a tip: whether deliveries come, when and how often; whether the target is protected, and by whom; whether it is guarded; a range for the value of what can be seen; and how many people work there. The scouts' skill and rank set how much the tip holds, how accurate it is and how likely they are to be seen or stopped, though the chance of that is low to begin with, lower at a storefront than at a compound. Every extra associate adds to what they learn, and to the target's heat and the chance it is warned (§8.1). A seasoned scout learns that a jewelry store takes a delivery every week, where a green one misses it or takes it for monthly. A good tip is the intelligence and the planning in the odds (§6.3).
2. **The capo's call.** If the tip is good enough, the capo sends soldiers to act on it, with a heist at the store or a hijack on the road (§6.6). The tip sets the risk, the risk sets the haul, and the soldiers' skill and rank set the odds.
3. **Working a tip again.** A tip can pay more than once. Hijack the delivery and its routes and days change, so the tip goes stale; hit the store after its deliveries instead, and it pays as steadily as they come. But each hit on the same store brings the police to it, and each repeat of a score in the same neighborhood in a month draws more heat than the last (§8.1). A store no family holds or protects, outside your own family's neighborhoods, can be worth the heat while what it pays outweighs the bribes it costs: its heat raises the price of that neighborhood's precinct, which you pay at half the rate if you keep a hideout there, and leaves your own precincts' prices alone (§8.2).
4. **The take.** Some jobs return only cash, some only goods or resources for the family's chains (§7.2), and some both: the 1978 Lufthansa heist took $5 million in cash and $875,000 in jewelry ([Lufthansa heist](https://en.wikipedia.org/wiki/Lufthansa_heist)). A stolen car can turn up money in the seats or the glove box. **Cash is the hardest take to bring back whole** (design values): it is easy to pocket, so most crews keep back about 3% of it, a Greedy one a tenth and a Steady one none (§5.5). Goods come back whole or within 5%, because a load is counted on and off the truck: a crew may knock off a television set or two for family and friends, which adds a tenth to the job's heat but is easy to hide from the IRS, while skimmed cash, once spent, shows in tax heat (§8.4). For a citizen hustling alone, cash is luck: small money, now and then.
5. **The sale.** A capo sells the goods through a front that fences them (the jewelry store for jewelry, the furniture store for hijacked goods, §7.4) or at a dock, on the trade markets (§7.7).

**Who decides.** A capo chooses his fronts and businesses and which tips his soldiers take, by what pays best (§5.1). The neighborhood's underboss keeps the balance there, between its crews and between cash and goods for its chains, and runs its imports and exports (§7.2); the Don keeps it across the borough, and uses his influence to make the other families' business easier or harder by how they act (§5.2, §9.4). The Don can also put any capo, crew or soldier on a job of his choosing.

### 6.6 Trucks and cargo

Every truck on the road is a real delivery, for the families' own supply chains (§7.2), the legal chains' freight or the trucking companies that carry both, and from the street you see only the truck. Hijacked cargo is the legal chains' finished goods: jewelry, furniture, food, clothes, electronics, guns, car parts and, now and then, a resource.

- **What's inside.** Only associates set on it find out, through a driver, a dispatcher or a loader who talks (§6.5). Without one, a hijack is a gamble on the load.
- **Hurrying the drivers.** A crew can rough up the drivers to make them hand over the load a third faster, but every driver hurt lowers the family's public perception in the borough (§5.2), and a Hothead does it unasked (§5.5).
- **How a family marks its trucks**, a choice it can change: **its own name on every truck**, which deters the timid and draws the bold; **a private carrier's trucks**, anonymous, but the family pays the carrier and trusts its drivers; **its own trucking company, each truck marked with its place in the legal chain**, the safest on the road because the police protect a legitimate business's trucks, though the marks tell a hijacker what each carries; or **unmarked**, for a family that thinks it has no enemies.
- **Illegal loads** go unmarked, openly as the family's, or **disguised as legal**. Nobody hijacks a weed truck they take for furniture, but if the police open it, the business whose name it carries takes the heat (§8.1).
- **Precedent.** Gotti carried out truck hijackings at Idlewild in the 1960s. In February 1968 United Airlines employees identified him as having signed for stolen merchandise, and later that year he was arrested again, for a $50,000 load of cigarettes on the New Jersey Turnpike ([John Gotti](https://en.wikipedia.org/wiki/John_Gotti)).

### 6.7 The job catalog

The first version's rolled jobs at level 1, in 1931 dollars (§7.14). Each row is a kind of job, whose instances the game deals from the opportunities below; the other examples in §6.2 are building, buying and dealing, priced with their systems (§7.4, §8.2, §9, §10).

- **Base** is the base difficulty (§6.3), set so that a typical crew of the job's tier succeeds about 85% of the time on routine work, 72% on standard work and 55% to 65% on hard work. A typical crew is in the right roles, unscouted and led at its own tier, with the skill and grade usual at that rank in Act I: skill 35 for a citizen and 44 for associates, who hold no grade, and 52 at soldier III for soldiers, rising to 60 at soldier VI for the Don's work. A target guarded differently is a row of its own, because the risk sets the haul (§6.5).
- **Minutes** are the most the job takes played in person, at ×1 (§6.1). Run automated it takes 2 to 4 times as long, by its odds (§6.3), and on the street, where your people work, each minute is 0.6 of a game day. Jobs that are only ever ordered, never played, show their game time instead: the blockade, the drive, the bust-out, the strike, the gasoline-tax scheme, sabotage and the informant.
- **Heat** is what success adds in the neighborhood, with city and federal heat named where a job draws them (§8.1). Most of it is a stir that passes within days. Each point costs the family the neighborhood's own price for heat, under $2 where the streets are cool and $10–16 where they run hot late in the game, so the same job is worth less where heat is high (§8.1).
- **Jobs get harder from Act IV.** Each act from Act IV adds a twentieth to every job's difficulty, and a tenth instead to the protection and union rackets' difficulty and heat; from 1970 those rackets draw federal heat as well (§8.4). With rank counting more each act (§6.3), a family whose men keep rising holds its odds, and one that stands still slips.
- **Value and pay:** what the job brings the family, or the doer on a hustle, then what an order or contract pays each man upfront (§6.1), a steady cost for the family (§5.6). **In a war, recruiting costs double:** the pay for a recruiting order and the price of each recruit from a drive (§9.4).
- **Respect** is what the job earns the man who does or leads it: its base difficulty ÷ 9 for an order, and ÷ 8 for a contract or an operation (§5.2). Hustles earn none, and an underboss's projects and a Don's strategies count instead among his seat's responsibilities (§5.2).
- **Odds** are the typical crew's. Where they are low, as for the escorted truck, air cargo and a hit on an associate, the job is meant for a scouted target, a senior leader or a better crew (§6.3).

| Job | Tier | Slots | Base | Minutes | Heat | Takes | Gives | Value and pay | Respect | Odds |
|---|---|---|---|---|---|---|---|---|---|---|
| Steal a car | 0 hustle | Wheelman | 26 | 4 | 2 | — | A car: the chop shop pays $20 | $20 | — | 65% |
| Liquor run, as a driver | 0 hustle | Wheelman | 28 | 5 | 2, federal 1 | — | $30 from the contact (1931 to 1933) | $30 | — | 61% |
| Liquor run with your own cases | 0 hustle | Wheelman | 34 | 5 | 3, federal 1 | Up to 20 cases at $10 on rum row | $25 a case from a speakeasy: up to $300 a run (1931 to 1933) | $300 | — | 52% |
| Run numbers slips | 0 hustle | Earner | 20 | 2 | 1 | — | $6, the runner's cut | $6 | — | 73% |
| Burglary | 0 hustle | Specialist | 34 | 4 | 3 | — | About $35 in cash and goods, fenced | $35 | — | 52% |
| Recruit a citizen for a contact | 0 hustle | Fixer | 24 | 3 | 0 | — | $10 and a contact | $10 | — | 68% |
| Sell weed | 0 hustle | Earner | 30 | 3 | 2 | A bale at $50 | $110 on the street | $60 | — | 58% |
| Recruit nightworkers for a cabaret | 0 hustle | Fixer | 24 | 3 | 1 | — | $15 a recruit | $15 | — | 68% |
| Collect a debt for a friend | 0 hustle | Muscle | 26 | 3 | 2 | — | $15, a fifth of a $75 debt | $15 | — | 65% |
| Car theft for the family | 1 order | Wheelman | 30 | 5 | 2 | — | A car for the chop shop: $60 to the family once papered and sold | $60; $10 a man | 3 | 72% |
| Collections | 1 order | Muscle | 30 | 4 | 1 | — | $60 collected | $60; $10 a man | 3 | 72% |
| Deliveries | 1 order | Wheelman | 18 | 3 | 1 | — | A load moved: $25 of trucking saved | $25; $6 a man | 2 | 85% |
| Numbers running | 1 order | Earner | 18 | 4 | 1 | — | $90 of slips to the bank: $25 of profit | $25; $8 a man | 2 | 85% |
| Street dealing | 1 order | Earner | 37 | 4 | 3, federal 1 | Two units of product | About $70 of margin | $70; $10 a man | 4 | 61% |
| Recruiting | 1 order | Fixer | 30 | 4 | 0 | — | An associate, nightworker, gambler or construction worker | $40; $8 a man | 3 | 72% |
| Lookout | 1 order | Muscle | 18 | 3 | 0 | — | +5 to the power of the job it covers | $15; $5 a man | 2 | 85% |
| Scouting a tip | 1 order | Fixer | 30 | 5 | 1 | — | A tip: +8 intelligence and +5 planning, and the load named | $60; $10 a man | 3 | 72% |
| Buying guns for the family at a gun shop | 1 order | Fixer | 18 | 2 | 1 | — | Guns at the counter price; from 1938 a record that can be traced | $15; $5 a man | 2 | 85% |
| Selling ration stamps | 1 order | Earner | 37 | 4 | 2, federal 1 | — | $60 (1942 to 1945) | $60; $10 a man | 4 | 61% |
| Service a coin-machine route | 1 order | Wheelman | 18 | 4 | 1 | — | A route's vending machines, jukeboxes and pinball machines stocked and emptied: $40 to the family | $40; $8 a man | 2 | 85% |
| Pass counterfeit bills | 1 order | Earner | 37 | 3 | 2, federal 1 | $100 in bills from a batch | $100 in goods and change at the shops: $70 after the batch's price | $70; $10 a man | 4 | 61% |
| Impersonating a toll collector | 1 hustle | Earner | 37 | 4 | 0, city 3 | — | 60 cars' tolls at 50 cents: $30 (from 1931) | $30 | — | 61% |
| Big collections | 2 contract | Muscle, Muscle | 84 | 4 | 3 | — | $200 collected | $200; $25 a man | 10 | 85% |
| Racketeering: a big payer, or a union local | 2 contract | Muscle, Fixer | 96 | 5 | 4 | — | A big payer on protection, or $250 from a local while its racket lasts (§7.14) | $250; $30 a man | 12 | 72% |
| Run a backroom game for a night | 2 contract | Earner, Earner, Muscle | 139 | 6 | 2 | — | The house's $220 | $220; $20 a man | 17 | 85% |
| Take the bets on a big fight or race day | 2 contract | Earner, Earner | 84 | 5 | 2 | — | The book's day: about $180 kept | $180; $20 a man | 10 | 85% |
| Cut a parcel at a cutting lab | 2 contract | Specialist, Specialist | 84 | 5 | 3, federal 1 | A parcel of raw cocaine or heroin | Street goods: the cut stretches a parcel 1.6 times (cocaine) or 2 times (heroin) | $300; $30 a man | 10 | 85% |
| Escort a shipment | 2 contract | Shooter, Wheelman | 84 | 6 | 1 | — | The load arrives; the odds of hijacking it fall by half | $40 a man | 10 | 85% |
| Forge papers for a stolen car | 2 contract | Specialist | 41 | 4 | 1 | — | A stolen car papered: $60 more at the dealership | $60; $15 a man | 5 | 72% |
| Forge ration stamps | 2 contract | Specialist | 45 | 5 | 2, federal 1 | — | A batch of books: $120 (1942 to 1945) | $120; $25 a man | 6 | 66% |
| Print counterfeit bills | 2 contract | Specialist, Specialist | 96 | 6 | 2, federal 2 | Paper, ink and plates, $40 | A batch of $1,000 in bills, sold to passers at a third | $330; $40 a man | 12 | 72% |
| Cargo hijack: an unguarded truck | 2 contract | Wheelman, Shooter, Muscle | 90 | 5 | 6 | — | A load: $1,000 at retail, $300 fenced | $300; $25 a man | 11 | 95% |
| Cargo hijack: a guarded truck | 2 contract | Wheelman, Shooter, Muscle | 150 | 8 | 8 | — | A load: $2,500 at retail, $750 fenced | $750; $60 a man | 19 | 73% |
| Cargo hijack: an escorted truck | 2 contract | Wheelman, Shooter, Muscle | 190 | 10 | 10 | — | A load: $5,000 at retail, $1,500 fenced | $1,500; $120 a man | 24 | 16% |
| Cargo hijack: at a dock | 2 contract | Wheelman, Shooter, Shooter, Muscle | 210 | 10 | 10 | — | A dock load: $3,000 at retail, $900 fenced; a grievance with the waterfront | $900; $60 a man | 26 | 66% |
| Cargo hijack: air cargo | 2 contract | Wheelman, Shooter, Fixer, Specialist | 230 | 10 | 10, federal 2 | — | $5,000 at retail, $1,500 fenced (from 1939) | $1,500; $90 a man | 29 | 34% |
| Jewelry heist | 2 contract | Specialist, Shooter, Wheelman | 160 | 8 | 8 | — | Three lots of jewelry: $1,800 at retail, $540 fenced | $540; $45 a man | 20 | 58% |
| Crack a safe | 2 contract | Specialist, Muscle | 104 | 6 | 5 | — | About $350 | $350; $45 a man | 13 | 60% |
| Armed robbery of a payroll | 2 contract | Shooter, Shooter, Wheelman | 160 | 9 | 12 | — | About $800 | $800; $70 a man | 20 | 58% |
| Rob a rival's card game or numbers bank | 2 contract | Shooter, Shooter | 104 | 6 | 8 | — | About $400; a grievance | $400; $50 a man | 13 | 60% |
| Bribe delivery | 2 contract | Fixer | 30 | 3 | −2 | The bribe | The bribe lands: influence rises | $25 a man | 4 | 84% |
| Intimidating witnesses or jurors | 2 contract | Muscle, Fixer | 96 | 5 | 6, federal 1 | — | +15 to the trial odds; jurors draw 3 federal heat | $50 a man | 12 | 72% |
| Arson and bombing | 2 contract | Specialist, Wheelman | 104 | 6 | 0, city 8 | — | A rival front wrecked, or $400 of insurance | $400; $60 a man | 13 | 60% |
| Sanctioned hit | 2 contract | Shooter, Shooter, Wheelman | 160 | 10 | 15, federal 2 | — | The target removed; his guard's power adds to the difficulty | $250 a man | 20 | 58% |
| Hit on an associate or an independent | 2 contract | Shooter, Shooter | 120 | 8 | 10 | — | The target removed; no sanction is needed, but his friends remember | $100 a man | 15 | 34% |
| Blockade of a bridge or tunnel | 2 contract | Muscle, Muscle, Shooter, Shooter | 206 | 1 day | 0, city 12 | — | A rival's route cut for a day | $40 a man | 26 | 72% |
| Raid a rival front in your territory | 3 operation | Shooter, Shooter, Muscle, Muscle | 230 | 10 | 12 | — | Damage, robbery (a week's take and its goods, about $500) or the manager seized; defenders add to the difficulty | $500 | 29 | 60% |
| Racketeer an independent shop | 3 operation | Muscle, Muscle | 104 | 5 | 3 | — | A payer: 10% of its earnings, about $8 a week; a seller is difficulty 118 | $200 | 13 | 72% |
| Place coin machines in a shop | 3 operation | Muscle, Earner | 104 | 5 | 2 | — | The shop takes the family's machines: about $6 a week | $150 | 13 | 72% |
| Bust out a debtor's business | 3 operation | Earner, Fixer | 112 | 28 days | 3, federal 1 | A business whose owner owes the family's book | Its credit run up and its goods sold off: about $1,200, and then it fails | $1,200 | 14 | 60% |
| Sweep a front, club or home for bugs | 3 operation | Specialist | 58 | 4 | 0 | — | Finds a planted bug or wire (from 1968) | — | 7 | 52% |
| A recruiting drive at a hub | 3 operation | Fixer, Fixer | 104 | 3 days | 0 | $50 | One recruit for each rank of the man leading it, from the hub's weekly supply (§5.6); rivals at the hub add to the difficulty | $40 a recruit | 13 | 72% |
| Call a strike at a union local | 4 project | Fixer, Muscle | 112 | 7 days | 0, city 6 | — | The trade, dock or route shut until settled | — | — | 72% |
| Run a gasoline-tax scheme | 4 project | Fixer, Earner | 120 | 90 days | 0, federal 3 | — | A wholesaler's gasoline sold without the taxes owed on it: about $400 a week kept while it lasts (from 1983) | — | — | 60% |
| Sabotage a rival front, truck or boat | 5 strategy | Specialist, Wheelman | 126 | 8 hours | 6 | — | Its output stopped for 2 to 4 weeks | — | — | 60% |
| Plant an informant in a rival family | 5 strategy | Fixer, Fixer | 126 | 28 days | 0 | $300 | A level of intelligence on that family each season until exposed; its counter-intelligence adds to the difficulty | — | — | 60% |


**How often each comes up.** Each week, every neighborhood a family works deals it these opportunities per 100 citizens (§7.14): 5 car thefts, times the era's car ownership, worth half as much without a chop shop in the borough; 5 collections and 2 big collections; 1.5 racketeering or union jobs; 1 night of a backroom game and half a day at the book; trucks on the road, 1 unguarded, 0.6 guarded and 0.15 escorted; 0.15 jewelry heists, 0.2 safes and 0.1 payrolls; and in the war 4 ration-stamp sales and a batch to forge, and 1.6 times the car thefts, since no new civilian cars are sold. Hijacks at a dock or the airport, raids, hits, blockades and the higher tiers' work come from tips, events and orders. The coin routes come with the shops that take the family's machines, the bills to pass with each batch printed, and a bust-out with each debtor's business on its book.

**What the catalog was checked for.** It passes §14's test of the odds, with shown and seen within 4 points of each other in every band of ten over 10,000 jobs, the sampling's own noise, and within 1.5 over 40,000; and over its 56 rolled jobs each role is the best choice for 14% to 19% of them (Fixers and Earners 19% each, Muscle 17%, Wheelmen 16%, Shooters and Specialists 14% each), close to §5.4's one in six.

## 7. Economy

### 7.1 Money and respect

| Currency | Comes from | Spent on | Rule |
|---|---|---|---|
| **Dirty cash** | Illegal jobs and rackets | Bribes, crew wages, illegal purchases (guns, drugs, hired soldiers), kick-ups | Spent visibly (property, construction, city contracts, your own lifestyle), or beyond what the family's declared income explains, it raises the IRS's tax heat (§8.4). Capone's tax conviction in October 1931 is the lesson |
| **Clean cash** | Legal revenue and laundering (§7.8) | Property, construction, legal businesses, city contracts, investments, hospital funding | In Acts V and VI what a Don buys, legal holdings, political campaigns and the Commission's business, takes clean money only |
| **Family respect** | The Don's respect, less a little for each made man short of his rank's standing (below) | Commission votes, diplomacy, recruiting | Wherever you start, respect turns into money in the end |

**Family respect is the Don's to make.** A family stands among the others as high as its Don's acts have raised it: its family respect is his own respect, less a small deduction for each made man who has not yet earned the standing of his rank (design values):

- **His acts as Don** raise his respect: each season, 5 for each family his own out-earns; for each neighborhood taken, 60 by a sit-down, 40 by a squeeze and 20 by force, so the more peaceful the conquest, the more it earns (§10.4); 100 for a war won, when the enemy sues for peace (§9.4); 10 for each motion he carries at the Commission, 20 for each grievance it upholds for him, and 10 a season while he holds the chair (§9.4); 5 for each marker he honors (§10.2) and for each occasion he hosts (§5.11); and his prestige, 1 a season for each tier of his compound, each level of its decoration and each antique in his garage (§5.9, §10.2).
- **His failures** lower it: 100 for a war lost, 40 for each neighborhood lost, 20 for each grievance upheld against him and 20 for each marker he breaks. His acts move the family's respect, never his men's: a war lost costs the family its standing, but each of his men keeps the respect he has earned (§5.2).
- **The deductions,** for as long as a made man stays below his rank's line: 1 for a soldier under 200 respect, 3 for a capo under 600 and 6 for an underboss under 1,000. A growing family's respect sits a little below its Don's until its new men earn their places, and an underboss raised for his earnings alone (§5.3) costs it the most.
- **A new Don** brings his own respect to the seat, so a family's standing falls when its Don dies and climbs again as the new one proves himself. At the start every Don holds 1,500 respect, so the families begin level.

**Where money is kept.** Keep money in more than one place: a raid empties a stash, a federal case can freeze a bank account, and a money man can be arrested, skim or vanish with your balance.

| Where | Holds | What it's for | What can go wrong |
|---|---|---|---|
| **Cash in hand** | Dirty and clean | Most deals: bribes, wages, street purchases | A stop at a crossing takes it all (§8.5); robbery |
| **Stashes:** your home, the family's safehouses and businesses, the compound's counting room and the Don's stash | Dirty and clean | Paying out locally; holding dirty cash until it is laundered | Raids, except on the warehouse's protected floor (§6.4) |
| **A bank account**, at any borough's bank (§7.5) | Clean only | **Buying property**; small loans | Deposits over $10,000 reported from 1970; frozen by a federal case |
| **The money man's offshore account** (§7.8) | Dirty in, clean out | **Shipments from abroad**, such as raw narcotics for your dock (§7.2); large loans | His arrest, his greed or his disappearance |

**It takes money to make money.** What a family earns starts with what it spends first: the associates it pays for every order, and the resources its fronts, plants and men need before they earn (§5.6, §7.2).

**What the money is for.** Most of what a family spends goes on five things (§7.14), from Act III much of it through its capos' and underbosses' running costs (§7.9):

- **Security:** guns, ammunition and armor for its men (§7.10) and the cars they drive (§5.9), replaced as they are lost, worn out or outclassed, and bought in bulk in a war (§9.4).
- **Resources:** food for the men it quarters, and the loads that feed its shops, fronts, plants and building through its underbosses' supply chains (§7.2).
- **Property:** plots and buildings, in its own neighborhoods and, once its Don buys in, in others' (§10.4), with the property tax on every plot (§2.4).
- **The compound and the family's buildings:** new buildings, tiers and upgrades, in cash and resources (§10.2, §10.6).
- **Associate work:** every order is paid upfront, recruiting and car theft above all, and recruits cost double in a war (§5.6).

Beyond these, the largest sink is the expansions: from Act III a family's capos and underbosses buy parts in Lansky's venues at a year or more of its earnings apiece, and each venue takes a crew out of the city, which spreads a family thin if it holds too many at once (§3.12).

**What you earn and spend grows with your rank** and with the ground you hold (§5.1, §5.9):

| Rank | What you earn | What you spend it on | What holds you back |
|---|---|---|---|
| **Associate and soldier** | Small: the pay for each order and contract (§6.1) | Your lifestyle: your home, clothes, car and guns (§5.9) | Your rank's lifestyle ceiling, until you earn your way up |
| **Capo** | Your crew's take from your neighborhood, after its bills, the associates' orders among them (§5.6), and your kick-up (§7.9) | Your crew's guns, armor and cars; your fronts and rackets; from Act III, their running costs (§7.9) and parts in the expansions' venues (§3.12) | What your neighborhood can bear |
| **Underboss** | Your neighborhood's earnings, after its bills and your kick-up | Its buildings, production and supply chains (§7.2); from Act III, their running costs (§7.9) and parts in the expansions' venues (§3.12) | Your neighborhood's ground, and what the Don approves |
| **Don** | The family's take: the kick-ups that reach you, after every bill | Your bigger deals (§7.9): property at your level, the compound, the price of peace (§9.4), campaigns (§8.6), and the family's seats in the expansions' venues, with Atlantic City's permission (§3.12) | Your borough's ground and the resources you control |

**A Don's ceiling is his borough.** Once his borough is built out, a Don grows only by taking ground, and the growth that pays soonest is where his money already goes: the borough he trades with most, above all one that charges him a premium, such as Staten Island's tax on every cargo (§7.2), the Bronx's price for wood (§7.13) or an importer's price for a resource he lacks. Each neighborhood he takes there earns for him instead, and a conquered borough's import, dock and singletons become his (§9.7, §11.6).

### 7.2 Supply chains: resources, cash cows and goods

Everything the families trade runs along a chain: where it comes from, where it is made or processed, and where it is sold or used. Its buildings are defined in §7.4 (storefronts), §7.5 (singletons), §10.1 (production and racket sites) and §10.2 (the compound).

**Two doors to the world.** A borough's own imports come in by land, and its dock is its door to the trade markets. The two never mix: trouble at a dock doesn't touch the imports, and a cut road doesn't close the dock.

- **The land routes** carry each borough's own imports by truck and freight car, over the bridges, through the tunnels and along the rail lines, to a depot in the borough. Each route is kept open or cut on its own: escorts and paid police at the crossings keep it open (§8.5); hijacks (§6.6), a blockade (§6.2) or a strike (§9.3) cut it, and while it is cut the imports wait at the depot's gate or are bought at a dock at full price.
- **The dock** (§7.5) is where a family buys and sells beyond its own imports: goods from other families and from abroad, such as raw narcotics paid for offshore (§7.1), and everything it exports. Port Newark is New Jersey's (§7.6).

**From the gate to the shop.** Each underboss sets up his neighborhood's supply chains (§5.1): which of the family's stocks feeds each of its shops, fronts and plants, and how much, from what the family can spare once its men are fed, topped up at the wholesale market or the dock. Freight waits at the depot's gate or on the pier until a truck collects it. The family's own trucking company (§7.5) carries its loads at cost; a family without one, or with more loads than its trucks can carry, hires outside truckers, who charge twice as much and whose drivers can be bought or followed (§9.3). Every load is a real truck on the map, from the depot or the dock to the compound, the restaurants and wherever else it is bound, so it can be hijacked (§6.6), and a shop whose loads don't arrive runs short of input (§7.4).

**The routes in.** Geography decides who can squeeze whom. Queens' freight crosses the Bronx, Brooklyn's crosses Queens, Staten Island's crosses New Jersey, and Manhattan's comes both ways, by road through New Jersey and by rail through the Bronx. So the Bronx, Queens and a sixth family in New Jersey (§3.9) can hijack or cut a rival's route on their own ground, and Manhattan, with two ways in, is the hardest to cut off. Each new crossing adds a way around:

| Borough | Its imports come in by | Depot | New ways in |
|---|---|---|---|
| **Manhattan** | Road from New Jersey through the Holland Tunnel (1927), and the New York Central's freight line from upstate, down through the Bronx and the West Side, raised above the streets as the High Line in 1934 | A West Side freight depot | The George Washington Bridge (25 October 1931); the Pulaski Skyway into the Holland Tunnel (1932); the Lincoln Tunnel (1937) |
| **Bronx** | Rail and road from upstate and New England | A South Bronx freight yard | The Major Deegan's first section, from the Triborough Bridge to the Grand Concourse (April 1939) |
| **Queens** | Rail from the Bronx over the Hell Gate Bridge, on the New York Connecting Railroad (1917), to the Fresh Pond yard in Glendale, beside Ridgewood | Fresh Pond | The Triborough Bridge (11 July 1936), by road from the Bronx and Manhattan; the Bronx–Whitestone Bridge (1939); the Queens–Midtown Tunnel (1940) from Manhattan; the Throgs Neck Bridge (1961) |
| **Brooklyn** | The same line, which runs on south of Fresh Pond as the Bay Ridge Branch to the 65th Street Yard; road and rail along Atlantic Avenue from Long Island | The 65th Street Yard | The Brooklyn–Battery Tunnel from Manhattan (1950); the Verrazzano–Narrows Bridge from Staten Island (1964) |
| **Staten Island** | Road from New Jersey over the Goethals Bridge and the Outerbridge Crossing (both 29 June 1928), and rail over the Arthur Kill swing bridge (1890) | A Port Richmond depot | The Bayonne Bridge (15 November 1931); the Verrazzano–Narrows Bridge from Brooklyn (1964), its first road link to the rest of the city. Garbage never passes a depot or a dock: it goes by scow and by truck straight to the dump, at Fresh Kills from its first scow in April 1948 |
| **New Jersey** | Recruits and hired soldiers by bus and rail | The bus station in Jersey City | The New Jersey Turnpike (5 November 1951) |

([Holland Tunnel](https://en.wikipedia.org/wiki/Holland_Tunnel); [West Side Line](https://en.wikipedia.org/wiki/West_Side_Line); [High Line](https://en.wikipedia.org/wiki/High_Line); [Arthur Kill Vertical Lift Bridge](https://en.wikipedia.org/wiki/Arthur_Kill_Vertical_Lift_Bridge); [George Washington Bridge](https://en.wikipedia.org/wiki/George_Washington_Bridge); [Pulaski Skyway](https://en.wikipedia.org/wiki/Pulaski_Skyway); [Lincoln Tunnel](https://en.wikipedia.org/wiki/Lincoln_Tunnel); [Interstate 87](https://en.wikipedia.org/wiki/Interstate_87_%28New_York%29); [Hell Gate Bridge](https://en.wikipedia.org/wiki/Hell_Gate_Bridge); [New York Connecting Railroad](https://en.wikipedia.org/wiki/New_York_Connecting_Railroad); [Triborough Bridge](https://en.wikipedia.org/wiki/Robert_F._Kennedy_Bridge); [Bronx–Whitestone Bridge](https://en.wikipedia.org/wiki/Bronx%E2%80%93Whitestone_Bridge); [Queens–Midtown Tunnel](https://en.wikipedia.org/wiki/Queens%E2%80%93Midtown_Tunnel); [Throgs Neck Bridge](https://en.wikipedia.org/wiki/Throgs_Neck_Bridge); [Brooklyn–Battery Tunnel](https://en.wikipedia.org/wiki/Brooklyn%E2%80%93Battery_Tunnel); [Verrazzano–Narrows Bridge](https://en.wikipedia.org/wiki/Verrazzano%E2%80%93Narrows_Bridge); [Outerbridge Crossing](https://en.wikipedia.org/wiki/Outerbridge_Crossing); [Bayonne Bridge](https://en.wikipedia.org/wiki/Bayonne_Bridge); [Fresh Kills Landfill](https://en.wikipedia.org/wiki/Fresh_Kills_Landfill); [New Jersey Turnpike](https://en.wikipedia.org/wiki/New_Jersey_Turnpike))

**The choke points.** Where there are few ways across, whoever holds an end, or pays the police at its posts (§8.5), decides what crosses: a blockade (§6.2), a strike (§9.3) or a hijack crew there stops every route that uses it, until a new crossing opens a way around. Where there are many, traffic goes around a cut, slowed by a day for each delivery (design values). Every crossing between the boroughs:

| Between | The crossings | A choke point? |
|---|---|---|
| **New Jersey and Manhattan** | By road only: the Holland Tunnel (1927), the George Washington Bridge (25 October 1931) and the Lincoln Tunnel (1937, with a second tube in 1945 and a third in 1957), and the Hudson ferry from 1946 (§8.5). Freight cars can't use the Pennsylvania Railroad's tunnels under the Hudson and the East River (1910), so rail freight from New Jersey crosses the harbor by car float, or 140 miles north at Selkirk, a detour known as the "Selkirk hurdle" (§2.5, liberty 14) | **Yes**, the city's front door: one crossing at the start, two from October 1931 and three from 1937 |
| **New Jersey and Staten Island** | The Goethals Bridge and the Outerbridge Crossing (both 29 June 1928), the Bayonne Bridge (15 November 1931), and the railroad's Arthur Kill swing bridge (1890), replaced by a lift bridge in 1959 | **Yes**: until 1964 Staten Island's imports have no other way in |
| **Staten Island and the rest of the city** | Directly, ferries only until the Verrazzano–Narrows Bridge (21 November 1964): from St. George to Manhattan all game, and to Brooklyn, at 39th Street until a fire at St. George on 25 June 1946 and at 69th Street until the bridge opened. The 69th Street boats carried 8,000 vehicles a day by then, but each took "only 42 vehicles, which meant for traffic jams at both of the ferry's slips". Otherwise the way is by road through New Jersey, across both choke points above | **Yes, the tightest**, held by whoever holds the Ferry (§7.6) |
| **The Bronx and Queens** | No road bridge until the Triborough Bridge (11 July 1936), only the railroad over the Hell Gate Bridge (1917), which carries Queens' and Brooklyn's imports (above); then the Bronx–Whitestone (1939) and the Throgs Neck (1961) | **Yes until 1936**, and the Hell Gate's track all game |
| **Manhattan and Queens** | The Queensboro Bridge (1909), the Triborough (1936) and the Queens–Midtown Tunnel (1940). The way round is through Brooklyn | No, though the Queensboro is the only road until 1936 |
| **Manhattan and the Bronx** | Seven road bridges over the Harlem River by 1910, from the Washington Bridge (1888) to the Madison Avenue Bridge (1910); the New York Central's freight line over the Spuyten Duyvil Bridge; and from 1936 the Henry Hudson and Triborough bridges, and the Alexander Hamilton (1963) | No |
| **Manhattan and Brooklyn** | The Brooklyn (1883), Williamsburg (1903) and Manhattan (1909) bridges, and the Brooklyn–Battery Tunnel (1950) | No |
| **Brooklyn and Queens** | Newtown Creek forms part of their border, crossed by bridges such as the one at Meeker Avenue, rebuilt as the Kosciuszko in 1939, and the Pulaski (1954); the rest is land, for Staten Island is the only borough with no land border to another | No |
| **Brooklyn and New Jersey** | No direct road or track, so the way round is through Manhattan, and freight crosses the bay by car float, as it does from the Pennsylvania Railroad's Greenville Yard (1904) to the 65th Street Yard, which the game counts as dock trade | Not a land route |

([List of bridges and tunnels in New York City](https://en.wikipedia.org/wiki/List_of_bridges_and_tunnels_in_New_York_City); [Lincoln Tunnel](https://en.wikipedia.org/wiki/Lincoln_Tunnel); [Greenville Yard](https://en.wikipedia.org/wiki/Greenville_Yard); [North River Tunnels](https://en.wikipedia.org/wiki/North_River_Tunnels); [Staten Island Ferry](https://en.wikipedia.org/wiki/Staten_Island_Ferry); [West Side Line](https://en.wikipedia.org/wiki/West_Side_Line); [Brooklyn Bridge](https://en.wikipedia.org/wiki/Brooklyn_Bridge); [Williamsburg Bridge](https://en.wikipedia.org/wiki/Williamsburg_Bridge); [Manhattan Bridge](https://en.wikipedia.org/wiki/Manhattan_Bridge); [Queensboro Bridge](https://en.wikipedia.org/wiki/Queensboro_Bridge); [Henry Hudson Bridge](https://en.wikipedia.org/wiki/Henry_Hudson_Bridge); [Alexander Hamilton Bridge](https://en.wikipedia.org/wiki/Alexander_Hamilton_Bridge); [Newtown Creek](https://en.wikipedia.org/wiki/Newtown_Creek); [Kosciuszko Bridge](https://en.wikipedia.org/wiki/Kosciuszko_Bridge); [Pulaski Bridge](https://en.wikipedia.org/wiki/Pulaski_Bridge); [Staten Island](https://en.wikipedia.org/wiki/Staten_Island))

**What the lines really carried** was mostly food and fuel. The West Side freight brought coal, dairy products and beef into Manhattan ([High Line](https://en.wikipedia.org/wiki/High_Line)); the city opened the Bronx Terminal Market, a wholesale fruit and vegetable market south of Yankee Stadium, in 1935 ([Bronx Terminal Market](https://en.wikipedia.org/wiki/Bronx_Terminal_Market)); the Bay Ridge line was electrified in 1927 for the New Haven's freight off the Hell Gate Bridge, and its 65th Street yard had had piers for lumber since 1907 ([Bay Ridge Branch](https://en.wikipedia.org/wiki/Bay_Ridge_Branch); [65th Street Yard](https://en.wikipedia.org/wiki/65th_Street_Yard)); and Brooklyn's Wallabout Market sold produce, meat and provisions from 1884 until the Navy Yard took its ground in the war ([Wallabout Market](https://en.wikipedia.org/wiki/Wallabout_Market)). The game gives each borough one building resource and one cash cow instead (§2.5, liberty 3).

**Why land, and not the sea.** Much of the real trade came by ship, heroin from Marseille among it ([French Connection](https://en.wikipedia.org/wiki/French_Connection)). The game keeps the sea for the trade markets and brings each borough's own import by land whatever its real origin, so that the docks and the routes are two things to hold, and a family can lose one without the other.

**Each family guards its own dock, and the waterfront works them all.** Each borough's dock stands on its family's ground and is guarded by its men, but one of Anastasia's men runs each pier as foreman through the union local, and he is the man the borough's family deals with to land or ship anything (§2.3). The real waterfront worked the same way: the mob would "extract tribute from shipping companies by threatening to prevent cargo from being loaded or unloaded", and took kickbacks through the foremen who hired at the daily shape-up ([International Longshoremen's Association](https://en.wikipedia.org/wiki/International_Longshoremen%27s_Association)).

**Staten Island sets the tax.** Every cargo through every dock pays the waterfront a tax, and Staten Island sets each family's rate: the waterfront's leader while he is an underboss, the Don once the faction merges into the family. A low rate is a favor that friends return; a high one raises a rival's cost on everything it lands or ships, and the family taxed hard cools towards Staten Island. From 1931, long before Fresh Kills, that is Staten Island's leverage over every family (§11.1).

- **The rate** (design values) starts at 8% of the trade through a family's dock, 0.08 points lower for each point of that family's influence with the waterfront's leader and 6 higher for a family a coalition has formed against, held between 3% and 18%, and at most 6% once the Waterfront Commission licenses the piers (below). An AI leader moves each rate once a season within that range: lower for friends and for families wavering towards taking their own dock, higher for enemies, for the other bloc and when Staten Island needs money.
- **Where the money goes.** The tax pays the foremen and the waterfront's bribes; the rest goes to its leader, who kicks up to his Don like any underboss and spends what he keeps on his own men and on friends in other families. The richer the faction, the stronger his claim to the Don's seat (§3.5, §5.7).

**Three things put a family's trade at risk:**

- **An enemy in Staten Island.** Its rate rises, and once it stands against the waterfront, the foremen refuse its cargo (below).
- **A war with Staten Island's ally.** The waterfront takes the ally's side, and the family's cargo waits or is refused.
- **Taking a dock.** A family can throw the waterfront off any pier, its own or another borough's, by force (a raid that seizes the foreman, §9.1) or by winning the longshoremen's local with three levers, which add up: its **business agent** (a bribe, quick but rented, since the waterfront can buy him back), an **election** in the local (a slate backed with money and men, which holds for years, though leaning on voters draws dock heat) and a **strike** (§9.3: calling one shuts the dock to everyone, your own cargo included, until the waterfront gives way; breaking one the waterfront calls wins the shippers). It then puts one of its capos on the pier as foreman, with his crew to hold it (§5.4), lands its own cargo free of the tax and charges others to land theirs, so a family that takes every dock becomes the tax man for as long as it can hold them. The cost is the boycott, which follows by itself (below), since the waterfront turns Distant if the family won the local and Hostile if it used force (§5.2):
  - The waterfront's other docks refuse anything sent by that family or bound for it, so it buys other families' imports through a middleman at a markup, lands them at its own dock at full price, or trucks them from another dock that has broken away.
  - The waterfront fights to win the dock back, and can cut its tax for the families that stay, so that they don't follow.
  - The first family to break away bears the boycott alone, unless it takes two or more docks at once; each dock that follows weakens it, because the docks that have broken away trade with each other (§11.3). The Castellammarese pair pay their tax to a faction of the other bloc (§2.2), so they have the most reason to break away, and two can go together. Anastasia's troubles are what move them: when he is at war, under indictment or dead, Brooklyn and Queens are the likeliest to take their docks and split away.

**Anastasia calls a boycott; each foreman enforces it.** Anastasia, or the Staten Island Don he answers to, calls a boycott on any family that stands **Distant or Hostile** with the waterfront, as the family that took a pier does for its own, and each foreman enforces it on his pier (design values). He lands the cargo of a family **Neutral or better** with the family he works for (Staten Island's waterfront while he is Anastasia's man, or the family that took his pier), at its rate, and refuses a boycotted family's, unless its influence with him has reached the friendship threshold (§5.2): a foreman you have cultivated keeps landing your cargo after his bosses have turned against you. So a family that harms the waterfront, wars with its ally or takes one of its piers is refused everywhere except where it has a friend, and the dock panel shows each foreman's answer before you ship.

**Dividing the docks runs through Anastasia.** One man holds the faction together, so a family can divide it through him:

- **Befriend him.** A family close to Anastasia gets his lowest rate, and with his blessing it can take its own dock without a boycott, because the waterfront stays its friend.
- **Remove him.** If he is killed or purged before he takes the Don's seat, the faction splits: each dock passes to its borough's family free of the tax, which puts one of its capos on the pier as foreman, and the docks bargain with each other one by one. Killing an underboss risks war with Staten Island (§9.1).
- **Who leads after him.** If he dies any other way, the faction passes whole to his brother Anthony, who ran ILA Local 1814, and after Anthony's death in 1963 to Anthony Scotto, who had married Anthony's daughter in 1957 and became the "successor New York waterfront racketeer" ([Anthony Anastasio](https://en.wikipedia.org/wiki/Anthony_Anastasio)). Once the faction has merged into the family, they run the docks for its Don. Either way Staten Island keeps the docks after him with a looser grip, and every pier is open to a family willing to take it.

**History changes the waterfront:**

- **If Anastasia takes the Don's seat,** as he did in 1951, the waterfront and its tax merge into the Staten Island family (§3.5).
- **From 1953** the Waterfront Commission, a bi-state agency set up by a compact between New York and New Jersey, screens, registers and licenses everyone who works on the docks, and can deny or revoke a licence for criminal activity (§8.4) ([Waterfront Commission](https://en.wikipedia.org/wiki/Waterfront_Commission_of_New_York_Harbor)). It is a law-enforcement agency, so no family can own it: a family bribes its people to get its men licensed and its piers inspected lightly. Dock heat rises on every pier, and once hiring runs through the Commission's employment information centers, no foreman can refuse a family's cargo any longer, and the waterfront's boycotts end.
- **From 1956** containers draw shipping to Port Newark (§7.6). In the 1970s the industry moves "from Manhattan and Brooklyn to the Staten Island and New Jersey docks" ([International Longshoremen's Association](https://en.wikipedia.org/wiki/International_Longshoremen%27s_Association)), so Manhattan's and Brooklyn's docks lose their trade and Staten Island's gains.

**The dock table.** Once two or more families hold docks, the rates stop being one man's call. Each dock-holding family sends a delegate to a table of their own, with a seat for each dock it holds, and the table votes each family's rate, and sanctions on a family that breaks its rules. A sanction turns the family of every seated dock Distant towards the family sanctioned, so their foremen refuse its cargo by themselves until the table lifts it; from 1953, when no foreman can refuse, a sanction doubles its rate instead (design values). It is neither the Waterfront Commission nor the Mafia Commission (§9.4), and it decides only rates and sanctions: prices stay with the markets (§7.7).

**Port Newark stays outside the waterfront;** the dock owner runs it (§7.6). **Losing a dock** costs a family its trade, not its imports, which keep coming by land: until it takes the dock back, it trades through whoever holds another dock, at that dock's rate.

The tables below name each import's historical borough; the Ellis Island settings can move them (§3.2).

**Resources:**

| Resource | Imported by | Otherwise produced at (underboss builds) | Goes to | Trade |
|---|---|---|---|---|
| **Food** | Brooklyn, by rail and along Atlantic Avenue (above) | Farms and fisheries | The wholesale market, then restaurants, butcher shops, diners and pizza shops; the compound kitchen; the hospital; population growth | Exportable |
| **Wood** | Bronx | Timber yards on timber land; slum demolition | The construction company (low and medium density; compound tiers I, II and V; decoration); furniture stores; newspapers | The scarcest resource: barter, or cash at a premium (§7.13) |
| **Steel** | Manhattan | A steel factory | The construction company (upgrades, high density, compound tiers III to V); the car factory; the arms factory; the compound workshop (armor) | Exportable |
| **Cement** | Queens | A cement factory | The construction company (nearly every building and upgrade); city infrastructure | Exportable |

Steel and cement are worked only by the borough's **construction company**, and your **influence with City Hall** sets how much you are allowed to build (§8.2, §10.1).

**Making your own.** Any family can build the production that makes what it would otherwise import (§10.1), but it pays only with three things in place: **supply** (the land it needs, such as timber land, farmland, the waterfront for a fishery or an industrial plot, and the steel, cement and wood to build it), **men** (associates to run it) and **security** (guards or ready strength nearby, since rivals raid and sabotage production, §9.3). Short of them, the importer's discount wins (§11.3).

**Feeding the family.** The compound's kitchen and mess (§10.2) feeds every made man and hired soldier the family quarters, a tenth of a load of food a week each, from the family's own stocks or bought at the wholesale market, and in a week it runs short its men lose loyalty, and in a war morale (§9.4). Food the family has to spare goes first to its own restaurants, butcher shops, diners and pizza shops, as their input (§7.4). What they can't use is sold at the market or given to the poor of the slums through a soup kitchen, each load raising the family's public perception in the borough, up to a limit each season in each neighborhood (§5.2). Newark's Boiardo "funded soup kitchens in the First Ward" ([Richard Boiardo](https://en.wikipedia.org/wiki/Richard_Boiardo)), and in Chicago, "In an effort to clean up his image, Capone donated to charities and sponsored a soup kitchen" ([Al Capone](https://en.wikipedia.org/wiki/Al_Capone)).

**Cash cows:**

| Cash cow | Imported by | Otherwise produced | Processed at | Sold through | Era (§4.3) |
|---|---|---|---|---|---|
| **Weed** | Brooklyn | Grow houses | — | Associates on the street; clubs; **flower shops** | Illegal in the state from 1927, federal from 1937 |
| **Cocaine** | Manhattan | Raw, landed at a dock and paid for offshore (§7.1) | A **cutting lab** | Nightclubs and cabarets | Booms in the 1970s and 1980s |
| **Heroin** | Queens | Raw, landed at a dock | A cutting lab | Street networks; **pizza shops**, as the Pizza Connection showed | Marseille labs from the 1930s; peaks in the 1960s |
| **Gambling** | Bronx (gamblers) | The gamblers of every neighborhood (§7.3) | A numbers bank | Numbers drops in bars, **barbershops**, candy stores and social clubs, where bets were placed "at a tavern, bar, barber shop, social club" ([Numbers game](https://en.wikipedia.org/wiki/Numbers_game)); backroom games in restaurants; bookmaking in bars; the hotel casino; Aqueduct | Squeezed by the lottery (1967) and off-track betting (1971) |
| **Nightwork** | Staten Island (nightworkers) | Associates recruit | — | The nightlife storefront (§7.4) | Federal if it crosses a state line |
| **Garbage** | Staten Island (garbage and landfill capacity) | Every building and citizen makes it | Carting companies and depots | Disposal at a landfill, a city incinerator or, late, a waste-to-energy plant; the carting contracts are the money (§7.11) | Regulated from 1996 |

The family whose cash cow it is buys at the import discount, about 60% of what the others pay at the docks (§11.3). Raw product trades like any other good (§7.7).

**Goods:**

| Good | Comes from | Through | Goes to |
|---|---|---|---|
| **Cars** | Theft (citizens, associates); the car factory | The chop shop: parts and new papers | The dealership; the taxi service; the family garage; the fence. Stolen cars across a state line are a federal crime (Dyer Act). No new civilian cars 1942–45 |
| **Alcohol** | 1931–33: rum-row ships, landed on the Jersey shore or at a dock, and stills. From 1934: licensed distillers, through a **liquor distributor** a family can own | The warehouse | Bars, nightlife, restaurants. White from Repeal |
| **Jewelry** | Heists and cargo hijacks (soldier contracts); legal wholesale | — | Jewelry stores, which sell it and fence it |
| **Hijacked cargo** | Truck, dock and air-cargo hijacks | The warehouse; the furniture store, which fences and stores it | Resale; the fence |
| **Weapons and ammunition** | Gun shops; Port Newark; from Act IV the licensed arms factory | The armory | Units; trades between families (§7.10) |
| **Armor** | The compound workshop, from steel; the fence, and later the gun shop | The armory | Units (§7.10) |
| **Ration stamps** | 1942–45: forged by Specialists, or stolen | — | Associates on the street; butcher shops |

### 7.3 People as a resource

- **Population.** Each neighborhood's population follows its housing capacity (density × plots) and how content its citizens are, which also moves each family's public perception in the borough (§5.2). Contentment rests on jobs, safety (low heat), services (hospital, university), garbage collection, and protection its shops can bear (§7.4).
- **Growth against control.** A family controls only as much of its borough as it has men to cover. Each associate, soldier and capo covers a share of the population, more with rank and with a social club or front nearby (design values): an associate 1.2 citizens (§7.14), a soldier 3 and a capo or an underboss 10; each storefront 1, and each neighborhood held 5 for its union local and precinct; a third more with a social club for every capo. The map shows each neighborhood's coverage. Where the population grows faster than the family, the surplus is uncontrolled: independents open shops, protection goes unpaid, rivals buy in more cheaply (§10.4), its recruits go to whoever pays most, and crime nobody controls raises the neighborhood's heat. Early on, with few members and fast growth, it is easy to be outpaced; later each new citizen matters less, because control also comes from what you have built (fronts, the union local, the precinct) and growth slows as neighborhoods fill.
- **Citizen mix per 10 citizens:**

  | Borough | Nightworkers | Gamblers | Regular economy | Effect |
  |---|---|---|---|---|
  | Default | 1 | 2 | 7 | — |
  | Bronx | 1 | 4 | 5 | Gambling stronger, the legal economy slightly weaker |
  | Staten Island | 3 | 2 | 5 | Nightlife stronger, the legal economy slightly weaker |

  These two rows follow the imports of gamblers and nightworkers, and move with them in the settings (§3.2).

- **What each group does.** **Nightworkers** staff nightlife fronts. **Gamblers** feed backroom games, numbers, bookmaking and the casino. **Regular citizens** are the customers and workers of legal businesses and fill the housing; associates recruit **construction workers** among them for the borough's construction company (§7.5). Any citizen can become a recruit, with the two traits he was born with (§5.5).
- **Housing density:** **low**, wood and cement; **medium**, wood and cement with a steel upgrade; **high**, steel and cement.
- **Slums** house people cheaply and badly: low rent, high heat, and **wood** when they come down (§10.1). Over the years the city seizes them and sells their plots, to citizens and families alike (§2.4).

### 7.4 Storefronts

Every storefront runs in **legal mode** (clean revenue, with laundering capacity that rises with legal revenue) or **front mode** (an illegal function on top, more heat, and laundering at 70% of what it would as a legal shop). A business can stay purely legal. Each storefront's output scales with how much of its **input** is supplied.

**Front or legal.** A front is the fast money when you build or reopen: its take from the neighborhood's rackets dwarfs a new shop's legal profit, about four times as much on an ordinary site in 1932. A legal shop gains in other ways (design values):

- **Goodwill.** Its trade grows by a quarter over its first two years in legal mode; a switch of mode starts it again.
- **No raids.** The police raid fronts, never a shop run legal (§8.1).
- **Fewer men.** A front needs about an associate to run and cover it, a legal shop a quarter of that and a staple an eighth (§7.3).
- **All its trade.** A front loses 5% of its customers, and a tenth of a percent more for each point of its neighborhood's heat.
- **Busy sites.** A shop's legal trade follows its neighborhood's commercial pull (§7.14); where it draws at least 1.3 times its borough's average, legal profit can rival a front's take from the start.
- **Staples.** Run legal, a staple draws 1.6 times an ordinary shop's trade, so it earns more legal than as a front, which loses that pull. It costs 1.5 times an ordinary shop's price when its day to sell comes (below), and bought to run legal it comes with its goodwill.

After the first years heat decides. Heat's price (§8.1) and legal trade both grow, so more and more shops are worth more legal, which is why bars go legal when La Guardia and Dewey arrive (§11.2) and the late game drifts legal. The AI families weigh every shop both ways each season, counting heat's price, raids, men and laundering, and switch when the other mode is worth 15% more.

**Who owns them.** At the start most storefronts belong to no family: mom-and-pop shops, and a few bigger, popular restaurants, with the families' and the factions' own (§2.3) among them.

**What each family holds on the first day.** Besides its singletons (§7.5), each family holds the shops and property its rackets ran on in 1931 (§2.1), where it ran them, a few on another family's ground. Where the record names no shop, the racket's usual front stands in: a candy store or barbershop for numbers, a butcher shop for loansharking:

| Family | On its own ground | On others' ground |
|---|---|---|
| **Manhattan** | Speakeasies and a cabaret in Midtown and Times Square; bars and candy stores on the Lower East Side with Costello's slot machines; garbage carting, and trucking routes in the Garment District; the guard on its dock in Hell's Kitchen | — |
| **Bronx** | Numbers drops in candy stores and barbershops in Morrisania and Belmont; the ice routes of Reina's ice-box monopoly; Gagliano's lathing and hoisting firms, which work for its construction company | A numbers bank in East Harlem, the part of it the family controlled |
| **Queens** | A cement yard in Long Island City; bars in Ridgewood and Maspeth | Shops in Williamsburg, the Castellammarese clan's base, and the Don's house in Brooklyn (§2.5, liberty 4) |
| **Brooklyn** | Profaci's olive-oil importing business, with a warehouse and a grocery; a butcher shop for loansharking and a barbershop numbers drop in Bensonhurst; a nightlife front for its prostitution racket | — |
| **Staten Island** | The guard on its dock; the island's first dumps and its garbage carting (§7.11) | The waterfront's piers in every borough through Anastasia's faction (§7.2), Brooklyn's Local 1814 from 1932, and the Don's house in Brooklyn |
| **The factions** | The waterfront's foremen work every pier; the dock owner holds Port Newark; the Newark and Elizabeth families keep their rackets in Newark and Peterstown (§2.3) | — |

- **One of each per family.** A neighborhood holds at most one storefront of each type per family; independents don't count against that. Nightlife and gun shops are scarcer still: one per neighborhood in all, because each needs a licence.
- **Saturation.** A neighborhood's demand for each type is shared among all its shops of that type: each takes 1 ÷ (1 + each rival family's shop + 0.8 for each independent) of the type's trade, weighted by its quality (its level, and how fully its input is supplied) and its prices, and a front loses a little to its heat (above). If all five families run a butcher shop in one neighborhood, each earns a fraction of what one would. So the pull is to put the others out of business by any means (raids, §9.1; sabotage, §9.3; the police, §8.2), and in the end to buy every plot you can in your own neighborhoods so that they can't come back.
- **Independents** come in three kinds: **sellers** can be bought out; **payers** pay a capo for protection (§6.2), and enough pressure makes them sell; **staples** won't sell or pay at any price, and change hands only with time: a retirement, a death, heirs who sell, a neighborhood that changes. They are dealt at the start by neighborhood, about half sellers, a third payers and the rest staples, with more staples in old, settled neighborhoods. Pressure turns a payer into a seller, and a retirement or a death a staple.
- **Citizens' shops live on local trade.** A citizen can buy a plot from the city or another citizen and open a shop, and it survives on its neighborhood's trade. Squeeze it too hard for protection (§6.2) and it closes, which helps you only if you can buy the plot and flip it, or afford to build on it yourself (§10.1). Every plot pays property tax, so a citizen whose shop loses money for a year sells, plot and all (§2.4), while a family can carry a losing shop on its other income for as long as it likes, for a front's take or a foothold.

| Storefront | Legal side (input) | Front side | Laundering capacity | Era notes |
|---|---|---|---|---|
| Restaurant | Meals (food) | Backroom card games; sit-downs | Medium to high | — |
| Jewelry store | Jewelry | Fencing stolen jewelry and goods | High per sale | — |
| Butcher shop | Meat (food) | Loansharking and collections office | Medium | A rationing premium in 1942–46 |
| Grocery | Groceries (food), from the wholesale market or a farm | Fencing hijacked food; numbers drop | Medium | Rationing in 1942–46 |
| Flower shop | Flowers (food, as greenhouse produce) | Message drop; numbers drop; weed distribution | Low to medium | — |
| Barbershop | Haircuts and shaves (no input) | Numbers drop; bookmaking; card games in the back | Low to medium | Anastasia was shot in the barber shop of the Park Sheraton Hotel in 1957 ([Albert Anastasia](https://en.wikipedia.org/wiki/Albert_Anastasia)) |
| Bar | Drinks (alcohol) | Numbers spot; bookmaking | Medium | An illegal speakeasy until 5 December 1933, then a licensed bar |
| **Nightlife** (one per neighborhood) | Entertainment (alcohol) | Nightwork; cocaine | Medium to high | Burlesque or cabaret until 1937, then brothel, licensed club or cabaret (licences and cabaret cards can be bribed for), go-go bar from the 1960s to the early 1990s |
| **Gun shop** (one per neighborhood) | Guns sold over the counter (guns) | Sales to the family off the books | Medium | §7.10: Thompsons on sale until June 1934; dealers licensed, with records, from 1938 |
| Chop shop | Auto repair, the mechanic's cover (cars) | Stolen-car parts and new papers | Medium | Feeds the dealership |
| Furniture store | Furniture (wood) | Fencing hijacked goods; storage | Medium to high (big-ticket sales) | — |
| Small fronts: laundromat, pizza shop, diner, candy store, bakery | Small sales | Drop points: numbers at the candy store, heroin at the pizza shop | **Low** | — |

**The staples, neighborhood by neighborhood.** Each neighborhood's staples are real: one or two long-lived shops from the record, of different kinds where the record allows, each changing hands on its real dates, and until then refusing to sell or pay. One still trading appears under an invented name (§13.3); one that has closed keeps its own. A staple under an invented name also has a 1% chance each year of coming up early, by a death, a retirement or an heir who sells; on the Ellis Island start a setting extends the chance to every staple (§3.2).

| Neighborhood | Staple (its type) | How it changes hands | Name |
|---|---|---|---|
| Lower East Side and Little Italy | Katz's (diner) | Opened in 1888; the Katz cousins bought out the founders in 1910, and their landlord bought into the partnership in 1917; sold in 1988 ([Katz's Delicatessen](https://en.wikipedia.org/wiki/Katz%27s_Delicatessen)) | Invented |
| | John Jovino (gun shop) | Founded in 1911 in the gun district behind police headquarters on Centre Street; sold to the Imperato family in the 1920s; closed in 2020 ([John Jovino Gun Shop](https://en.wikipedia.org/wiki/John_Jovino_Gun_Shop)) | Real |
| Financial District | Delmonico's (restaurant) | The Delmonico family closed every location by 1923; Oscar Tucci bought it and reopened it at 56 Beaver Street in 1926 ([Delmonico's](https://en.wikipedia.org/wiki/Delmonico%27s)) | Invented |
| | Fraunces Tavern (bar) | Owned since 1904 by the Sons of the Revolution, so it never sells ([Fraunces Tavern](https://en.wikipedia.org/wiki/Fraunces_Tavern)) | Invented |
| Midtown and Times Square | Lindy's (restaurant) | Opened by Leo Lindemann and his wife Clara on 20 August 1921 at 1626 Broadway; he died in 1957 and the original closed that year; the chain ran until 1969 ([Lindy's](https://en.wikipedia.org/wiki/Lindy%27s)) | Real |
| | The Stork Club (nightlife) | Opened in 1929; raided by Prohibition agents in 1931 and moved; closed in 1965 ([Stork Club](https://en.wikipedia.org/wiki/Stork_Club)) | Real |
| Hell's Kitchen | Manganaro's (grocery) | Founded in 1893 as a wine and spirits store that sold groceries; the founder's nephew took it over in the 1920s and bought the building in 1927; at his death in 1953 it passed to his brother and sister; split into a grocery and a sandwich shop in 1962; closed in 2012 ([Manganaro's](https://en.wikipedia.org/wiki/Manganaro%27s)) | Real |
| | The Landmark Tavern (bar) | Opened by Patrick Henry Carley in 1868, when Eleventh Avenue faced the river; a speakeasy from 1919 to 1932 ([Forgotten New York: Landmark Tavern](https://forgotten-ny.com/2017/05/landmark-tavern-hells-kitchen/)) | Invented |
| East Harlem | Rao's (restaurant) | Started in 1896 by Joshua Anthony Rao, who ran it until his death in 1909 ([Rao's](https://en.wikipedia.org/wiki/Rao%27s)) | Invented |
| | Patsy's (pizza shop) | Founded in 1933 by Pasquale Lanceri; his widow sold it to longtime employees in 1991 ([Patsy's Pizzeria](https://en.wikipedia.org/wiki/Patsy%27s_Pizzeria)) | Invented |
| Belmont and Arthur Avenue | Mario's (restaurant) | The Migliucci family's since 1919, or 1915 on 114th Street by another account ([Mario's](https://en.wikipedia.org/wiki/Mario%27s)) | Invented |
| Fordham and Bronx Park | Loew's Paradise (nightlife) | A movie palace on the Grand Concourse, opened on 7 September 1929; Alexander's opens a store at Fordham Road and the Concourse in 1933; the Paradise closed in January 1994 ([Paradise Theater](https://en.wikipedia.org/wiki/Paradise_Theater_%28Bronx%29); [Alexander's](https://en.wikipedia.org/wiki/Alexander%27s)) | Invented |
| Hunts Point | Hunts Point Palace (nightlife) | A dance hall for more than 4,000 by 1919, with boxing from 1921; closed by 1989 ([Hunts Point Palace](https://en.wikipedia.org/wiki/Hunts_Point_Palace)) | Real |
| Morrisania | Alexander's (furniture store) | A department store opened on Third Avenue in 1928 with $7,500 ([Alexander's](https://en.wikipedia.org/wiki/Alexander%27s)) | Real |
| Riverdale | Stella D'oro (restaurant) | The Kresevich family's biscuit bakery, founded in 1930, ran a restaurant beside its plant at the north end of Kingsbridge; sold to Nabisco in 1992 and to a private equity firm in 2006; closed in October 2009 after disputes with the unions ([Stella D'oro](https://en.wikipedia.org/wiki/Stella_D%27oro)) | Invented |
| Ridgewood and Maspeth | Gottscheer Hall (bar) | Established in December 1924 by the Gottscheer community's holding company; moved to a bigger hall in 1962 ([Gottscheer Hall](https://en.wikipedia.org/wiki/Gottscheer_Hall)) | Invented |
| Long Island City | The courthouse restaurant (restaurant) | The old Long Island City Hall, a restaurant from about 1910 under several names, serving the lawyers, court staff and defendants of the courthouse across the street; bought in the 1970s and named Brooks for its owner; closed in 2025 ([Forgotten New York: Brooks 1890](https://forgotten-ny.com/2026/05/brooks-1890-building-long-island-city/)) | Real |
| Corona and Flushing Meadows | The Lemon Ice King (candy store) | Founded in 1944 by Nicola Benfaremo in a garage; his son partnered with him to open the storefront in 1964, for the World's Fair ([The Lemon Ice King of Corona](https://en.wikipedia.org/wiki/The_Lemon_Ice_King_of_Corona)) | Invented |
| North Beach and East Elmhurst | Donhauser's (flower shop) | Founded in 1889 by Hans Donhauser, a German immigrant florist, to serve St. Michael's Cemetery: greenhouses on Astoria Boulevard and a shop, worked by his sons and daughters; his great-granddaughter and her husband own it from 1977 ([QNS: Donhauser Florist](https://qns.com/2014/07/125-year-old-east-elmhurst-flower-shop-blossoms-next-to-controversial-homeless-shelter/)) | Invented |
| Ozone Park and Howard Beach | Neir's Tavern (bar) | In Woodhaven, at Ozone Park's edge; the Neir family's from 1898 to 1967; saved from closing in 2009 ([Neir's Tavern](https://en.wikipedia.org/wiki/Neir%27s_Tavern)) | Invented |
| Bensonhurst | L&B Spumoni Gardens (pizza shop) | Ludovico Barbati sold spumoni from a horse and wagon in 1938 and bought his 86th Street property in 1939 ([L&B Spumoni Gardens](https://en.wikipedia.org/wiki/L%26B_Spumoni_Gardens)) | Invented |
| Red Hook | Sunny's (bar) | Opened in 1890 as John's Bar and Restaurant, serving sailors, stevedores and other waterfront workers; the Balzano family's for decades ([Sunny's Bar](https://en.wikipedia.org/wiki/Sunny%27s_Bar)) | Invented |
| | Defonte's (diner) | Opened in 1922 on Columbia Street as a bodega, and soon making sandwiches for the longshoremen ([Defonte's](https://en.wikipedia.org/wiki/Defonte%27s)) | Invented |
| Downtown and Atlantic Avenue | Gage & Tollner (restaurant) | The Dewey family's from 1919; sold in 1988; run from 1995 until it closed in 2004; reopened in 2021 ([Gage and Tollner](https://en.wikipedia.org/wiki/Gage_and_Tollner)) | Invented |
| | The Rosens' diner (diner) | The Rosen family's diner at Flatbush and DeKalb from 1929, renamed Junior's in 1950 ([Junior's](https://en.wikipedia.org/wiki/Junior%27s)) | Invented |
| Williamsburg | Peter Luger (restaurant) | Peter Luger died in 1941; his son closed it and put it up for auction in 1950 ([Peter Luger Steak House](https://en.wikipedia.org/wiki/Peter_Luger_Steak_House)) | Invented |
| Brownsville | Midnight Rose's (candy store) | Rosie Gold's 24-hour candy store under the elevated at Saratoga and Livonia Avenues, where in the 1930s and 1940s Murder, Inc. waited by her wall of pay phones for the call that gave the details of a hit ([Atlas Obscura: Murder, Inc.'s headquarters](https://atlasobscura.com/places/the-old-headquarters-of-murder-inc)) | Real |
| | Fortunoff (jewelry store) | A home, jewelry and furniture store founded in 1922 on Livonia Avenue; its flagship opened on Long Island in 1964 ([Fortunoff](https://en.wikipedia.org/wiki/Fortunoff)) | Invented |
| Todt Hill | The country club (restaurant) | Organized in 1888 for fox hunting and, later, golf; on Todt Hill from 1897, in an estate bought with the help of George Cromwell, later the borough's first president; an 18-hole course on Todt Hill Road begun in 1908 ([Richmond County Country Club](https://en.wikipedia.org/wiki/Richmond_County_Country_Club)) | Invented |
| St. George | The St. George Theatre (nightlife) | Opened on 4 December 1929; Fabian Theatres ran it, then its former general manager until 1975; reopened in June 2004 ([St. George Theatre](https://en.wikipedia.org/wiki/St._George_Theatre)) | Invented |
| Port Richmond | Denino's (bar) | A tavern on Port Richmond Avenue, in the Elm Park section, opened in 1937; pizza from 1951 ([NYC Tourism: Denino's](https://www.nyctourism.com/restaurants/deninos-pizzeria-tavern/); [Time Out: Denino's](https://www.timeout.com/new-york-kids/restaurants/deninos-pizzeria-tavern)) | Invented |
| | Ralph's (candy store) | Italian ices sold from a truck from 1928, a Port Richmond store from 1949; the founder's daughters took over in 1966 ([Red Sauce America: Italian ice](https://www.redsauceamerica.com/blog/the-history-of-italian-ice-in-new-york-city/)) | Invented |
| Tottenville | Killmeyer's (bar) | In Charleston, beside Tottenville: Nicolas Killmeyer's bar and inn from 1859; sold to the Simonson family in 1945, who renamed it; reopened in January 1996 ([Staten Island Chamber: Killmeyer's](https://www.sichamber.com/news/killmeyers-old-bavaria-inn-celebrating-25-years-with-the-chamber)) | Invented |
| Fresh Kills | Tennyson's (candy store) | A penny candy store in Travis for almost a hundred years, handed down to the owner's son-in-law, who ran it until about his death in 1986. The linoleum plant that named the village closed in 1931 ([Travis, Staten Island](https://en.wikipedia.org/wiki/Travis%2C_Staten_Island)) | Real |
| Jersey City | Loew's Jersey (nightlife) | Opened on 28 September 1929; closed in August 1986; bought by the city in 1993 ([Loew's Jersey Theatre](https://en.wikipedia.org/wiki/Loew%27s_Jersey_Theatre)) | Invented |
| | White Mana (diner) | The 1939 World's Fair diner, bought by Louis Bridges and set up in Jersey City; sold in 1979; sold in 1996, then bought back ([White Manna](https://en.wikipedia.org/wiki/White_Manna)) | Invented |
| Hoboken | Carlo's (bakery) | Founded in 1910 by Carlo Guastaferro; sold to another pastry chef's family in 1964 ([Carlo's Bake Shop](https://en.wikipedia.org/wiki/Carlo%27s_Bake_Shop)) | Invented |
| | The Elysian (bar) | Opened in 1895; a saloon by 1902; by 1925 a confectionery that some say was a speakeasy dressed as a beauty parlor ([Hoboken Girl: oldest businesses](https://www.hobokengirl.com/oldest-businesses-hoboken-restaurants-delis-pharmacies/)) | Invented |
| Newark | Bamberger's (furniture store) | A department store on Market Street from 1892, with a flagship from 1912; bought by R.H. Macy in June 1929; renamed in 1986; the Newark store closed in 1992 ([Bamberger's](https://en.wikipedia.org/wiki/Bamberger%27s)) | Real |
| | Jimmy Buff's (diner) | A hot dog restaurant opened in 1932 at 14th Avenue and 9th Street, where it lasted until 1974 ([Jimmy Buff's](https://mrlocalhistory.org/jimmybuffs/)) | Invented |
| Elizabeth | Spirito's (restaurant) | Opened in 1932 and run by the Spirito family for four generations; closed in 2020 ([The Pizza Snob: Spirito's](https://thepizzasnob.net/2017/03/25/spiritos-restaurant-tavern-in-elizabeth-nj-making-fantastic-pizza-since-1932); [Retro Roadmap: Spirito's](https://retroroadmap.com/?p=26480)) | Real |

### 7.5 Borough singletons

One of each per borough, serving every neighborhood in it. Most start with the family whose borough it is; the docks are guarded by it but worked by the waterfront (§7.2), the hospitals start neutral, and a few are independent institutions a family can only influence. Any that can be owned can be taken.

| Singleton | What it does | Inputs | At the start | Era |
|---|---|---|---|---|
| **Dock** | The borough's door to the trade markets: what a family buys from other families and from abroad lands here, and its exports leave here (§7.2). Rum-row liquor until Repeal, then raw cocaine and heroin for the cutting labs. Not guns, which come only through Port Newark | Cash for shipments; longshoremen, through the local on its pier | Guarded by the borough's family and worked by the waterfront's foremen, who collect Staten Island's tax (§7.2) | Dock heat from the Waterfront Commission (1953); narcotics heat from the Federal Bureau of Narcotics (1930–68); shipping moves to containers from 1956 |
| **Construction company** | Builds and demolishes everything in the borough, and works beyond it on its family's plots elsewhere and on city contracts (§10.1) | Steel, cement and wood; **construction workers**, recruited by associates | The borough's family | The Commission's "Concrete Club" rigged big concrete contracts in the 1980s |
| **Union local** | Labor rackets in the borough's trades; strikes, called or prevented (§9.3). The longshoremen's locals on the piers belong to the waterfront (§7.2) | Members | The borough's family | — |
| **Trucking company** | Moves goods between neighborhoods and boroughs: the family's own loads at cost, from the depot and the dock to the compound, shops and plants (§7.2), and others' for clean income. Its trucks are hijack targets, and its drivers are eyes on the road (§9.3) | Cars (trucks) | The borough's family | — |
| **Hotel** | Clean income from rooms and its restaurant. Can be upgraded to a **casino**, a **brothel** or both in its back rooms (§7.12) | Food | The borough's family. Only the Bronx's opens with its casino | Casinos legal only in Atlantic City, from 1978 |
| **Wholesale market** | The borough's wholesaler: food comes in by land in Brooklyn and through the dock elsewhere (§7.2), or from farms and fisheries, and the market sells it on to grocers, restaurants, butcher shops, diners and pizza shops and sets the borough's food price. A shop that buys straight from a farm (§10.1) skips it, for fresher food, higher prices and more trade (§7.4) | Food | The borough's family | La Guardia's artichoke ban at the Bronx Terminal Market (1935) is the cautionary event |
| **Car dealership** | Sells cars from your chop shops and factory for clean revenue; a big laundering channel | Cars | Independent, except Manhattan's, which its family owns. Anyone can buy one, Jersey City's included (§3.7) | — |
| **Taxi service** | Faster travel for your people; street intelligence, with drivers as eyes; clean fare revenue | Cars | Manhattan's family's; elsewhere open, as cab firms compete until 1937 (below) | Medallions from 1937 |
| **Hospital** | Heals the wounded and the sick. Neutral, it treats anyone and reports gunshot wounds; a family that owns it uses it as a compound infirmary for its men, earns its revenue and launders through it (§8.3) | Food; doctors and nurses | A citizen or a faction, so neutral, until a family buys it. New Jersey has one too | — |
| **Bank** | Accounts for clean cash, needed to buy property (§7.1); loans; laundering | Steel | Brooklyn's family owns Brooklyn's. The others are independent, and deposits, a stake and friendly officers buy influence | Reports cash deposits over $10,000 from 1970 |
| **Newspaper** | Lowers heat; moves public perception in its borough (§5.2); exposes rivals | Wood (paper) | No family | — |
| **University** | The best place in the borough to recruit and to sell; skilled recruits (accountants for laundering, lawyers for defense, engineers for construction); research | Cement, steel | The borough's family, where it stood in 1931: Fordham, Wagner, Brooklyn College and City College. Queens' goes only to the family that wins the bid to build it (§10.1) | Brooklyn College opened in 1930 and Queens College in 1937, so Queens' slot unlocks in 1937; Fordham (Bronx), Wagner (Staten Island) and City College (Manhattan, 1847) already existed ([City College of New York](https://en.wikipedia.org/wiki/City_College_of_New_York); [Brooklyn College](https://en.wikipedia.org/wiki/Brooklyn_College); [Queens College](https://en.wikipedia.org/wiki/Queens_College,_City_University_of_New_York)) |

The precinct houses and the post offices are city buildings (§2.4): families fund them but never own them.

**The work each singleton gives** (orders, §6.2):

- **Dock:** soldiers guard it.
- **Construction company:** associates recruit and rally the construction workers, above all where no union local backs the family.
- **Union local:** a capo protects the union's jobs or leans on the union. The underboss and the Don can make their own deals with it, or let the capo enforce as he sees fit. A family that holds a local can also do what the waterfront's mobsters did with theirs, "create no-show jobs for their associates and loot the local's treasury and benefit funds", and lend to the men it hires, as the mob on the docks made longshoremen "take out loans at usurious rates if they wanted to be hired" ([International Longshoremen's Association](https://en.wikipedia.org/wiki/International_Longshoremen%27s_Association)): money now, and city heat when the members complain (§8.1).
- **Trucking company:** soldiers protect its trucks and depots (§6.6).
- **Hotel:** associates bring gamblers to its casino and nightworkers to its brothel, which draw the most heat of any building.
- **University:** associates recruit and sell there, the best place in the borough for both.
- **Car dealership:** a family that owns one can have its salesmen sell "protection insurance" with each car, as Adonis's did ([Joe Adonis](https://en.wikipedia.org/wiki/Joe_Adonis)), for more take and more heat. A dealership sells more the fewer cars are stolen in its borough.
- **Taxi service:** no jobs of its own.

**The taxi service and the medallions:**

- **Until 1937 anyone can run cabs:** a family, or an independent who pays the borough's family for protection (§3.7). In the Depression the city had up to 30,000 cab drivers, and in 1931 a peak of 21,000 cabs ([Schaller Consulting: New York's taxi medallion system](https://schallerconsult.com/taxi/taxi2.htm)). Only Manhattan's family starts with most of its borough's cabs; everywhere else the field is open.
- **In 1937 the Haas Act creates medallions,** capping licences at 16,900, a number that dwindles to 11,787 ([Taxis of New York City](https://en.wikipedia.org/wiki/Taxis_of_New_York_City)). The first medallions were issued "for ten dollars apiece", when 13,566 licensed taxis worked the streets ([Gotham Gazette: Taxis](https://www.gothamgazette.com/transportation/2276-taxis)). The act stopped new licences, so the medallions went to the owners already licensed, in separate pools for fleets and for owner-drivers, and passed on only by sale with the city's approval ([Schaller Consulting: New York's taxi medallion system](https://schallerconsult.com/taxi/taxi2.htm)). The game simplifies this: each borough's medallions go, at $10 each, to whoever runs most of its cabs on the day they are issued, or has bought enough of them from City Hall. Buying has precedent: a plan for a taxi monopoly was dropped after Mayor Walker "was accused of accepting a bribe from the Parmelee company, the largest taxi company" ([Taxis of New York City](https://en.wikipedia.org/wiki/Taxis_of_New_York_City)).
- **A central station** (§10.1) consolidates a borough's medallions into one taxi service with the full bonus.

### 7.6 Special interests

**Control goes to the most ready troops nearby:**

- **Ready strength** for a family = the sum, over its units in the special interest's neighborhood (weight 1.0) and the neighboring ones (weight 0.5), of combat power × readiness: 1 for a healthy, armed unit that is idle or on guard duty, 0.5 on a non-combat job, and 0 when injured, jailed or unarmed.
- **Control changes** when a challenger's ready strength beats the holder's by 25% for three game days running, or at once when the challenger wins a battle there.
- **Output** = the bonus × the share of its **inputs** supplied: troops decide who holds a special interest, resources how much it produces.
- **Every borough starts with its special interest in 1931**, so that no family begins without one. Where the famous one came later, the game starts with what stood there: Queens has the North Beach airfield, a private seaplane base opened in June 1929, until LaGuardia opens on the same ground in December 1939 ([LaGuardia Airport](https://en.wikipedia.org/wiki/LaGuardia_Airport)). History adds further special interests on their own dates (below), and those are where the balance shifts on purpose, each favoring a different family in a different era (§11.2).
- **Each starts with the family whose borough it is in**, and can be contested from the first day. One that opens later starts with that family too, unless another family won its construction contract and has its men on site first (§10.1). Port Newark and Ellis Island never belong to a family.
- **Balance by era.** Each borough's special interests are valued so that their combined bonus stays within about a fifth of the five boroughs' average through Act IV, and within about a quarter in Acts V and VI, where history's later arrivals shift it on purpose (§7.14). Where one starts small, another fills the gap: Queens' airfield is a minor prize until LaGuardia opens, but Queens also holds Aqueduct from 1931, and the Bronx has only the Zoo, but its hotel alone opens with a casino (§7.12).

| Special interest | Where | Available | Bonus to the holder | Inputs |
|---|---|---|---|---|
| **Wall Street** | Manhattan | From 1931 | Clean investment returns; laundering through brokerages; a white-market multiplier late in the game | Steel, clean cash |
| **Bronx Zoo** | Bronx | From 1931 (opened 1899) | Public perception across the borough (§5.2), influence with City Hall and lower heat; clean tourist income | Food, wood |
| **The airport** | Queens | The North Beach airfield; LaGuardia, built from 1937 and opened on 2 December 1939; Idlewild from 1948 | A **smuggling channel**, an alternative to the docks for cocaine and heroin; air-cargo hijacks (the 1978 Lufthansa heist took $5.875 million); fast travel; recruiting from 1954 | Cement, steel |
| **Atlantic Avenue** | Brooklyn | From 1931 | The trade artery to the piers: food imports and exports, freight, and cargo that goes missing | Food, cement |
| **The Ferry** | Staten Island | From 1931; loses value after November 1964 | Controls movement between Staten Island and the city, the tightest choke point (§7.2): tolls, smuggling, blockade | Steel, food |
| **Port Newark** | New Jersey | From 1931; containers from 1956 | The **only bulk source of illegal guns**, through the dock owner; shipping; smuggling; grows with containers | Cement, steel |
| Ellis Island | Neutral | 1931–1954, on the Ellis Island start | Recruiting only, Brooklyn's recruiters most of all; a federal presence; can't be controlled | — |

**Port Newark is never owned.** The dock owner runs it (§3.1), and no family may hold New Jersey ground (§11.3). The family with the most ready strength around the docks wins the **dock owner's protection contract**, and with it the bonus: first call on gun shipments at a better price, plus the shipping and smuggling channel. Every family can still buy guns there, at the price its influence with the dock owner sets (§7.10), unless a sixth family holds the contract and cuts the others off or taxes them (§3.9).

**Lobbying for the airport.** Work on LaGuardia began in 1937 with WPA backing, at a cost of $23 million to the city ([LaGuardia Airport](https://en.wikipedia.org/wiki/LaGuardia_Airport)). From then on, the family that holds Queens can spend clean cash and City Hall favor on the project, and later on Idlewild, for a higher score in the bidding for its construction contracts (§10.1), its men on site first (a head start in ready strength when the airport opens) and first call on cargo and recruits. Openings are fixed history, so lobbying never opens an airport early.

**Special interests that arrive or change with history:**

| Special interest | Where | When | Bonus | Inputs |
|---|---|---|---|---|
| World's Fair | Queens | 1939–40 and 1964–65 | A temporary boom: clean revenue and contracts | Steel, cement, wood (pilings, §7.13) |
| Fresh Kills landfill | Staten Island | From 1948 | Huge garbage capacity and leverage over every borough | Cement |
| Brooklyn Navy Yard | Brooklyn | Wartime peak, 1942–45 | War contracts, labor, steel | Steel |
| Aqueduct Racetrack | Queens | From 1931 | Betting and laundering on horse racing, with a fuller racing system as an expansion (§3.12); squeezed by off-track betting from 1971 | Food, wood |
| Fulton Fish Market | Manhattan | From 1931 | Control of food distribution; Lanza's union racket ran it from 1923 to 1968 | Food |
| Broadway and Times Square | Manhattan | Revives from 1993 | The peak of the white market: clean revenue and respect | Steel, cement |

### 7.7 Trade between families

- **Prices.** Each borough has a market price for each item, set by local supply and demand. A trade can be a **spot** sale, a **contract** (quantity × price × weeks), **barter** (for wood, §7.13) or a **service**: troops on loan, guard duty, garbage dumping.
- **The AI's asking price** is what the item is worth to that family *now*, so shortages raise it. A warmer relationship and more influence lower prices (§5.2), and members of the same bloc trade cheaper.
- **Theft and resale.** The Bronx can steal Manhattan's cars and sell them back. The chance of **detection** is the victim's intelligence (spies, taxi drivers, guards) against the thief's stealth; being caught costs influence and brings a grievance and retaliation.
- **Import advantages carry through.** Brooklyn can buy cars legally from Manhattan, because Manhattan's imported steel makes them cheaper.
- **Trade-only goods:** wood (§7.13); illegal guns, only between families or from the dock owner, while legal guns go through gun shops, with records (§7.10); new cars, only through dealerships; jewelry, fenced only through jewelry stores.
- **The fence.** Your friend at the Jersey City chop shop is New Jersey's fence: he buys and sells anything at a markup, with no family competition. Bringing stolen goods back across the river means passing a police post (§8.5) and a federal risk.
- **Storage.** A load kept in a warehouse costs 2% of its price a week (design value), so buying ahead of a shortage pays only when the shortage is near and sure: steel bought at cost about five months before the 1942 spike returns about 38% when sold into it, not 110%.

### 7.8 Laundering

- **Channels:**
  - **fronts**, whose weekly capacity rises with their legal revenue; laundromats, pizza shops and diners stay small
  - **boosting legal revenue**: cutting in citizens or buying ads brings more customers and more capacity
  - the **dealership** and the **jewelry store**: high-ticket sales
  - the **casino**
  - **Wall Street** and the **bank**
  - a **money man**, a Lansky-type financier with offshore accounts from 1932, helped by the Swiss secrecy law of 1934. He takes 20% of each deposit off the top and pays the rest back as clean income at 1% of the deposit a day, so a deposit comes back clean over 80 days. Until then the balance can pay for shipments from abroad and secures his larger loans (§7.1)
  - **safehouses**, at the cost of their safety (§10.1)
  - a **hospital** the family owns: patients' bills and supply contracts (§8.3)
  - postwar **real estate and construction**
- **Fees** depend on the channel and the era, from 5% at a bank before 1970 to 25% with the money man after 1986; §7.14 gives each channel's fee and capacity, except Wall Street's and the safehouses', which playtests set.
- **Going over capacity** raises federal (IRS) heat, and so does **holding dirty cash**: a hoard of more than about half a year of the family's dirty income draws it until it is washed.
- **The rules tighten over time.** The Bank Secrecy Act (1970) requires reports on cash over $10,000, which cuts the banks' capacity, and the Money Laundering Control Act (1986) makes laundering itself a federal crime. Each time the hoard line halves, to a quarter of a year's dirty income in 1970 and an eighth in 1986, and the heat on a hoard doubles.
- **Late money must be clean** (§7.1), so laundering binds to the end.

### 7.9 Kick-ups and wages

Associates and soldiers kick up on every hustle (their orders are paid upfront), capos and underbosses weekly. The share falls as rank rises, and **the Don sets the floor**:

| Rank | When | Default rate | Range the Don can set |
|---|---|---|---|
| Associate | Each hustle | 40% | 30–60% |
| Soldier | Each hustle | 30% | 20–50% |
| Capo | Weekly, on crew and front earnings | 20% | 10–40% |
| Underboss | Weekly, on the neighborhood's earnings | 10% | 5–30% |

- **Flow.** Money passes up to each man's direct superior: soldier to capo, capo to underboss, underboss to Don. Associates work family-wide, so an associate kicks up to the capo whose turf the hustle is on.
- **Bills before the kick-up.** Each crew and neighborhood pays its own bills out of its earnings and kicks up a share of what is left: the wages, bribes and upkeep of what it runs, the property tax on its plots (§2.4) and the tax on what it declares (§8.4), its food and trucking (§7.2), the extra pay of its men's grades, its soldiers' stipends and its associates' orders (§6.7). The family's own bills, such as City Hall's, the compound's guards and a war's costs (§7.14), are shared among its crews and neighborhoods by what each earns. The Don's bigger deals come out of the family's take, after the kick-ups: property bought at his level, such as plots in another family's borough (§10.4), and the compound; the price of peace (§9.4); campaigns (§8.6); and Lansky's stakes and the expansions (§3.12).
- **Running costs after the kick-up.** Out of what is left after his kick-up, each capo and underboss pays to keep up what he runs, and the more it earns, the more that costs. A richer crew carries more and better guns, armor and cars, replaced sooner as they wear and are outclassed (§7.10), and its fronts and rackets need more repairs, lawyers and bail (§5.5); a richer neighborhood's buildings and supply chains cost more to repair, renew and stock (§7.2, §10.6). Each pays a share of his week's take that rises with the act (§7.14), and the money leaves the economy. A losing week costs nothing, and its loss comes off the next weeks' take first, so that a bill paid each quarter, such as the property tax (§2.4), counts as a weekly one would. None are due in Acts I and II, while a family is still buying up its ground and its underbosses need their cash for the plots that keep rivals out (§10.4). The Don's take pays none, so that it can still pay the price of peace (§9.4). A capo or underboss can pay less and let his standard slip: each season he falls short, a capo's crew's gear counts a tenth less in its odds (§6.3) and an underboss's buildings earn a tenth less, to three tenths at most, and each season paid in full wins a tenth back (design values).
- **Skimming.** Anyone can under-report, and Greedy men do (§5.5). The counting room, accountants and espionage catch it.
- **Punishment** can be a fine, demotion, shelving or worse, and the choice affects everyone else's loyalty.
- **Wages and pay.** Associates who run the family's operations are paid weekly (§5.4), and the rest by the order, upfront, the best of them asking most (§5.6). A made soldier draws a weekly stipend while he holds no standing post, $5 in 1931 money (design values), and his cut of every contract on top, so he is paid to stay as well as to work, and each contract counts toward his loyalty (§5.3). Men on standing duty, such as a permanent guard post at the compound or a special interest, and hired soldiers on retainer draw a weekly wage instead, and a hired soldier on a fee is paid by the contract (§5.6). One-off jobs, a single night's guard duty included, are paid per order, and each grade adds a twentieth to a man's pay, stipend and wage (§5.1). Unpaid men stop working.
- **Precedent.** Profaci's $25-a-month tithe started a revolt, so the Don's floor really is a loyalty lever, and in a war a morale lever too (§9.4).

### 7.10 Weapons, gun shops, ammunition and armor

**Gun shops evolve rather than vanish.** Through the whole period gun shops stayed legal; what changed is what they could sell and the paper trail they had to keep, and the black market grew beside them.

| Era | The gun shop (legal counter) | The black market | Your family's own supply |
|---|---|---|---|
| **To June 1934** | Sells pistols, rifles, shotguns and the Thompson submachine gun, about $200 and sold even through hardware stores ([Thompson](https://en.wikipedia.org/wiki/Thompson_submachine_gun)). In New York a pistol, or any gun small enough to conceal, needs a police licence the police can refuse (Sullivan Act, 1911; [Sullivan Act](https://en.wikipedia.org/wiki/Sullivan_Act)). In New Jersey, from 1927, anyone who sells or has a machine gun or automatic rifle without a licence is "guilty of a high misdemeanor" ([Duke Firearms Law: 1927 N.J. Laws 180-81](https://firearmslaw.duke.edu/laws/1927-n-j-laws-180-81-a-supplement-to-an-act-entitled-an-act-for-the-punishment-of-crimes-ch-95-c2a7c2a7-1-2)), and a dealer may sell a pistol or revolver only to a buyer who already has a police permit to purchase or carry one; rifles and shotguns need no permit until 1966 ([New Jersey State Library: the pistol laws of 1924–27](https://repo.njstatelib.org/server/api/core/bitstreams/aa1f0a47-c5a8-4161-b5ee-89d672018a04/content); [New Jersey State Library: the 1966 firearms amendments](https://repo.njstatelib.org/bitstreams/628f904a-f995-4d3e-b120-556a83276e7e/download)). Every pistol sale goes into a register the police can inspect ([Duke Firearms Law: 1912 N.J. Laws 364](https://firearmslaw.duke.edu/laws/act-of-mar-28-1912-ch-225-c2a7c2a7-1-5-n-j-laws-364-364-66)), so a pistol bought with a permit can be traced to you. The Jersey City counter sells shotguns and rifles over it, and keeps unregistered pistols and its Thompsons under it | Port Newark, in bulk: cheaper per gun and untraceable | None. **The shop is the best source of better weapons** |
| **From 26 June 1934** | Machine guns, sawn-off rifles and shotguns and silencers must be registered and carry a $200 tax, which "was quite prohibitive at the time" ([National Firearms Act](https://en.wikipedia.org/wiki/National_Firearms_Act)). No family puts its name on that list, so automatic weapons leave the counter for you. Ordinary pistols, rifles and shotguns stay on sale | **Port Newark is the only bulk source of automatic weapons** | None |
| **From 30 June 1938** | Dealers need a federal licence, keep customer records and may not sell to convicted felons ([Federal Firearms Act](https://en.wikipedia.org/wiki/Federal_Firearms_Act_of_1938)). A made man with a record can't buy at the counter | Port Newark; guns sold off the books by family-owned shops, with false records; associates with clean records buying for the family, which is a federal risk if traced ([Straw purchase](https://en.wikipedia.org/wiki/Straw_purchase)) | From Act IV, a **licensed arms factory** (below) |
| **From 22 October 1968** | Interstate gun sales go only through licensed dealers, and mail-order sales end ([Gun Control Act](https://en.wikipedia.org/wiki/Gun_Control_Act_of_1968)) | Out-of-state trafficking grows: guns smuggled up I-95 from states with looser laws to New York and New Jersey ([Iron Pipeline](https://en.wikipedia.org/wiki/Iron_Pipeline)), a route named the Iron Pipeline in print by 1993 ([Barry Popik: Iron Pipeline (I-95)](https://barrypopik.com/blog/iron_pipeline_i_95)) | The factory, under stricter rules |
| **From 1986 and 1994** | No newly made machine guns for civilians from 19 May 1986 ([Firearm Owners Protection Act](https://en.wikipedia.org/wiki/Firearm_Owners_Protection_Act)). Background checks at licensed dealers from 28 February 1994 ([Brady Act](https://en.wikipedia.org/wiki/Brady_Handgun_Violence_Prevention_Act)). An assault weapons ban from 1994 to 2004 ([Federal Assault Weapons Ban](https://en.wikipedia.org/wiki/Federal_Assault_Weapons_Ban)) | Straw buyers and the Iron Pipeline matter more | The factory, under the same limits |

**How guns work in play:**

- **Gun shops** are storefronts, one per neighborhood (§7.4). A family that owns one earns clean revenue in legal mode, and in front mode it supplies the family off the books, which carries federal heat once records are required (1938). Your own guns are bought where the era sells them (§5.9).
- **Port Newark** sells illegal guns in bulk. Price = base × your **influence with the dock owner** × the era: the 1934 Act and the war raise it. Underbosses and Dons restock when supplies run low, with automatic reorder thresholds.
- **The licensed arms factory** (from Act IV) turns steel into legal guns, ammunition and parts. It earns white-market income through licensed sales, but its guns are traceable: one found at a crime scene brings federal heat back to the family. The compound workshop can assemble factory parts into guns off the books (§10.2).
- **Ammunition** is used up in fights. It is bought with guns or made at the factory.
- **Armor** lowers the odds of injury and death, and history decides how much. "By 1900, US gangsters were commonly wearing the $800 silk vests" ([Bulletproof vest](https://en.wikipedia.org/wiki/Bulletproof_vest)). The vests of the 1920s and 1930s, such as the Dunrite, were made for police; gangsters' vests were "usually stolen from police officers" and gave "minimal protection" ([La Crosse County Historical Society: Bulletproof vest](https://lchshistory.org/things-that-matter-2016/2017/1/14/bulletproof-vest)). So in the 1930s armor comes from the fence, stolen, and stops little. The compound **workshop** makes heavier steel armor; outside a family, or before yours has a workshop, the fence and later the gun shop sell it at a markup. Kevlar, introduced by DuPont in the mid-1970s, makes armor light and strong in the last era ([Bulletproof vest](https://en.wikipedia.org/wiki/Bulletproof_vest)).
- **The dock owner** is a neutral character. You build influence with him by paying on time, protecting his cargo and keeping heat off the port. He can embargo a family.

**The arsenal.** Six types of weapon, each winning somewhere and losing somewhere, so that none is simply better (§1.2):

| Type | Range | What it hits | Where it hides | Noise |
|---|---|---|---|---|
| **Melee** | Close | One man; wounds more than kills | A pocket | Silent |
| **Pistol** | Short | One man | A pocket or a coat | Loud |
| **Shotgun** | Close | Several men at close range | A coat if sawn off; otherwise the car | Loud |
| **Machine gun** | Medium | Several men a round; burns ammunition | The car | Loudest |
| **Rifle** | Long | One man, accurately | The car | Loud |
| **Explosive** | An area | Men, cover and property | A coat or the car | Loudest; city heat; bystanders (§12.3) |

- **The ground sets the range:** close inside a building, medium on the street, long across open ground or a road. A weapon's fit to the range scales its attack (§6.3).
- **Noise brings the police sooner** (§12.3), and a silencer or a blade keeps a job quiet. **Concealment** decides what a stop finds: a long gun on the seat is found at any stop, a pistol only in a search, and a pistol carried without a licence in New York is taken (§8.5, §12.4).
- **Each man carries** a primary weapon of any type but explosives, a secondary (a pistol, a bat, a knife or brass knuckles) and one kind of explosive, two charges. The armory equips him with his role's preferred types (§5.4) in the best models it holds, and you or his capo can change them.
- **Weapon fit** is 1.0 with his role's preferred types and 0.75 with any other; Shooters have 0.9 with every other type.
- **Newer is better one way and worse another:** dearer, rarer, hotter or easier to trace, as the factory's guns are.
- **Old guns.** A gun becomes an antique 25 years after it was made, as a car does (§5.9), and a model the market no longer sells, or one newer models have outclassed, is worth more to a collector than in a fight: it can hang in the Don's house for prestige, be shown, or be dealt to collectors, a legal trade. The law draws two lines for collectors: from 1968 any gun "made in or before 1898" counts as an antique, "generally outside of Federal jurisdiction" ([Antique firearms](https://en.wikipedia.org/wiki/Antique_firearms)), and once new machine guns are barred to civilians in 1986, a registered one made before the ban "commands a huge premium" ([National Firearms Act](https://en.wikipedia.org/wiki/National_Firearms_Act)).

**What arrives when.** Each weapon enters the game on its real date and stays on sale. Civilian guns are sold at the counter as the era allows (above); military weapons only on the black market, the First World War's from the start and the Second World War's from Act IV. In the game they go by type or military designation unless licensed (§13.3).

| Type | From the start (Act I) | Later |
|---|---|---|
| **Melee** | Bats, knives and brass knuckles, popular since the Civil War and associated with organized crime ([Brass knuckles](https://en.wikipedia.org/wiki/Brass_knuckles)) | — |
| **Pistols** | The .45 automatic, adopted by the Army on 29 March 1911 ([M1911 pistol](https://en.wikipedia.org/wiki/M1911_pistol)); a snub-nosed .38 revolver, introduced in 1927 ([Colt Detective Special](https://en.wikipedia.org/wiki/Colt_Detective_Special)) | A .357 Magnum revolver, 1935 ([Smith & Wesson Model 27](https://en.wikipedia.org/wiki/Smith_%26_Wesson_Model_27)); a .22 automatic, 1949 ([Ruger Standard](https://en.wikipedia.org/wiki/Ruger_Standard)); a 9 mm automatic, in production from May 1976 ([Beretta 92](https://en.wikipedia.org/wiki/Beretta_92)); a polymer-framed 9 mm, sold in the United States from 1986 ([Glock](https://en.wikipedia.org/wiki/Glock)) |
| **Shotguns** | The 1897 pump gun, the trench gun ([Winchester Model 1897](https://en.wikipedia.org/wiki/Winchester_Model_1897)); the lupara, a sawn-off break-action shotgun "traditionally associated with the Sicilian Mafia" ([Lupara](https://en.wikipedia.org/wiki/Lupara)) | Pump guns of 1937 ([Ithaca 37](https://en.wikipedia.org/wiki/Ithaca_37)) and 1950 ([Remington Model 870](https://en.wikipedia.org/wiki/Remington_Model_870)) |
| **Machine guns** | The Thompson, the Model of 1921 ([Thompson](https://en.wikipedia.org/wiki/Thompson_submachine_gun)); the Browning automatic rifle, designed in 1917, on the black market ([M1918 Browning automatic rifle](https://en.wikipedia.org/wiki/M1918_Browning_automatic_rifle)) | The M3, adopted on 12 December 1942, from Act IV ([M3 submachine gun](https://en.wikipedia.org/wiki/M3_submachine_gun)); a machine pistol developed in 1964, from Act VI ([MAC-10](https://en.wikipedia.org/wiki/MAC-10)) |
| **Rifles** | The Springfield, the Army's rifle from 19 June 1903 ([M1903 Springfield](https://en.wikipedia.org/wiki/M1903_Springfield)) | A bolt-action hunting rifle, 1936 ([Winchester Model 70](https://en.wikipedia.org/wiki/Winchester_Model_70)); the M1 carbine, standardized on 22 October 1941, from Act IV ([M1 carbine](https://en.wikipedia.org/wiki/M1_carbine)); a bolt-action rifle, 1962 ([Remington Model 700](https://en.wikipedia.org/wiki/Remington_Model_700)); the semi-automatic AR-15, sold from 1964 ([Colt AR-15](https://en.wikipedia.org/wiki/Colt_AR-15)); a light semi-automatic rifle, 1973 ([Ruger Mini-14](https://en.wikipedia.org/wiki/Ruger_Mini-14)) |
| **Explosives** | Dynamite, patented in 1867 ([Dynamite](https://en.wikipedia.org/wiki/Dynamite)); a gasoline firebomb, named the Molotov cocktail in the Winter War ([Molotov cocktail](https://en.wikipedia.org/wiki/Molotov_cocktail)) | The Mk 2 grenade, standard in the Second World War, from Act IV ([Mk 2 grenade](https://en.wikipedia.org/wiki/Mk_2_grenade)); plastic explosive, in pilot production from 1956, from Act V ([C-4](https://en.wikipedia.org/wiki/C-4_%28explosive%29)) |
| **Attachments** | The Thompson's drum magazine; a silencer, sold from about 1902 ([Silencer](https://en.wikipedia.org/wiki/Silencer_%28firearms%29)); a sawn-off barrel; a telescopic sight, as on the Springfields of the First World War ([M1903 Springfield](https://en.wikipedia.org/wiki/M1903_Springfield)) | Silencers and sawn-off guns leave the counter in June 1934, and large magazines can't be made for civilians from 1994 to 2004 (above) |

### 7.11 Garbage

- Every building and citizen produces garbage each week. **Carting** collects it, and **landfill** or **burning** disposes of it.
- Each family can run carting in its own borough at small capacity. **Staten Island has the big capacity**, growing in steps, and from 1948 Fresh Kills.
- **Burning it.** The city burns much of its garbage early. New York opened the nation's first trash incinerator in 1885 and ended ocean dumping in the 1930s. Its municipal incinerators peaked at 21 plants in 1937, wartime salvage closed nine, and the last closed in 1990 ([New York City waste management system](https://en.wikipedia.org/wiki/New_York_City_waste_management_system); [Fresh Kills Landfill](https://en.wikipedia.org/wiki/Fresh_Kills_Landfill)). The incinerators are city property (§2.4): their capacity serves every borough and shrinks on its historical dates, which is what makes Fresh Kills decisive in 1948.
- **A plant of your own.** From 1971, in the Empire act, a Don can build a **waste-to-energy plant**, the kind that takes Manhattan's trash today ([New York City waste management system](https://en.wikipedia.org/wiki/New_York_City_waste_management_system)). It is slow and very expensive (steel, cement and a large permit). It frees a family from buying landfill space, and the power it sells is clean income.
- **Uncollected garbage** stops growth (no density upgrades), lowers health, which loads the hospital, draws city attention as heat, and drives citizens away.
- **The balance of power.** Most boroughs have to buy dumping capacity from Staten Island, at prices that rise as the city grows, so the other families have more and more reason to capture Staten Island.
- Garbage is also a **cash cow** through carting contracts, until the city's reform in 1996.

### 7.12 Gambling, the casino and family values

- **The casino.** Each borough's hotel (§7.5) can be upgraded to a casino in its back rooms; only the Bronx's opens with one, because gambling is the Bronx's trade (§2.1). A casino is illegal, so it brings raids and heat. It pays high gambling income and launders well, and it needs gamblers (strongest in the Bronx) and security. Casinos are legal only in Atlantic City, from 1978, which opens the Atlantic City expansion (§3.12).
- **Smaller gambling:** **backroom games** in restaurants, bars and social clubs; **numbers**, with a bank, runners (associates) and drops (bars, barbershops, candy stores); **slot machines**, until La Guardia's crackdown in 1934; and **horse racing**, through Aqueduct (§7.6) and the bookmakers.
- **Family values.** A Don can **forbid a cash cow**:
  - **Benefit:** a production bonus (for example +15% legal output), lower heat, more influence with City Hall and better public perception.
  - **Cost:** that channel **stays open on your turf**, and rival families can move in. You can tolerate them, raid them (heat and the risk of war) or quietly **tax** them, which secretly breaks your own value and costs respect if exposed.
  - **Historical defaults.** On the New Jersey start, and on the Ellis Island start unless the settings change them, each family takes up its values when its history does: **Brooklyn forbids dealing on its own streets** from the start, though it still imports weed and sells it wholesale to other families, the channel rivals want, and on the Ellis Island route dealing in Brooklyn breaks a family rule and costs loyalty; **Manhattan forbids nightwork** from 1936, after its Don's conviction. The Ellis Island settings can set each family's values or deal them at random (§3.2).
  - **You choose your own** once you are a Don, on either start. Dropping a value your family has long held costs loyalty for a season, because the men were raised on it. A family you found starts with none.

### 7.13 Wood

**Where wood comes from:** the **Bronx import**, the cheapest source, about 60% of the cost of making it yourself (§11.3); **timber land**, which any underboss can cut at full cost (§10.1); and **slum demolition**, a supply that grows later as slums spread along new highways and through the Bronx's decline (§10.1).

**Where it goes:**

| Use | Who needs it | When it peaks |
|---|---|---|
| Low- and medium-density buildings: rowhouses, storefronts, social clubs, walk-ups (§10.1) | Every family, above all those with no wood of their own | Acts I and II, then again in the postwar housing boom |
| Compound tiers I and II, and every compound upgrade at those tiers (§10.2) | Every family | Acts I to III |
| Compound tier V, new wings and decoration (§10.2) | Every Don | To the end of the game: the one use that never fades |
| Farms and fisheries (§10.1) | Brooklyn first, and anyone feeding troops | Act III, under rationing |
| Furniture stores and newspapers, as inputs (§7.4, §7.5) | Whoever runs them | Steady |
| The Bronx Zoo, Aqueduct and the World's Fair, as inputs (§7.6). The 1939 Fair's builders drove "thousands of Douglas fir timbers" into the ground as pilings ([Flushing Meadows](https://en.wikipedia.org/wiki/Flushing_Meadows%E2%80%93Corona_Park)) | Their holders | 1939, for the Fair |

So demand is front-loaded: wood is the city's first bottleneck, and it fades as towers go up in steel. The Bronx's leverage fades by Act IV, which is why its AI moves into construction and real estate then (§11.6), but wood never leaves play: every Don's estate wants it for the top tier, for new wings and for decoration.

**How wood trades:** by **barter at the best rate**, for goods, services and favors; for **cash at a premium** the Bronx sets, about 1.5 times the barter value, paid in **clean** money because wood moves through a legal lumberyard; and the **Bronx can refuse** either. **The fence in Jersey City** sells small amounts at its markup, a safety valve against a total embargo.

This keeps the Bronx as the early kingmaker and forces trade across the bloc lines, while giving every family a way in. Staten Island, which has no building resource to offer, can buy once its nightlife money is laundered; Manhattan can pay rather than trade, but the premium funds the Bronx.

### 7.14 The economy's numbers

The economy's starting values for the first version. Simulations of the whole city, playing the five AI families every week from 6 July 1931 to 1999 with every historical date in place, set and checked them, and the economy simulation report, kept apart from this document, records their runs and results. Every number is a starting value for playtests and the balancing harness (§15.4), and a curve with no source is a design curve.

**Money.** Prices are set in 1931 dollars and shown in dollars of the day, scaled by the consumer price index ([Federal Reserve Bank of Minneapolis: Consumer Price Index, 1913-](https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-)). Sums a law fixed stay as the law wrote them: the $10 medallion (§7.5), the $200 machine-gun tax (§7.10) and the $10,000 reporting line (§7.8).

| Year | 1931 | 1933 | 1940 | 1945 | 1950 | 1960 | 1970 | 1980 | 1990 | 1999 |
|---|---|---|---|---|---|---|---|---|---|---|
| $1 of 1931 | $1.00 | $0.85 | $0.92 | $1.18 | $1.59 | $1.95 | $2.55 | $5.42 | $8.60 | $10.96 |

**Citizens.** A neighborhood's citizens are its customers, workers and recruits in the game's terms. Their number follows the borough's census, damped by a square root because the map shows the families' turf rather than every street, so that 100 is a neighborhood of an average borough in 1930. New Jersey's follows Jersey City, Hoboken, Newark and Elizabeth together ([Manhattan](https://en.wikipedia.org/wiki/Manhattan); [The Bronx](https://en.wikipedia.org/wiki/The_Bronx); [Queens](https://en.wikipedia.org/wiki/Queens); [Brooklyn](https://en.wikipedia.org/wiki/Brooklyn); [Staten Island](https://en.wikipedia.org/wiki/Staten_Island); [Jersey City](https://en.wikipedia.org/wiki/Jersey_City%2C_New_Jersey); [Hoboken](https://en.wikipedia.org/wiki/Hoboken%2C_New_Jersey); [Newark](https://en.wikipedia.org/wiki/Newark%2C_New_Jersey); [Elizabeth](https://en.wikipedia.org/wiki/Elizabeth%2C_New_Jersey)). Citizens in each neighborhood:

| Borough | 1931 | 1940 | 1950 | 1960 | 1970 | 1980 | 1990 | 1999 |
|---|---|---|---|---|---|---|---|---|
| Manhattan | 116 | 117 | 119 | 111 | 105 | 102 | 104 | 105 |
| Bronx | 96 | 100 | 102 | 101 | 103 | 92 | 93 | 98 |
| Queens | 89 | 97 | 106 | 114 | 120 | 117 | 119 | 126 |
| Brooklyn | 136 | 140 | 141 | 138 | 137 | 127 | 129 | 133 |
| Staten Island | 34 | 35 | 37 | 40 | 46 | 50 | 52 | 56 |
| New Jersey | 82 | 80 | 81 | 78 | 76 | 71 | 68 | 70 |

Two design curves sit on top of the census:

- **Manhattan's daytime trade.** Its neighborhoods also serve the people who come in to work, so they count 1.15 times the citizens above in 1931, 1.2 times by 1946, 1.35 by 1958, 1.45 by 1971 and 1.5 by 1999.
- **Prosperity**, what a citizen spends in 1931 dollars: 1.0 in 1931, 0.85 at the bottom of the Depression in 1933, 1.2 in 1942, 1.45 in 1950, 2.2 in 1970 and 3.1 by 1999. Legal trade grows with it in full, and so does protection, a share of its payers' trade; union rackets follow the trades they tax (below); the other rackets, drugs and special interests grow with its square root, so the white market pulls ahead as the century goes on (§4.3).

**Neighborhoods.** Within a borough, neighborhoods differ in two design values, each averaging 1.0 across the borough: **commercial pull**, the legal trade a shop there draws from foot traffic, offices and transit (§7.4), and **land**, the neighborhood's level against its borough's (below).

| Borough | Pull and land, by neighborhood |
|---|---|
| Manhattan | Lower East Side 0.9 and 0.8; Financial District 1.3 and 1.5; Midtown 1.6 and 1.6; Hell's Kitchen 0.7 and 0.7; East Harlem 0.5 and 0.4 |
| Bronx | Belmont 1.1 and 1.0; Fordham 1.4 and 1.3; Hunts Point 0.8 and 0.7; Morrisania 1.0 and 0.8; Riverdale 0.7 and 1.2 |
| Queens | Ridgewood 1.0 and 0.9; Long Island City 1.2 and 1.1; Corona 1.1 and 0.9; North Beach 0.8 and 1.0; Ozone Park 0.9 and 1.1 |
| Brooklyn | Bensonhurst 1.0 and 1.0; Red Hook 0.7 and 0.7; Downtown 1.5 and 1.4; Williamsburg 1.0 and 1.0; Brownsville 0.8 and 0.9 |
| Staten Island | Todt Hill 0.9 and 1.4; St. George 1.4 and 1.1; Port Richmond 1.1 and 0.9; Tottenville 0.8 and 0.8; Fresh Kills 0.8 and 0.8 |

The busy sites, with a pull of 1.3 or more, are the Financial District, Midtown, Fordham, Downtown Brooklyn and St. George (§7.4).

**Base prices.** Resources come in loads. A load's market price moves around the cost of making it yourself (below); the importing family lands its own for 60% of that (§11.3), and wood sells for cash at 1.5 times its barter value (§7.13).

| Resource | Made yourself | Landed by its importer | Importer |
|---|---|---|---|
| Food | $60 | $36 | Brooklyn |
| Wood | $90 | $54 | Bronx |
| Steel | $150 | $90 | Manhattan |
| Cement | $50 | $30 | Queens |

| Cash cow | Raw, at a dock | Cut into | Each sells on the street for |
|---|---|---|---|
| Weed | $50 a bale | — | $110 |
| Heroin | $400 a parcel | 2 parcels | $480 |
| Cocaine | $300 a parcel | 1.6 parcels | $420 |

The family whose cash cow it is pays 60% of the raw price (§7.2).

| Good | Price |
|---|---|
| A stolen car | $20 from the chop shop; $120 to the dealer once papered |
| A car | $250 used, at a dealership; $500 new, from the factory |
| A case of liquor | Until Repeal, $10 on rum row, $25 to a speakeasy and about $38 over its bar; then $12 wholesale and $24 at a bar |
| A lot of jewelry | $600 at retail |
| A truckload | $1,000 to $5,000 at retail, by its guard (§6.7) |
| Stolen goods | 30% of retail from a fence; the Jersey City fence sells at 40% over the going price |
| Weapons | A blade, bat or brass knuckles $1 to $3; a pistol $20, a shotgun $15, a rifle $25; a Thompson about $200 at the counter, until June 1934; dynamite $1 a charge; ammunition $1 a box. Later models and attachments cost more (§15.4) |
| Armor | A stolen vest $50 from the fence; a steel vest $40, made in the workshop |
| A ration book | $5 (1942–45) |

**Lifestyle** (§5.9). The home is rented by the week at the first two tiers:

| Tier | Home | Car | Clothes |
|---|---|---|---|
| 1 | A room, $5 a week | $250 | $15 |
| 2 | A better apartment, $10 a week | $650 | $30 |
| 3 | A house of your own, $4,000 | $1,200 | $75 |
| 4 | A bigger house, $10,000 | $3,000 | $150 |
| 5 | A mansion, $40,000 | $8,000 | $400 |

In the prologue the garage pays $15 a week in clean wages, and the dealership your friend sells to keeps a fifth of the cash it runs through its books (§3.3).

**What the city uses each week**, for every 100 citizens:

| Use | A week | How it moves |
|---|---|---|
| Food | 10 loads | With prosperity's 0.4 power |
| Building | 20 units at the construction cycle's peak | A design curve: 0.55 of the peak in 1931, 0.3 in the war, the peak from 1950 to 1957, 0.55 in 1975 and 0.65 by 1999. A unit takes 0.62 of a load of wood and 0.38 of cement at low density, 0.45 of steel and 0.55 of cement at high density, and 0.72 of cement and 0.28 of steel for infrastructure |
| Garbage | 10 loads | 15 by 1960, 20 by 1980 and 22 by 1999 |
| Liquor | 110 cases | Until Repeal |
| Drugs, at their peak | $700 of weed, $1,300 of heroin and $1,500 of cocaine, at street prices | Demand peaks in the mid-1960s for heroin, from the late 1960s for weed and in the mid-1980s for cocaine (§7.2) |
| Cars to steal | Car ownership, a design curve: 1.0 in 1931, 0.9 in the war, 2.1 by 1955 and 3.0 by 1970 | Scales the car thefts (§6.7) |

Low density is 62% of the city's building in 1931; public works lead in the reform and war years (40% to 60%), and high density from the 1960s (about half). The war takes another 120 loads of steel and 45 of wood a week, 1942–45.

**Rackets**, a week per 100 citizens (§7.3), before the family's share against independent operators and its coverage:

| Racket | Fed by | A week, 100 citizens of the usual mix | In the Bronx (4 gamblers in 10) | On Staten Island (3 nightworkers in 10) |
|---|---|---|---|---|
| Numbers | Gamblers | $280 | $560 | $280 |
| Bookmaking | Gamblers | $200 | $400 | $200 |
| Card games | Gamblers | $120 | $240 | $120 |
| Loansharking | Regular citizens | $245 | $175 | $175 |
| Fencing | Regular citizens | $175 | $125 | $125 |
| Nightwork | Nightworkers, up to 15 staffing each nightlife front | $20 a nightworker staffed | — | Staffs its fronts from home |

The numbers bank keeps 15% of a handle of about $95 a gambler a week, and the bookmaker 10% of about $100. The lottery (1967) cuts the numbers by a fifth, and off-track betting (1971) cuts them further and the books by almost half (§7.12).

**Protection and the union rackets.** Protection takes 10% of each payer's earnings (§6.7). Each union racket takes a share of the trade its local works, so it rises and falls with that trade, and ends on its recorded date: the waterfront's grip on the piers with the Waterfront Commission in 1953 (§7.2), the Fulton Fish Market with Lanza in 1968 (§7.6), the concrete club's two-percent kickback on the city's building when its union president leaves his post in April 1985 (§10.1), and the carting cartel with the city's reform of 1996 (§7.11). From Act IV both kinds grow harder and hotter (§6.7).

**How prices move.** Each week a market price closes a tenth of the gap to its target, so a shock takes a season to work through. The target is the cost of making a load yourself, times this week's demand over the year's average, times the era's pressure: wood up to a third dearer while the city builds low, steel half again in the war, food 30% dearer under rationing and cement a little dearer while public works lead. The families' own farms, yards and factories ease the target by up to 30%, and it is held between 0.6 and 2.5 times the cost of making a load. Each importer sells about 40% of the city's weekly demand over its land route, a twentieth more for each new crossing on it (§7.2); in the war the city takes four fifths of Manhattan's steel, and its share falls to 8%.

**Recruits a week** at each hub (§5.6):

| Hub | 1931 | 1943 | 1950 | 1955 | 1960 | 1970 | 1980 |
|---|---|---|---|---|---|---|---|
| Bus station (Jersey City) | 4 | 1.5 | 2.5 | 2.5 | 2.5 | 3 | 3 |
| Ellis Island (its start only) | 3 | 1 | 2 | 0 | 0 | 0 | 0 |
| The airport (Queens) | 0 | 0 | 0 | 2 | 2 | 4 | 4 |
| Hired soldiers (New Jersey; the hit bureau to 1941) | 1.5 | 0.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 |

Each neighborhood a family holds also yields a quarter of an associate a week from local recruiting, a tenth in the war. The bus station's recruits go to the families in proportion to their earnings; the airport's holder takes two in five of its recruits, and each other family about one in seven. Hired soldiers cost about $30 a week, from $20 when Newark's partition floods the market (1937) to $45 when it is dry (1941–45), and $32 after the war.

**Laundering** (§7.8). A family washes through its cheapest channel first:

| Channel | Capacity a week | Fee |
|---|---|---|
| The family's own bank | About $2,500 (Brooklyn's from the start) | 5%; 15% from the Bank Secrecy Act (1970); 20% from 1986 |
| Deposits at an independent bank | About $600 | As above |
| Singletons: the hotel, trucking company, wholesale market, dealership, taxi service, hospital and newspaper | What each launders (§10.5) | 8% |
| Fronts | Their storefronts' capacity (§10.5) | 10% |
| Real estate | Up to 1.5 times the week's rent | 10% |
| The casino | About $1,500 | 12% |
| The money man (from 1932) | No limit | 20%, paid back over 80 days |

From 1986 laundering is itself a federal crime, and every channel but the banks costs 5 points more.

**Special interests** (§7.6): the bonus a week at full input, before prosperity's square root:

| Family | Special interest | 1932 | 1937 | 1943 | 1952 | 1966 | 1985 | 1998 |
|---|---|---|---|---|---|---|---|---|
| Manhattan | Wall Street | $1,375 | $1,525 | $1,825 | $2,377 | $2,975 | $3,206 | $4,261 |
| Manhattan | Fulton Fish Market | $800 | $800 | $800 | $800 | $800 | $300 | $300 |
| Bronx | Bronx Zoo | $1,008 | $1,034 | $1,066 | $1,112 | $1,182 | $1,253 | $1,298 |
| Bronx | The Bronx hotel's casino (§7.12) | $1,510 | $1,543 | $1,583 | $1,777 | $1,973 | $1,700 | $1,700 |
| Queens | The airport | $250 | $250 | $1,644 | $2,456 | $2,702 | $2,988 | $3,096 |
| Queens | Aqueduct | $2,200 | $2,200 | $1,200 | $1,200 | $1,200 | $900 | $900 |
| Brooklyn | Atlantic Avenue | $2,500 | $2,500 | $2,000 | $2,665 | $2,475 | $2,347 | $2,302 |
| Staten Island | The Ferry | $2,500 | $2,500 | $2,500 | $2,500 | $1,000 | $1,000 | $1,000 |
| Brooklyn | Navy Yard | — | — | $900 | — | — | — | — |
| Staten Island | Fresh Kills landfill, beyond its fees | — | — | — | $700 | $700 | $700 | $700 |
| Staten Island | The Verrazzano Bridge's land boom (§3.5) | — | — | — | — | $900 | $900 | $900 |
| Manhattan | Broadway and Times Square | — | — | — | — | — | — | $1,200 |

Two rows are not special interests but are balanced with them: the Bronx hotel's casino (§7.12), and Staten Island's land boom once the Verrazzano Bridge opens (§3.5). Port Newark's protection contract (§7.6) is worth $700 a week to its holder, and $1,400 once containers arrive in 1956. Measured against the five boroughs' average, each borough's combined bonus stays within a fifth of it through Act IV, 8% to 18% at the widest; in Acts V and VI the airports, Wall Street and Broadway lift Queens and Manhattan about a quarter above it, and Brooklyn, whose Atlantic Avenue loses trade as its piers empty, falls about a quarter below: the shift §11.2 gives those acts.

**City contracts** (§10.1). The city's public building is its infrastructure and, from 1946, half its low-density housing, for slum clearance. Contractors keep a fifth of its materials' cost as profit, and the era scales that pool: 0.4 under La Guardia (1934–45), 1.2 when O'Dwyer takes office, easing back by 1950, 0.7 when the Knapp Commission sits (1970) and 0.5 from the Commission Trial (1985–86). A family's share follows its bid score: its influence with City Hall times the size of its construction company (0.5, plus 0.1 for each neighborhood it builds in), with half a share more for the Commission's chair, who steers the rotation (§9.4). Manhattan's family starts with City Hall's ear: Neutral with City Hall rather than Distant (§5.2), and its influence counts double until 1961 and one and a half times after (design values).

**The landfill fee** (§7.11). Until Fresh Kills, Staten Island's dumps charge $2 a load, rising up to 3.4 times as the city's other dumps and incinerators close and dumping space runs short. Fresh Kills (1948) charges $16 a load, more as the volume grows. The carters keep $5 a load. From the carting reform (1996) the fee falls by three fifths and the carters' margin to 30% of what it was. A waste-to-energy plant burns 120 loads a week and sells $30 of power for each.

**Land** (design curves). A neighborhood's land index is the city's land level × its borough's × its own (above):

- **The city's:** 1.0 in 1931, 0.65 in 1933, 0.75 in 1940, 1.2 in 1950, 1.8 in 1960, 2.3 in 1970, 1.9 in 1975, 3.0 in 1985, 3.3 in 1990, 2.8 in 1993 and 3.6 by 1999.
- **The borough's:** Manhattan 1.6, rising to 1.9 by 1999; Brooklyn 1.0, easing to 0.95; Queens 0.8, rising to 0.95 by 1960 and 1.0 by 1999; the Bronx 0.9 until 1960, 0.7 by 1975 and 0.75 by 1999; Staten Island 0.5, then 0.55 by 1963 and, with the Verrazzano Bridge, 0.8 by 1966 and 0.9 by 1999.
- **Plots and rent.** A housing plot costs $10,000 × the land index^1.5: $10,000 in Bensonhurst in 1931, $30,800 in Midtown and $1,900 in Tottenville in 1932, and $158,500 in Midtown in 1971. Rent follows only the square root of the land index (§10.5). Land bottoms out in the Depression and climbs for most of the century, dipping only in the 1970s and early 1990s, so whoever buys early keeps the yield, and every later buyer pays more for less.

**What a family pays each week,** besides its buildings' upkeep, all rising with prosperity to the 0.8 power and all paid before the kick-ups (§7.9):

- 12 men on standing guard, at $22 each.
- Its precincts (§8.2), and $400 for City Hall and the judges, a hundredth more for each point of its city heat, both times the era's price: 0.7 in the Tammany years, 1.5 under La Guardia, 0.9 under O'Dwyer, 1.6 when the Knapp Commission sits, 1.3 after it and 1.0 otherwise.
- $250 for each police raid on its fronts (§8.1).
- A fifth of its gross while it fights a war, for the guns, ammunition, armor, cars and recruits it goes through (§9.4).

Besides these, it pays the property tax, 2% of each plot's price a year, a quarter of it each quarter (§2.4); food, a tenth of a load a week for each made man and hired soldier it quarters (§7.2); trucking, $1 a load within its borough and $3 to another on its own trucks, and twice that with hired truckers (§7.2); and its associates' orders at their pay (§6.7), with recruiting paid double in a war (§5.6).

**Running costs** (§7.9), the share of his week's take, after his bills and kick-up, that each capo and underboss pays to keep up what he runs: none in Acts I and II, 20% in Act III, 40% in Act IV, 60% in Act V and 80% in Act VI.

**Lansky's stakes** (§3.12): a part costs 4 seasons of the family's net, at its last season's rate, in Havana, 8 in Las Vegas and 16 in Atlantic City, sold from Act III, up to four a venue, and returns 2% of its price a year while its venue lasts, shared among its buyers by what each paid. Havana's parts are lost in 1959 and Las Vegas's in 1979. A venue's crew is a capo and 12 soldiers, quartered there and paid a guard's wage, and a family posts one only if it keeps 36 soldiers at home; a quarter of Havana's crew is lost when it falls. Atlantic City's permission costs a season of the family's net.

**What the simulations show** (the report has the runs): the acts rotate as §11.2 says, with 308 of 320 act checks passing at the design values; the black market earns two thirds of the families' money in Act I, about half in Acts II and III and about a third by Act VI, as legal profit, rent, singletons and special interests overtake it (§4.3); prices stay between 0.68 and 2.1 times the cost of making a load, each resource dearest in the act §11.1 gives it; heat bites through police raids and worse odds while bribes stay under 3% of a family's gross; going legal spreads as heat's price and legal trade grow; a family passes the third of the city's power that sets off a coalition (§11.4) in 9 of 32 runs, and in all but two falls back within 12 weeks; and the families spend most of what they keep: with each rank keeping its share, buying what §7.1 gives it, paying its running costs (§7.9) and buying parts in the expansions (§3.12), a family spends 86–94% of what it keeps after its bills, and ends 1999 with $7–34 million unspent, about 6 years of its net in Act VI, against $35–88 million without the expansions (§15.3); and the rules for jobs, the repeats' heat and attention, the skim and the soldiers' stipends among them, take about 3% of a family's net (§5.5, §7.9, §8.1). The player's career meets §14's targets: the prologue takes about 1.9 hours, and players are made after about 8.7 hours, in December 1933, and become capos after about 14, in May 1936, when a Staten Island capo's first build pays back, after the kick-up, in 45 to 60 weeks for cars, nightlife or gambling alike.

## 8. Law and heat

### 8.1 Three layers

| Layer | Tracked per | Raised by | Lowered by | Consequences |
|---|---|---|---|---|
| **Precinct** (local police) | Neighborhood | Violence, visible crime, raids, bodies, citizens' complaints | **Weekly cash bribes paid by the underboss**; lying low; time | Arrests on jobs; raids on fronts; **dearer bribes**, because violence raises the price |
| **City** (City Hall, the police commissioner, the district attorney, the licence commissioner, building inspectors) | Borough and city | Big violence, scandals, failed bribes, reform mayors, and anything done openly on city property (§2.4) | The Don's influence: bribes, campaign money, city contracts done well | Licences revoked, task-force raids, **permit freezes** on construction, special prosecutors |
| **Federal** | Family and the whole city | Crossing into New Jersey (stolen cars under the Dyer Act, nightworkers under the Mann Act); narcotics; taxes (dirty cash spent where it shows, spending beyond declared income, tax unpaid and laundering over capacity: its tax heat, §8.4); guns traced to the family; **violence and provoking war**; activity at Ellis Island and Port Newark | A low profile, clean books, lawyers, political cover, cooperation deals (Operation Underworld) | Investigation, indictment, trial, then prison or deportation. Later, wiretaps and RICO |

**Heat on a target.** Hitting the same company, shipment or route again and again brings the police to it: escorts on its trucks, a patrol car outside its warehouse. Each target keeps its own heat, which raises the difficulty of every job against it (§6.3) and fades with time, so the smart crew moves on.

**The same score, again** (design values). A score repeated in the same neighborhood in the same month draws more heat each time. Scores are thefts, hijacks, heists, robberies, raids, arson and passing counterfeit bills, counted for each doer (you, an associate, a pair, or a crew working as one), for each kind of job, neighborhood and calendar month. The first draws its usual heat, the second 1.5 times it and the third twice; the fourth and fifth draw twice as well and bring **attention**, by the job: the precinct's, 5 more precinct heat, for cars, stores, safes and rival games; the city's, 3 more city heat, for payrolls, armed robbery, arson, raids and hijacks on the road and at the docks; and federal, 2 more federal heat, for air cargo, loads taken across a state line, drug loads and counterfeiting. Where the neighborhood's heat is already 50 or more, or the family's city heat 40 or more, the attention comes from a level higher. Five is the most: no doer repeats a score a sixth time in a month. Steady work doesn't count: collections, protection, numbers, books, games, deliveries, recruiting, guard duty, bribes, lookout and scouting. The AI's capos work to the same limit and draw the same attention (§11.5).

Federal attention has two parts, and each keeps someone in line:

- **A citywide level.** Every family's violence raises it for everyone (§11.3, the commons). It holds the Commission together: when it runs high, the Dons have a shared reason to rein in, or sanction, whoever is raising it (§9.4).
- **A family level.** Each family's own conduct raises or lowers it, and it is the Don's to manage. A Don whose family heat drags the citywide level up gives his own underbosses and the Commission a reason to replace him (§5.7, §9.7).

**Precinct heat in numbers** (design values). Each neighborhood's heat runs from 0 to 100.

- **What adds to it each week:**
  - each front, 0.02, and 0.02 more for each step of its type's heat class: none for the laundromat, diner and bakery, one for most shops, two for the jewelry store, butcher shop, gun shop and chop shop, and three for nightlife;
  - rackets, 0.1 for each $1,000 a week of take, and drugs, 0.25 for each $1,000 of street sales, in 1931 money;
  - streets the holding family's men don't cover, 0.8 × the uncovered share of its citizens (§7.3);
  - the city's campaigns, 0.01 for each point of the holder's city heat, and 1.2 while the holder is at war.
- **A job's heat** (§6.7) is a stir that fades about 30% a day, raising the odds of arrest on the jobs that follow it there for a few days; 0.4% of it stays in the standing heat.
- **It fades** 4% a week while the precinct is paid (§8.2).
- **Police raids.** Each week a front's chance of a raid is 0.3% × (heat ÷ 30)³ × the era, up to 6%: 0.3% at heat 30, 2.4% at 60 and the cap from about 81. The era is 0.8 to 1933, 1.3 under La Guardia (1934–45), 0.9 under O'Dwyer, 1.0 from 1950, 1.4 while the Knapp Commission sits (1970–73) and 1.1 after it (design curve), and each point of the family's city heat adds 2% to the odds. A raid closes the front for four weeks, fines it $250, costs the family an associate, who is arrested, and adds 2 heat. Shops run legal are never raided.
- **Licences.** Once a family's city heat passes 40, each of its nightlife and gun-shop fronts can lose its licence for a season: a 0.2% chance a week for every 10 points above 40.

**What heat costs.** A point of standing heat lasts about 25 weeks at 4% a week, and over that life it costs its family the bribes, raids and worse odds on jobs it brings. That price is a result, not a constant: it climbs steeply past heat 30, where raids and the heat penalty on jobs begin to bite (§6.3), and grows with prosperity, which scales every bribe, fine and loss. A point of a job's heat costs under $2 where the streets are cool and $10–16 where they run hot late in the game (§6.7).

### 8.2 Bribes and influence

- **The precinct** (the underboss, per neighborhood). A weekly cash payment of $40 × (1 + the neighborhood's heat ÷ 100) × the era's multiplier (§7.14), half that where the family has only a hideout, and up to about a third less at full public perception in the borough (§5.2). Paid, the precinct lets heat fade (§8.1).
- **City Hall** (the Don). Permits, contracts and licences. More influence means a bigger **yearly permit allowance**, so you can build more. Campaign money is the surest way to it, and the least reliable (§8.6).
- **The police commissioner** (the Don). How often citywide raids and task forces happen. His price falls with the family's public perception across the boroughs where it works.
- **Judges and district attorneys** (the Don and underbosses). Trial odds and bail.
- **Federal agents** (the Don only). Expensive and risky. They give early warnings, and they become much harder to buy after 1957.
- **How the city changes with the era:**
  - **The Tammany years (to 1933):** cheap and easy. Mayor Walker was forced out in 1932 over money taken for municipal contracts ([Jimmy Walker](https://en.wikipedia.org/wiki/Jimmy_Walker)).
  - **La Guardia's reform (1934–45):** hard and expensive. He broke Tammany's patronage ([Fiorello La Guardia](https://en.wikipedia.org/wiki/Fiorello_La_Guardia)).
  - **O'Dwyer (1946–50):** easier. He was later questioned about his "association with organized crime figures" ([William O'Dwyer](https://en.wikipedia.org/wiki/William_O%27Dwyer)).
  - **The Knapp Commission (1970–72)** exposes police corruption, and bribes get dearer again.

### 8.3 Arrest, trial, prison, deportation and the hospital

1. **Arrest.** The unit is held. Pay **bail** or leave him in custody. A known man's bail costs more, and a man on parole gets none and goes back to serve his term (§5.5).
2. **Trial.** The odds depend on the **lawyer** (lawyers from your university are better) and your influence with the judge. Soldier contracts to intimidate witnesses or jurors improve the odds but add heat.
3. **Sentence.** From days to years. The unit returns with a little prison respect and new contacts.
4. **Deportation.** Non-citizens (Ellis Island recruits, and the Ellis Island protagonist until naturalized) can be deported on conviction, and only a lawyer, a judge or a Fixer's Fix a case stops it (§5.5). Naturalization is a quest.
5. **The hospital.** Each borough has one, and so does New Jersey, all privately owned (§2.4). Injured units recover there.
   - **Neutral,** while a citizen or a faction owns it, it treats anyone and reports gunshot wounds to the police. A report brings a detective to the bedside: heat on the wounded man and his family, and a charge if he talks. Your contributions raise your men's survival odds and recovery speed, and buy fewer reports.
   - **A family's,** once a Don buys it from its owner, it doubles as the compound infirmary for the family's men (§10.2), with no reports. It earns clean revenue and launders through patients' bills and supply contracts (§7.8). Rivals' wounded are treated at its mercy: it can report them, treat them and learn what they know, or turn them away to a neutral hospital farther off, which costs time and lives.
   - **Its level** sets how many of the wounded it saves and how fast they mend. Levels open with the history of medicine, from a blood bank in 1937 to a shock trauma unit in 1966, and each costs its owner cash and materials (§10.6). A neutral hospital rises a level when its owner can pay for it, which your contributions hasten, and a family's when its Don pays.
   - **Buying one** costs more the more its owner cares for it, and a faction sells only to a family it favors. An owner sells when the hospital is in debt or the price is right: the asking price rises with its level and falls with your influence with him (§15.4).

### 8.4 Federal pressure by era

Federal pressure grows **by addition**: each era adds a layer on top of the heat system above, with one new pressure and a counter to it, and nothing earlier is taken away.

| From | What's added | In play | Your counter |
|---|---|---|---|
| 1931 | Treasury tax cases; federal Prohibition agents until December 1933; the Federal Bureau of Narcotics (1930–68). The FBI acts only on interstate crimes, and Hoover "refused to acknowledge" the Mafia | Visible dirty cash and spending beyond declared income (tax heat, below), narcotics, and stolen cars or nightworkers taken across a state line draw federal heat | Laundering; a clean car to cross; lawyers |
| 1934 | The National Firearms Act | Machine guns, sawn-off guns and silencers are taxed and registered, so automatic weapons come only through Port Newark | The dock owner's favor; stockpiles |
| 1938 | The Federal Firearms Act | Dealers are licensed and keep customer records, and felons can't buy | Clean buyers, at a risk; keep factory guns away from crime scenes |
| 1950–51 | The Kefauver hearings, televised | A one-off spike and public exposure | A low profile and clean books |
| 1953 | The Waterfront Commission: not federal, but a New York–New Jersey agency set up under a compact Congress authorized (§7.2) | Heat on every pier, and the end of the waterfront's boycotts (§7.2) | Legal cargo alongside the illegal |
| 1957 | The FBI enters after Apalachin | Investigations of whole families; informants | Counter-intelligence; Smart men; support for jailed men's families |
| 1963 | Valachi testifies | An exposure spike that reveals family secrets | Compartmented secrets: what a man doesn't know, he can't tell |
| 1968 | Wiretap orders (Title III); the Gun Control Act (§7.10) | Phone orders and remote management can be tapped and used as evidence | Couriers, pay phones and codes (the comms room, §10.2) |
| 1970 | RICO; the Bank Secrecy Act | Dons are liable for their crews' crimes, and protection and union rackets draw federal heat. Bank deposits over $10,000 are reported, and a smaller hoard of dirty cash draws more heat (§7.8). Long sentences push men to inform | Insulate the Don; move into legal holdings |
| 1971 | Witness Protection | Informants can disappear into new lives, so flipping pays better | Loyalty and family support |
| 1976–81 | An FBI agent inside a family ("Donnie Brasco") | Planted agents as well as informants | Vetting; counter-intelligence |
| 1985–86 | The Commission Trial | Leaders removed all at once | An heir ready to take over (§5.7) |
| 1986 | The Money Laundering Control Act; no new machine guns for civilians | Laundering itself becomes a federal crime, and the hoard line tightens again (§7.8) | Legal businesses that earn on their own |
| 1994 | Background checks at gun dealers; the assault weapons ban (to 2004) | The counter is closed to straw buyers who fail checks | The Iron Pipeline, at federal risk |

**Tax heat and the IRS.** The Treasury's surest case against a boss was his own spending. Assistant Attorney General Willebrandt "is said to have originated the tactic of charging obviously wealthy crime figures with federal tax evasion on the basis of their luxurious lifestyles", and Capone was convicted of it in October 1931 ([Al Capone](https://en.wikipedia.org/wiki/Al_Capone)). In the city, Schultz's rackets were weakened by "two tax evasion trials" ([Dutch Schultz](https://en.wikipedia.org/wiki/Dutch_Schultz)), and Anastasia pleaded guilty in 1955 "to tax evasion for underreporting his income during the late 1940s" ([Albert Anastasia](https://en.wikipedia.org/wiki/Albert_Anastasia)). In the game the part of a family's federal heat that comes from money is its **tax heat** (design values):

- **What raises it.** Each season the family's visible spending, on property, construction, city contracts, cars, upgrades and its men's lifestyles (§5.9, §7.1), is set against its declared income: its legal businesses' profits and the money it has laundered (§7.8). Every tenth of its declared income that it spends beyond it adds 1, and dirty cash spent where it shows is beyond it by definition. A hoard of dirty cash over the line adds to it (§7.8), and so does tax unpaid.
- **The tax itself.** Declared income owes a fifth of itself in tax each year, a steady cost of going legal. A family can keep the money instead, but each quarter unpaid adds 3, and the IRS finds an unpaid bill before anything else.
- **What lowers it.** Declared income to match the spending, the tax paid, the counting room's books kept to match (§10.2), lawyers, and time: it fades like any heat.
- **A case alongside the others.** When a family's federal heat brings a case against it (§8.1), the IRS joins whatever agency opens it if the family has tax heat, and a tax count is added to the charges, so the case has a second way to convict.
- **A case of its own.** Tax heat alone can bring the IRS, however low the family's other heat: it opens a tax case by itself, at the odds a federal case of that heat would have, even against a family no other agency is watching. It charges the man whose spending shows most, usually the Don. A conviction costs the back taxes and a fine, freezes the family's bank accounts while it runs (§7.1), and sends the man to prison (§8.3).

### 8.5 Police at the crossings

Police watch every bridge, tunnel and ferry landing, and each crossing is a check. The police at a crossing can be paid like a precinct's (§8.2), to wave a family's loads through or to stop a rival's, which is worth the most at the choke points (§7.2).

- **The chance of a stop** depends on what you drive and on the crossing's heat: about **50% in a stolen car**, and low in a clean one. Taking a stolen car across the state line is also a federal crime (§3.3).
- **A stop** costs you everything illegal the police find. Dirty cash, contraband and unlicensed guns are confiscated, though a pistol or a blade carried on you is found only if they search you (§7.10). In a stolen car you are arrested (§8.3).
- **Carry too much** and the police follow up with a raid on your home.
- **Before you cross,** the odds panel shows the chance of a stop and what you would lose (§6.3), so the habit the game teaches is to stash before you cross and to drive clean.

**The Hudson ferry.** From 1946 one ferry crosses the Hudson, from Hoboken to lower Manhattan, on a city franchise (§10.1):

- **Who can bid:** only the two families with a landing: Manhattan, and the sixth family if there is one (§3.9). Without a sixth family, Manhattan can take it at the city's asking price.
- **When:** from 1946, the start of Act IV. Either family can ask City Hall to open the bidding, which then stays open for a season.
- **Who wins:** the highest bid, if it meets the city's asking price of about a year of the route's fares, more for a bidder City Hall holds Distant (§5.2). If two bids are equal, the one made first.
- **What the holder gets:** a crossing of its own. Its loads are stopped far less often at the landings, the fares are clean income, and its boats can smuggle. Rivals' loads cross at its price, and it can refuse them or tip off the police at the landing. The bridges and tunnels cap that price, because a family charged too much drives across instead and takes its chances with the police there.
- **Attacking it.** A rival can bribe the police at the landings to stop the holder's loads, sabotage a boat, which stops the service for weeks (§9.3), or block a landing with Muscle (§6.2). If the holder's heat runs high, City Hall takes the franchise back and puts it out to bid again.
- **How long:** history sets the terms. The first franchise ends in November 1967, when the last railroad ferry from Hoboken stopped. A second, from Weehawken to Midtown's West Side, is put out to bid in 1986, when NY Waterway opened that route (§2.5). The landings stay city property (§2.4).

### 8.6 Politicians and campaigns

The officeholders of the record, mayors, governors, district leaders and judges, hold their offices on their real dates, and no Don can buy an election, only the winner's ear (§2.5, liberty 19). That is how it went. Tammany's Hines "provided protection for the policy racket in Harlem" ([James Joseph Hines](https://en.wikipedia.org/wiki/James_Joseph_Hines)); in 1943 a recorded call caught Aurelio, a Tammany associate running for the state's Supreme Court, as he "pledged undying loyalty to Costello" ([Tammany Hall](https://en.wikipedia.org/wiki/Tammany_Hall)); and Lucchese "built close relations with many powerful New York politicians, including Mayors William O'Dwyer and Vincent Impellitteri" ([Lucchese crime family](https://en.wikipedia.org/wiki/Lucchese_crime_family)).

- **Funding a campaign.** Before an election a Don can give to a candidate's campaign, in clean money from Act V (§7.1). It raises his influence with the candidate (§5.2), twice as much if the candidate wins. In office a politician repays it as his office allows: City Hall with permits and contracts (§8.2), a judge at trial (§8.3), a district leader by keeping the police off your rackets.

- **Politicians can't be trusted.** Each has a trait, as a made man does (§5.5): a Greedy one wants more each season, an Ambitious one turns on you when it helps his career, a Smart one is hard to catch and a Steady one keeps his word. Four things break the bond, as history broke it (§15.4):

  - **Exposure.** A prosecutor brings him down when the families he serves run hot. Dewey had Hines "convicted on 13 counts of racketeering" ([James Joseph Hines](https://en.wikipedia.org/wiki/James_Joseph_Hines)), and Newark's mayor Addonizio, indicted with Boiardo's son over kickbacks on city contracts, was sentenced in 1970 to ten years in federal prison ([Hugh J. Addonizio](https://en.wikipedia.org/wiki/Hugh_J._Addonizio); [Richard Boiardo](https://en.wikipedia.org/wiki/Richard_Boiardo)). Your influence with him is lost, and his fall brings city heat on the families he served (§8.1).
  - **Denial.** Under pressure he keeps his distance, as DeSapio, who had met Costello several times, insisted that "politics was never discussed" ([Frank Costello](https://en.wikipedia.org/wiki/Frank_Costello)). His favors stop until the pressure passes.
  - **Turning.** An Ambitious man elected with your money can make his name attacking the families once the public turns against them, while the city's heat runs high (§8.1).
  - **Talking.** Convicted, he can trade what he knows for a lighter sentence, like any informant (§5.7).

- **The sixth Don on the ballot.** Only the sixth family's Don, and only once he holds the Commission's chair (§3.9), may run for office himself, Newark's mayor first. No other Don can bring that much attention on his family, but one who has made it to the top can do as he pleases (§3.12). From Newark the ladder branches (design values):
  - **New Jersey's governor,** the nearer prize, appoints "all superior court judges and county prosecutors" ([Governor of New Jersey](https://en.wikipedia.org/wiki/Governor_of_New_Jersey)), and the members of the Casino Control Commission, which has licensed Atlantic City's casinos since 1977 ([New Jersey Casino Control Commission](https://en.wikipedia.org/wiki/New_Jersey_Casino_Control_Commission)), so his seat reaches the expansion (§3.12).
  - **New York's governor,** the greater prize, can "grant pardons" and name a special prosecutor, as Lehman named Dewey in 1935 ([Thomas E. Dewey](https://en.wikipedia.org/wiki/Thomas_E._Dewey)), and the state's law reaches every borough. He must have lived in New York for the five years before the election and be at least thirty ([Governor of New York](https://en.wikipedia.org/wiki/Governor_of_New_York)), so the sixth Don first moves his seat into a borough his family holds.

  Either way he must be a citizen (§8.3), pay for the campaign in clean money and win the vote, which follows his public perception across the state's neighborhoods and his spending against his opponent's (§15.4). A win puts him in the real officeholder's seat from that election on (§2.5, liberty 19), with its say over permits, contracts and the police. Office also raises his family's federal heat every season he holds it, and an exposure ends his career and can reach his family (§8.4).

## 9. Conflict

### 9.1 Protection, raids and hits

- **Who is protected:**
  - **Citizens, associates and hired soldiers are fair game.** Hurting them doesn't start a war.
  - **Killing a soldier is a grievance, not a war.** His family can take it to the Commission for compensation, or answer in kind, one of yours for one of theirs. Soldiers die in this business, and they can be turned or lured away (§5.6), so their loss is part of the trade (§2.5, liberty 17).
  - **Killing a capo or an underboss without a sanction risks war.** It is a blow at the family's structure, and its Don decides whether war is the answer.
  - **Killing a Don demands an answer.** Without the Commission's sanction, the killers' family must answer to the Commission: justify it, give up a sacrifice (the shooter, the capo who sent him, or territory), or face the other families together.
- **Capo raids** hit rival fronts **inside your own territory**: a capo raids in the neighborhood he controls (§5.4), and elsewhere in the family's ground when his underboss sends him. Each raid has an aim:

  | Aim | What it does | The catch |
  |---|---|---|
  | **Damage** | Wrecks the front and frightens its staff. Kept up, it forces the front to close, and then its owner to put the plot on the market (§7.4) | Slow, and every raid adds heat |
  | **Robbery** | Takes its cash and goods: the most profit now | Done often enough it closes the front too, but its owner knows whom to blame |
  | **Seizing the manager** | Immediate leverage if he is the key to the operation: it stops until you get your terms | If he isn't, it is only an insult, and retaliation is certain |

  Rival fronts exist inside your territory because rival Dons buy into it (§10.4) and because your own family values can leave a trade open (§7.12). A rival's **hideout** in your territory is a target like any front, once you find it. Raiding outside your territory is the Don's decision and counts as war.
- **Racketeering.** Capos also put the independent shops in their neighborhoods on protection (§7.4). One that won't pay can be leaned on until it sells, unless it is a staple, which only time moves.
- **Hits** are soldier contracts. Targets and consequences follow the protection rule above, and a hit on another family's capo, underboss or Don needs a **Commission sanction**, which is a vote. The Dons protect their own: a hit on a Don is sanctioned only when a Don asks for it and most of the others already stand against the target, Distant or Hostile (§5.2). So it went with Galante in 1979: the families were "alarmed at Galante's brazen attempt to take over the narcotics market" before his own boss asked (§9.4). A grievance the Commission upholds frees a family to retaliate as it pleases, short of that. **A Don seen in public** can still be attacked without a sanction, but it is very hard: his driver and bodyguards stand around him (§5.10), and alone you face them all. Whether it succeeds or not, the attempt starts a war and gives his family a grievance at the Commission (§9.4).

### 9.2 Live raids

Raids happen in real time on the neighborhood map, seen from above (§12.1).

- **Any raid in progress is visible**: rival raids, your own family's raids and police raids. Muzzle flashes, cars at the curb and a marker on the map show where.
- **Drive by and you can join in**, on whichever side makes sense:

  | Raid | You can |
  |---|---|
  | On a front of your own family or an ally | Defend it |
  | By your own family or an ally, on a rival front | Join the attack |
  | By the police, on a front of your own family or an ally | Help the men inside get away (heat, and arrest risk for you) |
  | Between two families you are at peace with | Stay out, or take a side, which counts as hostility towards the other: a loss of influence and a grievance |
  | Anything else | Watch, or drive on |

- **Joining** opens the odds panel for your part (§6.3): your own power, and that of any crew in your car, is added to that side, and you share the outcome.
- **Defending against raids** is part of running a front. Guard posts, the front's posture (open, guarded or lying low) and the response time of crews nearby all count. A capo who is close by in person can lead the defense himself.
- **Quick and quiet raids.** A raid at night, with silenced guns or blades (§7.10), in a precinct the family pays (§8.2), and over before the police can arrive, draws a third of a raid's usual heat, and the police come late or not at all (design values). It is how a family at war takes ground in another borough without bringing the city down on itself (§9.4).

### 9.3 Espionage and sabotage

Espionage finds where a rival is weak, and sabotage hits him there. Both are the work of the Don and his underbosses, and both risk exposure.

**Intelligence.** You hold an intelligence level on each family. It rises with your assets and operations, and falls by about a level a season without an asset in place, and at once when a sweep burns one. Each step up shows more:

1. Its strength by neighborhood, which sharpens the odds shown for raids against it (§6.3).
2. Its stockpiles, shipments and routes: where its supply chains run thin (§7.2).
3. Its people: each leader's loyalty, grievances and price, and which soldiers have been passed over (§5.6).
4. Its plans: wars, coups, raids and votes before they happen, and who stole from you.

**Assets:**

- **Spies:** associates planted in a rival's crews. Ellis Island recruits with hometown ties cut both ways.
- **Informants:** rival members with low loyalty, bought. Short of a defection, this is the only way into a rival's made ranks.
- **Eyes on the street:** the drivers of your taxi service and trucking company (§7.5), and your newspaper's reporters.
- **Officials:** your precinct and City Hall contacts, who hear about raids, permits and city plans (§4.2).
- **Wiretaps and bugs**, more powerful, and more dangerous to you, from 1968 (§8.4).

**Operations:**

| Operation | What it does | Time and cost (§15.4) |
|---|---|---|
| **Scout** | Raises your intelligence on one neighborhood for a while: the planning bonus in the odds (§6.3) | A day of an associate's time |
| **Plant** | Puts a spy in a crew | A season before he reports, and his wage |
| **Turn** | Buys an informant, or offers a passed-over soldier a capo's seat (§5.6) | Weeks of approaches, and his price, set by his loyalty and traits: Greedy men come cheapest |
| **Cultivate** | Builds your influence with a rival's leaders through favors, gifts and shared rackets: the first step of a takeover (§9.7) | Ongoing favors, gifts and cuts |
| **Frame** | Plants evidence that pins a theft, a skim or a hit on someone else | A week, and the evidence. The likeliest to be exposed |
| **Leak** | Feeds what you know to the police, the newspaper or the Commission: a tip-off, a scandal or a case against a Don (§9.7) | A day. The leak can be traced back |
| **Sweep** | Counter-intelligence: guard towers, the guard house and sweeps for bugs find spies in your own family | A week of men taken off other work |

**Exposure.** Every operation shows its exposure risk before you commit. The risk starts from the operation's own, rises with the target's counter-intelligence (its sweeps, guard towers and guard house) and falls with your asset's skill and loyalty. An exposed operation is a grievance the target can take to the Commission; it costs influence with that family's leaders and burns the asset.

**Sabotage** hits a rival's supply chain at its weakest link:

| Link | Sabotage |
|---|---|
| Imports | Cutting its land route, or hijacking shipments on it (§7.2); hijacking its trade at the dock; tipping off the Waterfront Commission or the narcotics bureau |
| Production | Arson and bombing at a factory, lab or racket site (soldier contracts) |
| Labor | Strikes through your union local; luring away its construction workers and associates |
| Distribution | Hijacking its trucks; a blockade of a crossing (§6.2); a price war against its storefronts |
| Services | Stopping a borough's garbage collection |
| Public perception and heat | Tip-offs to the police; leaks to the newspaper |

### 9.4 War, peace and the Commission

- **War.** The Don declares it, or an unsanctioned hit on a capo or underboss sets it off.
  - **It costs upfront:** wages, guns, ammunition, armor and cars, replaced as they are lost; recruits to replace the dead, at double the usual price (§5.6); and the income lost when the family **goes to the mattresses**, with men moving into safehouses, so that defense rises, income falls and heat rises. The enemy's hijacks and blockades cut its supply chains (§7.2).
  - **How it goes moves loyalty and morale.** A war going well, with fronts taken and rivals' men down, raises loyalty. One that stalls wears loyalty and income down.
  - **Morale** (0–100) exists only in a war: the family's will to fight, shown on its panel until the peace (design values).
    - It starts at 50, and 5 more each for a kitchen and mess and for decoration at level 2 or above (§10.2, §10.6).
    - It rises 1 for each job or contract done against the enemy, such as a raid won, a hijack of its trucks or a hit on one of its men; 3 for each front or hideout taken; and 10 for each neighborhood taken. Work that isn't against the enemy doesn't count. It also rises each week by 1 for every 5 points the kick-up floors stand below their defaults (§7.9): lighter takes are good for morale.
    - It falls 2 for each man killed or jailed, 3 for each raid lost, 5 for each attack on the family's property and 15 for an attack on its compound, and each week by 1 for every 5 points the kick-up floors stand above their defaults (§7.9) and by 2 if the men go hungry (§7.2).
    - It scales the family's power in every fight, from 0.9 at 0 to 1.1 at 100, and sets its **attrition**: each week of war the family loses half a percent of its soldiers and hired soldiers, killed, wounded, jailed or gone, half that at 80 or more and double at 20 or less. A family that keeps winning keeps its men.
  - Federal attention climbs throughout.
- **Peace** is made at a **sit-down**, either at the Estate's **guest house** or on neutral ground. In 1928 Cleveland was chosen as "neutral territory" for a meeting of bosses ([Colombo family](https://en.wikipedia.org/wiki/Colombo_crime_family)). Terms can include:
  - tribute
  - handing over fronts or territory
  - control of a special interest
  - the sanctioned removal of whoever caused the war
  - **When the AI sues for peace** (design values, §11.5). An AI Don asks for peace once he has lost two neighborhoods, or one and a key point (his special interest, his dock, his depot or a singleton), or once the war has cut his earnings by a quarter or his power by a tenth, whichever comes first. The faster you take what earns and protects him, the sooner he asks.
  - **What the war has cost.** Each side's panel keeps a running tally of what the war has cost it: wages, guns, ammunition, armor, cars and recruits, the income lost and what the other side has taken. The tally is the number that makes peace worth buying, and an AI Don weighs it against his motives (§5.5): vengeance, after a hit on his kin or on one of his capos or higher, keeps him fighting longer, and so does the interest at stake, such as a dock, a special interest or a singleton he means to keep.
  - **The price of peace.** The side suing prices what it has lost: every plot, building and neighborhood the other took, at what it would cost to buy and build (§10.5), plus a season of what it earns. Its first offer is that sum, paid upfront, for all of it back. A side that can't pay offers instead one of its neighborhoods the other hasn't taken, ceded for good, for the rest. The other side can accept, ask for more or fight on, and an AI accepts when the offer is worth more than another season of war would win it.
- **A war, start to finish.** A rival has agreed to a pact to stay out of your borough (below), and keeps buying in anyway. You take the breach to the Commission, which upholds your grievance, so you may answer it as you please, though it won't sanction a hit on the rival's Don unless the Dons already stand against him (§9.1). You declare war and retake your own neighborhoods first, raiding the rival's hideouts and fronts there (§9.1). Then you carry it into his borough with quick, quiet raids on paid precincts (§9.2), taking his property there neighborhood by neighborhood, each run by one of your capos (§10.4). Your men wear down and your spending climbs, on guns, armor, cars and recruits, while his crews hit your trucks. After you have taken a neighborhood or two, or sooner if you take his dock or his special interest, he asks for peace, and offers to buy back what you took, or a neighborhood if he can't pay (above).
- **Diplomacy.** Between wars, families deal through six actions, each shown with its price and the other side's likely answer. The AI families use the same ones (§11.5).

  | Action | What it does | The price or the risk |
  |---|---|---|
  | **A delegation** | Your consigliere or an underboss carries an offer, a warning or a request for a sit-down | Cheaper than going yourself, and worth less (§12.4) |
  | **A gift** | Raises your influence with one leader | Money. A gift to an underboss behind his Don's back is a tie the Don can find (§9.7) |
  | **A marker** | A favor done (a job, a loan, a hit, a vote) puts the receiver in your debt, to be called in for a favor of like size | A marker refused when called is a grievance, and one you refuse to honor costs you influence with every Don |
  | **A pact** | No raids or hits between the two families for a year and, if both agree, no buying plots or running business in each other's borough | Breaking it costs influence with every Don, and the wronged family can take the breach to the Commission |
  | **An alliance** | The two families become Allied (§5.2): you vote together, lend each other men and join each other's wars | Their enemies become yours |
  | **A marriage** | Joins two Dons' families at the chapel (§10.2): an alliance that fades slowly and is costly to break | Only between families already Friendly |

- **The Commission** is the five Dons, and a sixth once one is recognized (§3.9). It exists from September 1931 (§3.4).
  - **What it votes on:**
    - sanctions for hits on capos, underbosses and Dons, and compensation for soldiers killed (§9.1)
    - disputes over territory and theft, and grievances such as a broken pact, which frees the wronged family to retaliate (§9.1)
    - opening or closing the books (historically closed from 1957 to 1976; an optional setting)
    - punishments, such as forcing a Don out: in 1963 it forced Magliocco to retire after his plot against it was exposed ([Joseph Bonanno](https://en.wikipedia.org/wiki/Joseph_Bonanno))
    - recognizing a family's new Don, or a new family (§3.9)
  - **Votes:** one per Don, so a Don who holds two families has one voice (§9.7).
  - **The chair** calls the meetings and breaks ties. The Dons elect it at their regular meeting, or when it falls vacant, and only the Don with the most family respect can stand against its holder. At the start the Commission's founder, Luciano, holds it. Winning the chair wins the storyline (§3.12).
  - **Purpose:** to manage the shared federal heat (§8.1) and prevent wars, as its founding intended: "to avoid such feuds in the future" ([Castellammarese War](https://en.wikipedia.org/wiki/Castellammarese_War)).
  - **When it meets:** every five years while the city is quiet, as the real Commission agreed to meet "every five years or when they needed to discuss family problems" ([The Commission](https://en.wikipedia.org/wiki/The_Commission_%28American_Mafia%29)), and as often as it takes when it isn't. The chair calls a meeting unasked when citywide heat passes a threshold, when a hit on a capo or higher goes unanswered, when a war outlasts a season, or when a succession is contested (§5.7). Story events bring their own: the 1935 meeting that ordered Schultz to drop his plan to murder Dewey, and the 1957 meeting at Apalachin.
  - **How each Don votes.** An AI Don scores each motion by his relationship with the Don who brings it and the one it touches, and the influence each has with him (§5.2), his bloc (§2.2), what it costs or brings his own family, and the heat it lifts from all of them. Fear counts too, and it cuts both ways: a motion that helps a family holding about a third of the city's power draws votes against it from the Dons who would stand up to that family, and for it from those who would rather be on its side (§11.3). A marker called in buys one vote. The likely votes are shown as far as your intelligence reaches (§9.3).
  - **A war that outlasts a season** goes to the vote at the meeting it calls. The motion is against the side that started it without a grievance the Commission upheld or, in any other war where ground has changed hands, the side that has taken more. The other side votes for it, and so does each other Don, except one who is weak, under about an eighth of the city's power (§11.3), while that side holds about a third of it (above) and, unless that side started the war without a grievance, one of its bloc (§2.2) or Friendly with it. With three votes of five the Commission imposes peace (design values). A war without a grievance ends with each side giving back what it took, counts as the aggressor's loss, and makes the aggressor the coalition's target for five years (§11.3). Any other war, a coalition's among them, ends on the price of peace: the side that has lost more ground buys it all back, or cedes one of its neighborhoods for the rest.
  - **A case against a Don** is judged on the evidence the accuser brings (his intelligence on the accused, and framed evidence until it is exposed, §9.3), on the two Dons' family respect, and on the heat the accused brings on everyone. He has no vote on his own case, and a majority of the rest removes him (§9.7).
  - **Enforcing a sanction.** The wronged family carries it out, or the chair's family if no one else will: a hit, tribute or a Don's forced retirement. In 1979 Galante's own boss asked for a sanction, and the Commission "swiftly approved a contract on Galante" ([Carmine Galante](https://en.wikipedia.org/wiki/Carmine_Galante)). A family that defies a sanction loses its vote until it complies, and its Don becomes a target the others can sanction.

### 9.5 Street fights: counters and battles

The six roles are set out in §5.4. In a fight, three of them form a **counter triangle**:

- **Shooters beat Muscle** (firepower beats fists).
- **Muscle beats Wheelmen** (holding the block; roadblocks).
- **Wheelmen beat Shooters** (the drive-by strikes first).

Each counter gives +30%, and each role brings its own edge (§5.4). The non-combat roles fight at half strength. **Weapons** follow the arsenal (§7.10): the ground sets the range, each man's attack depends on his fit with his weapon and its fit to the range, and noise brings the police sooner. Armor and an armored car cut casualties. The counters stay fixed: new units and weapons are added as sideways options, never as upgrades that make the old ones obsolete.

**Resolving a battle:**

- It is fought in rounds, each settled by the odds formula (§6.3). Each side's power comes from its men's skill, rank and roles, the counters, its gear and its leader's command, counted as for a job (§6.3), and in a war its family's morale (§9.4). Seasoned men under a high-grade capo beat a greener crew of the same size.
- Each capo brings at most three cars, four men to a car (§5.4); a bigger battle takes several capos.
- Casualties split into killed, injured and arrested. **Arrests are spread across unit types in proportion to their numbers**, which stops one side from throwing cheap units at the police to protect its best ones; within a type, legal status decides who is held (§5.5).

### 9.6 Special-interest battles and compound defense

- **Special interests** are contested through ready strength (§7.6). A battle happens when both sides commit troops.
- **The compound's defenses:**
  - **Walls and gate:** a defense multiplier.
  - **Guard towers:** early warning and intelligence.
  - **The guard house:** protects the Don from assassination and coups.
  - **Barracks:** hold the garrison, at least one capo and his crew at all times (§5.4).
- **Sieges** happen only in all-out war. The compound itself is a game invention; its historical counterpart is going to the mattresses.

### 9.7 Satellites, takeovers and conquest

There are three ways to bend another family to your will, and they differ in what you end up holding:

| | What you hold | How | At the Commission | Best for |
|---|---|---|---|---|
| **A satellite** | Nothing you can see: the family keeps its Don, its ground and its seat, but follows your lead | Ties to its people, from associates to the Don himself (below) | Its Don votes with you while your hold on him lasts | The chair (§3.12) |
| **A takeover** | Its seat: you or your man become its Don | Winning over its underbosses and bringing a case against its Don (below) | With your man in the seat, a friendly vote; with you in it, the two families have one voice | Growth without a war |
| **A conquest** | Its ground, taken as your own | Buying it out neighborhood by neighborhood (§10.4), or war (§9.4) | One rival fewer, and the rest afraid | The last Don (§3.12) |

**A satellite.** You can reach a family at every level, and each tie counts for more the higher the man:

- **Associates and soldiers** sell you information and tip you off; turning a made man is espionage (§9.3).
- **Capos** share rackets with you, owe you money, or run fronts you supply.
- **Underbosses** are cultivated as in a takeover (below), but kept where they are.
- **The Don** owes you markers or money, or holds his seat because you put him there.

Your **hold** on the family is your influence with its people, weighted by rank, the Don's counting most. Strong enough, and the family becomes your satellite, Allied with yours (§5.2): its Don votes with you, trades at friendly prices, lends you men for your wars and warns you of plots. A satellite costs upkeep instead of a war, and it frightens nobody, which is why satellites, not conquests, win the chair.

- **What each leader wants** follows his traits (§5.5): an Ambitious man a seat for himself or his man, a Greedy one a cut, a Smart one protection from the law, a Steady one peace, a Hothead a rival's head, a Family man his family's safety. Espionage shows it (§9.3).
- **How a hold slips.** Your influence there fades each season unless you feed it with favors, cuts and markers, and faster when a rival courts the same family, when you lose a war or when your family respect falls below its own. Below a threshold the family is no longer Allied and its Don stops voting with you, and if he finds your ties to his men, he purges them and holds a grievance.
- **A new Don** resets it to your influence with him, so a Don you put in the seat holds better than one you courted.

**A takeover.** A Don can take a whole family without a war, by winning over its underbosses: the political road to growth, and the fast counterpart of buying in neighborhood by neighborhood (§10.4).

**An example.** You are Don of Brooklyn and take territory from Manhattan. Your influence with Manhattan's leaders falls, and with the underbosses of Queens, your ally and Manhattan's rival, it rises (§5.2). You then run espionage against Queens itself, to learn what each of its underbosses wants, and cultivate them (§9.3). Once two of them are Friendly, you bring a case against their Don to the Commission. With its sanction he goes, and the seat is open.

1. **Influence with each leader.** Your influence is tracked with each family's Don, underbosses and capos (§5.2). It moves with what you do to their family and to its rivals, and with what you do for them.
2. **Cultivation.** Espionage reveals each underboss's grievances and price, and favors, shared rackets and gifts raise your influence with him (§9.3).
3. **The case.** With at least **two** of a family's underbosses Friendly, you can bring a case against its Don at the Commission: a plot, a theft, an unsanctioned hit, or the heat he brings on everyone (§8.1). History or the AI can also hand you one. If the Commission sanctions his removal, it is not war.
4. **The seat.** The family's underbosses decide it by claim score (§5.7), and your friends vote your way:
   - With **two** friends, back one of them. He becomes a Friendly Don who owes you a marker.
   - With **three or four**, they can make you Don of their family too, and each friend raises the odds. You then hold two families. You run the second through an acting boss chosen from its underbosses (§5.7), who follows your standing orders and his own traits: an Ambitious one builds his own backing, a Greedy one skims, a Hothead picks fights with his neighbors. The two families have one voice at the Commission (§9.4). The other Dons count their power together when they weigh a coalition against you (§11.3).
5. **Promises.** Each underboss wants more than he has (above): a bigger neighborhood, a capo seat for his man, a cut. You can promise each of them more than you can give, even the same thing twice, and play them against each other. A broken promise is a grievance, and enough of them bring a coup against your man, or against you. Each promise is tracked like a marker you owe (§9.4): what, to whom and by when. Kept, it raises your influence with him; late, it is a grievance each season; and two men promised the same thing find out when one of them is paid.

**The risks.** If the Don learns of it, through his own espionage or a loose underboss, he strikes first. A case the Commission rejects is a grievance against you. And a Don who swallows a second family is the leader every coalition forms against (§11.3).

**A conquest.** Conquest takes a family's ground as your own, economically, by buying in and squeezing its neighborhoods one at a time (§10.4), or by war (§9.4). Its neighborhoods, singletons, special interest and import become yours, and the family ends or lives on as a remnant. Once the whole borough is yours, its four underboss seats open: the Don makes underbosses of the capos who ran its neighborhoods, or of whoever else he chooses, and its compound quarters crews of your own (§10.2, §10.4). The borough then runs as a family without a Don of its own: each of its four underbosses runs his neighborhood and keeps its balance (§6.5), kicking up to your Don, who keeps the balance across both boroughs. Its men who come over keep their respect and grades, and count in your family respect as your own men do (§7.1), while a war kills theirs. Every conquest frightens the Dons who remain, and fear splits them: most join a coalition against you, and some come to your side (§3.12). Conquest mostly leads to the last-Don ending rather than to the chair.

**Precedents.** In 1957 Genovese enlisted Anastasia's own underboss, Gambino, in Anastasia's murder, and Gambino took over the family ([Carlo Gambino](https://en.wikipedia.org/wiki/Carlo_Gambino); [Albert Anastasia](https://en.wikipedia.org/wiki/Albert_Anastasia)). In 1963 Colombo exposed his boss's plot against the Commission, which forced the boss to retire, and "as a reward for turning on his boss, Colombo was awarded the Profaci family" ([Joseph Colombo](https://en.wikipedia.org/wiki/Joseph_Colombo)).

## 10. Building

### 10.1 How building works

**Who builds what, by rank:**

| Rank | What you can build |
|---|---|
| Citizen | Nothing at first. Outside a family you can later buy plots and have your own home built (§10.2) |
| Associate | Nothing. The family houses you (§10.2) |
| Soldier | Buy a home or property for yourself. You can't build yet |
| Capo | Open, upgrade, re-purpose and staff **storefronts**, switching each between legal mode and front mode (§7.4). Run your crew's **social club** (below) |
| Underboss | **Construction in your own neighborhood**, through the borough's construction company: build and demolish fronts, housing and infrastructure. Farms, fisheries, markets and factories. Timber cutting and slum demolition for wood. Your compound mansion and barracks |
| Don | Everything the family owns, anywhere. **Plots in other boroughs:** apartments first, then a hideout, then businesses (§10.4), the peaceful route to growth. **City contracts** (slums, infrastructure, special interests). The Estate |

**What every project needs:**

1. **A plot** you own or lease. You can buy from the city, citizens or another family, take one in war, or win one with a city contract.
2. **Materials** by building class (table below).
3. **The construction company.** Each borough has one (§7.5), and every project in the borough is built by it.
   - Its crews are construction workers, recruited by associates. More crews build faster and take on more projects at once.
   - The family that holds it builds at cost. Anyone else building in the borough pays its price: independents, the city on its contracts, and rival families on plots they bought (§10.4), unless they bring their own company's crews from home, which work slower away from it. It bids on city contracts anywhere.
   - In New Jersey a neutral contractor builds for anyone.
   - Owning your borough's construction company is a major prize.
4. **A permit** from City Hall. Your influence with City Hall sets a **yearly permit allowance** (§8.2).
   - Building without a permit is cheaper and faster, but inspectors can issue stop-work orders and fines, and it adds heat.
   - Inspectors can be bribed.
5. **Labor and time.** Construction workers supply the labor, and union locals can strike, or be made to (§9.3). Build times shorten with more crews and lengthen in the war years, when steel goes to the war effort.

**Materials by building class:**

| Class | Build with | Upgrade with | Examples |
|---|---|---|---|
| Low density | Wood + cement | Steel (+ cement) to reach medium | Rowhouses, storefronts, social clubs |
| Medium density | Wood + cement | Steel (+ cement) | Walk-up apartments, larger stores, small hotels |
| High density | Steel + cement | Steel + cement | Apartment towers, office towers, department stores, big hotels, theaters |
| Neighborhood infrastructure | Cement (+ steel for pipes) | Cement, steel | Below |
| Compound tiers I–II | Wood + cement | Wood + cement | §10.2 |
| Compound tiers III–IV and the Estate | Steel + cement | Steel + cement | §10.2 |
| Compound tier V and new wings | Steel + wood | Steel + wood | §10.2 |
| Decoration | Wood | Wood | §10.2 |
| Production | Cement + steel (wood for farms and fisheries) | Steel | Farms, fisheries, markets, timber yards, steel, cement and car factories, licensed arms factories (§7.10), carting companies, liquor distributors (from 1934) and, from 1971, waste-to-energy plants (§7.11) |

**Neighborhood infrastructure** (underboss projects):

| Infrastructure | Effect |
|---|---|
| Streets and lighting | Land value rises; ambush and street-crime risk falls; required for medium density |
| Water and sewer | Health rises; required for high density |
| Carting depot | Raises your own garbage-collection capacity, which still stays below Staten Island's (§7.11) |
| Transit stop | More customers for storefronts and more population. On city lines, it comes only through a Don's city contract |

**Density, population and land value.** A plot's zoning sets its highest building class, and the city raises it with the era (design values): low density until 1946, medium from 1946 and high from 1958, except in Manhattan, whose plots allow high density from 1946. Each class also needs its infrastructure (below), and high density needs garbage service (§7.11).

- **Population** follows housing (§7.3).
- **Land value** starts from the neighborhood's land index (§7.14). It rises with infrastructure, special interests nearby and low heat, and falls with slums, uncollected garbage and violence.
- **Rent** is clean income. Postwar, real estate is also a major laundering channel (§7.8).

**Slums:**

- **Where they come from.** The game starts with them, the Hoovervilles of the 1930s ([Hooverville](https://en.wikipedia.org/wiki/Hooverville)), and they spread where heat, garbage and neglect build up. Highways can create them: one theory holds that Robert Moses's Cross Bronx Expressway, completed in 1963, "destroyed existing residential neighborhoods and created instant slums" ([The Bronx](https://en.wikipedia.org/wiki/The_Bronx); [Robert Moses](https://en.wikipedia.org/wiki/Robert_Moses)). The Bronx declined from the mid-to-late 1960s into the 1980s, with a wave of arson in the late 1970s.
- **What they offer.** Slum plots are cheap to buy, high in heat and low in rent.
- **Demolition** yields **wood** and an empty plot.
- **Clearing them** at scale is a Don's city contract.

**City contracts** (the Don):

- **Kinds of contract:**
  - **Slum clearance and public housing.** Postwar, Moses used federal urban-renewal money (Title I), which "provided federal funding for cities to acquire and clear 'blighted' land", as chairman of the Mayor's Slum Clearance Committee ([Robert Moses](https://en.wikipedia.org/wiki/Robert_Moses)). The game pays you in clean cash, wood and influence with City Hall. It costs you displaced citizens and street goodwill.
  - **Infrastructure:** bridges, tunnels, highways, water and transit. History fixes **when** each one opens (Appendix A); the contract decides **who profits** from building it. A highway contract can leave slums along its route.
  - **Special interests built over time:** the World's Fair, the airports and Fresh Kills. The winner gets the construction profit and has its men on site first, a head start in the ready-strength contest for control (§7.6).
  - **The Hudson ferry** (from 1946): a franchise to run the crossing rather than a building contract, open only to Manhattan and the sixth family (§8.5).
- **Bidding.** Sealed bids are scored on price, your influence with City Hall and the size of your construction company. The ferry franchise is the exception: the highest bid wins (§8.5).
- **Rigging.** Families can rig contracts through the Commission. The precedent: in the 1980s, concrete contracts "between $2 million and $15 million were reserved for a club of contractors called the 'Concrete Club', which were selected by The Commission" ([Mafia Commission Trial](https://en.wikipedia.org/wiki/Mafia_Commission_Trial)). The contractors paid the Commission a two-percent kickback, and the president of the concrete workers' union, who extorted them, held his post from 1977 to April 1985 (same source). In the game the club's take grows with the building it controls and ends then (§7.14). A rigged rotation pays well, but cartels tempt cheating (§11.3) and from 1970 they're RICO evidence.

**Family buildings in the neighborhoods** (outside the compound):

- **Social club** (one per capo): the crew's headquarters, where the capo holds court. A new capo takes over a vacant club if the family has one; otherwise his first job is to build his own. Each era has its own kind, and its look and cover change with the decade (§12.1). It is a bugging target once wiretaps arrive (1968). Precedent: Gotti's crew worked out of the Bergin Hunt and Fish Club in Queens, and he briefed his underboss at the Ravenite Social Club in Manhattan ([John Gotti](https://en.wikipedia.org/wiki/John_Gotti)).
- **Safehouses:** apartments converted for the family. They earn half their normal rent, with a few tenants kept on as cover, and they hide units when the family goes to the mattresses (§9.4). Laundering through one draws heat and attention, and a safehouse that is known is no longer safe.
- **Hideout** (one per neighborhood outside your territory): a converted apartment, needed before you can run businesses or protection there (§10.4). If the neighborhood becomes yours, the hideout becomes a safehouse.
- **Racket sites:** a numbers bank, grow houses, stills (to 1933) and **cutting labs**, which turn raw product, from your own imports or bought at a dock, into goods that can be sold. They are small, hidden and raidable, and they draw heat as product moves through them. Plots near slums, or on slums just cleared, are the cheapest for them, but heat builds faster there.
- **Dock** (one per borough, §7.5): the family's most exposed asset. Everyone knows where it is, rivals hijack there first, the waterfront wants it back if you take it (§7.2), and its piers draw dock heat, from 1953 the Waterfront Commission's. Guard it.
- **Central station** (one per borough, from 1937): the garage and dispatch office that consolidates your borough's medallions into one taxi service (§7.5).
- **The hotel** (one per borough, §7.5) is where the casino goes.

### 10.2 The compound and the Estate

**Access by rank:**

- Every family's compound exists from the first day, run by the AI at tier II.
- As a **capo**, you train and retrain your crew's pairs at your barracks (§5.4).
- As an **underboss**, you live in a compound mansion and command a barracks.
- As **Don**, you take the Estate.

**Compound tier.** The compound has five tiers, I to V, and each tier of the Don's mansion **opens new buildings** (the table below says which). Other buildings can be upgraded past the mansion's tier, but a tier spent on an old building is a tier not spent on the mansion, so taking early buildings to tier V before the mansion reaches III is rarely wise. Tiers I and II build with wood and cement, III and IV with steel and cement, and V with steel and wood. Before you're Don, the AI Don upgrades on the historical timeline (§10.3), and you can **contribute materials** for respect.

**The compound's neighborhood stays low density.** The family holds its zoning, so the Don's estate keeps its gardens and its quiet while the city grows up around it. Wood stays in demand here to the end: the top tier, new wings and decoration all take it (§7.13).

**Where you live as you rise:**

1. An apartment in Jersey City, or a boarding house after Ellis Island.
2. A house the family provides (associate): on the Staten Island route, a single-family home on the island.
3. A house you buy in your capo's neighborhood (soldier and capo). It doubles as a safe stash.
4. A compound mansion (underboss).
5. The Don's mansion (Don).

The family provides the associate's house and the mansions. You pay for the rest, rent as a citizen and your own house from soldier on, and hustle money can go toward them, up to your rank's ceiling (§5.9).

**Outside a family** (§3.7, §3.9) you skip the family's houses: you buy plots and have your own house built, then a mansion, and with enough money a compound of your own, with the same five tiers as any family's.

**The buildings:**

| Building | Opens at | Count | What it does | Who uses it | Upgrades add |
|---|---|---|---|---|---|
| **Estate: Don's mansion** | I | 1 | The Don's home and seat; sets the compound tier | Don | Compound tier; the Don's stash; prestige (the Don's respect) |
| **Estate: HQ** | I | 1 | Family meetings: appointments, kick-up floors, values, war councils | Don, with underbosses attending | More family operations running at once (wars, sabotage campaigns, city contracts) |
| **Estate: guest house** | III | 1 | Receives delegations; hosts sit-downs and Commission meetings. **Petitions:** citizens and officials ask the Don for favors, and each favor granted becomes a **marker** you can call in later. | Don | Better diplomacy odds; prestige; lower risk of a meeting gone bad |
| **Estate: guard house** | II | 1 | The Don's bodyguards; defense against assassination and coups; sweeps for bugs | Don | More guards (soldier slots); counter-intelligence; earlier coup warnings |
| **Mansions** | I | 4 | Home and office of each underboss | Underbosses | More construction projects at once; personal guard; stash |
| **Barracks** | I | 4 | Each quarters two capos and their crews, who train there: two **capo slots** (below). One crew is always the garrison, holding the compound (§5.4) | Capos train, underbosses command | Training speed; the highest skill training can reach; soldier slots; a training yard |
| **Guard towers** | II | 2 | Early warning; spotting spies and attackers around the compound | — | Range, warning time, a defense bonus; soldier slots |
| **Warehouse** | I | 1 | Stores resources and goods; a **protected floor** raids can't take (a lesson from the research) | Underbosses | Capacity; a bigger protected floor |
| **Walls and gate** | I | 1 set | A defense multiplier; the gate controls who comes in (deliveries, delegations) | — | Defense; siege resistance |
| **Library** | II | 1 | Research: bookkeeping (laundering capacity), law (trial odds), engineering (construction speed), tradecraft (spy and wiretap resistance), logistics (trade and travel) | Underbosses, Don | More topics; faster research |
| **Armory** | II | 1 | Stores and issues guns and ammunition; reorders automatically from Port Newark (§7.10) | Underbosses, Don | Capacity; reorder thresholds; maintenance |
| **Workshop** | III | 1 | Makes **armor from steel**, armors the Don's limousine and repairs guns; restores antique cars, and old guns, for show or sale (§5.9, §7.10). From Act IV, assembles guns from factory-made parts | Underbosses | Better armor; more output |
| **Garage** | I | 1 | Family cars for getaways, drive-bys and crew transport; armored cars for the Don; holds stolen cars before the chop shop | Capos and up | Fleet size; car quality; armored cars |
| **Counting room** | II | 1 | Counts kick-ups, catches skimming (§7.9), holds dirty cash and queues it for laundering | Underbosses, Don | Better skim detection; larger safe |
| **Kitchen and mess** | I | 1 | Feeds every made man and hired soldier the family quarters, a tenth of a load of food a week each (§7.2); family dinners as loyalty events (§5.11) | — | In a war, morale from level 2 (§9.4) |
| **Infirmary** | III | 1 | First aid that stabilizes the injured before the hospital; fewer deaths in fights at the compound. A hospital the family owns does this and more across its borough (§8.3) | — | Survival odds |
| **Chapel** | III | 1 | Weddings, christenings and funerals, the family's own occasions (§5.11). **Marriage alliances** between families, as when Profaci's niece Rosalie married Salvatore Bonanno, son of the Bonanno boss ([Joe Profaci](https://en.wikipedia.org/wiki/Joe_Profaci)) | Don | Bigger events |
| **Comms room** | II | 1 | Switchboard, then radio, enabling remote orders (§12.4). From 1968, couriers, pay phones and codes cut wiretap risk | Capos and up | Range; security |
| **New wings** | IV | — | Join neighboring plots to the compound: room for more buildings, more barracks among them, each with two more capo slots | Don | More plots |
| **Decoration** | V | — | Gardens, paneling and art, in fine wood: prestige (the Don's respect, §7.1) and, in a war, morale (§9.4) | Don | Grander rooms |

**A capo stationed at a building** (§5.4) makes it work better (design values): at a **barracks** his crew trains a quarter faster and two points higher than the barracks' level allows; at the **guard towers** attackers are spotted a day sooner and the compound defends at a tenth more; at the **warehouse** a raid on it meets his whole crew; and at the **counting room** skimming is caught twice as often (§7.9). The garrison counts as stationed at its barracks, so the crew that holds the compound is also its best trained.

**Slots.** The compound has room for so many crews and so many guards, and a family can keep no more of either than it has room for. Building and upgrading make more (design values):

- **Capo slots,** two to each barracks, each for a capo and his crew (§5.4). The four barracks give eight, room for the six crews a family starts with and two more, and each barracks the new wings make room for gives two more.
- **Soldier slots,** the compound's standing posts at the guard house, the towers and the barracks, for soldiers on guard duty there (§6.2). They are not the six slots inside a crew, which are its pairs (§5.4). There are twelve at the start, the 12 men on standing guard every family pays for (§7.14), and each level the guard house, a tower or a barracks gains adds four (§10.6). The family mans as many as it chooses, each at a guard's pay, and every man on them fights if the compound is attacked (§9.6).
- **The garrison.** At least one capo and his crew hold the compound at all times, besides its guards (§5.4).
- **A conquered compound.** A borough taken whole brings its compound (§9.7): its barracks add their capo slots to yours, and one of your capos holds it as its garrison.

### 10.3 What to build, when, and why

The forces in each act decide what pays to build. §11.6 breaks this down by family.

| Act and your likely rank | Introduce | Upgrade | Why now |
|---|---|---|---|
| **I. Last Call** (1931–33): Citizen to Soldier | Your apartment and stash. On the family side: speakeasies, chop shops, numbers drops (flower shops, bars, barbershops), stills, rum-row landings at the dock, and a gun shop | The garage and warehouse (bootleg trucks and stock) | Prohibition makes alcohol logistics the money engine. Depression property is cheap, so buy plots now. Gun shops still sell Thompsons, until June 1934, so arm up. Heat is mostly local |
| **II. The Reformers** (1934–38): Soldier, then Capo | Your social club; licensed bars; laundromat and diner fronts; law research in the library; a cutting lab as French Connection heroin arrives; the central station once medallions arrive (1937) | The armory's capacity, since automatic weapons now come only through Port Newark; storefronts to medium; nightlife licences | Repeal turns alcohol legal, so bars go legal or become numbers spots. The 1934 gun act makes the dock owner and stockpiles matter. La Guardia and Dewey make trials and bribes dearer, so lawyers pay. Medallions make the taxi service a scarce prize, and the central station turns them into one service. Work on LaGuardia starts in 1937, so Queens' lobbying pays (§7.6). Gun shops keep records from 1938, so off-the-books sales get riskier |
| **III. World of Tomorrow** (1939–45): Underboss | Your mansion and barracks; farms, fisheries and markets; steel and cement factories; more construction crews; a carting depot; armor from the workshop | Butcher shops; chop shops; the garage; walls and guard towers; compound tier III | Rationing pays a premium on food, meat and cars, and no new civilian cars are sold from 1942. LaGuardia (December 1939) and the World's Fair create contested sites, so ready troops (barracks) matter. Steel goes to the war, so your own supply is worth more. Murder, Inc.'s exposure (1940–41) dries up hired soldiers, so you train your own |
| **IV. The Boom** (1946–57): Underboss, then Don | The Estate; apartments and hideouts in other boroughs (§10.4); high-density housing and offices; the car factory; the licensed arms factory (§7.10); the counting room; hospital funding; a stake in the bank; more construction crews; carting contracts at Fresh Kills (1948) | The guard house; compound tier IV (steel) | Becoming Don opens expansion beyond your borough. The postwar construction boom drives cement and steel. Fresh Kills makes garbage capacity decisive. The Kefauver hearings (1950–51) reward clean books. Coups (1951, 1957) threaten Dons. Recruiting moves to the airport (1954). Containers (1956) raise Port Newark's value |
| **V. The Commission** (1958–70): Don | Couriers and codes in the comms room; urban-renewal and highway contracts; Wall Street holdings; a holding company for legal businesses; housing on Staten Island after the Verrazzano Bridge (1964) | The guest house (Commission diplomacy); the library (bookkeeping and law); the guard house | The FBI is in (1957), Valachi talks (1963), wiretaps arrive (1968), and RICO and the Bank Secrecy Act follow (1970). With the closed-books setting on, no one is made until 1976, so hired soldiers must fill the crews (§5.6). The lottery (1967) squeezes numbers. Staten Island gains its first road link to the rest of the city. The Gun Control Act (1968) tightens out-of-state gun buying |
| **VI. Empire** (1971 on): Don, then heir | White-market flagships: Broadway theaters, office towers, hotels | Everything legal; compound tier V, new wings and decoration | Off-track betting (1971) squeezes bookmaking. Casinos come to Atlantic City (1976 vote, 1978 opening), the ground of its expansion (§3.12). Laundering becomes a crime (1986). Carting reform (1996) ends garbage's black-market value. The white market dominates |

### 10.4 Expanding into another family's borough

Taking a neighborhood from another family is a three-stage operation: **the ground** (buying plots), **a foothold** (housing, then a hideout) and **business and the street** (commercial buildings and fronts, and leaning on the locals). The Don buys the ground, and one of his capos runs the rest from the hideout, his headquarters there. Each stage opens the next, and what the operation earns opens the overthrow. It is how a family sets itself up to grow across a borough: hard and slow, but over a long time it pays well, since each neighborhood taken earns for the family from then on and opens the way to the next (§7.1). Raiding outside your own ground is the Don's call and counts as war (§9.1), so until he chooses to fight, the operation runs on money and pressure.

**Stage one, the ground.**

1. **Buy plots (Don only).** Once you're Don you can buy plots in other boroughs, from the city (never its own property, §2.4), from citizens, or from the family that holds the neighborhood, which can refuse to sell. Land comes up in two ways (design values):
   - **The city's releases.** The city releases a housing plot in every neighborhood in mid-1931, 1946, 1958 and 1971. The family that holds the neighborhood has six months to buy it before anyone else can.
   - **Citizens' plots.** Each quarter a citizen puts a plot up for sale in each neighborhood with a 2% chance, doubled where the holding family is falling and doubled again where the precinct's heat is 35 or more: people sell out of trouble. A family is **falling** when its share of the city's power over the last six months is about 4% or more below its average since 1931. The offer stands for six months, and the holder gets no first word. Outside Manhattan citizens own houses, so their plots carry rowhouses and cost three tenths of a city plot; in Manhattan they own buildings, so their plots keep the neighborhood's zoning, towers from 1946, at a city plot's full price.
   - **One door per rival.** A family can buy a citizen's plot only in a neighborhood where it holds no plot yet.
   - **A falling holder can't outbid.** The holder can buy a citizen's plot in its own neighborhood only to keep a rival out, where the site is busy (§7.4) or a rival already has a plot or a hideout there, and only while it isn't falling.

**Stage two, a foothold.**

2. **Build apartments first.** At first, housing is the only thing you can build in another family's territory. It gives you a legal foothold, rent as clean income, and tenants who become customers and recruits.
3. **Turn one apartment into a hideout.** One per neighborhood. It is the headquarters there of the capo the Don sends to run the operation: it quarters him, a few of his men and a stash, and everything that follows runs from it. It is hidden, not secret: the local family's spies, taxi drivers and precinct contacts can find it, an AI holder about 30% of the time each quarter (design values). Once found, its capos can raid it like any rival front in their territory (§9.1), and a hideout raided can't be reopened for two years.

**Stage three, business and the street.**

4. **Build and run commercial businesses, and lean on the locals.** Only with a hideout can you build or buy commercial businesses outside your territory, run them as legal businesses or fronts (§7.4), and lean on the locals: put the neighborhood's independent shops on protection, winning its payers from the holding family one by one (§7.4, §9.1). You are competing with the family that holds it, and every payer who switches comes out of its pocket, so expect its capo to raid your hideout once he finds it. Lose the hideout and your businesses stand idle; a year idle, and they are sold.

**The overthrow.**

5. **Overthrow the underboss.** Once your operation there, its businesses and its protection together, earns more than half what the holding family takes from the neighborhood over 13 weeks, or you own more commercial businesses there than it does, you can start working to overthrow its underboss (design values). The count covers storefronts and other commercial buildings, not housing, hideouts or racket sites.

   There are three routes, and the more peaceful the conquest, the more respect it earns the Don (§7.1). Each draws on systems you already use, so the choice follows what you are strong in:

   | Route | How it works | It draws on | Best when | Respect | Heat and risk |
   |---|---|---|---|---|---|
   | **Sit-down** | Take your lead to the holding family's Don, or to the Commission, and negotiate a handover for tribute, a trade of territory or a favor. Needs a Neutral relationship or better | Influence with its leaders (§5.2), markers, and votes at the Commission (§9.4) | The holding Don owes you, needs peace, or is your satellite (§9.7) | Most | Least |
   | **Squeeze** | Undercut his protection, win over his precinct with bribes, lure away his associates and sabotage his fronts. If his neighborhood earns less than your operation there for 13 weeks, he loses face and his own Don pulls him out | Storefronts and protection (§7.4), precinct bribes (§8.2) and sabotage (§9.3), judged by the same 13-week earnings that decide promotions (§5.3) | You have money and he is short of it, or busy in a war elsewhere | Medium | Medium; expect raids on your hideout |
   | **Force** | Remove him by force. He's an underboss, so without a Commission sanction this risks war (§9.1) | Raids, hits and ready strength (§9.1, §9.5) | His family is weak on the street or already at war | Least | Most, including federal attention |

6. **Holding it.** The neighborhood joins your family, and a capo controls it from a social club there, his crew's headquarters (§5.4, §10.5): the one who ran the operation, or another the Don sends. Until the whole borough is yours he runs it as acting underboss (§11.4), and his crew needs one of your capo slots (§10.2). Once the family holds every neighborhood in the borough, its four underboss seats open (§2.4): the Don makes underbosses of the capos who took them, or of whoever else he chooses, the men who came over included, and one of his capos holds its compound as the garrison (§9.7). Unless the handover was agreed, the old family holds a grievance and can try to win the neighborhood back the same way.

**The AI plays by the same rules.** Rival Dons buy into your borough this way. That is how rival fronts end up inside your territory, and why, as an underboss, you defend your neighborhood's business lead long before you're Don.

Growing neighborhood by neighborhood is the slow road to conquest. The fast roads are to take the whole family through its underbosses, or to make it a satellite without taking anything (§9.7).

### 10.5 Level-1 buildings

Every building of the first version at level 1, in 1931 dollars (§7.14). A building's **price** is its plot (bought apart for housing, below), its materials at the cost of making them yourself (§7.2), the construction company's labor at half the materials' cost, and its fittings, so every build draws on the resource markets and moves their prices. Prices rise over the decades: a storefront's with prosperity to the 0.8 power, a quarter of it also scaled by its borough's and neighborhood's land levels (§7.14), and housing's as below (design values). **Weeks** is the build time with one crew (§10.1).

**Storefronts** (§7.4), in a neighborhood of 100 citizens of the usual mix, sharing its type's trade with its usual independents (§7.4). Wages and rent move with the shop's trade. The front take is what front mode adds when the family holds the neighborhood's usual outlets for each racket, and the Launders column is the shop's weekly laundering capacity in legal mode; a front launders 70% of it.

| Storefront | Price | Weeks | Trade a week | Input | Wages and rent | Legal profit | Front take | Launders | Pays back |
|---|---|---|---|---|---|---|---|---|---|
| Restaurant | $2,850 | 6 | $294 | food 30% | 52% | $52 | $36 | $235 | 55 weeks (32 in front mode) |
| Jewelry store | $4,150 | 6 | $178 | jewelry 45% | 16% | $69 | $50 | $213 | 60 weeks (35 in front mode) |
| Butcher shop | $1,900 | 4 | $250 | food 45% | 40% | $38 | $94 | $150 | 51 weeks (14 in front mode) |
| Grocery | $1,800 | 4 | $224 | food 50% | 34% | $36 | $54 | $134 | 50 weeks (20 in front mode) |
| Flower shop | $1,300 | 3 | $94 | food 35% | 37% | $26 | $29 | $38 | 49 weeks (23 in front mode) |
| Barbershop | $1,300 | 3 | $88 | — | 68% | $28 | $87 | $35 | 46 weeks (11 in front mode) |
| Bar | $2,000 | 4 | $200 | alcohol 40% | 38% | $44 | $109 | $120 | 45 weeks (13 in front mode) |
| Nightlife | $5,150 | 8 | $333 | alcohol 30% | 42% | $93 | $111 | $267 | 55 weeks (25 in front mode) |
| Gun shop | $2,700 | 4 | $122 | guns 50% | 13% | $45 | — | $73 | 60 weeks |
| Chop shop | $2,450 | 4 | $167 | cars 35% | 35% | $49 | — | $100 | 50 weeks |
| Furniture store | $4,200 | 6 | $278 | wood 35% | 40% | $70 | $50 | $222 | 60 weeks (35 in front mode) |
| Laundromat | $1,150 | 3 | $83 | — | 70% | $25 | — | $21 | 45 weeks |
| Pizza shop | $1,150 | 3 | $77 | food 35% | 31% | $26 | — | $19 | 44 weeks |
| Diner | $1,150 | 3 | $88 | food 35% | 36% | $26 | — | $22 | 45 weeks |
| Candy store | $950 | 2 | $58 | food 30% | 33% | $21 | $58 | $14 | 44 weeks (12 in front mode) |
| Bakery | $1,150 | 3 | $100 | food 40% | 37% | $23 | — | $25 | 50 weeks |

**Family buildings** (§10.1):

| Building | Price | Weeks | Upkeep a week | What it does |
|---|---|---|---|---|
| Social club | $2,350 | 5 | $40 | The crew's headquarters, from which its capo controls the neighborhood (§5.4); with a club for every capo, the family's men cover a third more citizens (§7.3) |
| Safehouse | $1,800 | 4 | $10 | Hides 4 units; half the normal rent (about $15 a week) |
| Hideout | $1,900 | 4 | $15 | A capo's headquarters outside your territory: quarters him, a few of his men and a stash (§10.4) |
| Numbers bank | $1,750 | 3 | $60 | Runs the numbers of its neighborhood and the next: the bank's 15% |
| Grow house | $1,400 | 3 | $30 | 4 bales of weed a week at about $30 each to make |
| Still (to 1933) | $1,400 | 2 | $25 | 30 cases a week at about $6 each to make |
| Cutting lab | $2,450 | 4 | $80 | Cuts 4 parcels of raw cocaine or heroin a week into street goods |
| Central station (from 1937) | $5,150 | 8 | $150 | Consolidates the borough's medallions into one taxi service: fares +50% |

**Production** (§10.1). A plant runs while the market price covers its cost and stands idle otherwise, at 30% of its upkeep; a year idle, and it is sold for a quarter of its price. A waste-to-energy plant also sells $30 of power for each load it burns (§7.11).

| Building | Price | Weeks | Upkeep a week | Makes a week | Cost of a load or unit |
|---|---|---|---|---|---|
| Farm | $5,000 | 8 | $260 | 5 loads of food | $52 |
| Fishery | $5,650 | 8 | $230 | 4.5 loads of food | $51 |
| Timber yard | $3,850 | 6 | $330 | 4 loads of wood | $82 |
| Steel factory | $18,750 | 26 | $1,050 | 7 loads of steel | $150 |
| Cement factory | $12,000 | 20 | $500 | 10 loads of cement | $50 |
| Car factory | $24,000 | 30 | $900 | 4 cars | $375 |
| Licensed arms factory (Act IV) | $16,100 | 24 | $500 | 40 guns | $20 |
| Carting company | $4,650 | 6 | $250 | 20 loads of garbage hauled | $12 |
| Liquor distributor (from 1934) | $6,650 | 8 | $300 | 80 cases of liquor | $4 |
| Waste-to-energy plant (from 1971) | $248,750 | 104 | $4,000 | 120 loads of garbage burned | $33 |

**Housing and infrastructure** (§7.3, §10.1). Rent is clean income, and a family can launder up to 1.5 times a week's rent through its housing (§7.8). Plots limit how much a family can build (§10.4), and a housing plot is bought apart from its building (§7.14). The prices below are the buildings alone, and rise with the square root of prosperity. Rent is for a land index of 1 and follows the square root of the index, and upkeep rises with the square root of prosperity (design values).

| Building | Price | Weeks | Upkeep a week | Rent or effect |
|---|---|---|---|---|
| Rowhouses (low density) | $5,700 | 12 | $40 | $110 a week from 2 households |
| Walk-up apartments (medium) | $11,400 | 20 | $90 | $240 a week from 4 households |
| Apartment tower (high) | $35,250 | 52 | $300 | $760 a week from 10 households |
| Slum (as found) | $300 with its plot | 0 | $10 | $40 a week from 2 households |
| Streets and lighting | $5,350 | 12 | $60 | Land value +15%; required for medium density |
| Water and sewer | $11,000 | 20 | $80 | Health up; required for high density |
| Carting depot | $3,750 | 8 | $120 | +30 loads a week of your own garbage collection |

**Borough singletons** (§7.5), at a borough of average trade:

| Singleton | Price where bought | Net a week | Launders a week | Uses |
|---|---|---|---|---|
| Dock | Held at the start, or taken | $900 | — | cash for shipments; longshoremen |
| Construction company | Held at the start, or taken | — | — | steel, cement, wood; construction workers |
| Union local | Held at the start, or taken | $650 | — | members |
| Trucking company | Held at the start, or taken | $400 | $300 | trucks (cars) |
| Hotel | Held at the start, or taken | $500 | $600 | food |
| Casino (hotel upgrade) | $12,000 | $1,400 | $1,500 | gamblers; security |
| Wholesale market | Held at the start, or taken | $550 | $400 | food |
| Car dealership | $9,000 | $450 | $1,200 | cars |
| Taxi service | $6,000 | $350 | $500 | cars |
| Hospital | $60,000 | $600 | $900 | food; doctors and nurses |
| Bank | Held at the start, or taken | $500 | $2,500 | steel |
| Newspaper | $25,000 | $200 | $300 | wood (paper) |
| University | Held at the start, or taken | — | — | cement, steel |

**The compound** (§10.2). Raising the Don's mansion to each tier costs the price below. Each building the tier opens costs a share of it at level 1: a fifth for the guard towers and the kitchen and mess, a quarter for the garage and the comms room, 30% for the warehouse, walls and gate, library, armory, counting room and chapel, 35% for the workshop and the infirmary, 40% for the barracks and the guard house, half for the HQ and each underboss's mansion, and three fifths for the guest house. New wings are priced by their plots, and decoration by its wood.

| Tier | Materials | Price | Weeks |
|---|---|---|---|
| I | 40 wood, 30 cement | $11,650 | 12 |
| II | 60 wood, 45 cement | $19,500 | 16 |
| III | 40 steel, 60 cement | $28,500 | 26 |
| IV | 70 steel, 90 cement | $52,500 | 39 |
| V | 80 steel, 120 wood | $94,200 | 52 |

### 10.6 Upgrades

Every building has five levels, and the Don's mansion has the compound's five tiers (§10.2). A building starts at level 1 (§10.5), and each level above it costs cash and materials and takes a build (§10.1). So the city's buildings grow over the decades, as the garbage system's capacity does (§7.11), and every step is a sink. A level opens only when history and the family are both ready (design values):

- **History.** Level 2 opens in Act II, level 3 in Act III, level 4 in Act IV and level 5 in Act V, unless history gives a building dates of its own, as medicine does the hospital's (below). The mansion's tiers follow the compound's own rules (§10.2, §10.3).
- **The family.** Whoever upgrades must hold the rank that builds the building (§10.1). Outside the compound, a family's building can rise no more than one level above its compound's tier, so the Don's estate leads the family's buildings; inside it, buildings can pass the mansion's tier (§10.2). A building a citizen or a faction owns rises when its owner can pay for it, as the hospitals do (§8.3).
- **The price.** Level 2 costs half the building's price, and each level above costs half again the one before, so reaching level 5 costs about four times the price in all, paid in the materials its class upgrades with (§10.1). The mansion's tiers have their own prices (§10.5). The top levels are among a rich family's largest sinks (§7.1), and they keep the resource markets busy to the end.
- **What a level gives.** A storefront's level is part of its quality, and so of its share of trade (§7.4). Any other building gains a fifth of its level-1 output or capacity at each level, and the compound's buildings gain what their table lists (§10.2).
- **Levels and density.** A level improves a building within its density class. Housing grows by density instead, as zoning allows (§10.1), and a storefront rebuilt as a larger store keeps its level.

**The hospital's levels** follow the history of medicine:

| Level | Opens | What it adds |
|---|---|---|
| 1 | 1931 | Wards and an operating room |
| 2 | 1937, when Fantus at Cook County Hospital in Chicago "established one of the first hospital blood banks in the United States" ([Blood bank](https://en.wikipedia.org/wiki/Blood_bank)) | A blood bank: fewer of the wounded die |
| 3 | 1942, when on 14 March "the first patient was treated for streptococcal sepsis with US-made penicillin" ([Penicillin](https://en.wikipedia.org/wiki/Penicillin)) | Penicillin: fewer die of infection, and the wounded mend faster |
| 4 | 1962, when Bellevue "established the first intensive care unit in a New York City public hospital" ([Bellevue Hospital](https://en.wikipedia.org/wiki/Bellevue_Hospital)) | An intensive care unit: the gravely wounded live |
| 5 | 1966, when Cook County Hospital opened the first civilian shock trauma unit on 16 March ([Trauma center](https://en.wikipedia.org/wiki/Trauma_center)) | A shock trauma unit: the most survive, and soonest back on their feet |

Each level raises the survival odds and recovery speed of the men a hospital treats, and the price its owner asks (§8.3). The first version builds everything at level 1 (§14).

## 11. Strategy and AI

This section sets out the game theory between the families and their resources. §10.3 turns it into the build timeline, and §11.6 into a build order for each family.

### 11.1 Who holds what

**Endowments:**

| Family | Resource it imports | Cash cow it imports | Must get from others | Special interest | Bargaining position |
|---|---|---|---|---|---|
| **Manhattan** | Steel | Cocaine | Food, wood, cement, landfill space | Wall Street | Rich and political. Strongest late, when high density and clean money dominate |
| **Bronx** | Wood | Gamblers (4 in 10 citizens) | Food, steel, cement, landfill space | Bronx Zoo | Kingmaker early. Wood is the scarcest resource (§7.13), and every early building and compound tier uses it |
| **Queens** | Cement | Heroin | Food, wood, steel, landfill space | The airport (from December 1939) | Everyone's supplier. Cement goes into nearly everything, so Queens' leverage grows with the city |
| **Brooklyn** | Food | Weed (sold wholesale; no dealing at home) | Wood, steel, cement, landfill space | Atlantic Avenue | The city's kitchen. Demand is steady and peaks under wartime rationing |
| **Staten Island** | None (garbage and landfill capacity instead) | Nightworkers (3 in 10 citizens) | All four building resources | The Ferry | Weak early: must trade for everything. Once Fresh Kills opens (1948), it holds every borough's growth hostage |
| **New Jersey** (neutral) | Citizens and soldiers (recruits and hired soldiers) | — | — | Port Newark, the only bulk gun channel | Everyone depends on it, and nobody may hold it until a sixth family is founded there (§3.9) or, from 1978, the Atlantic City family moves on it (§3.12) |

These are the historical imports. If the Ellis Island settings deal them out differently (§3.2), every family's needs and bargaining position change with them.

**Every family needs something from every other,** and the historical blocs can't escape that:

- The **Luciano bloc** (Manhattan and the Bronx, with Staten Island's underboss faction) has steel and wood but no cement or food.
- The **Castellammarese pair** (Queens and Brooklyn) has cement and food but no steel or wood.

Rivals must therefore trade across bloc lines. That interdependence is the main brake on all-out war, and the reason a war's first move is usually an embargo. Staten Island is the **swing family**: courted by both blocs, and from 1948 holding the landfill both need.

**Rivalries over cash cows:**

- **Drugs:** Manhattan's cocaine against Queens' heroin. Any family can land its own at a dock, so the two import holders compete on price. Precedent: Galante was killed in 1979 after "challenging the Gambino family for control of New York's drug trade" ([Bonanno family](https://en.wikipedia.org/wiki/Bonanno_crime_family)).
- **Numbers:** the Bronx against upper Manhattan (Harlem, with Schultz and St. Clair, §2.3).
- **Nightlife:** Staten Island's nightworkers against Manhattan's clubs, until Manhattan's value takes it out of nightwork in 1936.
- **Weed:** Brooklyn is the wholesaler. Its no-dealing value leaves its own streets open to rivals.

**Demand for each resource over time.** These are design curves anchored on dated events; §4.3 covers the legal history of each market.

| Resource (holder) | 1931–33 | 1934–41 | 1942–45 | 1946–57 | 1958–70 | 1971 on | Why |
|---|---|---|---|---|---|---|---|
| **Wood** (Bronx) | **Peak** | High | Medium | Falling | Low, steady for compounds | Low, steady for compounds | Early building is low density and the compound starts in wood. Towers use steel, and slum clearance adds wood supply later. Compounds keep a steady demand to the end (§7.13) |
| **Cement** (Queens) | Medium | High | Medium | **Peak** | High | High | Bridges, tunnels, the Fair and LaGuardia in the 1930s, then the postwar boom, Idlewild, highways and urban renewal |
| **Steel** (Manhattan) | High | Medium | **War price spike** | High | High | High | 1930s towers, war demand, then high density, cars and gun parts |
| **Food** (Brooklyn) | Medium | Medium | **Peak** (rationing) | High | High | High | Follows population, with a wartime premium |
| **Landfill space** (Staten Island) | Low | Rising (ocean dumping ends) | Medium | **Peak** (Fresh Kills, 1948) | Peak | Falls after carting reform (1996) | Follows population and density (§7.11) |
| **Guns** (gun shops, Port Newark) | High: Thompsons at the gun shop until June 1934 | Automatic weapons only through Port Newark | Low | Spikes with succession fights (1951, 1957) | Spikes (Gallo war, Banana War) | Medium | Wars drive demand; the dock owner sets the bulk price (§7.10) |
| **Recruits** (bus station, Ellis Island on its start, then the airport) | High (Depression) | Medium | Low (the draft) | Medium | Medium (no making 1957–76 under the closed-books setting) | High (new arrivals after 1965) | Labor market, war and immigration law |

### 11.2 How leverage moves, act by act

| Act | Scarcest thing | Who holds the cards | Who is squeezed | What the AI tends to do | Your opening |
|---|---|---|---|---|---|
| **I** (1931–33) | Liquor routes; wood | Bronx (wood, numbers); whoever controls liquor landings and trucks | Staten Island, until Fresh Kills (1948): no building resource, ferries only to the city, and no liquor runs after Repeal | The Bronx prices wood high. The Luciano bloc trades within itself. Staten Island pays with nightlife and car money | Learn trade. Run cars and liquor over the Jersey bridges |
| **II** (1934–38) | Automatic weapons (Port Newark only); licences under La Guardia; taxi medallions (1937) | Whoever has the dock owner's favor; whoever has City Hall | Manhattan: slot machines dumped (1934), Don convicted (1936). Bronx numbers while Schultz lives (to 1935) | An arms race after the 1934 gun act. Manhattan's leadership crisis invites a challenger (§3.6), and rivals buy into its neighborhoods as citizens sell (§10.4) | Stockpile guns; hire lawyers; move bars to legal mode |
| **III** (1939–45) | Food, cars, steel | Brooklyn (food); chop-shop owners (no new cars); Queens (the Fair, then LaGuardia) | Manhattan, whose steel import goes four fifths to the war (§7.14); Staten Island; everyone short of cars | Brooklyn and Queens prosper together. Families on the docks cooperate with the Navy for relief from waterfront heat | Farms and butcher shops; chop shops; barracks to hold the airport |
| **IV** (1946–57) | Cement, steel, landfill space | Queens, Manhattan, and Staten Island from 1948 | The Bronx (wood matters less); the waterfront, under the Waterfront Commission (1953); Brooklyn's piers after containers (1956, design) | Staten Island raises dumping prices, and the others weigh capturing it. Succession fights and coups | The Fresh Kills contract; more construction crews; clean books before Kefauver |
| **V** (1958–70) | Secrecy; heroin channels; new made men (if the books are closed) | Queens (heroin peak, airport); Staten Island (landfill); Manhattan (Wall Street, the Commission) | The Bronx (lottery 1967, decline); Brooklyn (the Gallo revolt); whoever holds the Ferry after 1964 | Coalitions form against aggressive Dons (the Banana War). Drug-trade disputes | Commission votes; insulate the Don; move into legal holdings |
| **VI** (1971 on) | Clean money; legitimacy | Manhattan (towers, the white market; cocaine in the 1980s); Queens (air cargo) | Staten Island after 1996; Bronx gambling (off-track betting 1971, Atlantic City 1978) | The Atlantic City family moves north into New Jersey from 1978, and families invest in Atlantic City's casinos once it allows them or is beaten, played in its expansion (§3.12) | The white market; the chair, before age catches up with you (§3.12) |

This is the rotation of golden ages in §4.3: no family's strength lasts the whole game.

### 11.3 The strategic situations, and the rule that handles each

| # | Situation | Where it appears | The pull | Design rule | Historical echo |
|---|---|---|---|---|---|
| 1 | **Comparative advantage** | Every family imports one building resource and needs three | Specializing and trading beats making everything yourself | An import costs about **60%** of local production (to tune). Any family can still make its own at full cost, with the men to run and guard it (§7.2) | Profaci's olive-oil imports |
| 2 | **Hold-up, and make-or-buy** | Landfill after you build high; wood early; guns | A supplier squeezes buyers who have already invested | Contracts over several weeks (§7.7); stockpiles; your own small carting and production as a fallback. The AI builds its own supply when (chance of a cut-off × cost of a shortage) exceeds the extra cost of making it, its men and guards included. **Capture** is the last resort: your incentive to take Staten Island | The city's 1996 move against the carting cartel |
| 3 | **The commons: federal heat** | Violence anywhere raises the shared citywide federal level | Each family gains from its own violence but shares the cost | Citywide and per-family federal heat, and the Commission's sanctions (§8.1, §9.4) | The Commission was founded "to avoid such feuds"; Schultz was killed (1935) to stop his plan to kill Dewey |
| 4 | **Security dilemma** | Troops near a special interest defend it but look like an attack force | Arms races | Ready strength is visible within range. Guard towers and spies reveal intent. A sit-down can cap the troops near a site | The 1930–31 war's spiral of hits |
| 5 | **Principal and agent** | Kick-ups | Every subordinate knows his true take; his boss doesn't. Skimming pays | The counting room and spies catch skimming; the Don's floor trades income against loyalty (§7.9) | Profaci's tithe and the Gallo revolt |
| 6 | **Tournament** | Capos and underbosses competing for seats | Competition drives effort, and sabotage between peers | Promotion goes to the top earners. Favoritism costs loyalty. Out-earning the Don raises his suspicion (§5.3) | The coups of 1951 and 1957 |
| 7 | **Balance of power** | A family pulling ahead | The others gang up on it, bandwagon with it, or stay out | The AI tracks each family's share of city power. Above **about a third** for 13 weeks, or once the Commission makes it the coalition's target (§9.4), each other family weighs three options: a coalition against it (the likeliest), bandwagoning (weak families, under about an eighth of the city's power), or neutrality (the leader's bloc (§2.2) and families Friendly with it, families far from the fight, and those doing well from both sides). The coalition's members act as allies (§9.4): each at peace lends a third of its men to any family at war with the leader, and while the leader is at peace the strongest declares on it once its men and the loans reach four fifths of the leader's (design values). Neutrality is always possible, so the leader is never simply ganged up on | The Commission forced Magliocco out and replaced Bonanno after their 1963 plot |
| 8 | **Commitment and credibility** | Family values; threats; treaties | Commitments tempt cheating | A family value pays only while it's kept (§7.12). The AI remembers grievances and **retaliates in kind**, forgiving after tribute or time | Omertà as a binding promise |
| 9 | **Prisoner's dilemma: informants** | Two arrested men | Each does better by talking, unless the family makes silence pay | Informant risk (§5.7) falls with loyalty, family support and good lawyers, and rises with sentence length, which RICO multiplies | Murder, Inc.'s jailed men's families were paid; Valachi talked (1963) |
| 10 | **Cartels and bid-rigging** | City contracts | Splitting contracts beats bidding against each other, but each member gains by cheating | Commission rotation agreements. A cheat loses influence with the other Dons. From 1970 the cartel is RICO evidence | The "Concrete Club" (§10.1) |
| 11 | **War of attrition** | Open war | Whoever can bear the cost longer wins | A stalled war wears loyalty, income and men down, and going to the mattresses trades income for defense; the Commission can impose peace (§9.4) | The Gallo war (1959–63); the Banana War (1964–68) |
| 12 | **Signaling** | Strength and goodwill | You have to show it | Showing up in person, your guard (§5.10), funding the hospital or the zoo, and hosting at the guest house. At family occasions staying away gives offense, and going puts you in one known place, where an ambush can wait (§5.11) | The Apalachin meeting (1957) was raided |
| 13 | **First mover** | New special interests | The best-connected arrive first | Rumors (§4.2), land speculation, and the contract winner's head start (§10.1) | LaGuardia, the Fair, Idlewild |
| 14 | **Neutral ground** | New Jersey; Ellis Island, on its own start | Everyone needs them (the bus station, Port Newark, the island's recruits), and none can hold them alone | No family can hold New Jersey territory until a sixth family shows itself there (§3.9) or the Atlantic City family opens its first hideout there, from 1978 (§3.12). Until then, breaking neutrality brings Commission sanctions and federal heat | The 1929 Atlantic City conference, where bosses discussed the bootleg wars "and how to avoid them in the future"; the 1937 partition of Newark ([Atlantic City Conference](https://en.wikipedia.org/wiki/Atlantic_City_Conference)) |
| 15 | **Entry and deterrence** | A rival Don buys into your neighborhood | Every business he opens moves him towards an overthrow; every one you open pushes him back | The three-stage operation (§10.4): find and raid his hideout, outbuild him or undercut his protection before his take there passes half yours, or his businesses outnumber yours, and opens the overthrow | The real families overlapped in every borough (§2.5) |
| 16 | **Divide and rule** | A takeover (§9.7) | Each of a rival's underbosses wants the most for his support | Promises can be made to several and kept to one (§9.7) | Genovese and Anastasia's underboss (1957); Colombo, rewarded for exposing his boss (1963) |
| 17 | **Collective action** | Breaking away from the waterfront (§7.2) | Every family would pay less if all took their own docks, but the first to break away bears the boycott, unless it takes two or more docks at once | Each dock that breaks away weakens the boycott; families can break away together and settle rates at the dock table, and Staten Island cuts its tax for those that stay (§7.2) | The union locals held the port until the Waterfront Commission was set up in 1953 |

### 11.4 Keeping one family from running away with the game

1. **Federal attention scales with size.** A family's federal heat is multiplied by its share of city power and its visibility. This is a design rule.
2. **Coalitions** usually form against the leader and make war on it, though some families stay neutral (§11.3).
3. **Leverage rotates by era** (§11.2).
4. **Span of control.** Each neighborhood taken outside your borough is run by a capo as acting underboss (§10.4), at lower efficiency and with more loyalty strain, until the whole borough is taken and its four underboss seats open. Every crew needs a capo slot at the compound (§10.2) and men raised to the grades its work needs (§5.1), and a second family is harder still to hold (§9.7).
5. **Control needs men.** A family that expands faster than it recruits loses its grip on the surplus (§7.3).
6. **Succession.** Every Don ages, and every change of Don risks a fight.
7. **The white market** erodes the black-market rents of whoever holds them.
8. **The Commission** brakes runaway wars, imposing peace on a war that outlasts a season (§9.4).
9. **No rubber-banding for the player.** Difficulty settings are visible modifiers, never hidden dice.

**A worked case: Staten Island by sea.** On the sandbox route (§3.5) Staten Island starts with the waterfront's foremen on every pier, Brooklyn's among them (§7.2). Suppose it uses them to squeeze Brooklyn's trade and takes Brooklyn early. It then holds two boroughs' imports and docks, the waterfront's tax on every other dock and, from 1948, the landfill, so it can grow faster than anyone. That is meant to be possible: the sandbox rewards a player who sees it. What keeps it a contest is the same rules as for everyone, with no hidden help for the others:

- **The crossing.** Until the Verrazzano Bridge opens in 1964, its men and loads reach Brooklyn only by the ferries, the tightest choke point in the city, at 42 vehicles a boat, or the long way round through New Jersey and Manhattan (§7.2). A war in Brooklyn is fought at the end of that line, and Brooklyn's family can pay the police at the landing to stop what crosses (§8.5).
- **The waterfront.** Its sea power is the foremen, and they serve it only until the other families take their own docks together and sit at a dock table, which can sanction it (§7.2). From 1953 the Waterfront Commission ends every boycott, its own included.
- **Men and room.** Brooklyn's neighborhoods need capos as acting underbosses until the whole borough falls, each in a capo slot it must build, and men raised to the grades the work needs (item 4). A family that grows faster than it raises men spreads thin (§7.3).
- **The others.** At about a third of the city's power the other families weigh a coalition against it (§11.3), its federal heat grows with its share (item 1), and the Commission imposes peace on any war of its that outlasts a season and can sanction it (item 8).

So a Staten Island that runs away has to keep its rivals divided, its piers friendly and its ferries open. The runaway test plays this case (§13.1, §15.3).

### 11.5 The AI families

| Family | Personality | Priorities | Trading | Appetite for war | Toward the player |
|---|---|---|---|---|---|
| Manhattan | **The Chairman** | The Commission, alliances, City Hall, Wall Street | Fair prices, long contracts | Low; prefers sanctioned hits | Courts talent, and owes you a marker if you did the 1931 job; Distant towards players from the other bloc. History brings a crisis (1936) and a harder line later (1957) |
| Bronx | **The Builder** | Building trades, wood, numbers, staying quiet | A steady trading partner | Very low; Allied with Manhattan | Rewards reliability |
| Queens | **The Expansionist** | Heroin channels, lobbying for the airport (from 1937), growth beyond Queens | Hard bargainer | Medium to high, rising in the 1960s | Recruits the ambitious; turns on the weak; Hostile if it saw you at the 1931 job |
| Brooklyn | **The Patriarch** | Food imports, tradition, old-country ties, a high tithe | A reliable food exporter; strict about its values | Low abroad; prone to revolts at home | On the Ellis Island route, demands loyalty and rewards it, and never forgives the man who was sent and didn't come (§3.9) |
| Staten Island | **The Waterfront** | The tax on every dock's trade, through its underboss's waterfront faction (§7.2); nightlife; garbage; rivalry between the Don and his underboss | Buys everything; uses landfill leverage from 1948 | Medium; prone to coups | On the New Jersey start, its underboss's faction brings you in and its Don resents it |

- **How the AI decides.** Each family weighs its options (trade, build, raid, ally or war) by a utility score shaped by its personality and the era's pressures.
- **How relationships move.** Every leader holds a relationship and influence with every other (§5.2), and both move with what they do to each other: hits, raids, thefts, trade, votes and shared enemies. Untended, influence fades and each relationship drifts back towards where history set it (§2.2), so old blocs re-form after a quarrel.
- **Diplomacy.** Each season an AI Don weighs his threats and wants and acts through the same six actions as you (§9.4): he courts the underbosses of a family he fears, offers pacts against a rising one and calls in markers before a vote.
- **Peace.** An AI Don sues for peace, prices it and accepts terms by the rules of §9.4.
- **The expansions.** An AI family buys at most one part a season, in the oldest venue open to it where it holds fewer than four and can post a crew, and its capos and underbosses pay with what they hold above a year of their bills (§3.12, §7.14).
- **Fairness.** The AI uses the **same rules and information** as the player. Difficulty changes starting resources and aggression, never hidden dice.

### 11.6 Build order by family

This applies §10.3 to each family. It's the plan a strong AI follows, and the plan a player in that family should consider.

| Family | Acts I–II (1931–38) | Act III (1939–45) | Act IV (1946–57) | Acts V and VI (1958 on) |
|---|---|---|---|---|
| **Staten Island** (route 1) | The car chain and liquor runs over the Jersey bridges (liquor until 1933); nightlife fronts; hold the Ferry; trade nightlife cash for Bronx wood and Queens cement; stock the warehouse and the armory before June 1934 | Small carting and dumps; garage and chop shops for the wartime car shortage | Win the Fresh Kills contract (1948); carting depots; raise dumping prices carefully, since too high invites capture; more construction crews | Housing after the Verrazzano Bridge (1964); diversify before carting reform (1996) |
| **Brooklyn** (route 4) | Food imports into restaurants, butcher shops and markets; wholesale weed; Atlantic Avenue freight; keep loyalty under the tithe | Farms, fisheries and butcher shops for rationing; Navy Yard contracts | Feed the boom; housing | Ebbets Field land (1958–60); lower the tithe before a Gallo-style revolt; move into legal food distribution as the piers decline |
| **Queens** | Cement plants in Long Island City; its dock and first cutting labs for heroin; lobbying for LaGuardia from 1937 (§7.6); Aqueduct betting | Contracts for the World's Fair and LaGuardia (1939); barracks to hold the airport; new links (Whitestone 1939, Queens–Midtown 1940) | Idlewild (1948); airport recruiting (1954); cement for the boom | The heroin peak; air cargo (a Lufthansa-style heist in 1978); expect a coalition if it expands |
| **Bronx** | Price wood high; numbers banks and backroom games; the casino; outlast Schultz | Furniture stores; timber land; trade over the Triborough (1936) and Whitestone (1939) links | Wood matters less as towers rise, so move into construction and real estate | The lottery (1967) and off-track betting (1971) squeeze numbers; the expressway (completed 1963) and decline make land cheap: buy low |
| **Manhattan** (route 2) | Steel for towers; nightlife until 1936; Wall Street; City Hall; busy sites run legal before Dewey; survive Dewey and settle the succession (1936–38) | Stockpile steel before 1942 and sell it dear while the war takes four fifths of the import; dock cooperation with the Navy | Towers on its own steel from 1946, twelve years before the other boroughs, on city and citizens' plots; the car factory; a licensed arms factory on its own steel (§7.10); laundering through Wall Street | Cocaine in the 1980s; the Broadway revival (from 1993); the white market; hold its neighborhoods against rivals who buy in |

**Where to expand first.** Into the borough you trade with most, above all one that charges you a premium (§7.1), or into whichever family is weakest in the current era (§11.2). Buy early: a plot bought in 1932 is worth more than one bought at any later release, for what it will carry (§7.14). Staten Island's landfill after 1948 and Queens' cement in the boom are the obvious prizes, so expect those families to defend hardest.

## 12. Presentation

### 12.1 Views

- **City view:** the five boroughs, New Jersey and the harbor nodes, with strategic overlays.
- **Borough view:** neighborhoods and routes. You can travel only where you can reach and afford (§12.4).
- **Neighborhood view:** a top-down camera over 3D streets, with every plot visible. Cars and people move in real time. You drive here (§12.4), and street fights and raids play out here under your command (§12.3).
- **Interiors:** inside the building you have walked into, in first person or in third person over your character's shoulder, where you can move about the room. A setting picks the default and one key switches (§12.2).
- **One set of 3D models for every camera.** Buildings, cars and people are built once, in 3D, and seen from above on the street and up close inside, so the shopkeeper you pass at the curb is the man behind the counter (§13.4).
- **The period look.** Signs, cars, clothes and street furniture change by decade. A day and night cycle matters because nightlife does, and weather matters because it changes the roads (§12.4).
- **Art direction.** Realistic and true to the period, built from the archive references (§13.4) rather than from films. Each decade has its own palette, and the newspapers, menus and newsreels take the look of their decade's print and film.

### 12.2 Arriving at a building

1. **Click a building** on the neighborhood view. Your car drives there at the speed you choose (§12.4), and the drive doubles as loading time. Drive time is game time.
2. **The car pulls up**, your character gets out and walks in, seen from above.
3. **The camera moves down and inside,** into first or third person, facing whoever runs the place.
4. **The building's menu opens over the scene:** owner, mode (legal or front), inputs, outputs, staff, laundering and heat, and the actions your rank allows (§6.2). The person in the scene speaks the menu's main lines.
5. **Leaving reverses it:** you walk out and the camera rises back to the street.

**Who does the work depends on your rank.** As an associate or a soldier you do it yourself: you lean on the shopkeeper, collect the envelope, make the offer. From capo you walk in with your men and watch them do it, and you can step in. As underboss or Don you come in person for sit-downs and the places that matter, and send men to the rest.

After your first visit to a building you can skip straight to its menu, and remote orders skip the visit altogether (§12.4).

**Who you meet inside:**

| Building | The scene |
|---|---|
| Restaurant | The owner at the back table, where sit-downs happen |
| Bar | The bartender; before Repeal, a speakeasy's door slot first |
| Nightlife | The manager in his office above the floor, kept non-explicit |
| Gun shop | The owner behind his glass case, with the ledger he must keep from 1938 |
| Chop shop | Your friend, or his like, under a car |
| Butcher shop | The butcher at the block, the loan book under the counter |
| Jewelry store | The jeweler with his loupe |
| Flower shop, furniture store, small fronts | The shopkeeper at the till |
| Dealership | The salesman on the floor |
| Central station | The dispatcher at the radio |
| Dock | The foreman on the pier |
| Barbershop | The barber, with the slips in his drawer |
| Hotel | The manager at the front desk; once it has a casino, the pit boss in the back rooms |
| Bank | A teller, then the manager's office as your deposits grow |
| Construction company | The foreman in the yard office |
| Union local | The business agent at the hall |
| Trucking company | The dispatcher in the yard |
| Post office | The clerk at the window |
| Hospital | The doctor on the ward |
| Precinct | The desk sergeant |
| City Hall | A clerk, then an official's office as your influence grows |
| Social club | Your capo, or you, holding court |
| Compound and Estate | Each building's own room: the barracks yard, the counting room, the Don's study |

**How the interiors are built.** Most share a handful of room kits that change by decade (§13.4): the shop (counter, till and back room), the bar and restaurant, the office (desk, files and a bench to wait on), the yard (the chop shop, the dock, the trucking and construction yards) and the ward. A few places get scenes of their own because the story turns on them: the lobby on the day of the job (§3.4), the Ellis Island hall, the Commission's table, the guest house and the Don's study.

- **The lines vary** with your rank, the shopkeeper's kind (seller, payer or staple, §7.4), his mood (heat, a recent raid) and the week's news, so the same butcher sounds different in 1933 and in 1943.
- **Moving about the room** lets you talk to the staff and the customers (a scout in person, §9.3), notice what is on show (the loan book, the slips, the back door), choose where to stand when a fight starts (§12.3) and plant or find a bug (§9.3).

### 12.3 Street fights and raids

- **Raids are shown from above** as they happen, cars at the curb, muzzle flashes and police lights, and you can stop and join one on whichever side your relationships allow, or watch your own front hold (§9.2).
- **On the street you command.** A fight in the open plays from above, in real time with pause, in rounds of a few seconds. You choose who shoots whom, which soldiers or capos go after which men, where each takes cover, and when to advance, hold, fall back or get back to the cars.
- **The odds still decide.** Each round is resolved by the battle rules (§9.5): skill, grade and command, roles and counters, weapons and range, armor and morale. Your orders move the odds, and your aim and reflexes never do, so the odds shown stay exact in every view. Set your Shooters on their Muscle and you earn the counter. Cover cuts the hits a man takes, fire from his flank or rear or an explosive cancels his cover, a window or a roof adds to his aim, and men bunched in a doorway take more (§15.4). The predicted result is shown before you commit and changes with each order, and any fight can be left to resolve on its own.
- **Inside a building the view turns first or third person** (§12.1): a raid that reaches the floor, a hit at a table, a fight in a back room. You choose your target and your moment, and the odds settle the shot.
- **The police come.** From the first shot a patrol is on its way. Influence with the precinct slows it (§8.2), a Hostile captain speeds it, and a long fight or loud weapons bring more cars (§7.10). Once they arrive, every round risks arrests on both sides, spread across unit types (§9.5).
- **Bystanders.** The street has people on it, fewer at night and in bad weather. A citizen hit by a stray bullet brings heat on the family, takes respect from the man who fired and from his leader, lowers the family's public perception in the borough (§5.2) and puts the fight in the newspaper (§8.1). Each order shows its risk to the crowd.
- **Leaving.** You can drive off at any time. Your men keep your last order or fight on by themselves, and leaving before they do costs you respect. Staying once the police arrive risks your own arrest.

### 12.4 Driving and travel

- **Click to drive.** Click anywhere on the neighborhood view and your car drives there. Click a building and the drive becomes its loading (§12.2).
- **Three speeds:**
  - **Slow,** to take in the view. You see more of the street, and spot a tail sooner.
  - **The speed limit,** the default.
  - **Fast,** which saves game time at two risks. A patrol car can pull you over unless you or your family have influence with that precinct (§8.2). And you can crash: the risk rises with low driving skill, a worn car, bad weather and poor tires, and falls with a better car and upgrades such as new tires (§5.9).
- **A stop.** The officer walks up to the window, and you choose: talk your way out (your clothes help, and so do your street rep outside a family and your influence with that precinct inside one, §5.9), pay him (the price rises with your heat and falls with influence), run, which starts a pursuit, or let him look. Whether he searches depends on your heat and on what can be seen: a long gun on the seat always is (§7.10). What he finds is seized and can lead to an arrest (§8.3). The checks at the crossings are stricter (§8.5).
- **A crash** damages the car, takes it off the road for repairs or wrecks it, can injure whoever rides in it, spills its cargo and, in town, brings the police.
- **Weather** follows the season: snow and ice in winter, rain in any month, fog on the water. It changes the odds of a crash, how far you see, and how many people are on the street to see you.
- **Wheelman work is driven.** Getaways, pursuits, liquor runs and drive-bys play out on the neighborhood view. Rival cars and the police come at you from different directions, and you shake them by the turns, alleys and crossings you choose. Pursuers follow simple rules: they head for where they last saw you, block the crossings ahead (§6.2) and call more cars. Break their line of sight (an alley, traffic, the pillars of an elevated line) and stay out of it until they give up; a faster car and a better wheelman widen the gap. The odds panel shows the chance before you start (§6.3), your driving moves it, and you can hand the wheel to your wheelman instead.
- **Reach and afford.** Where you can go is limited by:
  - the crossings open in that era (Appendix A)
  - tolls and fares
  - a car, or the subway and ferries within the city. The only way out of New Jersey is by car, past a police post, until the Hudson ferry runs from 1946 (§2.5, liberty 14; §8.5)
  - safe passage through rival turf, with ambush risk scaled by your relationship with that family and by who rides with you (§5.10)
- **Remote orders** (capo and above). Give orders by telephone or messenger without travelling. Showing up in person earns respect and better odds at sit-downs. Phone orders carry **wiretap risk**, which rises sharply after 1968 (§8.4).
- **Fast travel** opens for routes you have driven before: the drive still takes game time, but the camera skips it.

### 12.5 Interface

- **The odds panel** (§6.3).
- **The guide panel and story cards** (§3.1, §5.8).
- **The newspaper and radio:** history beats, and rumors of city plans (§4.2).
- **The weekly ledger:**
  - income by source
  - dirty and clean cash
  - laundering
  - kick-ups in and out
  - wages, bribes and taxes, on property and on declared income (§2.4, §8.4)
  - where your money is: in hand, stashed, banked and offshore (§7.1)
- **The heat overlay:** precinct, city, federal and tax.
- **The dock panel:** each foreman's answer for your cargo before you ship, and each dock's rate (§7.2).
- **The compound panel:** its buildings and their levels, and its capo and soldier slots, filled and free (§10.2, §10.6).
- **The war panel,** while a war lasts: the family's morale, its losses, what each side has taken and the price of peace (§9.4).
- **The relations panel:** your relationship and influence with each family and its leaders, the waterfront, the police, City Hall, the dock owner and the hospitals, and on the Ellis Island start the old country.
- **The lifestyle panel:** your home, car and clothes, and your rank's ceiling (§5.9).
- **The roster:**
  - role, grade, skills and traits
  - loyalty
  - health and legal status
  - made or hired
- **Map overlays:** ownership (family, faction, citizen or city), density, land value, garbage, public perception, ready strength, slums, target heat, raids in progress, and the crossings, with their choke points (§7.2).
- **Accessibility:** pause anywhere, scalable text, colorblind-safe overlays and remappable keys; subtitles for every spoken line, with the speaker's name; full controller support, with a cursor for click-to-drive and radial menus for orders; and assists you turn on one by one: fights left to resolve on their own (§12.3), the wheelman at the wheel (§12.4), a slower clock (§4.1) and less camera motion.
- **Built to be translated.** Every line of text, the newspapers, signs and event cards included, lives in data files and is laid out as the game runs, never baked into the art, so translations can follow the English release.

### 12.6 Sound

- **Music by decade:** an original score in each decade's styles, and period songs whose copyright has run out, recorded new for the game (§13.4).
- **The radio,** in the car and at home, plays the era's music between news bulletins that carry the history beats (§3.1), and newsreels narrate each act and promotion.
- **The city sounds different by borough, by decade and by night:** the elevated lines, ship horns at the docks, traffic that changes with each decade's cars, a ballpark crowd on game days, church bells on Sunday.
- **Voices.** The people you meet speak the menu's main lines (§12.2) in accents true to their origins, from the old country's Sicilian to the voices of each borough.
- **Sound you play by.** A raid nearby is heard before it is seen, a tail's engine stays in the mix behind you, and sirens tell you how close the police are (§12.3, §12.4).

## 13. Platform and production

### 13.1 Engine and architecture

- **A simulation core with no engine code.** The whole simulation lives in a plain C++ library that is:
  - **deterministic:** a seeded random generator, a fixed tick, and no iteration order that follows string hashing, which made the second economy simulation's runs differ from process to process
  - **headless and testable**
  - **command-driven:** every player and AI action is a command

  That one choice gives saves, replays and automated balancing. The same core runs inside either engine below, and later on the servers of the multiplayer game (§13.3).
- **What Foxhole uses.** Foxhole "uses Unreal Engine 4, utilizing an axonometric projection perspective, much like that of a conventional real-time strategy video game with a top-down view". Its makers chose designs that were "original rather than historical" ([Foxhole](https://en.wikipedia.org/wiki/Foxhole_%28video_game%29)). This game takes the same top-down view and goes the other way on history, and it also needs the close-ups Foxhole never shows: a shopkeeper's face, a back room, the walk to the counter.
- **Presentation engine: Unreal Engine 5,** with PC first. Nanite, "a system that automatically adjusts the level of detail of meshes", lets one detailed model serve both the street camera and the close-up, and Lumen lights night streets and smoky rooms. Epic takes 5% of gross revenue above a first threshold, waived on its own store ([Unreal Engine 5](https://en.wikipedia.org/wiki/Unreal_Engine_5)).
- **Unity, if phones come first.** Unity is "particularly popular for iOS and Android mobile game development", and it canceled its planned runtime fee in September 2024 ([Unity](https://en.wikipedia.org/wiki/Unity_%28game_engine%29)). Godot, "an open-source game engine released under the MIT License", is the free alternative ([Godot](https://en.wikipedia.org/wiki/Godot_%28game_engine%29)). The choice is made outside this document (§15).
- **Platforms.** PC (Windows and macOS) first, the home of city builders and grand strategy; consoles and phones can follow.
- **Data-driven content.** Jobs, buildings, eras, story beats and the timeline's events live in data files, so the design can be tuned without code changes. The timeline file (Appendix A) is already in that form.
- **The AI consigliere** calls a hosted language model through the game's own server, which holds the key, enforces the rules and keeps the budget (§5.8). Everything else runs offline, and without the server the consigliere falls back to its written lines.
- **A balancing harness:**
  - Start from the economy simulations' values, and rerun their checks on every change (§7.14).
  - Run thousands of headless games to tune the economy.
  - Check that the odds shown match the outcomes.
  - Check the sideways options: each capo specialty within about a tenth of the others across earning, balanced and war play, as the traits are within about 6% (§5.5), and each weapon type the best choice somewhere (§7.10).
  - Look for runaway families (§11.4).

### 13.2 Saving, difficulty and rating

- **Saving:** an autosave every game week and before major events, plus manual saves. **Ironman** mode keeps a single save, with permanent consequences (§5.7).
- **Difficulty:** Easy, Normal and Hard, each a visible list of modifiers. On the Ellis Island start every modifier can be set one by one, with the other advanced settings; the New Jersey story runs on one fixed preset, difficulty included (§3.2).
- **Rating: M (ESRB) and PEGI 18.** The game is made for adults. Its fights, raids and hits are played and shown (§12.3), and PEGI 18 "applies when illegal drugs, simulation of gambling or explicit sexual activity is glamorised" ([PEGI](https://en.wikipedia.org/wiki/PEGI)).
  - **What is shown:** a strip club's stage at most, a joint or a bong, and the capo who gets into his own product and is seen sniffing it (§5.5).
  - **What is never shown:** sex, sex work, or any other drug use.
  - **Drugs are never played or rewarded.** Australia refuses classification to games with "illicit or proscribed drug use related to incentives or rewards" or "interactive drug use which is detailed and realistic" ([Guidelines for the Classification of Computer Games 2023](https://www.legislation.gov.au/F2023L01424/asmade/2023-10-27/text/original/epub/OEBPS/document_1/document_1.html)). The player never takes a drug, and no one in the game gains by using.
  - Killings in story beats happen off camera where they can (§3.4).
  - The guide never gives real-world crime advice (§5.8).

### 13.3 Legal and business

This maps the ground for a lawyer's review before release (§2.6); it is a design note, not legal advice.

| Area | What the law or the record says | What the game does |
|---|---|---|
| **Violent games** | In the US, games are "protected speech under the First Amendment as other forms of media" ([Brown v. Entertainment Merchants Association](https://en.wikipedia.org/wiki/Brown_v._Entertainment_Merchants_Association)) | Rated for adults (§13.2) |
| **Living people** | New York protects the living against commercial use of their "name, portrait, or picture" ([Davis Wright Tremaine](https://www.dwt.com/insights/2020/12/new-york-post-mortem-right-of-publicity)). A computer-made image can count as a portrait; a suit over a game character failed because the plaintiff "is not recognizable from the images at issue" ([Gravano v Take-Two, 2018](https://www.nycourts.gov/reporter/3dseries/2018/2018_02207.htm)) | No living people, and no invented character close enough to a living one to be recognized (§2.6) |
| **The dead** | New York's post-mortem right covers only someone who "dies on or after that date", 29 May 2021, and "expires 40 years after the person's death" ([Davis Wright Tremaine](https://www.dwt.com/insights/2020/12/new-york-post-mortem-right-of-publicity)). It exempts an "audio or audiovisual work … if it is fictional or nonfictional entertainment" ([N.Y. Civil Rights Law, section 50-f](https://newyork.public.law/laws/n.y._civil_rights_law_section_50-f)). "Almost every state has adopted a right of publicity or similar law" ([Personality rights](https://en.wikipedia.org/wiki/Personality_rights)), so the game is checked against each market's rules | Real men appear at a distance, in small parts of a large game, through documented events (§2.6) |
| **Precedents in games** | Noriega's suit over *Call of Duty: Black Ops II* was dismissed: the use of his likeness was "protected by the First Amendment", and the game "relied very little on the inclusion of Noriega" ([CBS News](https://www.cbsnews.com/news/judge-nixes-ex-dictators-lawsuit-against-call-of-duty-maker)). *Empire of Sin* (2020) offered bosses "directly modelled on Prohibition-era criminals such as Al Capone" ([Empire of Sin](https://en.wikipedia.org/wiki/Empire_of_Sin_%28video_game%29)) | The same pattern: real figures inside a larger invented story |
| **The title** | The Rogers test lets an artistic work's title make "a minimally relevant use of a celebrity's name" ([Rogers v. Grimaldi](https://en.wikipedia.org/wiki/Rogers_v._Grimaldi)), but not when a mark is used "as a designation of source" for one's own goods ([Jack Daniel's v. VIP Products](https://en.wikipedia.org/wiki/Jack_Daniel%27s_Properties%2C_Inc._v._VIP_Products_LLC)), and a game's own title is exactly that. "Five Families" was the subtitle of Kabam's *The Godfather: Five Families*, which ran from 2011 to 2019 ([Kabam](https://en.wikipedia.org/wiki/Kabam)) | A trademark search and clearance on "Five Families of New York" before it is used in public. Nothing from the Godfather books, films or games: no names, lines, music or look |
| **Expansion names** | 2K's *Mafia: The Old Country* (2025) is "Set in Sicily, Italy, in the early 1900s" ([Mafia: The Old Country](https://en.wikipedia.org/wiki/Mafia%3A_The_Old_Country)) | The old-country expansion is sold under another name (§15) |
| **Venues and shops** | Hotels, casinos, clubs, racetracks, restaurants and shops that still trade under their old names, such as the neighborhood staples (§7.4) | Appear under invented names unless licensed. Streets, bridges and places that no longer trade keep their names |
| **Guns** | Gun makers' names and models are trademarks: Colt, for one, "owns the AR-15 trademark" ([Colt AR-15](https://en.wikipedia.org/wiki/Colt_AR-15)) | Guns go by type or military designation unless licensed (§7.10) |
| **Cars** | Car makers guard their names and their looks. A Beetle-based kit sold as a Humvee lookalike changed its name and "the grille design to make it look less like the real thing" under "the threat of a lawsuit from General Motors" ([Humvee](https://en.wikipedia.org/wiki/Humvee)) | The real makes and models of each act (§5.9) are licensed, or renamed with their badges and grilles redrawn |
| **Archive images** | The city licenses its archive's photographs for commercial use: "License fees will apply to commercial uses" ([NYC Department of Records](https://www.nyc.gov/site/records/historical-records/terms-and-conditions.page)) | Licensed, or used only as reference for new models (§13.4) |
| **Italian Americans** | Portrayals have drawn organized protest. The Italian-American Civil Rights League got the producer of *The Godfather* to drop the words Mafia and Cosa Nostra from its dialogue, and had Macy's stop selling "a board game called The Godfather Game" ([Italian-American Civil Rights League](https://en.wikipedia.org/wiki/Italian-American_Civil_Rights_League)) | The city is shown whole: most of the Italian Americans you meet are shopkeepers, workers, police and neighbors outside the life, and the game shows what the families cost them |

**The business model.**

- **The base game is free, and the expansions are its only purchases** (§3.12). On Apple's store, unlocking "game levels, access to premium content, or unlocking a full version" must go through in-app purchase (guideline 3.1.1, [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)); on PC the expansions are sold as downloadable content. Nothing else is sold: no currency, no random items and nothing that buys power. That keeps the game clear of Apple's odds disclosure for "mechanisms that provide randomized virtual items for purchase" and of PEGI's rating for "purchasable random items like loot boxes" ([PEGI](https://en.wikipedia.org/wiki/PEGI)).
- **The game's gambling uses game money only.** Numbers, books, casinos and racing pay out in money that can never be bought or cashed out, since real-money gaming apps "must have necessary licensing and permissions in the locations where the app is used" (guideline 5.3.4).
- **The onchain multiplayer game comes later,** once the single-player economy is proven. Players would trade with a token, and the trading fees would pay for the servers, so revenue grows as the game does. Five questions need counsel before any of it is built:
  - **Securities.** A token bought in the hope that it rises as the game grows can be an investment contract under the Howey test: "a contract, transaction or scheme whereby a person invests his money in a common enterprise and is led to expect profits solely from the efforts of the promoter or a third party" ([SEC v. W. J. Howey Co.](https://en.wikipedia.org/wiki/SEC_v._W._J._Howey_Co.)). The token is never sold or promoted as an investment.
  - **New York's BitLicense.** Activities "involving the state of New York or a New York resident", including "controlling, administering, or issuing a virtual currency", need a licence from the state's Department of Financial Services ([BitLicense](https://en.wikipedia.org/wiki/BitLicense)).
  - **App stores.** Apple's apps "may not use their own mechanisms to unlock content or functionality, such as … cryptocurrencies and cryptocurrency wallets", an exchange needs "appropriate licensing and permissions", and an NFT may not unlock features (guidelines 3.1.1 and 3.1.5). On phones the token stays out of anything it would unlock.
  - **Gambling.** Once the currency has real value, the game's casinos, numbers and racing would become real-money gambling (guideline 5.3.4), so they never pay out in the token.
  - **Rating.** Since July 2026 PEGI rates games with "block chain or NFT purchasing features" at 18 ([PEGI](https://en.wikipedia.org/wiki/PEGI)), which the game already is (§13.2).

### 13.4 Making the assets

Every building, car, prop and person is a 3D model, built once and seen from every camera (§12.1). They can be made in-house, one at a time, in this order:

1. **Period references.** Every model starts from sources of its decade:
   - Sanborn insurance maps, for which the company "sent out legions of surveyors to map building footprints" ([Sanborn maps](https://en.wikipedia.org/wiki/Sanborn_maps)): footprints, floors and materials, block by block.
   - Berenice Abbott's *Changing New York*, shot for the Federal Art Project from 1935, for storefronts and street life ([Berenice Abbott](https://en.wikipedia.org/wiki/Berenice_Abbott)).
   - The Municipal Archives' tax photographs, with "pictures of every house and building in the city dating from 1940 and 1985" ([New York City Municipal Archives](https://en.wikipedia.org/wiki/New_York_City_Municipal_Archives)), licensed for commercial use (§13.3).
   - Period catalogs, advertisements, and surviving cars, clothes, guns and furniture, for props.
2. **Photogrammetry** where the thing survives: photographs turned into 3D models, as games have done for "photorealistic environmental assets" ([Photogrammetry](https://en.wikipedia.org/wiki/Photogrammetry)). Old buildings, shopfronts, cars in museums and collections, and props bought for the purpose.
3. **Modeling by hand,** in Blender, for what is gone, from the references.
4. **Kits by decade.** Facades, signs, storefronts, street furniture and cars are built as kits that change by decade, so the same block ages from 1931 into the 1980s.
5. **People.** A base set of bodies and heads, dressed and groomed by decade. Real men keep to the distance §2.6 sets.
6. **AI tools for parts, with a human hand on the result.** Texture variations, concept sketches and clean-up can be AI-assisted, but most legal systems "only grant copyright to original works of authorship by human authors" ([Artificial intelligence and copyright](https://en.wikipedia.org/wiki/Artificial_intelligence_and_copyright)), so a model made from a prompt alone may not be ours to protect.
7. **Public domain material.** US works published with notice and renewal are protected "for 95 years after the first publication", so works from 1931 enter the public domain on 1 January 2027, and each later year follows ([Public domain in the United States](https://en.wikipedia.org/wiki/Public_domain_in_the_United_States)). Sound recordings wait longer: "Recordings from 1923 to 1946 will enter the public domain on January 1 the year after they turn 100 years old" ([Music Modernization Act](https://en.wikipedia.org/wiki/Music_Modernization_Act)). So the game's period music can be free songs in new recordings (§12.6).

## 14. The first version (MVP)

The first version is the whole game in breadth, with everything at its first level. It is designed in full before anything is built. Then it is built, played through once, changed where the playthrough shows it should be, and only then given its upgrades.

| | In the first version | After the first playthrough |
|---|---|---|
| **Map** | All five boroughs and New Jersey: 29 neighborhoods, the harbor nodes, the crossings of each era and the Hudson ferry (§2.4) | — |
| **Story** | Both storylines complete, New Jersey and Ellis Island, with all five routes, every act from 1931 to the Empire, the Atlantic City family's march on New Jersey, the chair, conquest, the heir and every ending (§3) | The expansions' storylines (§3.12) |
| **Settings** | The full set of advanced settings on the Ellis Island start: imports, family values, the staples' early sales, difficulty modifiers and Ironman (§3.2, §13.2) | — |
| **Jobs and contracts** | Every job and contract of every rank, citizen to Don, with exact odds and their effects on the economy: supply chains and trucking, the land routes and their choke points, the waterfront's foremen, trade, laundering, kick-ups, food and the property tax, the arsenal's six weapon types with their guns and attachments, the cars of each act and antiques, garbage, gambling and wood (§6, §7) | — |
| **People** | Every rank and role with its grades, the traits and attributes, crews of twelve soldiers and the associates hired beside them, relationships and influence, family respect, public perception, the occasions, the transfer market setting, the guide and the AI consigliere (§5) | — |
| **Building** | Every compound, and every compound building, housing type, commercial type, racket and front, each at level 1, with the compound's capo and soldier slots and the three-stage takeover (§7.4, §10) | Levels 2 and up for each, the hospital's among them (§10.6) |
| **Law and conflict** | Heat, tax heat and the IRS, bribes, politicians and campaigns, arrest to prison, the hospitals, the Commission, war with its morale and the price of peace, espionage, satellites, takeovers and conquest (§8, §9) | — |
| **Presentation** | Driving, command-mode street fights, interiors for every building type in first and third person, and the newspaper and radio (§12) | Sound in full (§12.6) |
| **Multiplayer** | — | The onchain game, once the economy is proven (§13.3) |

**Level 1 and the compound.** The Don's mansion opens the compound's other buildings by its tiers (§10.2), and those tiers are upgrades too. So in the first version each compound building opens with the rank and act that would reach its tier (§10.3), and with the resources to build it, and the tiers come back with the upgrades. Its slots are level 1's: two capo slots to each barracks, those the new wings make room for included, and twelve soldier slots (§10.2).

**How to know it works:**

- A new player finishes the New Jersey prologue in about two hours and reaches capo in 12 to 15.
- Playtesters can say, unprompted, why they needed a clean car and why their face mattered.
- Over 10,000 simulated jobs, the odds shown match the outcomes.
- By capo, at least three money strategies are viable: cars, nightlife and gambling.
- In the balancing harness every route reaches the Don's seat, both ways to win can be reached, every set of advanced settings gives a playable game, and no family runs away without the player (§11.4).

The economy simulations meet the first, third and fourth of these on paper (§4.1, §6.7, §7.14), and with every rule in, a family stays above a third of the city's power for more than half a year in 1 run of 32. Tested against an AI family that tries to run away from 1931, buying in or by force, the safeguards hold it in all but 6 of 160 runs, though not always Manhattan fighting from 1939, nor the family that rises as the pusher's wars weaken the rest (§15.3); playtests and the harness have to confirm them in play, and test them against you, Staten Island by sea among them (§11.4).

**Milestones:**

1. **The simulation core,** running headless: units, jobs, odds, the economy tick and saves.
2. **The whole city at level 1,** run by the AI families in the balancing harness until the economy holds.
3. **The New Jersey storyline,** from the bus to the chair or the last Don.
4. **The Ellis Island storyline** and the advanced settings.
5. **Presentation:** driving, street fights, interiors for every building type, and the views.
6. **The first playthrough,** then the changes it calls for, then the upgrades.

## 15. What's still missing

Everything still open is listed here and nowhere else: decisions to make, interpretations to confirm, designs still thin, numbers to tune, content to make and history to check. The engine and platform, art, sound, localization, the production plan, licensing, the title's trademark, the expansions' names and the onchain game's legal path are researched outside this document; §12 and §13 keep the design's side of each.

### 15.1 Decisions to make

None open.

### 15.2 Interpretations to confirm

None open.

### 15.3 Designs still thin

Every system of the first version has its rules and its starting numbers (§6.7, §7.14, §10.5). These areas need more:

| Area | What is designed | What is missing | Where |
|---|---|---|---|
| **The expansions** | Six, each opened by a thread of the base game's storyline on its historical dates, and the threads each route meets first; the Atlantic City family's march on New Jersey; the Upstate places; Lansky's stakes, sized against a family's net, and a crew quartered at each venue | Each one's own storyline, map and systems, beyond how it opens | §3.12 |
| **The dock table** | Who sits, what it votes (each family's rate, and sanctions) and what a sanction does | How a vote is called and settled | §7.2 |
| **Trucks and cargo** | Markings, tips and disguised loads; the supply chains whose loads are the trucks on the road, and who drives them (§7.2) | How the AI families choose their markings | §6.6, §7.2 |
| **Sinks at family scale** | What a family's money is for (§7.1): security, resources, property, the compound and its associates' orders, with the property tax, food, trucking, building levels to 5 (§10.6), wars and their recruits, campaigns (§8.6) and the expansions' parts and crews (§3.12), all growing with its rank and ground, and the capos' and underbosses' running costs, rising with the act (§7.9) | How much a Don should hold at the end. With every rule simulated, each rank buying what §7.1 gives it, paying its running costs and its soldiers' stipends and buying parts in the expansions, a family spends 86–94% of what it keeps after its bills, against 63–68% with the running costs alone, and the map moves no more than without them. The parts take about $31 million a family over the game, net of what they return, the most after the running costs, and a family ends 1999 with $7–34 million unspent, about 6 years of its net in Act VI. What it buys outright is bought only where it pays back (building levels return about ten times their cost), and lifestyle (§5.9) doesn't take it (§15.4) | §3.12, §7.1, §7.9, §7.14, §10 |
| **The overthrow** | Three stages and three routes, opened when your operation earns more than half the holder's take from the neighborhood, or your businesses outnumber his (§10.4) | Ground that changes hands for good. Simulated, the squeeze opens once in 16 runs, though 80 times in 16 runs against a family that stops paying its income tax and fails; force takes 40–60 neighborhoods a run in wars. When a fifth of the family's net reaches the Don, almost every peace buys them all back (§9.4); at §7.9's default rates a tenth does, he can't always pay, and another family holds 2–3 home neighborhoods a run at 1999, under half of one once the Commission imposes peace on a war that outlasts a season (§9.4). Whether a war should move the map is still open | §9.4, §10.4 |
| **Runaway safeguards** | Nine safeguards, and the worked case of Staten Island by sea (§11.4); the coalition's war (§11.3) and the Commission's vote on a war that outlasts a season (§9.4) | Simulated, Staten Island pushing by sea peaks at 23% of the city's power, and with every rule in, a family stays above a third for more than half a year in 1 run of 32. Against one AI family at a time pushing to run away, the rules hold one that buys in in 79 of 80 runs and one that fights from 1931 in 75 of 80, against 55 and 2 without them, and when Manhattan stops paying its income tax no family stays above a third for more than half a year, against 5 runs of 16. Two cases are still thin. **The vacuum:** in 22 of the 80 runs another family, Manhattan in 18, rises above a third for more than half a year as the pusher's wars weaken the rest, for about 4 years at the median. It needs a brake, such as a stronger federal multiplier (§15.4), a coalition that keeps what it takes from the leader, or a vote the weak don't give the leader. **A strong family that keeps starting wars:** Manhattan fighting from 1939 stays above a third for more than half a year in 8 runs of 16, for about 29 years at the median. It starts a war each season, and each is ruled against and given back, but its rivals fall behind, and once it holds a third the weak stop voting against it. The coalition, which declares only at four fifths of the leader's men, seldom fights it. It needs a stop, such as the Commission's sanction on its Don (§9.4) or a coalition that declares on its target whatever its strength | §9.4, §11.3, §11.4 |
| **The crews' time** | Each job's minutes played and automated, the street's pace and the soldiers' pairs (§5.4, §6.1, §6.7) | Whether the men's days should cap what a family's crews do. Simulated with each job at its automated length, a family's pairs have days for only about half of the contracts the AI deals them, while its associates have days for nearly every order; its crews earn a sixth to a third less, the family about 8% less, and the cut falls so unevenly that one family stays above a third of the city's power for decades in 2 runs of 16. A cap needs the AI to keep enough pairs for its work | §5.4, §6.1, §11.4 |
| **The AI's pacts** | The pact and what breaking it costs (§9.4); an AI Don offers pacts against a rising family (§11.5) | When an AI Don agrees to a pact, and when he keeps or breaks one. Simulated with every hideout raided out of a borough read as a pact, and an AI blind to them, the families fight about a war a year; keeping every pact, they fight none | §9.4, §11.5 |
| **Land on the grid** | The city's four releases and citizens' plots in each neighborhood | How they fit each neighborhood's finite build grid, with citizens' plots coming out of the citizens' own share | §2.4, §10.4 |
| **Building levels** | Five levels for every building, opened by act and by the compound's tier, at about four times the building's price in all; the hospital's levels by the history of medicine (§10.6) | What levels 2 to 5 give each kind of building beyond a fifth of its output. Simulated at one a quarter for each family, the levels cost $3.4 million a run and return about ten times that by 1999, so they add money more than they take it | §10.6 |
| **Laundering late** | The hoard line by era, and clean money only for a Don's late buying (§7.8) | A reason for laundering to bind late. With tax heat simulated (§8.4), cheap capacity still covers 3.1 to 12.1 times what the families need washed in Act VI, since a family that pays its taxes keeps its tax heat near nil | §7.8, §8.4 |
| **Rules not yet simulated** | The fourth economy simulation carries most of the design's rules and has run them, 16 runs to 1999 in each configuration; with its new rules off it repeats the third, and a run replays exactly from its commands. The odds harness carries §6.3's formula and gives its example's numbers exactly, and the career simulation plays your own jobs month by month, in person or automated (§4.1, §6.1). The economy simulation report lists what each carries and what the runs show | Runs of the trait check and the career simulation for what neither carries: health and legal status, the trait check with gear and age, hits on Dons, a Don attacked in public, attacks on a compound, a capo stationed at a building, a family taking a dock, the Commission's other votes, markers and occasions, the overthrow's sit-down, escorts at the crossings, the factions' own plots, the hospitals' levels, New Jersey's map, and the sixth Don's own campaign and either governor's seat; what a tip holds and the associates' market; the coin machines, counterfeit bills, bust-outs, the gasoline-tax scheme, a union local's no-show jobs and a dealership's insurance in the families' economy; cars aging; and vengeance and the interest at stake in the price of peace | §5.1, §5.5, §5.6, §6.3, §6.5, §7.1, §7.5, §8.4, §8.6, §9.4, §10 |

### 15.4 Numbers to tune

Every number in this document is a starting value for playtests and the balancing harness (§13.1): the design values in the body, the economy's in §7.14 and the buildings' in §10.5. These the design names but has yet to set:

| Area | Still to set | Where |
|---|---|---|
| Respect from capo up | The season's weights of kick-ups against peers', jobs led and the seat's responsibilities | §5.2 |
| Relationships and influence | The fade each season; what each favor, gift, bribe, marker and job adds | §5.2 |
| Occasions | The gift expected, by the host's rank | §5.11 |
| Unit attributes | A known man's odds of being held, and his bail; origin's starting loyalty | §5.5 |
| Using the product | The chance each season, by trait, and the cut in earnings | §5.5 |
| Capo specialties | The size of each crew bonus and ability, the War captain's deterrence and the Smuggler's better cars among them | §5.5 |
| Cars | What each tier adds to its men's power and how many arrests it turns into getaways; how much an armored car cuts casualties; what an antique fetches at a show and in a sale | §5.9 |
| Transfers (the Ellis Island setting) | How often offers come; the loyalty a man's partner and capo lose | §5.6 |
| Hired soldiers | Fees per contract; starting loyalty | §5.6 |
| The associates' market | How much a relationship lowers a man's price, and how fast; how far the market grows and shrinks with the citizens, hard times, war, the draft and arrests | §5.6 |
| Heirs | The takeover odds: the weights of his claim, his influence and yours with the family's leaders, family respect, the years since he was named, a runner-up, a war and a violent death | §3.12, §5.7 |
| The AI consigliere | The cap on calls per game day | §5.8 |
| The clock | The sizes at which a family of your own moves up the scale | §4.1 |
| Tolls | The take from posing as a toll collector, and the city heat it draws | §6.2 |
| Tips and trucks | How much each associate adds to a tip, and the heat he adds; how far a scout's skill and rank widen what a tip holds and sharpen it; the chance a load is read without a tip; police protection for marked legal trucks; the heat on a front whose name a disguised load carries | §6.5, §6.6 |
| Target heat | How much each job against the same target adds, and how fast it fades | §6.3, §8.1 |
| Heat | What happens when a precinct goes unpaid | §8.1 |
| Making your own | The men and guards each production building needs | §7.2, §11.3 |
| The waterfront | The boycott's markup; how much each dock that breaks away weakens it; how close a family must be to Anastasia for his blessing; how far an AI leader moves a rate each season; what each lever costs for winning a local; the dock table's majority for a sanction | §7.2 |
| Land routes | How long a cut lasts; the markup for buying at a dock while a route is cut; the cost of escorts and police at the crossings | §7.2, §8.5 |
| Citizens' shops | The protection rate at which a citizen's shop closes | §7.4 |
| Laundering | Wall Street's and the safehouses' fees and capacity | §7.8 |
| Weapons | Each type's attack, fit to each range, hits, concealment and noise (the economy simulation report proposes them); each later model's and attachment's price; Port Newark's multipliers by influence and era | §6.3, §7.10 |
| Wear and replacement | How fast guns, armor and cars wear out, how much a war buys of each, and how a capo's running costs divide among them and his fronts | §7.9, §7.10, §9.4 |
| Union rackets | Each one's share of the trade its local works; what no-show jobs, the local's funds and its loans yield, and the city heat when its members complain | §7.5, §7.14 |
| Car dealerships | The take and the heat of protection insurance | §7.5 |
| Neighborhoods | New Jersey's commercial pull and land | §7.14 |
| Trials | The weights of the lawyer, the judge and intimidated witnesses in the odds; sentences by charge and era | §8.3 |
| Hospitals | The asking price by level and influence; how often a neutral one reports, and how much contributions cut that; what a family-owned one adds as an infirmary; what each level adds to survival and recovery | §8.3, §10.6 |
| Tax heat | How fast it fades; the odds of the IRS's own case | §8.4 |
| The crossings | The chance of a stop in a clean car; how much carried cash brings a raid at home | §8.5 |
| The Hudson ferry | How much less often the holder's loads are stopped; how long sabotage stops the service | §8.5 |
| Politicians and campaigns | What a campaign gift buys, twice for a winner; how often each trait breaks the bond, and the heat that exposes him; the sixth Don's vote, by perception and spending | §8.6 |
| Quick and quiet raids | How late the police come | §9.2 |
| Espionage | Each operation's cost and exposure risk | §9.3 |
| The Commission | The citywide heat that calls a meeting; the weights in an AI Don's vote, fear among them | §9.4 |
| Diplomacy | How fast relationships drift back to where history set them; a marriage's slower fade | §9.4, §11.5 |
| The price of peace | How much a war's cost, vengeance and the interest at stake each weigh when an AI Don decides to sue | §9.4 |
| Combat | The size of each role's edge | §5.4, §9.5 |
| Takeovers | The odds each friend adds | §9.7 |
| Satellites | What holding one costs; how fast it slips away untended or courted by a rival; the hold below which its Don stops voting with you | §9.7 |
| Coalitions | How each family weighs balancing, bandwagoning and neutrality | §11.3 |
| Federal heat | The multiplier for a family's share of power and visibility | §11.4 |
| Manhattan's offer | How long the heat from the job takes to cool, clean or seen | §3.4, §3.6 |
| The Manhattan transfer | The price Manhattan pays | §3.6 |
| The sixth family | The hunt's levels, and how fast they rise and fall | §3.9 |
| The old country's tribute | The share of income, and how much it cools the hunt and Brooklyn's attacks; the price of paying it off for good, and how much further Brooklyn's attacks fall | §3.9 |
| The Atlantic City family | Its strength and pace on the march north from 1978 | §3.12 |
| Street fights | How much cover, a flank, height and a crowded doorway move the odds; how fast the police come, by influence and noise; the heat and respect a bystander costs | §12.3 |
| Driving | The chance of a stop at speed without influence; the bribe's price and the chance of a search, by heat; the chance of a crash by skill, car, weather and tires; the weather's odds by season | §12.4 |

**Checks to make first:**

- **Late heat.** Citizens' plots crowd more shops into more neighborhoods and lift late heat from about 30 to 40, with three times the police raids, and the wars lift it to about 50: check that this is the heat the late game should have (§8.1).
- **Manhattan's level** leans on its daytime trade and on Wall Street (§7.6), so tune those last, against §11.2's act checks (§7.14).
- **Queens' Act III margin is thin,** and thinner with the wars, so weigh the World's Fair and LaGuardia with it in mind (§7.6, §7.14).
- **Staten Island's rise with Fresh Kills** (§11.1) clears the simulations' check, a rise of more than 15%, in 25 of 32 runs with every rule in. In the rest it rises less, or in one run falls, since the island stands higher before 1948 once the families fight: check it again once the AI weighs its pacts (§15.3).
- **Morale.** At its values a side's morale holds only if it wins about four raids in five, so in most simulated wars both sides end near nil. Counting a raid beaten off as one won and a man lost at 1 keeps the morale of a side that wins most of its fights: set the values between the two (§9.4). Kick-up floors 5 points below their defaults in a war lift a side's morale at the war's end from about 20 to 25 on average, in as many wars, as long (§7.9).
- **The IRS's own case** never opened in the simulations, though tax heat alone can now bring it, since a case's odds start at heat 40 and no AI family comes near it: they launder and pay their taxes, and at 1999 their tax heat is 0.3 at the median and 29 at the most. A family reaches 40 only if what it spends where it shows runs more than about 70% beyond what it declares, quarter after quarter: check whether the IRS's own odds should start lower (§8.4).
- **Hustles against contracts.** At the clock's step a soldier's hustles pay about twice what a contract pays a minute, though only a contract earns him the respect that raises his grade: weigh the step against a contract's cut in playtests (§5.1, §6.1).
- **The war's cost.** A war's spending on guns, armor, ammunition and cars, with the income given up at the mattresses, comes to about a week of a family's net at the median and 18 weeks at the most, so what makes peace worth buying is mostly the ground and the earnings the other side takes: weigh those first (§9.4).
- **The casino** pays back its $12,000 in under nine weeks at $1,400 a week, against 44 to 60 weeks for a storefront (§10.5).
- **Security as a sink.** In the simulations guns, armor, ammunition and cars bought outright take under half a percent of the families' net, and a war's own costs, itemized, less than half of §7.14's fifth of gross. Most of it now comes through a capo's running costs (§7.9): itemize them as each act's models, their wear and their replacement, so that security is one of the main things a family pays for (§7.1, §7.10, §9.4).
- **A capo's running costs in Acts I and II.** In the simulations a capo's cash never limits what he buys, so his running costs could start in Act I without moving the map, while an underboss's have to wait for Act III: weigh it in playtests, with you as a capo (§7.9).
- **Lansky's stakes.** Most of what a family puts into the parts goes into Atlantic City's, from 1978 at four years of its net apiece, so tune that price first, against how much a Don should hold at the end. A family can buy no part between its last in Las Vegas, about 1951, and its first in Atlantic City, so its capos and underbosses build up cash again through Act V: weigh more parts in Las Vegas then. And a venue's crew costs a family the men it must make or hire again and their wages, not its room: weigh in play whether that spreads it thin enough (§3.12, §5.4, §7.14, §15.3).

### 15.5 Content to make

- **Scripts** for the scripted beats: the New Jersey prologue and the job (18 beats, §3.3, §3.4), the Ellis Island chapter (§3.8), the sixth family's beats (§3.9) and every offer.
- **History beats** for the 188 timeline events: a front page, radio bulletin or event card for each, and alternative outcomes for the 32 flexible ones, which can turn out differently once you are a capo (§4.2).
- **Invented characters.** In each family three underbosses and the capos the record doesn't name, about 40 in all, and a consigliere wherever the record names none; plus your friend, the passenger on the bus, the dock owner, the waterfront's foremen, the recruiter, the island contact and the emissary (§2.1, §3.1), and the Atlantic City family's leaders (§3.12).
- **The old country's events** on the Ellis Island start: letters, demands, emissaries, hunts, its answers to your tribute, and the business that can end it (§3.8, §3.9).
- **Newsreels** for each promotion and each act (§3.1).
- **Guide lines** for every voice on every route, and the consigliere's written fallback (§5.8).
- **Invented event chains** for every family, the Bronx's and Queens' first (§3.11), and for the Empire act's years (§3.10).
- **Shopkeepers' lines** and the scenes of the interiors (§12.2).
- **The staples and the first day.** Each staple's owners and changes of hands as events, early sales included, and the first-day map of every family's holdings (§7.4).
- **Recruits.** Each citizen's traits, age, origin and legal status, drawn from his neighborhood and era (§5.5, §5.6).
- **The arsenal.** Each weapon's model, look and sound, and its name in the game (§7.10, §13.3).
- **Cars.** Each act's five models and the antiques, with their looks and sounds, licensed or renamed with their badges and grilles redrawn (§5.9, §13.3).
- **Politicians.** Each era's officeholders with their traits, and the campaigns' events and front pages (§8.6).
- **Occasions.** The invitations, the families' own weddings, christenings, funerals and dinners, and the car shows (§5.11).
- **Building levels.** How each building looks at each level, by decade (§10.6, §13.4).
- **The map's dates:** bridges, tunnels, ferries, airports, incinerators and the landfill appearing and closing on their dates (§2.4, §7.2).
- **Epilogue pages** for every win and loss, varied by route, by the heir and by the real men's seats (§3.12).

### 15.6 History to check

None open.

## Appendix A. Timeline of real events

The 188 events the story runs on, grouped by act (§3.10). §4.2 defines their kinds and §4.4 how each was checked against its source.

### Already in force when the game begins (before July 1931)

| Date | What happened | Kind | In the game | Source |
|---|---|---|---|---|
| 1910 | Mann Act: taking women across state lines for prostitution becomes a federal crime | Fixed | Moving nightworkers across a state line draws federal heat | [Mann Act](https://en.wikipedia.org/wiki/Mann_Act) |
| 31 Aug 1911 | New York's Sullivan Act requires a licence to own a pistol or any gun small enough to conceal | Fixed | Pistols bought in New York need a licence the police can refuse | [Sullivan Act](https://en.wikipedia.org/wiki/Sullivan_Act) |
| 17 Dec 1914 | Harrison Narcotics Tax Act puts opiates and cocaine under federal control | Fixed | Heroin and cocaine are federal crimes from the start | [Harrison Narcotics Tax Act](https://en.wikipedia.org/wiki/Harrison_Narcotics_Tax_Act) |
| 9 Mar 1917 | Hell Gate Bridge is dedicated, carrying the New York Connecting Railroad from the Bronx into Queens | Fixed | Queens' and Brooklyn's imports come in by rail over it (§7.2) | [Hell Gate Bridge](https://en.wikipedia.org/wiki/Hell_Gate_Bridge) |
| 1919 | Dyer Act makes taking a stolen car across a state line a federal crime | Fixed | Why a stolen car can't leave New Jersey | [Leonidas C. Dyer](https://en.wikipedia.org/wiki/Leonidas_C._Dyer) |
| 17 Jan 1920 | National Prohibition begins | Fixed | Every bar is a speakeasy; liquor is the first black market | [Prohibition in the United States](https://en.wikipedia.org/wiki/Prohibition_in_the_United_States) |
| 1921 | The Thompson submachine gun goes on public sale at about $200, including through hardware stores | Fixed | Gun shops sell the best weapons, until June 1934 | [Thompson submachine gun](https://en.wikipedia.org/wiki/Thompson_submachine_gun) |
| 1923–68 | Joseph Lanza controls the Fulton Fish Market through the seafood workers' union | Background | The fish market is a racket from the start | [Joseph Lanza](https://en.wikipedia.org/wiki/Joseph_Lanza) |
| 1923–40 | The Cotton Club runs in Harlem until 1936, then in Midtown until 1940 | Background | A model for Prohibition-era nightclubs | [Cotton Club](https://en.wikipedia.org/wiki/Cotton_Club) |
| 1924 | Immigration Act of 1924 cuts immigration; Ellis Island becomes mainly a detention and deportation station | Fixed | Ellis Island opening: you are detained | [Immigration Act of 1924](https://en.wikipedia.org/wiki/Immigration_Act_of_1924); [Ellis Island](https://en.wikipedia.org/wiki/Ellis_Island) |
| 1925–29 | Mussolini's prefect Cesare Mori hits the Sicilian Mafia hard, and some of its men flee to the United States | Fixed | The old country is weak at home: its hunt can't pass its second level (§3.9) | [Cesare Mori](https://en.wikipedia.org/wiki/Cesare_Mori) |
| 1926 | New York City's Cabaret Law requires a licence for dancing in bars and clubs | Fixed | Nightlife licences, and bribes for them | [New York City Cabaret Law](https://en.wikipedia.org/wiki/New_York_City_Cabaret_Law) |
| 1927 | New Jersey makes it a high misdemeanor to sell, buy or possess a machine gun or automatic rifle without a licence | Fixed | The Jersey City counter keeps its Thompsons under the counter (§7.10) | [Duke Firearms Law: 1927 N.J. Laws 180-81](https://firearmslaw.duke.edu/laws/1927-n-j-laws-180-81-a-supplement-to-an-act-entitled-an-act-for-the-punishment-of-crimes-ch-95-c2a7c2a7-1-2) |
| 1927 | New Jersey forbids selling a pistol or revolver to anyone without a permit to purchase or carry one | Fixed | The Jersey City counter sells pistols to a newcomer only from under it; rifles and shotguns need no permit until 1966 (§7.10) | [New Jersey State Library: legislative history of R.S. 2A:151-41, the pistol laws of 1924 to 1927](https://repo.njstatelib.org/server/api/core/bitstreams/aa1f0a47-c5a8-4161-b5ee-89d672018a04/content) |
| 1927 | New York bans cannabis outright, after requiring a prescription from 1914 | Fixed | Weed is already illegal in the state when you arrive | [Cannabis in New York](https://en.wikipedia.org/wiki/Cannabis_in_New_York) |
| 1927 | Holland Tunnel opens between Lower Manhattan and Jersey City | Fixed | The road from Jersey City into Manhattan | [Holland Tunnel](https://en.wikipedia.org/wiki/Holland_Tunnel) |
| 29 Jun 1928 | Goethals Bridge and Outerbridge Crossing open between New Jersey and Staten Island | Fixed | Staten Island's road links all run to New Jersey | [Goethals Bridge](https://en.wikipedia.org/wiki/Goethals_Bridge); [Outerbridge Crossing](https://en.wikipedia.org/wiki/Outerbridge_Crossing) |
| 1 Oct 1928 | Newark Airport opens | Fixed | New Jersey's airfield | [Newark Liberty International Airport](https://en.wikipedia.org/wiki/Newark_Liberty_International_Airport) |
| May 1929 | Atlantic City Conference of bosses | Background | Precedent for New Jersey as neutral ground | [Atlantic City Conference](https://en.wikipedia.org/wiki/Atlantic_City_Conference) |
| 15 Jun 1929 | A private seaplane base opens at North Beach, Queens, on the ground where LaGuardia will stand | Fixed | Queens starts with an airfield as its special interest (§7.6) | [LaGuardia Airport](https://en.wikipedia.org/wiki/LaGuardia_Airport) |
| Oct 1929 | Wall Street crash; the Depression follows | Background | Cheap property, desperate recruits, Hoovervilles | [Wall Street crash of 1929](https://en.wikipedia.org/wiki/Wall_Street_crash_of_1929) |
| 1930 | Federal Bureau of Narcotics is founded | Fixed | Narcotics heat from the start | [Federal Bureau of Narcotics](https://en.wikipedia.org/wiki/Federal_Bureau_of_Narcotics) |
| 26 Feb 1930 | Gaetano Reina is killed; the Castellammarese War between Masseria and Maranzano begins in earnest | Background | Backstory of the war | [Gaetano Reina](https://en.wikipedia.org/wiki/Gaetano_Reina) |
| 1930–31 | Brooklyn College is founded | Fixed | Brooklyn's university | [Brooklyn College](https://en.wikipedia.org/wiki/Brooklyn_College) |
| 1931 | The linoleum plant on Staten Island's west shore closes, and Linoleumville renames itself Travis | Background | Fresh Kills' village and its candy store staple (§7.4) | [Travis, Staten Island](https://en.wikipedia.org/wiki/Travis%2C_Staten_Island) |
| 15 Apr 1931 | Joe Masseria is killed in a Coney Island restaurant, ending the war; Maranzano names himself boss of bosses | Background | The war is over when the game begins | [Joe Masseria](https://en.wikipedia.org/wiki/Joe_Masseria) |
| 1931 | After Masseria's death, Carlo Gambino and his cousins become soldiers in Mangano's family | Background | The Staten Island family takes in men who work with Luciano's people | [Carlo Gambino](https://en.wikipedia.org/wiki/Carlo_Gambino) |
| 1 May 1931 | Empire State Building opens | Fixed | Manhattan's steel and towers | [Empire State Building](https://en.wikipedia.org/wiki/Empire_State_Building) |
| 23 May 1931 | Floyd Bennett Field opens in Brooklyn | Fixed | Brooklyn's airfield | [Floyd Bennett Field](https://en.wikipedia.org/wiki/Floyd_Bennett_Field) |
| Summer 1931 | Maranzano rules as boss of bosses and has reorganized New York into five families | Background | The situation when you arrive | [Carlo Gambino](https://en.wikipedia.org/wiki/Carlo_Gambino) |
| 5 Jun 1931 | Al Capone is indicted for income tax evasion | Fixed | Newspaper on the bus: the IRS goes after a boss | [Al Capone](https://en.wikipedia.org/wiki/Al_Capone) |

### Act I. Last Call (July 1931 – 1933)

| Date | What happened | Kind | In the game | Source |
|---|---|---|---|---|
| Sep 1931 | Maranzano decides Luciano is a threat and hires Mad Dog Coll, an Irish gunman, to kill him | Background | The plot you are pulled into | [Salvatore Maranzano](https://en.wikipedia.org/wiki/Salvatore_Maranzano) |
| 10 Sep 1931 | Maranzano is killed in his office at 230 Park Avenue by four gunmen his people don't know, disguised as government agents and found with help from Lansky, Siegel and Gambino | Flexible | The New Jersey path's first big job: Luciano needs out-of-town faces | [Salvatore Maranzano](https://en.wikipedia.org/wiki/Salvatore_Maranzano) |
| 10 Sep 1931 | Coll arrives the same day to kill Luciano, Genovese and Costello, meets the gunmen leaving, learns Maranzano is dead and goes | Background | The meeting on the stairs | [Mad Dog Coll](https://en.wikipedia.org/wiki/Mad_Dog_Coll) |
| Sep 1931 | Luciano abolishes the boss of bosses and creates the Commission | Fixed | The Commission exists from your first weeks | [Salvatore Maranzano](https://en.wikipedia.org/wiki/Salvatore_Maranzano) |
| Sep 1931 | Joseph Bonanno, aged 26, is given most of Maranzano's family | Flexible | The Queens family's new Don, whose mentor your job killed | [Joseph Bonanno](https://en.wikipedia.org/wiki/Joseph_Bonanno); [Bonanno crime family](https://en.wikipedia.org/wiki/Bonanno_crime_family) |
| 13 Sep 1931 | The bodies of the Newark family's underboss, Sam Monaco, and of Louis Russo are found in Newark Bay, and Badami flees Newark | Flexible | The Newark family lets go of your racket (§3.3, §3.7) | [DeCavalcante crime family](https://en.wikipedia.org/wiki/DeCavalcante_crime_family) |
| Oct 1931 | Capone is convicted of tax evasion and sentenced to 11 years | Fixed | Unexplained wealth is the federal government's weapon | [Al Capone](https://en.wikipedia.org/wiki/Al_Capone) |
| 25 Oct 1931 | George Washington Bridge opens between Upper Manhattan and Fort Lee | Fixed | A second road from New Jersey into Manhattan | [George Washington Bridge](https://en.wikipedia.org/wiki/George_Washington_Bridge) |
| 15 Nov 1931 | Bayonne Bridge opens between Bayonne and Staten Island | Fixed | A third road from New Jersey to Staten Island | [Bayonne Bridge](https://en.wikipedia.org/wiki/Bayonne_Bridge) |
| 1932–34 | Lansky moves money to Swiss accounts; a Swiss bank-secrecy law follows in 1934 | Background | Offshore laundering exists from the start | [Meyer Lansky](https://en.wikipedia.org/wiki/Meyer_Lansky) |
| 1932–37 | Anthony Anastasio takes Brooklyn's Local 1814 of the longshoremen's union in 1932, and six Brooklyn locals by 1937 | Background | The waterfront's hold on the docks (§7.2) | [Anthony Anastasio](https://en.wikipedia.org/wiki/Anthony_Anastasio) |
| 1932 | The Pulaski Skyway opens, the last link of the road from the south into the Holland Tunnel | Fixed | A faster road for Manhattan's imports (§7.2) | [Pulaski Skyway](https://en.wikipedia.org/wiki/Pulaski_Skyway) |
| 8 Feb 1932 | Mad Dog Coll is shot dead in a drugstore phone booth | Background | The hired gun Maranzano sent after Luciano | [Mad Dog Coll](https://en.wikipedia.org/wiki/Mad_Dog_Coll) |
| 1 Sep 1932 | Mayor Jimmy Walker resigns during the Seabury investigation | Fixed | City Hall changes hands; bribes reset | [Jimmy Walker](https://en.wikipedia.org/wiki/Jimmy_Walker) |
| 7 Apr 1933 | The Cullen–Harrison Act makes low-alcohol beer and wine legal | Fixed | Beer turns legal eight months before liquor | [Cullen–Harrison Act](https://en.wikipedia.org/wiki/Cullen%E2%80%93Harrison_Act) |
| 5 Dec 1933 | Repeal: the Twenty-first Amendment ends national Prohibition | Fixed | Liquor moves to the white market: licensed bars and distributors | [Twenty-first Amendment to the United States Constitution](https://en.wikipedia.org/wiki/Twenty-first_Amendment_to_the_United_States_Constitution) |

### Act II. The Reformers (1934–1938)

| Date | What happened | Kind | In the game | Source |
|---|---|---|---|---|
| 1934 | La Guardia seizes Costello's slot machines and dumps them in the river | Fixed | Slot machines become contraband | [Fiorello La Guardia](https://en.wikipedia.org/wiki/Fiorello_La_Guardia) |
| 1 Jan 1934 | Fiorello La Guardia becomes mayor | Fixed | The reform era begins | [Fiorello La Guardia](https://en.wikipedia.org/wiki/Fiorello_La_Guardia) |
| 1934 | New York sets up the State Liquor Authority to license and regulate alcohol | Fixed | Bars and distributors need state licences, which can be bribed for | [Alcohol laws of New York](https://en.wikipedia.org/wiki/Alcohol_laws_of_New_York) |
| 26 Jun 1934 | National Firearms Act taxes and registers machine guns, sawn-off rifles and shotguns and silencers; ordinary pistols and long guns are left out | Fixed | Thompsons leave the gun shops; automatic weapons go black market | [National Firearms Act](https://en.wikipedia.org/wiki/National_Firearms_Act) |
| 1935 | Thomas Dewey is appointed special prosecutor against organized crime | Fixed | Trials get harder to fix in Manhattan | [Thomas E. Dewey](https://en.wikipedia.org/wiki/Thomas_E._Dewey) |
| 1935–37 | A Maranzano associate is murdered after plotting to take over the Newark family (1935); D'Amico flees after an attempt on his life ordered by Profaci (1937), and the Commission divides his territory among the five families and the Elizabeth family | Flexible | New Jersey stays neutral ground; on the sixth-family route, the five families come for yours (§3.9) | [Gaspare D'Amico](https://en.wikipedia.org/wiki/Gaspare_D%27Amico) |
| 23 Oct 1935 | Dutch Schultz is shot in Newark's Palace Chop House, after the Commission rejects his plan to kill Dewey | Flexible | Harlem and Bronx numbers open up | [Dutch Schultz](https://en.wikipedia.org/wiki/Dutch_Schultz) |
| 21 Dec 1935 | At the new Bronx Terminal Market, La Guardia bans artichokes citywide to break the price Ciro Terranova's racket had set | Fixed | Rackets in food markets draw the mayor | [Bronx Terminal Market](https://en.wikipedia.org/wiki/Bronx_Terminal_Market); [Ciro Terranova](https://en.wikipedia.org/wiki/Ciro_Terranova) |
| 1936 | Lansky has gambling operations in Florida and Cuba | Background | Lansky's Havana venture, whose parts go on sale in Act III (§3.12) | [Meyer Lansky](https://en.wikipedia.org/wiki/Meyer_Lansky) |
| 7 Jun 1936 | Luciano is convicted of compulsory prostitution | Flexible | Manhattan's Don is going to prison | [Lucky Luciano](https://en.wikipedia.org/wiki/Lucky_Luciano) |
| 18 Jun 1936 | Luciano is sentenced to 30 to 50 years and runs the family from prison through acting boss Vito Genovese | Flexible | The acting boss's seat: your first chance to run Manhattan | [Vito Genovese](https://en.wikipedia.org/wiki/Vito_Genovese); [Frank Costello](https://en.wikipedia.org/wiki/Frank_Costello) |
| 11 Jul 1936 | Triborough Bridge opens, linking Manhattan, the Bronx and Queens | Fixed | New road links between three boroughs | [Robert F. Kennedy Bridge](https://en.wikipedia.org/wiki/Robert_F._Kennedy_Bridge) |
| 1930s–70s | The French Connection carries heroin through France to the United States, from the 1930s to its peak in the 1960s | Background | Heroin supply for the docks and cutting labs | [French Connection](https://en.wikipedia.org/wiki/French_Connection) |
| 1937 | Bernard Fantus opens one of the first hospital blood banks in the United States, at Cook County Hospital in Chicago | Fixed | Hospitals can reach level 2, a blood bank (§10.6) | [Blood bank](https://en.wikipedia.org/wiki/Blood_bank) |
| 10 Jan 1937 | Vito Genovese, acting boss, flees to Italy fearing a murder prosecution; Luciano names his consigliere, Frank Costello, acting boss | Flexible | The acting boss's seat opens again | [Vito Genovese](https://en.wikipedia.org/wiki/Vito_Genovese); [Frank Costello](https://en.wikipedia.org/wiki/Frank_Costello) |
| 1937 | With Genovese gone to Italy, Costello makes Willie Moretti Manhattan's underboss | Flexible | Manhattan's senior underboss seat (§2.1) | [Willie Moretti](https://en.wikipedia.org/wiki/Willie_Moretti) |
| 1937 | The Haas Act creates taxi medallions, capping licences at 16,900, a number that dwindles to 11,787 | Fixed | Medallions go to whoever runs the cabs, or has bought City Hall (§7.5) | [Taxis of New York City](https://en.wikipedia.org/wiki/Taxis_of_New_York_City) |
| 1937 | Burlesque theaters lose their licences and close | Fixed | Nightlife fronts must change type | [Minsky's Burlesque](https://en.wikipedia.org/wiki/Minsky%27s_Burlesque) |
| 1937 | The city's municipal incinerators peak at 21 plants | Fixed | City plants burn much of the garbage, so landfill space matters less early | [Fresh Kills Landfill](https://en.wikipedia.org/wiki/Fresh_Kills_Landfill) |
| 2 Aug 1937 | Marihuana Tax Act puts cannabis under federal control | Fixed | Weed becomes a federal crime | [Marihuana Tax Act of 1937](https://en.wikipedia.org/wiki/Marihuana_Tax_Act_of_1937) |
| 1937 | Work on LaGuardia Airport begins, backed by the WPA; it costs New York City $23 million | Fixed | Queens can lobby for the airport | [LaGuardia Airport](https://en.wikipedia.org/wiki/LaGuardia_Airport) |
| 1937 | Queens College opens | Fixed | Queens' university | [Queens College, City University of New York](https://en.wikipedia.org/wiki/Queens_College%2C_City_University_of_New_York) |
| 1 Dec 1937 | Lepke Buchalter is indicted for smuggling heroin | Background | Heroin's first big federal case | [Lepke Buchalter](https://en.wikipedia.org/wiki/Lepke_Buchalter) |
| 1937 | Lincoln Tunnel opens between Midtown Manhattan and Weehawken | Fixed | Another road out of New Jersey | [Lincoln Tunnel](https://en.wikipedia.org/wiki/Lincoln_Tunnel) |
| 1938 | Tammany leader James Hines is accused of protecting Schultz's policy racket; the first trial ends in a mistrial, and Dewey later gets him convicted on 13 counts of racketeering | Background | A bought politician can be exposed (§8.6) | [James Joseph Hines](https://en.wikipedia.org/wiki/James_Joseph_Hines) |
| 30 Jun 1938 | Federal Firearms Act requires gun makers and dealers to hold a federal licence, keep customer records and refuse sales to convicted felons | Fixed | Gun shops stay open but keep records; straw buyers appear | [Federal Firearms Act of 1938](https://en.wikipedia.org/wiki/Federal_Firearms_Act_of_1938) |
| Oct 1938 | The Supreme Court refuses to review Luciano's case, and Costello becomes boss; Luciano keeps great influence from prison | Flexible | Manhattan's acting boss becomes Don | [Frank Costello](https://en.wikipedia.org/wiki/Frank_Costello) |

### Act III. World of Tomorrow (1939–1945)

| Date | What happened | Kind | In the game | Source |
|---|---|---|---|---|
| Apr 1939 | The Major Deegan's first section opens, from the Triborough Bridge to the Grand Concourse | Fixed | A road into the Bronx (§7.2) | [Interstate 87 (New York)](https://en.wikipedia.org/wiki/Interstate_87_%28New_York%29) |
| 29 Apr 1939 | Bronx–Whitestone Bridge opens | Fixed | Bronx–Queens link | [Bronx–Whitestone Bridge](https://en.wikipedia.org/wiki/Bronx%E2%80%93Whitestone_Bridge) |
| 30 Apr 1939 | The World's Fair opens at Flushing Meadows (1939–40) | Fixed | A temporary boom in Queens | [1939 New York World's Fair](https://en.wikipedia.org/wiki/1939_New_York_World%27s_Fair) |
| 14 Jul 1939 | Pete Panto, a longshoreman leading a revolt against the union's leaders, disappears; his body is found in a lime pit in Lyndhurst, New Jersey, in 1941 | Background | The waterfront kills its opposition (§7.2) | [Pete Panto](https://en.wikipedia.org/wiki/Pete_Panto) |
| 2 Dec 1939 | LaGuardia Airport opens to airline traffic | Fixed | The airport special interest goes live | [LaGuardia Airport](https://en.wikipedia.org/wiki/LaGuardia_Airport) |
| 1940–67 | Police require cabaret cards for nightclub performers and staff | Fixed | Nightlife staff need cards: another bribe point | [New York City Cabaret Law](https://en.wikipedia.org/wiki/New_York_City_Cabaret_Law) |
| 1940 | Saratoga Race Course installs its first parimutuel betting machines | Fixed | Track betting grows; the Upstate expansion's racing (§3.12) | [Saratoga Race Course](https://en.wikipedia.org/wiki/Saratoga_Race_Course) |
| 10 Nov 1940 | The Copacabana nightclub opens on East 60th Street | Background | Postwar nightclub glamour | [Copacabana (nightclub)](https://en.wikipedia.org/wiki/Copacabana_%28nightclub%29) |
| 15 Nov 1940 | Queens–Midtown Tunnel opens | Fixed | Queens–Manhattan link | [Queens–Midtown Tunnel](https://en.wikipedia.org/wiki/Queens%E2%80%93Midtown_Tunnel) |
| 1940–41 | Murder, Inc. is exposed when Abe Reles turns informant | Fixed | The hired-gun market collapses | [Murder, Inc.](https://en.wikipedia.org/wiki/Murder%2C_Inc.) |
| 1942–45 | Wartime rationing of food, tires, gasoline and cars; no new civilian cars | Fixed | Black-market premiums on food and cars | [Rationing in the United States](https://en.wikipedia.org/wiki/Rationing_in_the_United_States) |
| 1942–45 | Operation Underworld: Naval Intelligence works with the mob to secure the docks | Background | Dock cooperation brings relief from waterfront heat | [Operation Underworld](https://en.wikipedia.org/wiki/Operation_Underworld) |
| 14 Mar 1942 | The first patient is treated for streptococcal sepsis with US-made penicillin | Fixed | Hospitals can reach level 3, penicillin (§10.6) | [Penicillin](https://en.wikipedia.org/wiki/Penicillin) |
| 1942–45 | The Brooklyn Navy Yard reaches 75,000 workers | Fixed | War contracts in Brooklyn | [Brooklyn Navy Yard](https://en.wikipedia.org/wiki/Brooklyn_Navy_Yard) |
| 1943 | The Allies invade Sicily; with the Fascist regime's collapse the Mafia re-establishes itself | Fixed | The old country's hunt can rise to its top level (§3.9) | [Cesare Mori](https://en.wikipedia.org/wiki/Cesare_Mori) |
| 1943 | A recorded call is released in which Thomas Aurelio, a Tammany associate running for the state's Supreme Court, pledges loyalty to Costello | Background | A bought politician can be exposed (§8.6) | [Tammany Hall](https://en.wikipedia.org/wiki/Tammany_Hall) |
| 4 Mar 1944 | Lepke Buchalter is executed, the only top boss ever put to death | Background | The state can kill a boss | [Lepke Buchalter](https://en.wikipedia.org/wiki/Lepke_Buchalter) |

### Act IV. The Boom (1946–1957)

| Date | What happened | Kind | In the game | Source |
|---|---|---|---|---|
| 1946–50 | William O'Dwyer is mayor, until he resigns amid police-corruption investigations | Fixed | City Hall that can be bought, then a scandal | [William O'Dwyer](https://en.wikipedia.org/wiki/William_O%27Dwyer) |
| 1946 | Luciano's sentence is commuted and he is deported to Italy | Flexible | A Don's exile; deportation risk is real | [Lucky Luciano](https://en.wikipedia.org/wiki/Lucky_Luciano) |
| 1944–46 | Wartime salvage closes nine incinerators; by 1946 only ten remain, at half the 1937 capacity | Fixed | More garbage goes to landfill, which sets up Fresh Kills | [Fresh Kills Landfill](https://en.wikipedia.org/wiki/Fresh_Kills_Landfill) |
| 25 Jun 1946 | A fire at St. George kills three and destroys the Staten Island ferry's slips for Manhattan; the 39th Street ferry to Brooklyn is suspended and never resumes | Fixed | Staten Island's direct way to Brooklyn narrows to the 69th Street boats until 1964 (§7.2) | [Staten Island Ferry](https://en.wikipedia.org/wiki/Staten_Island_Ferry) |
| Dec 1946 | Bugsy Siegel opens the Flamingo in Las Vegas | Background | Casino know-how outside New York | [Bugsy Siegel](https://en.wikipedia.org/wiki/Bugsy_Siegel) |
| 20 Jun 1947 | Bugsy Siegel is killed | Background | Las Vegas changes hands (§3.12) | [Bugsy Siegel](https://en.wikipedia.org/wiki/Bugsy_Siegel) |
| 1948 | Fresh Kills Landfill opens on Staten Island | Fixed | Staten Island's landfill becomes every borough's problem | [Fresh Kills Landfill](https://en.wikipedia.org/wiki/Fresh_Kills_Landfill) |
| 1948 | The Port Authority takes over Port Newark and Newark Airport and modernizes them | Fixed | Port Newark grows | [Port Newark–Elizabeth Marine Terminal](https://en.wikipedia.org/wiki/Port_Newark%E2%80%93Elizabeth_Marine_Terminal) |
| 31 Jul 1948 | Idlewild Airport opens in Queens | Fixed | Queens' second airport | [John F. Kennedy International Airport](https://en.wikipedia.org/wiki/John_F._Kennedy_International_Airport) |
| 1949 | The Housing Act of 1949 funds slum clearance (Title I) | Fixed | Slum-clearance city contracts | [Housing Act of 1949](https://en.wikipedia.org/wiki/Housing_Act_of_1949) |
| 25 May 1950 | Brooklyn–Battery Tunnel opens | Fixed | Brooklyn–Manhattan link | [Brooklyn–Battery Tunnel](https://en.wikipedia.org/wiki/Brooklyn%E2%80%93Battery_Tunnel) |
| Feb 1951 | Tommy Gagliano dies; Tommy Lucchese leads the Bronx family | Flexible | The Bronx Don seat opens | [Tommy Lucchese](https://en.wikipedia.org/wiki/Tommy_Lucchese) |
| 1950–51 | The Kefauver Committee's hearings are televised | Fixed | A spike in public exposure | [United States Senate Special Committee to Investigate Crime in Interstate Commerce](https://en.wikipedia.org/wiki/United_States_Senate_Special_Committee_to_Investigate_Crime_in_Interstate_Commerce) |
| 19 Apr 1951 | Vincent Mangano disappears and his brother is found dead; Anastasia takes over | Flexible | Staten Island's Don seat opens, by coup; if the underboss takes it, the waterfront's docks become the family's | [Vincent Mangano](https://en.wikipedia.org/wiki/Vincent_Mangano) |
| 1951 | Anastasia, now boss, makes Frank Scalice his underboss | Flexible | Staten Island's senior underboss seat (§2.1) | [Frank Scalice](https://en.wikipedia.org/wiki/Frank_Scalice) |
| 4 Oct 1951 | Willie Moretti is shot in a New Jersey restaurant | Background | Jersey violence and the Commission | [Willie Moretti](https://en.wikipedia.org/wiki/Willie_Moretti) |
| 5 Nov 1951 | The New Jersey Turnpike opens | Fixed | A faster road into New Jersey (§7.2) | [New Jersey Turnpike](https://en.wikipedia.org/wiki/New_Jersey_Turnpike) |
| 1953 | The Waterfront Commission of New York Harbor is created by a New York–New Jersey compact | Fixed | Heat on every pier, and the waterfront's boycotts end | [Waterfront Commission of New York Harbor](https://en.wikipedia.org/wiki/Waterfront_Commission_of_New_York_Harbor) |
| 12 Nov 1954 | Ellis Island closes | Fixed | Recruiting moves to the airport | [Ellis Island](https://en.wikipedia.org/wiki/Ellis_Island) |
| 1956–59 | Aqueduct Racetrack closes in 1956 and reopens rebuilt on 14 September 1959 | Fixed | The racetrack special interest pauses, then grows | [Aqueduct Racetrack](https://en.wikipedia.org/wiki/Aqueduct_Racetrack) |
| 26 Apr 1956 | The Ideal X carries the first container shipment from Port Newark | Fixed | Containers raise Port Newark and squeeze the old piers | [SS Ideal X](https://en.wikipedia.org/wiki/SS_Ideal_X) |
| 29 Jun 1956 | The Federal-Aid Highway Act funds the Interstate highways | Fixed | Highway contracts; slums along new routes | [Federal-Aid Highway Act of 1956](https://en.wikipedia.org/wiki/Federal-Aid_Highway_Act_of_1956) |
| 2 May 1957 | Frank Costello survives a shot to the head and steps down; Genovese takes Manhattan | Flexible | Manhattan's Don seat changes by force | [Frank Costello](https://en.wikipedia.org/wiki/Frank_Costello) |
| 17 Jun 1957 | Frank Scalice is shot dead at a vegetable market in the Bronx, for selling memberships in the family; Carlo Gambino becomes Anastasia's underboss | Flexible | Staten Island's underboss seat changes (§2.1) | [Frank Scalice](https://en.wikipedia.org/wiki/Frank_Scalice) |
| 25 Oct 1957 | Albert Anastasia is killed in a hotel barber shop; Carlo Gambino takes over | Flexible | Staten Island's Don seat opens again | [Albert Anastasia](https://en.wikipedia.org/wiki/Albert_Anastasia) |
| 14 Nov 1957 | Police raid the Apalachin meeting of bosses; the FBI takes the Mafia seriously | Fixed | Federal investigations of whole families | [Apalachin meeting](https://en.wikipedia.org/wiki/Apalachin_meeting) |
| 1957–76 | The books are closed: no new members are made | Background | The optional closed-books setting | [Made man](https://en.wikipedia.org/wiki/Made_man) |

### Act V. The Commission (1958–1970)

| Date | What happened | Kind | In the game | Source |
|---|---|---|---|---|
| 1958 | The Dodgers leave Brooklyn; Ebbets Field is demolished in 1960 | Fixed | Brooklyn land opens up | [Ebbets Field](https://en.wikipedia.org/wiki/Ebbets_Field) |
| 1959 | After the Cuban revolution, Lansky's Havana businesses are nationalized and shut down | Fixed | The Havana expansion closes, and its parts are lost (§3.12) | [Meyer Lansky](https://en.wikipedia.org/wiki/Meyer_Lansky) |
| 1959 | Genovese is convicted on narcotics charges | Flexible | Manhattan run from prison | [Vito Genovese](https://en.wikipedia.org/wiki/Vito_Genovese) |
| 1960s–early 90s | Times Square's decline: go-go bars, sex shops and peep shows | Fixed | Nightlife's seediest era | [Times Square](https://en.wikipedia.org/wiki/Times_Square) |
| 11 Jan 1961 | Throgs Neck Bridge opens | Fixed | Bronx–Queens link | [Throgs Neck Bridge](https://en.wikipedia.org/wiki/Throgs_Neck_Bridge) |
| 1961–63 | The Gallo brothers revolt against Profaci | Flexible | A capo revolt in Brooklyn | [Joe Gallo](https://en.wikipedia.org/wiki/Joe_Gallo) |
| 1962 | Bellevue opens the first intensive care unit in a New York City public hospital | Fixed | Hospitals can reach level 4, an intensive care unit (§10.6) | [Bellevue Hospital](https://en.wikipedia.org/wiki/Bellevue_Hospital) |
| 26 Jan 1962 | Luciano dies in Naples | Background | The founder is gone | [Lucky Luciano](https://en.wikipedia.org/wiki/Lucky_Luciano) |
| 6 Jun 1962 | Joe Profaci dies of cancer; Magliocco succeeds him | Flexible | Brooklyn's Don seat opens | [Joe Profaci](https://en.wikipedia.org/wiki/Joe_Profaci) |
| 1963 | Joseph Colombo becomes boss in Brooklyn after Magliocco | Flexible | Brooklyn's Don seat again | [Joseph Colombo](https://en.wikipedia.org/wiki/Joseph_Colombo) |
| 1 Mar 1963 | Anthony Anastasio dies; Anthony Scotto succeeds him on the waterfront | Flexible | The waterfront changes hands (§7.2) | [Anthony Anastasio](https://en.wikipedia.org/wiki/Anthony_Anastasio) |
| Sep–Oct 1963 | Joseph Valachi testifies before Congress about Cosa Nostra | Fixed | Family secrets exposed | [Joseph Valachi](https://en.wikipedia.org/wiki/Joseph_Valachi) |
| 1963 | The Cross Bronx Expressway is completed | Fixed | Slums along its route | [Robert Moses](https://en.wikipedia.org/wiki/Robert_Moses) |
| 24 Dec 1963 | Idlewild is renamed John F. Kennedy International Airport | Fixed | The Queens airport's new name | [John F. Kennedy International Airport](https://en.wikipedia.org/wiki/John_F._Kennedy_International_Airport) |
| 1964–65 | The second World's Fair at Flushing Meadows | Fixed | Another Queens boom | [1964 New York World's Fair](https://en.wikipedia.org/wiki/1964_New_York_World%27s_Fair) |
| 1964–68 | The Banana War: Bonanno vanishes and his family splits | Flexible | A coalition against an ambitious Don | [Bonanno crime family](https://en.wikipedia.org/wiki/Bonanno_crime_family) |
| 21 Nov 1964 | Verrazzano–Narrows Bridge opens between Staten Island and Brooklyn | Fixed | Staten Island's first road link to the city | [Verrazzano–Narrows Bridge](https://en.wikipedia.org/wiki/Verrazzano%E2%80%93Narrows_Bridge) |
| 3 Oct 1965 | The Hart–Celler Act ends national-origin quotas | Fixed | A new wave of immigrant recruits | [Hart–Celler Act](https://en.wikipedia.org/wiki/Hart%E2%80%93Celler_Act) |
| 1966 | Brooklyn Navy Yard closes | Fixed | War contracts end | [Brooklyn Navy Yard](https://en.wikipedia.org/wiki/Brooklyn_Navy_Yard) |
| 16 Mar 1966 | Cook County Hospital in Chicago opens the first civilian shock trauma unit | Fixed | Hospitals can reach level 5, a shock trauma unit (§10.6) | [Trauma center](https://en.wikipedia.org/wiki/Trauma_center) |
| 1967 | The New York state lottery begins | Fixed | Legal competition for the numbers | [New York Lottery](https://en.wikipedia.org/wiki/New_York_Lottery) |
| 13 Jul 1967 | Tommy Lucchese dies; Anthony Corallo leads the Bronx family | Flexible | The Bronx Don seat opens | [Tommy Lucchese](https://en.wikipedia.org/wiki/Tommy_Lucchese) |
| 22 Nov 1967 | Ferry service from Hoboken Terminal to lower Manhattan ends | Fixed | The Hudson ferry's first franchise ends (§8.5) | [Hoboken Terminal](https://en.wikipedia.org/wiki/Hoboken_Terminal) |
| Feb 1968 | The FBI arrests Gotti for an Idlewild cargo hijacking | Background | Truck and air-cargo hijacks (§6.6) | [John Gotti](https://en.wikipedia.org/wiki/John_Gotti) |
| 1968 | The Federal Bureau of Narcotics is merged into a new bureau | Fixed | Narcotics enforcement reorganized | [Federal Bureau of Narcotics](https://en.wikipedia.org/wiki/Federal_Bureau_of_Narcotics) |
| 1968 | Title III of the Omnibus Crime Control Act sets rules for court-ordered wiretaps | Fixed | Phone orders can be tapped | [Omnibus Crime Control and Safe Streets Act of 1968](https://en.wikipedia.org/wiki/Omnibus_Crime_Control_and_Safe_Streets_Act_of_1968) |
| 22 Oct 1968 | The Gun Control Act ends mail-order gun sales and limits interstate sales to licensed dealers | Fixed | Out-of-state guns get harder; licensed makers face stricter rules | [Gun Control Act of 1968](https://en.wikipedia.org/wiki/Gun_Control_Act_of_1968) |
| 14 Feb 1969 | Vito Genovese dies in prison | Flexible | Manhattan's Don seat opens | [Vito Genovese](https://en.wikipedia.org/wiki/Vito_Genovese) |
| Late 1960s | The rail terminals on the Jersey City waterfront and their ferries to Manhattan close after the railroads' bankruptcies | Background | Background only: the game leaves out the railroad ferries (§2.5) | [Jersey City, New Jersey](https://en.wikipedia.org/wiki/Jersey_City%2C_New_Jersey) |
| 1970–72 | The Knapp Commission investigates police corruption | Fixed | Police bribes get riskier | [Knapp Commission](https://en.wikipedia.org/wiki/Knapp_Commission) |
| 29 Jun 1970 | 50,000 people attend the first Italian Unity Day rally in Columbus Circle | Background | A family courts public perception in the open (§5.2) | [Italian-American Civil Rights League](https://en.wikipedia.org/wiki/Italian-American_Civil_Rights_League) |
| Sep 1970 | Newark's former mayor Hugh Addonizio is sentenced to ten years in federal prison, convicted of conspiracy and extortion | Background | A bought politician's fall brings heat on the families he served (§8.6) | [Hugh J. Addonizio](https://en.wikipedia.org/wiki/Hugh_J._Addonizio) |
| 1970 | RICO lets prosecutors charge the leaders of an ongoing criminal organization | Fixed | The campaign's finale | [Racketeer Influenced and Corrupt Organizations Act](https://en.wikipedia.org/wiki/Racketeer_Influenced_and_Corrupt_Organizations_Act) |
| 26 Oct 1970 | The Bank Secrecy Act requires banks to report large cash deposits | Fixed | Laundering through banks gets harder | [Bank Secrecy Act](https://en.wikipedia.org/wiki/Bank_Secrecy_Act) |
| 1970 | The Controlled Substances Act sorts drugs into schedules | Fixed | Federal drug law takes its modern shape | [Controlled Substances Act](https://en.wikipedia.org/wiki/Controlled_Substances_Act) |

### Empire (1971 on)

| Date | What happened | Kind | In the game | Source |
|---|---|---|---|---|
| 1971 | The federal Witness Protection Program begins | Fixed | Informants have somewhere to go | [United States Federal Witness Protection Program](https://en.wikipedia.org/wiki/United_States_Federal_Witness_Protection_Program) |
| 8 Apr 1971 | Off-track betting opens in New York City | Fixed | Legal competition for bookmakers | [Off-track betting in New York](https://en.wikipedia.org/wiki/Off-track_betting_in_New_York) |
| 28 Jun 1971 | Joseph Colombo is shot at an Italian-American Civil Rights League rally | Flexible | Brooklyn's Don falls | [Joseph Colombo](https://en.wikipedia.org/wiki/Joseph_Colombo) |
| 7 Apr 1972 | Joe Gallo is killed in Umberto's Clam House | Flexible | Brooklyn's feud ends | [Joe Gallo](https://en.wikipedia.org/wiki/Joe_Gallo) |
| 1975 | New York City's fiscal crisis | Fixed | City assets and contracts come cheap | [1975 New York City fiscal crisis](https://en.wikipedia.org/wiki/1975_New_York_City_fiscal_crisis) |
| 1970s | Shipping moves from the Manhattan and Brooklyn piers to the container docks of Staten Island and New Jersey | Fixed | Manhattan's and Brooklyn's docks lose their trade, and Staten Island's gains (§7.2) | [International Longshoremen's Association](https://en.wikipedia.org/wiki/International_Longshoremen%27s_Association) |
| 1976–81 | FBI agent Joseph Pistone infiltrates the Bonanno family as "Donnie Brasco" | Background | A planted agent: espionage against families | [Joseph D. Pistone](https://en.wikipedia.org/wiki/Joseph_D._Pistone) |
| 15 Oct 1976 | Carlo Gambino dies; Paul Castellano succeeds him | Flexible | Staten Island's Don seat opens | [Carlo Gambino](https://en.wikipedia.org/wiki/Carlo_Gambino) |
| 2 Nov 1976 | New Jersey voters allow casinos in Atlantic City | Fixed | The New Jersey endgame begins | [Atlantic City, New Jersey](https://en.wikipedia.org/wiki/Atlantic_City%2C_New_Jersey) |
| 1977 | New York decriminalizes possession of small amounts of marijuana | Fixed | Weed's first step toward legal | [Cannabis in New York](https://en.wikipedia.org/wiki/Cannabis_in_New_York) |
| 26 May 1978 | Resorts opens Atlantic City's first legal casino | Fixed | Legal casinos next door | [Atlantic City, New Jersey](https://en.wikipedia.org/wiki/Atlantic_City%2C_New_Jersey) |
| 11 Dec 1978 | The Lufthansa heist at Kennedy Airport takes about $5.875 million | Flexible | Air-cargo heists | [Lufthansa heist](https://en.wikipedia.org/wiki/Lufthansa_heist) |
| 1979 | The FBI's Operation Strawman exposes the mob's skim at the Tropicana in Las Vegas | Fixed | Las Vegas's parts are lost (§3.12) | [Tropicana Las Vegas](https://en.wikipedia.org/wiki/Tropicana_Las_Vegas) |
| 12 Jul 1979 | Carmine Galante is killed in Brooklyn | Flexible | Fights over the drug trade | [Carmine Galante](https://en.wikipedia.org/wiki/Carmine_Galante) |
| 21 Mar 1980 | Philadelphia boss Angelo Bruno is killed | Background | Atlantic City's outfit turns violent | [Angelo Bruno](https://en.wikipedia.org/wiki/Angelo_Bruno) |
| 1985–90s | Crack spreads; in 1985 the New York Times reports crack use in the Bronx | Fixed | Cocaine's peak and its violence | [Crack epidemic in the United States](https://en.wikipedia.org/wiki/Crack_epidemic_in_the_United_States) |
| 1985–87 | The Pizza Connection trial: $1.65 billion of heroin moved through pizza parlors between 1975 and 1984 | Fixed | Pizza shops as heroin fronts | [Pizza Connection Trial](https://en.wikipedia.org/wiki/Pizza_Connection_Trial) |
| 16 Dec 1985 | Paul Castellano is killed outside Sparks Steak House; John Gotti takes over | Flexible | Staten Island's Don seat by coup | [Paul Castellano](https://en.wikipedia.org/wiki/Paul_Castellano) |
| 19 May 1986 | The Firearm Owners Protection Act bans sales of newly made machine guns to civilians | Fixed | No new automatic weapons, legal or factory | [Firearm Owners Protection Act](https://en.wikipedia.org/wiki/Firearm_Owners_Protection_Act) |
| 1986 | NY Waterway opens a ferry route from Weehawken to Pier 78 in Midtown Manhattan | Fixed | The Hudson ferry's second franchise is bid (§8.5) | [NY Waterway](https://en.wikipedia.org/wiki/NY_Waterway) |
| 27 Oct 1986 | The Money Laundering Control Act makes laundering a federal crime | Fixed | Laundering itself is now the crime | [Money Laundering Control Act](https://en.wikipedia.org/wiki/Money_Laundering_Control_Act) |
| 1985–86 | The Commission Trial convicts the heads of three families | Fixed | Dons removed by prosecution | [Mafia Commission Trial](https://en.wikipedia.org/wiki/Mafia_Commission_Trial) |
| 1990 | The city's last municipal incinerator closes | Fixed | All garbage now goes to landfill or out of the city | [New York City waste management system](https://en.wikipedia.org/wiki/New_York_City_waste_management_system) |
| 2 Apr 1992 | John Gotti is convicted after his underboss testifies | Flexible | Informants at the top | [John Gotti](https://en.wikipedia.org/wiki/John_Gotti) |
| 1993 on | Times Square revives as Morgan Stanley buys 1585 Broadway (1993) and 42nd Street is redeveloped | Fixed | The white market's peak | [Times Square](https://en.wikipedia.org/wiki/Times_Square) |
| 1993–94 | The Brady Act requires background checks at licensed dealers (from February 1994) | Fixed | Straw buyers and the Iron Pipeline matter more | [Brady Handgun Violence Prevention Act](https://en.wikipedia.org/wiki/Brady_Handgun_Violence_Prevention_Act) |
| 1994–2004 | The federal assault weapons ban | Fixed | Some guns leave the shops for ten years | [Federal Assault Weapons Ban](https://en.wikipedia.org/wiki/Federal_Assault_Weapons_Ban) |
| 1996 | The city's Trade Waste Commission takes on the carting cartel | Fixed | Garbage's black-market value ends | [New York City Business Integrity Commission](https://en.wikipedia.org/wiki/New_York_City_Business_Integrity_Commission); [New York City waste management system](https://en.wikipedia.org/wiki/New_York_City_waste_management_system) |
| 1997 | The Staten Island Ferry becomes fare-free | Background | The Ferry's toll income ends | [Staten Island Ferry](https://en.wikipedia.org/wiki/Staten_Island_Ferry) |

### After the sandbox's main span (background)

| Date | What happened | Kind | In the game | Source |
|---|---|---|---|---|
| 2001 | Fresh Kills Landfill closes | Background | Background only | [Fresh Kills Landfill](https://en.wikipedia.org/wiki/Fresh_Kills_Landfill) |
| Nov 2005 | The Fulton Fish Market moves to Hunts Point in the Bronx | Background | Background only | [Fulton Fish Market](https://en.wikipedia.org/wiki/Fulton_Fish_Market) |
| 2010 | New York City's off-track betting corporation closes (1971–2010) | Background | Background only | [Off-track betting in New York](https://en.wikipedia.org/wiki/Off-track_betting_in_New_York) |
| 2017 | New York City repeals the Cabaret Law | Background | Background only | [New York City Cabaret Law](https://en.wikipedia.org/wiki/New_York_City_Cabaret_Law) |
| 2018 | The Supreme Court strikes down the federal ban on sports betting; New Jersey takes legal bets | Background | Bookmaking's last legal turn | [Murphy v. National Collegiate Athletic Association](https://en.wikipedia.org/wiki/Murphy_v._National_Collegiate_Athletic_Association) |
| 2021 | New York legalizes recreational cannabis | Background | Weed's last legal turn | [Cannabis in New York](https://en.wikipedia.org/wiki/Cannabis_in_New_York) |

## Appendix B. Sources

All 649 sources were saved when read: 609 English Wikipedia articles, read through its public API and listed with the date of the revision read, and 40 other web pages, listed with the date they were read. Quotations in the text come from these saved copies. The 365 cited in the text are listed here; the 284 others, read to cross-check them, are listed in *Five-Families-of-New-York-sources-also-read.md*.

Other inputs: the design briefs and rulings of 8 to 22 December 2026, and the research into *The Godfather: Five Families* (§1.2).

### Cited in the text (365)

- [1932 Ford](https://en.wikipedia.org/wiki/1932_Ford), revision of 2026-10-19
- [1939 New York World's Fair](https://en.wikipedia.org/wiki/1939_New_York_World%27s_Fair), revision of 2026-11-07
- [1941 Ford](https://en.wikipedia.org/wiki/1941_Ford), revision of 2026-10-15
- [1964 New York World's Fair](https://en.wikipedia.org/wiki/1964_New_York_World%27s_Fair), revision of 2026-11-23
- [1975 New York City fiscal crisis](https://en.wikipedia.org/wiki/1975_New_York_City_fiscal_crisis), revision of 2026-11-30
- [65th Street Yard](https://en.wikipedia.org/wiki/65th_Street_Yard), revision of 2026-12-10
- [A Sicilian Message: the 1956 Commission meeting](https://asicilianmessage.substack.com/p/the-1956-commission-meeting), revision of 2026-12-13
- [Abner Zwillman](https://en.wikipedia.org/wiki/Abner_Zwillman), revision of 2026-10-18
- [Al Capone](https://en.wikipedia.org/wiki/Al_Capone), revision of 2026-12-04
- [Albert Anastasia](https://en.wikipedia.org/wiki/Albert_Anastasia), revision of 2026-11-25
- [Alcohol laws of New York](https://en.wikipedia.org/wiki/Alcohol_laws_of_New_York), revision of 2026-11-14
- [Alexander Hamilton Bridge](https://en.wikipedia.org/wiki/Alexander_Hamilton_Bridge), revision of 2026-11-23
- [Alexander's](https://en.wikipedia.org/wiki/Alexander%27s), revision of 2026-12-09
- [American Mafia](https://en.wikipedia.org/wiki/American_Mafia), revision of 2026-12-08
- [American Mafia history: Albert Anastasia](https://mafiahistory.us/a009/f_albertanastasia.html), revision of 2026-12-13
- [American Mafia history: the 1931 purge](https://mafiahistory.us/a052/f_purge.html), revision of 2026-12-13
- [Angelo Bruno](https://en.wikipedia.org/wiki/Angelo_Bruno), revision of 2026-10-05
- [Aniello Dellacroce](https://en.wikipedia.org/wiki/Aniello_Dellacroce), revision of 2026-10-05
- [Anthony Anastasio](https://en.wikipedia.org/wiki/Anthony_Anastasio), revision of 2026-10-05
- [Anthony Strollo](https://en.wikipedia.org/wiki/Anthony_Strollo), revision of 2026-11-16
- [Antique firearms](https://en.wikipedia.org/wiki/Antique_firearms), revision of 2026-10-07
- [Apalachin meeting](https://en.wikipedia.org/wiki/Apalachin_meeting), revision of 2026-11-23
- [Apple App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), revision of 2026-12-13
- [Aqueduct Racetrack](https://en.wikipedia.org/wiki/Aqueduct_Racetrack), revision of 2026-12-07
- [Arthur Kill Vertical Lift Bridge](https://en.wikipedia.org/wiki/Arthur_Kill_Vertical_Lift_Bridge), revision of 2026-12-10
- [Artificial intelligence and copyright](https://en.wikipedia.org/wiki/Artificial_intelligence_and_copyright), revision of 2026-12-02
- [Atlantic Avenue (New York City)](https://en.wikipedia.org/wiki/Atlantic_Avenue_%28New_York_City%29), revision of 2026-08-25
- [Atlantic City Conference](https://en.wikipedia.org/wiki/Atlantic_City_Conference), revision of 2026-10-08
- [Atlantic City, New Jersey](https://en.wikipedia.org/wiki/Atlantic_City%2C_New_Jersey), revision of 2026-11-24
- [Bamberger's](https://en.wikipedia.org/wiki/Bamberger%27s), revision of 2026-12-10
- [Bank Secrecy Act](https://en.wikipedia.org/wiki/Bank_Secrecy_Act), revision of 2026-07-17
- [Barry Popik: Iron Pipeline (I-95)](https://barrypopik.com/blog/iron_pipeline_i_95), revision of 2026-12-13
- [Bay Ridge Branch](https://en.wikipedia.org/wiki/Bay_Ridge_Branch), revision of 2026-11-07
- [Bayonne Bridge](https://en.wikipedia.org/wiki/Bayonne_Bridge), revision of 2026-11-12
- [Bayonne, New Jersey](https://en.wikipedia.org/wiki/Bayonne%2C_New_Jersey), revision of 2026-12-07
- [Bellevue Hospital](https://en.wikipedia.org/wiki/Bellevue_Hospital), revision of 2026-12-08
- [Berenice Abbott](https://en.wikipedia.org/wiki/Berenice_Abbott), revision of 2026-12-10
- [Beretta 92](https://en.wikipedia.org/wiki/Beretta_92), revision of 2026-10-02
- [BitLicense](https://en.wikipedia.org/wiki/BitLicense), revision of 2026-05-14
- [Blood bank](https://en.wikipedia.org/wiki/Blood_bank), revision of 2026-09-09
- [Bonanno crime family](https://en.wikipedia.org/wiki/Bonanno_crime_family), revision of 2026-12-10
- [Borscht Belt](https://en.wikipedia.org/wiki/Borscht_Belt), revision of 2026-12-11
- [Brady Handgun Violence Prevention Act](https://en.wikipedia.org/wiki/Brady_Handgun_Violence_Prevention_Act), revision of 2026-11-24
- [Brass knuckles](https://en.wikipedia.org/wiki/Brass_knuckles), revision of 2026-11-24
- [Bronx Terminal Market](https://en.wikipedia.org/wiki/Bronx_Terminal_Market), revision of 2026-11-07
- [Bronx–Whitestone Bridge](https://en.wikipedia.org/wiki/Bronx%E2%80%93Whitestone_Bridge), revision of 2026-11-23
- [Brooklyn](https://en.wikipedia.org/wiki/Brooklyn), revision of 2026-12-11
- [Brooklyn Bridge](https://en.wikipedia.org/wiki/Brooklyn_Bridge), revision of 2026-12-15
- [Brooklyn College](https://en.wikipedia.org/wiki/Brooklyn_College), revision of 2026-12-07
- [Brooklyn Navy Yard](https://en.wikipedia.org/wiki/Brooklyn_Navy_Yard), revision of 2026-11-23
- [Brooklyn–Battery Tunnel](https://en.wikipedia.org/wiki/Brooklyn%E2%80%93Battery_Tunnel), revision of 2026-12-02
- [Brooks 1890 Building, Long Island City](https://forgotten-ny.com/2026/05/brooks-1890-building-long-island-city/), revision of 2026-12-13
- [Brown v. Entertainment Merchants Association](https://en.wikipedia.org/wiki/Brown_v._Entertainment_Merchants_Association), revision of 2026-12-13
- [Buffalo crime family](https://en.wikipedia.org/wiki/Buffalo_crime_family), revision of 2026-12-08
- [Bugsy Siegel](https://en.wikipedia.org/wiki/Bugsy_Siegel), revision of 2026-11-26
- [Buick Roadmaster](https://en.wikipedia.org/wiki/Buick_Roadmaster), revision of 2026-11-05
- [Bulletproof vest](https://en.wikipedia.org/wiki/Bulletproof_vest), revision of 2026-12-11
- [C-4 (explosive)](https://en.wikipedia.org/wiki/C-4_%28explosive%29), revision of 2026-12-11
- [Cadillac Eldorado](https://en.wikipedia.org/wiki/Cadillac_Eldorado), revision of 2026-12-02
- [Cadillac Series 70](https://en.wikipedia.org/wiki/Cadillac_Series_70), revision of 2026-12-05
- [Cadillac Sixty Special](https://en.wikipedia.org/wiki/Cadillac_Sixty_Special), revision of 2026-09-17
- [Cadillac V-16](https://en.wikipedia.org/wiki/Cadillac_V-16), revision of 2026-11-21
- [Cannabis in New York](https://en.wikipedia.org/wiki/Cannabis_in_New_York), revision of 2026-11-28
- [Carlo Gambino](https://en.wikipedia.org/wiki/Carlo_Gambino), revision of 2026-11-12
- [Carlo's Bake Shop](https://en.wikipedia.org/wiki/Carlo%27s_Bake_Shop), revision of 2026-10-23
- [Carmine Galante](https://en.wikipedia.org/wiki/Carmine_Galante), revision of 2026-10-05
- [Castellammarese War](https://en.wikipedia.org/wiki/Castellammarese_War), revision of 2026-09-25
- [CBS News: Judge nixes ex-dictator's lawsuit against Call of Duty maker](https://www.cbsnews.com/news/judge-nixes-ex-dictators-lawsuit-against-call-of-duty-maker), revision of 2026-12-13
- [Cesare Mori](https://en.wikipedia.org/wiki/Cesare_Mori), revision of 2026-11-23
- [Chevrolet Bel Air](https://en.wikipedia.org/wiki/Chevrolet_Bel_Air), revision of 2026-12-15
- [Chevrolet Caprice](https://en.wikipedia.org/wiki/Chevrolet_Caprice), revision of 2026-11-08
- [Chevrolet Impala](https://en.wikipedia.org/wiki/Chevrolet_Impala), revision of 2026-12-10
- [Chevrolet Master](https://en.wikipedia.org/wiki/Chevrolet_Master), revision of 2026-09-06
- [Chevrolet Monte Carlo](https://en.wikipedia.org/wiki/Chevrolet_Monte_Carlo), revision of 2026-10-26
- [Ciro Terranova](https://en.wikipedia.org/wiki/Ciro_Terranova), revision of 2026-10-05
- [City College of New York](https://en.wikipedia.org/wiki/City_College_of_New_York), revision of 2026-12-10
- [Classic car](https://en.wikipedia.org/wiki/Classic_car), revision of 2026-12-05
- [Colombo crime family](https://en.wikipedia.org/wiki/Colombo_crime_family), revision of 2026-12-07
- [Colt AR-15](https://en.wikipedia.org/wiki/Colt_AR-15), revision of 2026-12-01
- [Colt Detective Special](https://en.wikipedia.org/wiki/Colt_Detective_Special), revision of 2026-10-23
- [Columbus Citizens Foundation](https://en.wikipedia.org/wiki/Columbus_Citizens_Foundation), revision of 2024-10-14
- [Controlled Substances Act](https://en.wikipedia.org/wiki/Controlled_Substances_Act), revision of 2026-12-03
- [Copacabana (nightclub)](https://en.wikipedia.org/wiki/Copacabana_%28nightclub%29), revision of 2026-12-09
- [Cotton Club](https://en.wikipedia.org/wiki/Cotton_Club), revision of 2026-12-08
- [Crack epidemic in the United States](https://en.wikipedia.org/wiki/Crack_epidemic_in_the_United_States), revision of 2026-11-27
- [Cullen–Harrison Act](https://en.wikipedia.org/wiki/Cullen%E2%80%93Harrison_Act), revision of 2025-07-30
- [Daniel P. O'Connell](https://en.wikipedia.org/wiki/Daniel_P._O%27Connell), revision of 2025-12-03
- [Davis Wright Tremaine: New York post-mortem right of publicity](https://www.dwt.com/insights/2020/12/new-york-post-mortem-right-of-publicity), revision of 2026-12-13
- [DeCavalcante crime family](https://en.wikipedia.org/wiki/DeCavalcante_crime_family), revision of 2026-12-08
- [Defonte's](https://en.wikipedia.org/wiki/Defonte%27s), revision of 2026-07-11
- [Delmonico's](https://en.wikipedia.org/wiki/Delmonico%27s), revision of 2026-10-31
- [Denino's Pizzeria and Tavern (NYC Tourism)](https://www.nyctourism.com/restaurants/deninos-pizzeria-tavern/), revision of 2026-12-13
- [Denino's Pizzeria and Tavern (Time Out)](https://www.timeout.com/new-york-kids/restaurants/deninos-pizzeria-tavern), revision of 2026-12-13
- [Duke Firearms Law: 1912 N.J. Laws 364](https://firearmslaw.duke.edu/laws/act-of-mar-28-1912-ch-225-c2a7c2a7-1-5-n-j-laws-364-364-66), revision of 2026-12-13
- [Duke Firearms Law: 1927 N.J. Laws 180-81](https://firearmslaw.duke.edu/laws/1927-n-j-laws-180-81-a-supplement-to-an-act-entitled-an-act-for-the-punishment-of-crimes-ch-95-c2a7c2a7-1-2), revision of 2026-12-13
- [Dutch Schultz](https://en.wikipedia.org/wiki/Dutch_Schultz), revision of 2026-11-10
- [Dynamite](https://en.wikipedia.org/wiki/Dynamite), revision of 2026-10-28
- [Ebbets Field](https://en.wikipedia.org/wiki/Ebbets_Field), revision of 2026-12-09
- [Elizabeth, New Jersey](https://en.wikipedia.org/wiki/Elizabeth%2C_New_Jersey), revision of 2026-12-06
- [Ellis Island](https://en.wikipedia.org/wiki/Ellis_Island), revision of 2026-12-09
- [Empire of Sin (video game)](https://en.wikipedia.org/wiki/Empire_of_Sin_%28video_game%29), revision of 2026-11-07
- [Empire State Building](https://en.wikipedia.org/wiki/Empire_State_Building), revision of 2026-11-26
- [Enoch L. Johnson](https://en.wikipedia.org/wiki/Enoch_L._Johnson), revision of 2026-11-27
- [Feast of San Gennaro](https://en.wikipedia.org/wiki/Feast_of_San_Gennaro), revision of 2026-04-20
- [Federal Assault Weapons Ban](https://en.wikipedia.org/wiki/Federal_Assault_Weapons_Ban), revision of 2026-12-01
- [Federal Bureau of Narcotics](https://en.wikipedia.org/wiki/Federal_Bureau_of_Narcotics), revision of 2026-10-02
- [Federal Firearms Act of 1938](https://en.wikipedia.org/wiki/Federal_Firearms_Act_of_1938), revision of 2026-01-18
- [Federal Reserve Bank of Minneapolis: Consumer Price Index, 1913-](https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-), revision of 2026-12-13
- [Federal-Aid Highway Act of 1956](https://en.wikipedia.org/wiki/Federal-Aid_Highway_Act_of_1956), revision of 2026-12-03
- [Fiorello La Guardia](https://en.wikipedia.org/wiki/Fiorello_La_Guardia), revision of 2026-12-02
- [Firearm Owners Protection Act](https://en.wikipedia.org/wiki/Firearm_Owners_Protection_Act), revision of 2026-12-07
- [Five Families](https://en.wikipedia.org/wiki/Five_Families), revision of 2026-12-02
- [Flamingo Las Vegas](https://en.wikipedia.org/wiki/Flamingo_Las_Vegas), revision of 2026-11-25
- [Floyd Bennett Field](https://en.wikipedia.org/wiki/Floyd_Bennett_Field), revision of 2026-11-23
- [Flushing Meadows–Corona Park](https://en.wikipedia.org/wiki/Flushing_Meadows%E2%80%93Corona_Park), revision of 2026-11-23
- [Ford Model A (1927–1932)](https://en.wikipedia.org/wiki/Ford_Model_A_%281927%E2%80%931932%29), revision of 2026-11-06
- [Ford Model T](https://en.wikipedia.org/wiki/Ford_Model_T), revision of 2026-12-05
- [Fort Lee, New Jersey](https://en.wikipedia.org/wiki/Fort_Lee%2C_New_Jersey), revision of 2026-12-06
- [Fortunoff](https://en.wikipedia.org/wiki/Fortunoff), revision of 2026-12-09
- [Foxhole (video game)](https://en.wikipedia.org/wiki/Foxhole_%28video_game%29), revision of 2026-10-22
- [Frank Costello](https://en.wikipedia.org/wiki/Frank_Costello), revision of 2026-11-13
- [Frank Scalice](https://en.wikipedia.org/wiki/Frank_Scalice), revision of 2026-09-05
- [Fraunces Tavern](https://en.wikipedia.org/wiki/Fraunces_Tavern), revision of 2026-11-29
- [French Connection](https://en.wikipedia.org/wiki/French_Connection), revision of 2026-11-20
- [Fresh Kills Landfill](https://en.wikipedia.org/wiki/Fresh_Kills_Landfill), revision of 2026-11-25
- [Fulton Fish Market](https://en.wikipedia.org/wiki/Fulton_Fish_Market), revision of 2026-08-30
- [Gaetano Reina](https://en.wikipedia.org/wiki/Gaetano_Reina), revision of 2026-09-20
- [Gage and Tollner](https://en.wikipedia.org/wiki/Gage_and_Tollner), revision of 2026-11-23
- [Gambino crime family](https://en.wikipedia.org/wiki/Gambino_crime_family), revision of 2026-12-08
- [Gaspare D'Amico](https://en.wikipedia.org/wiki/Gaspare_D%27Amico), revision of 2026-06-21
- [Genovese crime family](https://en.wikipedia.org/wiki/Genovese_crime_family), revision of 2026-12-10
- [George Washington Bridge](https://en.wikipedia.org/wiki/George_Washington_Bridge), revision of 2026-12-08
- [Giovanni Bonventre](https://en.wikipedia.org/wiki/Giovanni_Bonventre), revision of 2026-06-20
- [Glock](https://en.wikipedia.org/wiki/Glock), revision of 2026-12-12
- [Godot (game engine)](https://en.wikipedia.org/wiki/Godot_%28game_engine%29), revision of 2026-12-12
- [Goethals Bridge](https://en.wikipedia.org/wiki/Goethals_Bridge), revision of 2026-07-04
- [Gotham Gazette: Taxis](https://www.gothamgazette.com/transportation/2276-taxis), revision of 2026-12-13
- [Gottscheer Hall](https://en.wikipedia.org/wiki/Gottscheer_Hall), revision of 2026-10-15
- [Governor of New Jersey](https://en.wikipedia.org/wiki/Governor_of_New_Jersey), revision of 2026-12-04
- [Governor of New York](https://en.wikipedia.org/wiki/Governor_of_New_York), revision of 2026-11-29
- [Gravano v Take-Two Interactive Software (N.Y. 2018)](https://www.nycourts.gov/reporter/3dseries/2018/2018_02207.htm), revision of 2026-12-13
- [Greenville Yard](https://en.wikipedia.org/wiki/Greenville_Yard), revision of 2026-11-07
- [Guidelines for the Classification of Computer Games 2023 (Australia)](https://www.legislation.gov.au/F2023L01424/asmade/2023-10-27/text/original/epub/OEBPS/document_1/document_1.html), revision of 2026-12-13
- [Gun Control Act of 1968](https://en.wikipedia.org/wiki/Gun_Control_Act_of_1968), revision of 2026-11-24
- [Harrison Narcotics Tax Act](https://en.wikipedia.org/wiki/Harrison_Narcotics_Tax_Act), revision of 2026-10-17
- [Hart–Celler Act](https://en.wikipedia.org/wiki/Hart%E2%80%93Celler_Act), revision of 2026-12-08
- [Havana Conference](https://en.wikipedia.org/wiki/Havana_Conference), revision of 2026-10-21
- [Hell Gate Bridge](https://en.wikipedia.org/wiki/Hell_Gate_Bridge), revision of 2026-11-06
- [Henry Hudson Bridge](https://en.wikipedia.org/wiki/Henry_Hudson_Bridge), revision of 2026-11-15
- [High Line](https://en.wikipedia.org/wiki/High_Line), revision of 2026-11-29
- [Hoboken Terminal](https://en.wikipedia.org/wiki/Hoboken_Terminal), revision of 2026-12-07
- [Hoboken, New Jersey](https://en.wikipedia.org/wiki/Hoboken%2C_New_Jersey), revision of 2026-12-07
- [Holland Tunnel](https://en.wikipedia.org/wiki/Holland_Tunnel), revision of 2026-12-09
- [Hooverville](https://en.wikipedia.org/wiki/Hooverville), revision of 2026-12-09
- [Housing Act of 1949](https://en.wikipedia.org/wiki/Housing_Act_of_1949), revision of 2026-09-14
- [Hudson Hornet](https://en.wikipedia.org/wiki/Hudson_Hornet), revision of 2026-11-16
- [Hugh J. Addonizio](https://en.wikipedia.org/wiki/Hugh_J._Addonizio), revision of 2026-12-14
- [Humvee](https://en.wikipedia.org/wiki/Humvee), revision of 2026-11-28
- [Hunts Point Palace](https://en.wikipedia.org/wiki/Hunts_Point_Palace), revision of 2026-10-25
- [Immigration Act of 1924](https://en.wikipedia.org/wiki/Immigration_Act_of_1924), revision of 2026-11-20
- [International Longshoremen's Association](https://en.wikipedia.org/wiki/International_Longshoremen%27s_Association), revision of 2026-12-08
- [Interstate 87 (New York)](https://en.wikipedia.org/wiki/Interstate_87_%28New_York%29), revision of 2026-10-24
- [Iron Pipeline](https://en.wikipedia.org/wiki/Iron_Pipeline), revision of 2026-12-02
- [Italian-American Civil Rights League](https://en.wikipedia.org/wiki/Italian-American_Civil_Rights_League), revision of 2026-11-23
- [Ithaca 37](https://en.wikipedia.org/wiki/Ithaca_37), revision of 2026-11-23
- [Jack Daniel's Properties, Inc. v. VIP Products LLC](https://en.wikipedia.org/wiki/Jack_Daniel%27s_Properties%2C_Inc._v._VIP_Products_LLC), revision of 2026-12-13
- [James Joseph Hines](https://en.wikipedia.org/wiki/James_Joseph_Hines), revision of 2026-09-27
- [Jersey City, New Jersey](https://en.wikipedia.org/wiki/Jersey_City%2C_New_Jersey), revision of 2026-12-10
- [Jimmy Buff's](https://mrlocalhistory.org/jimmybuffs/), revision of 2026-12-13
- [Jimmy Walker](https://en.wikipedia.org/wiki/Jimmy_Walker), revision of 2026-12-06
- [Joe Adonis](https://en.wikipedia.org/wiki/Joe_Adonis), revision of 2026-10-05
- [Joe Gallo](https://en.wikipedia.org/wiki/Joe_Gallo), revision of 2026-11-23
- [Joe Masseria](https://en.wikipedia.org/wiki/Joe_Masseria), revision of 2026-11-30
- [Joe Profaci](https://en.wikipedia.org/wiki/Joe_Profaci), revision of 2026-08-26
- [John F. Kennedy International Airport](https://en.wikipedia.org/wiki/John_F._Kennedy_International_Airport), revision of 2026-12-09
- [John Gotti](https://en.wikipedia.org/wiki/John_Gotti), revision of 2026-12-05
- [John Jovino Gun Shop](https://en.wikipedia.org/wiki/John_Jovino_Gun_Shop), revision of 2026-12-10
- [Joseph Barbara (mobster)](https://en.wikipedia.org/wiki/Joseph_Barbara_%28mobster%29), revision of 2026-11-23
- [Joseph Bonanno](https://en.wikipedia.org/wiki/Joseph_Bonanno), revision of 2026-10-05
- [Joseph Colombo](https://en.wikipedia.org/wiki/Joseph_Colombo), revision of 2026-11-23
- [Joseph D. Pistone](https://en.wikipedia.org/wiki/Joseph_D._Pistone), revision of 2026-11-25
- [Joseph Lanza](https://en.wikipedia.org/wiki/Joseph_Lanza), revision of 2026-10-05
- [Joseph Magliocco](https://en.wikipedia.org/wiki/Joseph_Magliocco), revision of 2026-11-21
- [Joseph Massino](https://en.wikipedia.org/wiki/Joseph_Massino), revision of 2026-11-27
- [Joseph Valachi](https://en.wikipedia.org/wiki/Joseph_Valachi), revision of 2026-10-05
- [Junior's](https://en.wikipedia.org/wiki/Junior%27s), revision of 2026-12-09
- [Kabam](https://en.wikipedia.org/wiki/Kabam), revision of 2026-11-27
- [Katz's Delicatessen](https://en.wikipedia.org/wiki/Katz%27s_Delicatessen), revision of 2026-11-23
- [Killmeyer's Old Bavaria Inn: Celebrating 25 Years with the Chamber](https://www.sichamber.com/news/killmeyers-old-bavaria-inn-celebrating-25-years-with-the-chamber), revision of 2026-12-13
- [Knapp Commission](https://en.wikipedia.org/wiki/Knapp_Commission), revision of 2026-12-11
- [Kosciuszko Bridge](https://en.wikipedia.org/wiki/Kosciuszko_Bridge), revision of 2026-11-23
- [L&B Spumoni Gardens](https://en.wikipedia.org/wiki/L%26B_Spumoni_Gardens), revision of 2026-11-23
- [La Crosse County Historical Society: Bulletproof vest](https://lchshistory.org/things-that-matter-2016/2017/1/14/bulletproof-vest), revision of 2026-12-13
- [LaGuardia Airport](https://en.wikipedia.org/wiki/LaGuardia_Airport), revision of 2026-12-02
- [Landmark Tavern, Hell's Kitchen](https://forgotten-ny.com/2017/05/landmark-tavern-hells-kitchen/), revision of 2026-12-13
- [Legs Diamond](https://en.wikipedia.org/wiki/Legs_Diamond), revision of 2026-10-05
- [Leonidas C. Dyer](https://en.wikipedia.org/wiki/Leonidas_C._Dyer), revision of 2026-12-01
- [Lepke Buchalter](https://en.wikipedia.org/wiki/Lepke_Buchalter), revision of 2026-10-16
- [Lincoln Continental](https://en.wikipedia.org/wiki/Lincoln_Continental), revision of 2026-12-04
- [Lincoln Town Car](https://en.wikipedia.org/wiki/Lincoln_Town_Car), revision of 2026-12-05
- [Lincoln Tunnel](https://en.wikipedia.org/wiki/Lincoln_Tunnel), revision of 2026-12-03
- [Lindy's](https://en.wikipedia.org/wiki/Lindy%27s), revision of 2026-08-19
- [List of bridges and tunnels in New York City](https://en.wikipedia.org/wiki/List_of_bridges_and_tunnels_in_New_York_City), revision of 2026-11-24
- [Loew's Jersey Theatre](https://en.wikipedia.org/wiki/Loew%27s_Jersey_Theatre), revision of 2026-12-12
- [Los Angeles crime family](https://en.wikipedia.org/wiki/Los_Angeles_crime_family), revision of 2026-11-28
- [Lucchese crime family](https://en.wikipedia.org/wiki/Lucchese_crime_family), revision of 2026-12-08
- [Lucky Luciano](https://en.wikipedia.org/wiki/Lucky_Luciano), revision of 2026-11-24
- [Lufthansa heist](https://en.wikipedia.org/wiki/Lufthansa_heist), revision of 2026-12-07
- [Lupara](https://en.wikipedia.org/wiki/Lupara), revision of 2026-11-13
- [M1 carbine](https://en.wikipedia.org/wiki/M1_carbine), revision of 2026-12-11
- [M1903 Springfield](https://en.wikipedia.org/wiki/M1903_Springfield), revision of 2026-12-07
- [M1911 pistol](https://en.wikipedia.org/wiki/M1911_pistol), revision of 2026-12-12
- [M1918 Browning automatic rifle](https://en.wikipedia.org/wiki/M1918_Browning_automatic_rifle), revision of 2026-12-14
- [M3 submachine gun](https://en.wikipedia.org/wiki/M3_submachine_gun), revision of 2026-12-10
- [MAC-10](https://en.wikipedia.org/wiki/MAC-10), revision of 2026-11-26
- [Mad Dog Coll](https://en.wikipedia.org/wiki/Mad_Dog_Coll), revision of 2026-09-04
- [Made man](https://en.wikipedia.org/wiki/Made_man), revision of 2026-11-23
- [Mafia Commission Trial](https://en.wikipedia.org/wiki/Mafia_Commission_Trial), revision of 2026-11-09
- [Mafia: The Old Country](https://en.wikipedia.org/wiki/Mafia%3A_The_Old_Country), revision of 2026-11-21
- [Manganaro's](https://en.wikipedia.org/wiki/Manganaro%27s), revision of 2026-11-21
- [Manhattan](https://en.wikipedia.org/wiki/Manhattan), revision of 2026-12-06
- [Manhattan Bridge](https://en.wikipedia.org/wiki/Manhattan_Bridge), revision of 2026-12-14
- [Mann Act](https://en.wikipedia.org/wiki/Mann_Act), revision of 2026-11-27
- [Marihuana Tax Act of 1937](https://en.wikipedia.org/wiki/Marihuana_Tax_Act_of_1937), revision of 2026-09-08
- [Mario's](https://en.wikipedia.org/wiki/Mario%27s), revision of 2026-08-02
- [Mercedes-Benz S-Class](https://en.wikipedia.org/wiki/Mercedes-Benz_S-Class), revision of 2026-12-03
- [Mercury Eight](https://en.wikipedia.org/wiki/Mercury_Eight), revision of 2026-12-11
- [Meyer Lansky](https://en.wikipedia.org/wiki/Meyer_Lansky), revision of 2026-11-26
- [Minsky's Burlesque](https://en.wikipedia.org/wiki/Minsky%27s_Burlesque), revision of 2026-11-23
- [Mk 2 grenade](https://en.wikipedia.org/wiki/Mk_2_grenade), revision of 2026-12-06
- [Moe Dalitz](https://en.wikipedia.org/wiki/Moe_Dalitz), revision of 2026-10-16
- [Molotov cocktail](https://en.wikipedia.org/wiki/Molotov_cocktail), revision of 2026-12-08
- [Money Laundering Control Act](https://en.wikipedia.org/wiki/Money_Laundering_Control_Act), revision of 2026-07-17
- [Murder, Inc.](https://en.wikipedia.org/wiki/Murder%2C_Inc.), revision of 2026-10-31
- [Murphy v. National Collegiate Athletic Association](https://en.wikipedia.org/wiki/Murphy_v._National_Collegiate_Athletic_Association), revision of 2026-12-01
- [Music Modernization Act](https://en.wikipedia.org/wiki/Music_Modernization_Act), revision of 2026-07-30
- [N.Y. Civil Rights Law Section 50-F (public.law)](https://newyork.public.law/laws/n.y._civil_rights_law_section_50-f), revision of 2026-12-13
- [National Firearms Act](https://en.wikipedia.org/wiki/National_Firearms_Act), revision of 2026-12-06
- [Neir's Tavern](https://en.wikipedia.org/wiki/Neir%27s_Tavern), revision of 2026-11-23
- [New Jersey Casino Control Commission](https://en.wikipedia.org/wiki/New_Jersey_Casino_Control_Commission), revision of 2026-11-08
- [New Jersey State Library: legislative history of R.S. 2A:151-41, the pistol laws of 1924 to 1927](https://repo.njstatelib.org/server/api/core/bitstreams/aa1f0a47-c5a8-4161-b5ee-89d672018a04/content), revision of 2026-12-13
- [New Jersey State Library: legislative history of the 1966 firearms amendments, R.S. 2A:151](https://repo.njstatelib.org/bitstreams/628f904a-f995-4d3e-b120-556a83276e7e/download), revision of 2026-12-13
- [New Jersey Turnpike](https://en.wikipedia.org/wiki/New_Jersey_Turnpike), revision of 2026-12-12
- [New York City Business Integrity Commission](https://en.wikipedia.org/wiki/New_York_City_Business_Integrity_Commission), revision of 2026-11-23
- [New York City Cabaret Law](https://en.wikipedia.org/wiki/New_York_City_Cabaret_Law), revision of 2026-12-06
- [New York City Municipal Archives](https://en.wikipedia.org/wiki/New_York_City_Municipal_Archives), revision of 2026-11-23
- [New York City waste management system](https://en.wikipedia.org/wiki/New_York_City_waste_management_system), revision of 2026-11-23
- [New York Connecting Railroad](https://en.wikipedia.org/wiki/New_York_Connecting_Railroad), revision of 2026-03-25
- [New York Lottery](https://en.wikipedia.org/wiki/New_York_Lottery), revision of 2026-12-06
- [Newark Liberty International Airport](https://en.wikipedia.org/wiki/Newark_Liberty_International_Airport), revision of 2026-12-10
- [Newark, New Jersey](https://en.wikipedia.org/wiki/Newark%2C_New_Jersey), revision of 2026-12-09
- [Newtown Creek](https://en.wikipedia.org/wiki/Newtown_Creek), revision of 2026-12-07
- [Nicodemo Scarfo](https://en.wikipedia.org/wiki/Nicodemo_Scarfo), revision of 2026-11-26
- [North River Tunnels](https://en.wikipedia.org/wiki/North_River_Tunnels), revision of 2026-08-03
- [Numbers game](https://en.wikipedia.org/wiki/Numbers_game), revision of 2026-11-08
- [NY Waterway](https://en.wikipedia.org/wiki/NY_Waterway), revision of 2026-11-08
- [NYC Department of Records: Terms and conditions](https://www.nyc.gov/site/records/historical-records/terms-and-conditions.page), revision of 2026-12-13
- [Off-track betting in New York](https://en.wikipedia.org/wiki/Off-track_betting_in_New_York), revision of 2026-07-14
- [Omnibus Crime Control and Safe Streets Act of 1968](https://en.wikipedia.org/wiki/Omnibus_Crime_Control_and_Safe_Streets_Act_of_1968), revision of 2026-05-28
- [Operation Underworld](https://en.wikipedia.org/wiki/Operation_Underworld), revision of 2026-11-23
- [Outerbridge Crossing](https://en.wikipedia.org/wiki/Outerbridge_Crossing), revision of 2026-08-10
- [Owney Madden](https://en.wikipedia.org/wiki/Owney_Madden), revision of 2026-11-11
- [Packard Eight](https://en.wikipedia.org/wiki/Packard_Eight), revision of 2026-10-29
- [Packard Twelve](https://en.wikipedia.org/wiki/Packard_Twelve), revision of 2026-07-12
- [Paradise Theater (Bronx)](https://en.wikipedia.org/wiki/Paradise_Theater_%28Bronx%29), revision of 2026-11-29
- [Patsy's Pizzeria](https://en.wikipedia.org/wiki/Patsy%27s_Pizzeria), revision of 2026-11-23
- [Paul Castellano](https://en.wikipedia.org/wiki/Paul_Castellano), revision of 2026-11-30
- [PEGI](https://en.wikipedia.org/wiki/PEGI), revision of 2026-12-01
- [Penicillin](https://en.wikipedia.org/wiki/Penicillin), revision of 2026-11-05
- [Personality rights](https://en.wikipedia.org/wiki/Personality_rights), revision of 2026-11-26
- [Perth Amboy, New Jersey](https://en.wikipedia.org/wiki/Perth_Amboy%2C_New_Jersey), revision of 2026-11-23
- [Pete Panto](https://en.wikipedia.org/wiki/Pete_Panto), revision of 2026-10-20
- [Peter Luger Steak House](https://en.wikipedia.org/wiki/Peter_Luger_Steak_House), revision of 2026-11-21
- [Philadelphia crime family](https://en.wikipedia.org/wiki/Philadelphia_crime_family), revision of 2026-12-04
- [Photogrammetry](https://en.wikipedia.org/wiki/Photogrammetry), revision of 2026-11-24
- [Pinball](https://en.wikipedia.org/wiki/Pinball), revision of 2026-11-29
- [Pizza Connection Trial](https://en.wikipedia.org/wiki/Pizza_Connection_Trial), revision of 2026-11-08
- [Pontiac Bonneville](https://en.wikipedia.org/wiki/Pontiac_Bonneville), revision of 2026-10-18
- [Port Morris, Bronx](https://en.wikipedia.org/wiki/Port_Morris%2C_Bronx), revision of 2026-10-11
- [Port Newark–Elizabeth Marine Terminal](https://en.wikipedia.org/wiki/Port_Newark%E2%80%93Elizabeth_Marine_Terminal), revision of 2026-10-30
- [Prohibition in the United States](https://en.wikipedia.org/wiki/Prohibition_in_the_United_States), revision of 2026-12-06
- [Public domain in the United States](https://en.wikipedia.org/wiki/Public_domain_in_the_United_States), revision of 2026-11-21
- [Pulaski Bridge](https://en.wikipedia.org/wiki/Pulaski_Bridge), revision of 2026-06-12
- [Pulaski Skyway](https://en.wikipedia.org/wiki/Pulaski_Skyway), revision of 2026-10-01
- [QNS: 125-year-old East Elmhurst flower shop](https://qns.com/2014/07/125-year-old-east-elmhurst-flower-shop-blossoms-next-to-controversial-homeless-shelter/), revision of 2026-12-13
- [Queens](https://en.wikipedia.org/wiki/Queens), revision of 2026-12-12
- [Queens College, City University of New York](https://en.wikipedia.org/wiki/Queens_College%2C_City_University_of_New_York), revision of 2026-10-30
- [Queensboro Bridge](https://en.wikipedia.org/wiki/Queensboro_Bridge), revision of 2026-11-23
- [Queens–Midtown Tunnel](https://en.wikipedia.org/wiki/Queens%E2%80%93Midtown_Tunnel), revision of 2026-11-23
- [Racketeer Influenced and Corrupt Organizations Act](https://en.wikipedia.org/wiki/Racketeer_Influenced_and_Corrupt_Organizations_Act), revision of 2026-11-23
- [Rao's](https://en.wikipedia.org/wiki/Rao%27s), revision of 2026-10-09
- [Rationing in the United States](https://en.wikipedia.org/wiki/Rationing_in_the_United_States), revision of 2026-11-25
- [Remington Model 700](https://en.wikipedia.org/wiki/Remington_Model_700), revision of 2026-12-14
- [Remington Model 870](https://en.wikipedia.org/wiki/Remington_Model_870), revision of 2026-12-12
- [Richard Boiardo](https://en.wikipedia.org/wiki/Richard_Boiardo), revision of 2026-12-02
- [Richmond County Country Club](https://en.wikipedia.org/wiki/Richmond_County_Country_Club), revision of 2026-09-11
- [RIP Spirito's Italian, Elizabeth NJ](https://retroroadmap.com/?p=26480), revision of 2026-12-13
- [Robert F. Kennedy Bridge](https://en.wikipedia.org/wiki/Robert_F._Kennedy_Bridge), revision of 2026-11-23
- [Robert Moses](https://en.wikipedia.org/wiki/Robert_Moses), revision of 2026-12-07
- [Rogers v. Grimaldi](https://en.wikipedia.org/wiki/Rogers_v._Grimaldi), revision of 2026-02-12
- [Roy DeMeo](https://en.wikipedia.org/wiki/Roy_DeMeo), revision of 2026-12-07
- [Ruger Mini-14](https://en.wikipedia.org/wiki/Ruger_Mini-14), revision of 2026-12-04
- [Ruger Standard](https://en.wikipedia.org/wiki/Ruger_Standard), revision of 2026-10-17
- [Rum row](https://en.wikipedia.org/wiki/Rum_row), revision of 2026-07-16
- [Salvatore Bonanno](https://en.wikipedia.org/wiki/Salvatore_Bonanno), revision of 2026-11-25
- [Salvatore Maranzano](https://en.wikipedia.org/wiki/Salvatore_Maranzano), revision of 2026-11-23
- [Sanborn maps](https://en.wikipedia.org/wiki/Sanborn_maps), revision of 2026-11-13
- [Saratoga Race Course](https://en.wikipedia.org/wiki/Saratoga_Race_Course), revision of 2026-10-28
- [Saratoga Springs, New York](https://en.wikipedia.org/wiki/Saratoga_Springs%2C_New_York), revision of 2026-11-23
- [Schaller Consulting: New York taxi medallion system](https://schallerconsult.com/taxi/taxi2.htm), revision of 2026-12-13
- [SEC v. W. J. Howey Co.](https://en.wikipedia.org/wiki/SEC_v._W._J._Howey_Co.), revision of 2026-12-13
- [Sicilian Mafia Commission](https://en.wikipedia.org/wiki/Sicilian_Mafia_Commission), revision of 2026-11-30
- [Silencer (firearms)](https://en.wikipedia.org/wiki/Silencer_%28firearms%29), revision of 2026-11-18
- [Smith & Wesson Model 27](https://en.wikipedia.org/wiki/Smith_%26_Wesson_Model_27), revision of 2026-09-14
- [Spirito's Restaurant and Tavern in Elizabeth, NJ](https://thepizzasnob.net/2017/03/25/spiritos-restaurant-tavern-in-elizabeth-nj-making-fantastic-pizza-since-1932), revision of 2026-12-13
- [SS Ideal X](https://en.wikipedia.org/wiki/SS_Ideal_X), revision of 2026-11-01
- [St. George Theatre](https://en.wikipedia.org/wiki/St._George_Theatre), revision of 2026-10-24
- [Staten Island](https://en.wikipedia.org/wiki/Staten_Island), revision of 2026-12-01
- [Staten Island Ferry](https://en.wikipedia.org/wiki/Staten_Island_Ferry), revision of 2026-12-02
- [Stella D'oro](https://en.wikipedia.org/wiki/Stella_D%27oro), revision of 2026-12-09
- [Stephanie St. Clair](https://en.wikipedia.org/wiki/Stephanie_St._Clair), revision of 2026-12-09
- [Stork Club](https://en.wikipedia.org/wiki/Stork_Club), revision of 2026-11-21
- [Straw purchase](https://en.wikipedia.org/wiki/Straw_purchase), revision of 2026-01-28
- [Studebaker President](https://en.wikipedia.org/wiki/Studebaker_President), revision of 2026-07-25
- [Sullivan Act](https://en.wikipedia.org/wiki/Sullivan_Act), revision of 2026-11-20
- [Sunny's Bar](https://en.wikipedia.org/wiki/Sunny%27s_Bar), revision of 2026-04-19
- [Tammany Hall](https://en.wikipedia.org/wiki/Tammany_Hall), revision of 2026-12-10
- [Taxis of New York City](https://en.wikipedia.org/wiki/Taxis_of_New_York_City), revision of 2026-11-29
- [The Bronx](https://en.wikipedia.org/wiki/The_Bronx), revision of 2026-11-29
- [The Commission (American Mafia)](https://en.wikipedia.org/wiki/The_Commission_%28American_Mafia%29), revision of 2026-11-21
- [The history of Italian ice in New York City](https://www.redsauceamerica.com/blog/the-history-of-italian-ice-in-new-york-city/), revision of 2026-12-13
- [The Lemon Ice King of Corona](https://en.wikipedia.org/wiki/The_Lemon_Ice_King_of_Corona), revision of 2026-12-11
- [The Old Headquarters of Murder, Inc.](https://atlasobscura.com/places/the-old-headquarters-of-murder-inc), revision of 2026-12-13
- [The Oldest Businesses in Hoboken](https://www.hobokengirl.com/oldest-businesses-hoboken-restaurants-delis-pharmacies/), revision of 2026-12-13
- [Thomas E. Dewey](https://en.wikipedia.org/wiki/Thomas_E._Dewey), revision of 2026-11-29
- [Thompson submachine gun](https://en.wikipedia.org/wiki/Thompson_submachine_gun), revision of 2026-11-11
- [Throgs Neck Bridge](https://en.wikipedia.org/wiki/Throgs_Neck_Bridge), revision of 2026-11-23
- [Times Square](https://en.wikipedia.org/wiki/Times_Square), revision of 2026-12-04
- [Todt Hill](https://en.wikipedia.org/wiki/Todt_Hill), revision of 2026-08-26
- [Tommy Gagliano](https://en.wikipedia.org/wiki/Tommy_Gagliano), revision of 2026-10-05
- [Tommy Lucchese](https://en.wikipedia.org/wiki/Tommy_Lucchese), revision of 2026-12-02
- [Trauma center](https://en.wikipedia.org/wiki/Trauma_center), revision of 2026-07-13
- [Travis, Staten Island](https://en.wikipedia.org/wiki/Travis%2C_Staten_Island), revision of 2026-11-17
- [Tropicana Las Vegas](https://en.wikipedia.org/wiki/Tropicana_Las_Vegas), revision of 2026-12-07
- [Twenty-first Amendment to the United States Constitution](https://en.wikipedia.org/wiki/Twenty-first_Amendment_to_the_United_States_Constitution), revision of 2026-11-15
- [United States Federal Witness Protection Program](https://en.wikipedia.org/wiki/United_States_Federal_Witness_Protection_Program), revision of 2026-11-04
- [United States Senate Special Committee to Investigate Crime in Interstate Commerce](https://en.wikipedia.org/wiki/United_States_Senate_Special_Committee_to_Investigate_Crime_in_Interstate_Commerce), revision of 2026-07-30
- [Unity (game engine)](https://en.wikipedia.org/wiki/Unity_%28game_engine%29), revision of 2026-11-28
- [Unreal Engine 5](https://en.wikipedia.org/wiki/Unreal_Engine_5), revision of 2026-12-11
- [Utica, New York](https://en.wikipedia.org/wiki/Utica%2C_New_York), revision of 2026-12-06
- [Verrazzano–Narrows Bridge](https://en.wikipedia.org/wiki/Verrazzano%E2%80%93Narrows_Bridge), revision of 2026-12-08
- [Vincent Mangano](https://en.wikipedia.org/wiki/Vincent_Mangano), revision of 2026-10-24
- [Vito Genovese](https://en.wikipedia.org/wiki/Vito_Genovese), revision of 2026-11-25
- [Wall Street crash of 1929](https://en.wikipedia.org/wiki/Wall_Street_crash_of_1929), revision of 2026-12-08
- [Wallabout Market](https://en.wikipedia.org/wiki/Wallabout_Market), revision of 2026-03-28
- [Waterfront Commission of New York Harbor](https://en.wikipedia.org/wiki/Waterfront_Commission_of_New_York_Harbor), revision of 2026-11-15
- [Weehawken, New Jersey](https://en.wikipedia.org/wiki/Weehawken%2C_New_Jersey), revision of 2026-12-07
- [West Side Line](https://en.wikipedia.org/wiki/West_Side_Line), revision of 2026-09-23
- [White Manna](https://en.wikipedia.org/wiki/White_Manna), revision of 2026-11-08
- [William Morris Bioff](https://en.wikipedia.org/wiki/William_Morris_Bioff), revision of 2026-10-10
- [William O'Dwyer](https://en.wikipedia.org/wiki/William_O%27Dwyer), revision of 2026-11-08
- [Williamsburg Bridge](https://en.wikipedia.org/wiki/Williamsburg_Bridge), revision of 2026-12-10
- [Willie Moretti](https://en.wikipedia.org/wiki/Willie_Moretti), revision of 2026-11-23
- [Winchester Model 1897](https://en.wikipedia.org/wiki/Winchester_Model_1897), revision of 2026-12-09
- [Winchester Model 70](https://en.wikipedia.org/wiki/Winchester_Model_70), revision of 2026-11-26
