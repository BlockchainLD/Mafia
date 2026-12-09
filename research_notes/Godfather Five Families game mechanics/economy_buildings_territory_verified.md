# The Godfather: Five Families (Kabam 2011–2014, RockYou 2015–2019): Economy, Buildings, Research, Items and Territory, Verified and Completed (Round 2)

*How these notes were sourced (read first).* This second pass re-checked every first-round claim in `economy_buildings_territory.md`. The main source was a complete local download of the fan wiki godfather5f.fandom.com: all article pages, plus 1,416 talk, comment, board-thread and user pages. Each fact cites the live URL of the page it came from. Where it helps dating, the page's last-edit date is given.
- **Page revision histories** came from the fandom API (`api.php`, `prop=revisions`). They show when a value first appeared on the wiki.
- **GF5FCalc** is a fan calculator site whose data was last updated 14–21 Nov 2017. Its pages were opened, and its live jail calculator was queried with test inputs.
- **godfatherff.blogspot.com** is a Kabam-era player blog. Its posts of 30 Dec 2011 and 1 Jan 2012 were opened.
- **Unreachable sources:** bbgsite.com now redirects to a domain-sale page, guidescroll.com is down, and web.archive.org was blocked (tried twice, then skipped). A first-round claim that rests only on GuideScroll, BBGsite, Gamezebo or press extracts is therefore marked **unverifiable**, unless a wiki or blog page backs it.

*Era tags.* The wiki main page says RockYou "bought the rights to the game from Kabam in 2015" and that "As of Feb 2019, the game is officially dead" ([wiki main page](https://godfather5f.fandom.com/wiki/The_Godfather_Five_Families_Wiki), last edit 2020-01-28). The tags used below are:
- **[Kabam]**: evidence dated 2011–2014.
- **[2015]**: evidence dated 2015. The handover month is not stated, so this could be either publisher.
- **[RockYou]**: evidence dated 2016–2019, or a source that names RockYou.
- **[undated]**: no date evidence.

A page's last-edit date only proves that a value was current by that date. Player-written sources are labelled *(talk page)*, *(board thread)* or *(user blog)*. "(sic)" marks a number that is printed on the page but breaks that page's own pattern.

---

## 1. Which first-round claims are confirmed, which are wrong (and what is correct), and which are unverifiable?

### Takeaway
Most first-round facts taken from wiki extracts are **confirmed**, now with exact page sources. The corrections that matter most for a design foundation:
1. **The research system is a prerequisite tree, not a flat list.** Logistics is the root. Most topics need another topic at the same level plus a building level, and each Library level unlocks two research levels.
2. **Warehouse L2** protects 400,000 cash and 200,000 of each other resource, not "200,000 of each".
3. **Mansion L14–16** add no land slots and no Cityscapes on the wiki. They only gate L14–16 Estate buildings and cut bail costs by 2/4/6%. The rule "a level-N building needs a level-N Mansion" is documented only from level 12 up.
4. **A buyable shield existed.** The Olive Branch protects all neighborhoods for 12 h (25 Diamonds) or 24 h (40 Diamonds).
5. **Not every defensive troop is upkeep-free.** The non-trainable Mastermind costs $1,000/h.
6. **Upgrade costs stop doubling after level 12.** Hideout L12–L15 all cost the same; instead, each step needs more gating items (Sanctions, then a Permit). The Wall's L10 cement cost fits its pattern; the outlier is L1.
7. **Most extra neighborhoods are Kabam-era.** Chinatown, Park Avenue, Doria Airport, Brooklyn, Atlantic City, Harlem and Little Italy all appear on the wiki in 2013–2014. Only Queens (Nov 2015) is RockYou-era.
8. **Range corrections.** Speed-ups run from 1 minute to 7 days, not 5 min–1 day. Research caps rose from 20 (2012) to 40 (2015). Bureaucracy rose to 25 by 2017.
9. **Diamond instant-finish prices were found.**
10. **Source location.** The RockYou statement is on the wiki main page, not the FAQ.

Claims sourced only to GuideScroll, BBGsite or press could not be re-opened. Two of them (per-unit upkeep and Influence for mid-tier troops) **conflict** with the wiki's later values; they may be early-2011 figures or extraction errors.

### Cited Findings

Verdicts: **Confirmed**; **Corrected** (old → new value); **Conflict** (sources disagree; both kept); **Unverifiable** (source down or not re-openable); **Now found** (a first-round gap now filled; details in Q2–Q4). URLs are live wiki pages unless stated.

**First-round §1: resources, currencies, storage and upkeep**

| # | First-round claim | Verdict | Verified / corrected fact | Source |
|---|---|---|---|---|
| 1 | Four resources: Cash, Food, Steel, Cement. Cash from Apartments + Hideouts, Food from Restaurants, Steel from Steel Mills, Cement from Cement Factories | Confirmed | As stated. The Resources page also says Cement's "main use is to build or upgrade you[r] Estate and Neighborhood's buildings" | [Resources](https://godfather5f.fandom.com/wiki/Resources) (2014-11-10) |
| 2 | Cash is earned hourly in each hood; Cityscapes raise production | Confirmed | Also: up to $2,147,000,000 "can be stored in each of a player's hoods" | [Cash](https://godfather5f.fandom.com/wiki/Cash) (2014-12-27); [Cityscapes](https://godfather5f.fandom.com/wiki/Cityscapes) |
| 3 | Resources are per neighborhood and can be moved between neighborhoods (GV update, Jan 2012) | Confirmed in substance; press item unverifiable | Non-defensive troops have Load, used to carry loot and to move resources between hoods. Later the Queens Crew Bank also moved resources across hoods **[RockYou]** | [Load](https://godfather5f.fandom.com/wiki/Load); [Queens](https://godfather5f.fandom.com/wiki/Queens) (2017-10-12) |
| 4 | "Food and Cash are the key resources for mass-producing troops" (BBGsite); keep resources 1:1 (GuideScroll) | Unverifiable | bbgsite.com has expired and guidescroll.com is down | — |
| 5 | Restaurant food/h L2 300, L5 1,500 (150,000 capacity), L8 3,600; Restaurants earn respect | Confirmed | Full L1–L12 table in Q2 | [Restaurant](https://godfather5f.fandom.com/wiki/Restaurant) (2016-02-12) |
| 6 | Apartments: L2 240 cash/150 Influence; L3 480/350; L14 30,000/8,850/+2,000 march size | Confirmed | Full L1–L14 table in Q2 | [Apartments](https://godfather5f.fandom.com/wiki/Apartments) (2016-12-27) |
| 7 | The wiki's "costs double, gives three times" note is "loose" | Corrected | The page applies the note to the L1→L2 step, where it is exact: cash 80→240/h, Influence 50→150. Later levels follow cash = 80 × n(n+1)/2 (×2 at L3, ×1.67 at L4…) | [Apartments](https://godfather5f.fandom.com/wiki/Apartments) |
| 8 | Hideout cash 120/h (L1), 6,600/h (L10), 10,000/h (L12–15) | Confirmed | L11 is 7,480/h (sic; the triangular pattern predicts 7,920) | [Hideout](https://godfather5f.fandom.com/wiki/Hideout) (2016-11-10) |
| 9 | Cement Factory: no figures | Now found | Production and capacity per level are identical to the Steel Mill (Q2) | [Cement Factory](https://godfather5f.fandom.com/wiki/Cement_Factory) (2015-08-04) |
| 10 | Each held Cityscape gives 5% × its level, stackable (BBGsite) | Confirmed by other sources | Kabam-era blog: "Each one gives a 5% increase based on level. Lv1=5%, Lv10=50%… There is currently no cap to the % boost in resources" **[Kabam, 1 Jan 2012]**. The Cityscapes page says about 5% per level. BBGsite itself is unverifiable | [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html); [Cityscapes](https://godfather5f.fandom.com/wiki/Cityscapes) (2014-12-09) |
| 11 | Cooking, Cementing and SteelWork research add production | Confirmed | +5% per level each, max 40 | [Research](https://godfather5f.fandom.com/wiki/Research) (2017-10-26) |
| 12 | Fastest cash is farming gangs and inactive players; spare armory items sell for cash (BBGsite) | Confirmed in substance | The Armory FAQ says extra items can be sold for cash. The Dec 2011 blog advises farming "dead accounts… for easy cash". The gang loot table lists cash (Q4) | [Armory](https://godfather5f.fandom.com/wiki/Armory) (2016-04-08); [godfatherff: Advance Tips](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html); [Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) |
| 13 | About 4 rackets per hood, paying from $750/5 min up to $75,000 per 24–25 h | Confirmed for First Neighborhood and Greenwich Village; range too narrow | Later hoods' slot-machine rackets reach $65,000/18 h. Queens' Race Track pays $200,000 per 2.25 days. The Rackets page (2016) counts 29 rackets | [Rackets](https://godfather5f.fandom.com/wiki/Rackets) (2016-04-13); [Queens](https://godfather5f.fandom.com/wiki/Queens) |
| 14 | The Warehouse protects a small amount from looting | Confirmed | Protects cash and each resource separately | [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse) (2015-11-25) |
| 15 | Warehouse L2 protects 200,000 of each resource | **Corrected** | L2 = **400,000 cash and 200,000 of each other resource**. L1 = 200,000 / 100,000. Protection rises by 200,000 cash and 100,000 per resource each level | [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse) |
| 16 | Warehouse L8 1.6M cash / 800k per resource; L10 protects 10% of cash from hourly upkeep | Confirmed | L10 also protects 2.0M cash and 1.0M per resource | [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse) |
| 17 | Warehouse L11: 2.2M cash, 25% upkeep protection; costs 1 Don's Sanction + 1,536,000 cash / 1,024,000 food / 289,200 steel / 289,200 cement | Confirmed | Also 1.1M per resource. "289,200" is probably a typo: the page's doubling pattern gives 307,200 | [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse) |
| 18 | Capacity research adds +5% warehouse storage per level, max 40 | Confirmed (wording differs) | The Research page says "increases the warehouse storage by 5%", max 40. The Warehouse page says "each capacity research add[s] 5% more protection" | [Research](https://godfather5f.fandom.com/wiki/Research); [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse) |
| 19 | Looting rule: attackers who break the wall take only what the Warehouse cannot protect | Confirmed verbatim **[Kabam, 1 Jan 2012]** | "Should another player attack you and break your walls, that player will only be able to take any cash or resources your warehouse is not able to hold to protect" | [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html) |
| 20 | Unit Load limits haul; Mechanics research gives +5% load per level; Tommy Gunner "Load: 1, Speed: 1000" (GuideScroll) | Load and Mechanics confirmed; GuideScroll stats unverifiable | Mechanics: "increases unit load carrying capacity by 5%", max 40. A Jan 2012 player remark says "the load for most units now is low" *(talk page)* | [Research](https://godfather5f.fandom.com/wiki/Research); [Load](https://godfather5f.fandom.com/wiki/Load); [Talk:Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Talk:Gangs_%26_Cityscapes) |
| 21 | Kabam-era upkeep: Thug $50/h | Confirmed | The Thug page also says $50/h | [Thug](https://godfather5f.fandom.com/wiki/Thug) (2016-04-28) |
| 22 | Kabam-era upkeep: Professional $360/h; Tommy Gunner "Upkeep −240", Influence 80, Cash 12,600; Enforcer 12,000 cash; Professional 15,000 cash (GuideScroll, Oct 2011) | **Conflict** / unverifiable | Wiki troop pages (2016): Professional **$250/h**, Influence 40, $13,000 per unit. Tommy Gunner **$190/h**, Influence 40, $8,500. Enforcer $140/h, $5,700. Hitman $100/h, $3,800. The GuideScroll figures cannot be re-opened; they may be launch-era values | [Professional](https://godfather5f.fandom.com/wiki/Professional); [Tommy Gunner](https://godfather5f.fandom.com/wiki/Tommy_Gunner); [Enforcer](https://godfather5f.fandom.com/wiki/Enforcer); [Hitman](https://godfather5f.fandom.com/wiki/Hitman) |
| 23 | Enforcers give the best attack per upkeep and Professionals the best defense per upkeep; build 8–10 Hideouts to pay upkeep (GuideScroll) | Unverifiable | The Kabam-era blog instead recommends 14–18 equally levelled Hideouts for an offensive player and at least 8 for a defensive player | [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html) |
| 24 | Hitman $100/h, Trigger Man $300/h, Frontman $1,000/h | Confirmed | Full upkeep table in Q3 | [Hitman](https://godfather5f.fandom.com/wiki/Hitman); [Trigger Man](https://godfather5f.fandom.com/wiki/Trigger_Man); [The Frontman](https://godfather5f.fandom.com/wiki/The_Frontman) |
| 25 | "All defensive troops do not require any upkeep" | **Corrected** | True for the trainable defensive troops (e.g. Guard Dog, Moneyman: "do not require any upkeep at all"). The **non-trainable Mastermind** costs **$1,000/hour**: "Unlike the other defensive troops, Masterminds require upkeep". A 2018 player wrote "the mastermind upkeep is killing me" *(board thread)*. The first-round category-page quote was not found in the dump | [Mastermind](https://godfather5f.fandom.com/wiki/Mastermind) (2015-08-23); [Guard Dog](https://godfather5f.fandom.com/wiki/Guard_Dog); [board thread, 2018-11-11](https://godfather5f.fandom.com/wiki/Board_Thread%3AQuestions_and_answers/%40comment-67.61.152.115-20181111223946) |
| 26 | Cash is "the one drained by Upkeep but also the one that you need to Bail Troops" | Confirmed **[Kabam, Oct 2014]** | Quote from a user blog that reposts Kabam forum thread 360137 | [User blog: New Troop: The Money Man](https://godfather5f.fandom.com/wiki/User_blog%3AStarkiller131/New_Troop%3A_The_Money_Man) (2014-10-21) |
| 27 | Each Moneyman adds $8,000 of Upkeep Exempt cash, stacking on top of the Warehouse's Upkeep Exempt | Confirmed **[Kabam, Oct 2014]** | "Each Moneyman protects 8,000 Cash… 10 Moneymen… 80,000". It stacks with the protection from level 10+ Warehouses | [The Moneyman](https://godfather5f.fandom.com/wiki/The_Moneyman); [User blog: Money Man](https://godfather5f.fandom.com/wiki/User_blog%3AStarkiller131/New_Troop%3A_The_Money_Man) |
| 28 | Cash boosts are calculated after upkeep; remove unneeded troops to save upkeep (BBGsite) | Unverifiable | — | — |
| 29 | Influence comes from Apartments and caps troops trained at once | Confirmed | 36,650 Influence lets you train 3,665 Thugs (10 each) at once | [Influence](https://godfather5f.fandom.com/wiki/Influence); [Apartments](https://godfather5f.fandom.com/wiki/Apartments) |
| 30 | Influence per unit (BBGsite): Thug 10, Courier 10, Arsonist 10, Bruiser 20, Demolitionist 30, Delivery Truck 40, Enforcer 50, Hitman 60, Tommy Gunner 80, Professional 100 | **Conflict** for six units | Wiki troop pages (2015–16): Thug 10, Arsonist 10, Bruiser 20 (these match). Demolitionist **20**, Delivery Truck **15**, Enforcer **30**, Hitman **30**, Tommy Gunner **40**, Professional **40** (these differ). BBGsite cannot be re-opened | [Demolitionist](https://godfather5f.fandom.com/wiki/Demolitionist); [Delivery Truck](https://godfather5f.fandom.com/wiki/Delivery_Truck); [Enforcer](https://godfather5f.fandom.com/wiki/Enforcer); [Hitman](https://godfather5f.fandom.com/wiki/Hitman); [Tommy Gunner](https://godfather5f.fandom.com/wiki/Tommy_Gunner); [Professional](https://godfather5f.fandom.com/wiki/Professional) |
| 31 | Apartments versus Hideouts trade-off (BBGsite) | Confirmed by the wiki | "Hideouts are the preferred choice for players who want to accumulate more cash… because of their greater cash income than Apartments" | [Hideout](https://godfather5f.fandom.com/wiki/Hideout) |
| 32 | Respect sources: estate/First Neighborhood upgrades, attacking, training, research, Exchange, Restaurants | Confirmed | The page also records a Kabam announcement of **16 Nov 2011**: training offensive troops "will dramatically increase your respect", but "the respect is temporar[y]"; it is lost with the units | [Respect](https://godfather5f.fandom.com/wiki/Respect) (2017-08-03) |
| 33 | Temporary versus permanent respect; Cityscape respect is capped (GuideScroll, Feb 2012) | Partly confirmed | The temporary nature of troop respect is confirmed (row 32). The permanent/capped split is unverifiable | [Respect](https://godfather5f.fandom.com/wiki/Respect) |
| 34 | Power comes only from training and drops when troops die | Confirmed | Power is not lost when troops are sacrificed | [Power](https://godfather5f.fandom.com/wiki/Power) |
| 35 | Diamonds were a closed-beta currency credited daily, and beta data was wiped | Confirmed **[Kabam, 2011]** | FAQ: closed beta ran "September 12th… [to] September 28th". "Diamonds are the currency used to purchase store items during the Closed Beta", "credited to your account on a daily basis". Beta characters were "wiped once Closed Beta ends" | [FAQs](https://godfather5f.fandom.com/wiki/FAQs) (2015-12-01) |
| 36 | Kabam Gold versus Diamonds (conflict) | Clarified; both existed | FAQ: "When Open Beta begins… you will be able to purchase items by spending money by purchasing Kabam Gold". The Diamonds page (2015) lists Diamond bundles sold for US dollars (Q3). How the two related is not stated | [FAQs](https://godfather5f.fandom.com/wiki/FAQs); [Diamonds](https://godfather5f.fandom.com/wiki/Diamonds) (2015-04-04) |
| 37 | Don's Sanction costs 110 Diamonds, or 300 for 5 | Confirmed | Also from Mystery Boxes and the Don's Ransom Bundle (Q2) | [Don's Sanction](https://godfather5f.fandom.com/wiki/Don%27s_Sanction) (2016-06-12) |
| 38 | Extra Lucky Chance play costs 5 Diamonds | Confirmed | — | [Lucky Chance](https://godfather5f.fandom.com/wiki/Lucky_Chance) (2015-04-17) |
| 39 | Deed prices: "up to 10" Diamonds for GV, Brooklyn and Park Avenue; "usually 15" for Harlem; "up to 25" for Chinatown | Confirmed as printed; **Conflict** for Harlem and Chinatown | GF5FCalc's sale list (14–19 Jan 2016) gives the regular price as **10** Diamonds for Greenwich Village, Brooklyn, Park Avenue, Atlantic City, Chinatown and Harlem; 30 for Doria Airport; 149 for Little Italy; 399 for Queens **[RockYou]** | [Greenwich Village](https://godfather5f.fandom.com/wiki/Greenwich_Village); [Harlem](https://godfather5f.fandom.com/wiki/Harlem); [Chinatown](https://godfather5f.fandom.com/wiki/Chinatown); [GF5FCalc On Sale](https://www.gf5fcalc.com/sale) |
| 40 | Restaurant upgrade to L4 can be paid with 3 Diamonds | Confirmed | It is the instant-finish price; see the Diamond-price rule in Q2 | [Restaurant](https://godfather5f.fandom.com/wiki/Restaurant) |
| 41 | 100 Bonds of one type redeem a deed or expansion permit; Daily Tokens give 1 per 24 h; Kickbacks train Johnny Law troops and Favors train Pulitori troops, 1 per troop | Confirmed | Full lists in Q3 and Q4 | [Bonds](https://godfather5f.fandom.com/wiki/Bonds) (2017-08-01); [Vault](https://godfather5f.fandom.com/wiki/Vault); [Daily Tokens](https://godfather5f.fandom.com/wiki/Daily_Tokens) (2016-11-13); [Kickbacks](https://godfather5f.fandom.com/wiki/Kickbacks); [Favors](https://godfather5f.fandom.com/wiki/Favors) |
| 42 | Boarding passes come from the Doria Airport racket and are exchanged for Kickbacks | Partly confirmed | The General Aviation Terminal (unlocked at Sky Lounge L7) gives boarding passes. The Flight School exchanges them for several items: Bronze Building Permit, Bronze Toolbox, Don's Decrees +7 to +12, Master's Order and Slick Stitch. Kickbacks and Favors are also listed as boarding-pass rewards | [Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport) (2017-09-19); [Kickbacks](https://godfather5f.fandom.com/wiki/Kickbacks); [Favors](https://godfather5f.fandom.com/wiki/Favors) |
| 43 | The use of Tributes and Appointments was not found | Now found | **Tributes** (5 Diamonds each, or 25 for 50 Diamonds) raise the Exchange's respect tier for 24 h; a tribute may be "denied", which drops the tier by one. **Appointments** are spent to train Clean-Up Crew and Frontmen during Train-A-Thons | [Tributes](https://godfather5f.fandom.com/wiki/Tributes); [Appointments](https://godfather5f.fandom.com/wiki/Appointments) (2016-04-10) |

**First-round §2: buildings**

| # | First-round claim | Verdict | Verified / corrected fact | Source |
|---|---|---|---|---|
| 44 | Estate buildings sit in fixed places and cannot be demolished; each hood has its own Estate | Confirmed | — | [Estates](https://godfather5f.fandom.com/wiki/Estates) (2014-09-15) |
| 45 | Estate list: Mansion, Library, Wall, Armory, Warehouse, Front Gate, Guest House, Workshop, Guard Post, Garage, plus the Vault and Council Room | Confirmed | Council Room seats: War, Defense, Trade, Sabotage, Respect, Assault, Tactics, Barricade, Law | [Estates](https://godfather5f.fandom.com/wiki/Estates); [Council Room](https://godfather5f.fandom.com/wiki/Council_Room) (2017-09-28) |
| 46 | Neighborhood (slot) buildings: Apartments, Hideout, Cement Factory, Steel Mill, Restaurant, Exchange | Confirmed | The Exchange is First Neighborhood only | [Neighborhood Buildings](https://godfather5f.fandom.com/wiki/Neighborhood_Buildings); [Exchange](https://godfather5f.fandom.com/wiki/Exchange) (2017-01-22) |
| 47 | Mansion L1: 1 Cityscape and 11 land slots | Confirmed | L1 also adds 2% more jailed troops | [Mansion](https://godfather5f.fandom.com/wiki/Mansion) (2015-11-25) |
| 48 | "Levels 2 through 16 each open 3 more land slots" | **Corrected** | The page lists +3 slots only for **L2–L10, L12 and L13**, and has no L11 entry. **L14, L15 and L16** list only "prerequisite for level 14/15/16 Estate buildings" and **2% / 4% / 6% reduced bail costs** | [Mansion](https://godfather5f.fandom.com/wiki/Mansion) |
| 49 | Cityscape cap = Mansion level; Cityscape respect bonus +3% (L2) to +36% (L13) | Confirmed | Level N: occupy N Cityscapes; +2N% jailed troops; +3(N−1)% Cityscape respect; −3(N−1)% Cityscape respect cooldown | [Mansion](https://godfather5f.fandom.com/wiki/Mansion) |
| 50 | Mansion caps other buildings ("a level-N building needs a level-N Mansion") | **Corrected (narrower)** | Documented only from L12 up. L12/L13 Mansion is a "prerequisite for all level 12/13 buildings"; L14–16 is a prerequisite for L14–16 Estate buildings. Example given: "for a level 12 hideout, you need a level 12 mansion". No gating is documented below L12 | [Mansion](https://godfather5f.fandom.com/wiki/Mansion); [Hideout](https://godfather5f.fandom.com/wiki/Hideout) |
| 51 | Estate unlocks: Wall 1, Armory/Vault 3, Front Gate 5, Guest House 6, Workshop 7, Guard Post 8 | Confirmed; first-round gaps now found | Also **Mansion 1, Library 1, Warehouse 4, Garage 9**. The Vault entry is written "Requirements: level 3" | [Estates](https://godfather5f.fandom.com/wiki/Estates) |
| 52 | Rackets unlock at Mansion 3/5/7 | Confirmed for later hoods | Greenwich Village, Brooklyn, Chinatown, Harlem, Atlantic City and Little Italy rackets unlock with the deed and at Mansion 3/5/7. First Neighborhood rackets are marked "level 1 / 5 / 11 / 23", and the page does not say which level | [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| 53 | Original cap was level 10, with a Don's Blessing needed for 9→10 | Confirmed | "can be upgraded to level 10"; a Steel Mill revision of 22 Apr 2012 shows L10 with "No Further Upgrades" **[Kabam]** | [Getting Started](https://godfather5f.fandom.com/wiki/Getting_Started) (2015-05-18); [Don's Blessing](https://godfather5f.fandom.com/wiki/Don%27s_Blessing); [Steel Mill history](https://godfather5f.fandom.com/wiki/Steel_Mill?action=history) |
| 54 | Cap later raised to 14–16: Sanction for 10→11…14, Permit for 15; Mansion listed to L16 | Confirmed, and later exceeded | By Nov 2017 GF5FCalc models Mansion and Hideout levels up to **33** and Bureaucracy to 25 **[RockYou]** (Q5) | [Don's Sanction](https://godfather5f.fandom.com/wiki/Don%27s_Sanction); [GF5FCalc jail calc](https://www.gf5fcalc.com/jailcalc) |
| 55 | Costs double every level | Confirmed up to L10–L12; **corrected** after | Doubling holds for Hideout, Warehouse, Wall (from L2), Restaurant, Steel Mill, Cement Factory, Guard Post and Garage. **Hideout L12, L13, L14 and L15 all cost 2,457,000 cash and 1,024,000 food/steel/cement**; only the gating items grow (1 Sanction → 2 → 2 → a Permit). Research costs grow ×1.5, then ×1.6, then about ×1.7 per level, not ×2 | [Hideout](https://godfather5f.fandom.com/wiki/Hideout); [Logistics](https://godfather5f.fandom.com/wiki/Logistics) |
| 56 | Kabam-era descriptions of Estate and Mansion (GuideScroll, Gamezebo, Techulator) | Unverifiable | These sites could not be re-opened. The descriptions are consistent with the wiki | — |
| 57 | Greenwich Village rackets at Mansion L3/L5/L7; Business District at Mansion 7; Burgess Bank at Harlem Mansion L3 | Confirmed | — | [Rackets](https://godfather5f.fandom.com/wiki/Rackets); [Burgess Bank](https://godfather5f.fandom.com/wiki/Burgess_Bank) |
| 58 | Wall trains defensive units, unlocks new ones and adds defense; L1 and L10 costs | Confirmed | "Here you can train Defensive Units… Each Upgrade to the Wall unlocks new defensive units". Full table in Q2 | [Wall](https://godfather5f.fandom.com/wiki/Wall) (2018-11-24) |
| 59 | Armory unlocks at Mansion L3; items raise attack and health; gold items sell for cash | Confirmed | Set bonuses in Q2 | [Armory](https://godfather5f.fandom.com/wiki/Armory) |
| 60 | Vault: "First Neighborhood only" versus a per-estate listing | **Conflict** confirmed | Vault page: "a building in the First Neighborhood Mansion only. (It is not available in other hoods)". The Estates page lists it with "Requirements: level 3" | [Vault](https://godfather5f.fandom.com/wiki/Vault) (2014-11-05); [Estates](https://godfather5f.fandom.com/wiki/Estates) |
| 61 | Front Gate (L5): attack intel | Confirmed and extended | Full L1–L11 intel ladder, plus L10 (+25%) and L11 (+50%) attacker march time; L10 needs a Blessing and L11–13 need a Sanction each (Q2) | [Front Gate](https://godfather5f.fandom.com/wiki/Front_Gate) (2014-12-27) |
| 62 | Guest House (L6): each upgrade lets more crew members reinforce you | Confirmed | Level N houses troops from N crew members (L1–12). L10/L11/L12 give +10/20/50% attack to defending offensive troops | [Guest House](https://godfather5f.fandom.com/wiki/Guest_House) (2015-07-11) |
| 63 | Workshop (L7) cuts training time for "human units (Professionals, Hitmen, Thugs)" | **Corrected** | The Workshop page (L1–14) gives **−2.5%/level for Health and Operative units** and **−1.25%/level for Balance and Support units**. The "Professionals, Hitmen, Thugs" wording comes from the 1 Jan 2012 blog **[Kabam]**, written before the unit-class system | [Workshop](https://godfather5f.fandom.com/wiki/Workshop) (2014-11-05); [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html) |
| 64 | Guard Post (L8) cuts defensive-unit training; Guard Dog needs Guard Post 6 + Wall 6 | Confirmed | Guard Dog also needs Logistics 12. Every Guard Post level needs Steel Mill L3; −5%…−35% per-level table in Q2 | [Guard Dog](https://godfather5f.fandom.com/wiki/Guard_Dog); [Guard Post](https://godfather5f.fandom.com/wiki/Guard_Post) (2014-09-11) |
| 65 | Garage: −2.5% training time per level for Damage units | Confirmed and extended | Damage **and Shock** units −2.5%/level; Balanced and Support −1.25%/level. It "stacks additively" with the Workshop. Unlocks at Mansion 9 | [Garage](https://godfather5f.fandom.com/wiki/Garage) (2014-09-11) |
| 66 | Council Room: 9 seats; advisors levelled 1–18 with Don's Decrees | Confirmed for the 2016–17 pages; **changed later** | Seats once cost 25 Diamonds each (War seat free); later all seats became free. GF5FCalc (Nov 2017) lets advisors reach **level 40** **[RockYou]** | [Council Room](https://godfather5f.fandom.com/wiki/Council_Room); [Don's Decree](https://godfather5f.fandom.com/wiki/Don%27s_Decree); [GF5FCalc advisor bonus calc](https://www.gf5fcalc.com/bonuscalc) |
| 67 | Greenwich Village brought a "Consigliere" (press, Jan 2012); 2012 estate build order (GuideScroll) | Unverifiable | — | — |
| 68 | Restaurant: L5 4m46s, L6 10m, L7 25m, L8 ~1 h (76,800/25,600/64,000/25,600); L10 needs a Blessing, L11 a Sanction | Confirmed | L8 time is exactly 1h 1m 17s | [Restaurant](https://godfather5f.fandom.com/wiki/Restaurant) |
| 69 | Cement Factory L10: Blessing + 307,000 cash, 256,000 food, 102,400 steel; 7 h | Confirmed | "307,000" is likely a typo for 307,200 | [Cement Factory](https://godfather5f.fandom.com/wiki/Cement_Factory) |
| 70 | Steel Mill: no figures | Now found | Full table in Q2, with its 2012→2013 change | [Steel Mill](https://godfather5f.fandom.com/wiki/Steel_Mill) (2015-08-09) |
| 71 | Hideout cuts training time "(1%?)" per level | Confirmed as unknown | The Kabam-era blog: "the hideout does not state the % at how much it decreases training time, it is noticeable" | [Hideout](https://godfather5f.fandom.com/wiki/Hideout); [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html) |
| 72 | Hideout costs: L1, L6 and L10; L11 1 Sanction; L12 2,457,000/1,024,000 + Sanction + Mansion 12; L13–14 2 Sanctions each; L15 a Permit | Confirmed | L11 costs 1,228,000/512,000. L14 also "reduces bail cost". Full table in Q2 | [Hideout](https://godfather5f.fandom.com/wiki/Hideout) |
| 73 | Hideout unit gates: Thug 1, Arsonist 2, Bruiser 4, Hitman 6, Enforcer 7, Assassin 9, Frontman 12 | Confirmed per troop pages, with a **Conflict** | The Hideout page (both its 2014 revision and the current one) lists **Bruisers at L3 and Demolitionist at L4**. The troop pages say Bruiser L4 and Demolitionist L3 | [Hideout](https://godfather5f.fandom.com/wiki/Hideout); [Bruiser](https://godfather5f.fandom.com/wiki/Bruiser); [Demolitionist](https://godfather5f.fandom.com/wiki/Demolitionist) |
| 74 | "Build 14–18 hideouts… evenly" (attributed to Gamelytic) | Confirmed; source corrected | The verifiable source is the Kabam-era blog: "make sure to build 14-18 hideouts and keep them all equally leveled" **[1 Jan 2012]**. Gamelytic was not re-checked | [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html) |
| 75 | Layout advice: one each of Restaurant, Steel Mill and Cement Factory; the rest Hideouts plus a few Apartments | Confirmed | "Power build": 1 Steel Mill, 1 Restaurant, 1 Cement Factory, 5 Apartments, the rest Hideouts. "Resource build": 3/3/3, 5 Apartments, the rest Hideouts. A 6 Mar 2012 talk comment: "1 Cement, 1 Restaurant, 1 steel, 1-2 Apartments, rest Hideouts. All your Resources come from attacking Gangs" *(talk page)* **[Kabam]** | [Neighborhood Builds](https://godfather5f.fandom.com/wiki/Neighborhood_Builds) (2017-10-18); [Talk:Neighborhood Buildings](https://godfather5f.fandom.com/wiki/Talk:Neighborhood_Buildings) |
| 76 | The Radley Pawn Shop trades Favors for Kickbacks | Confirmed and extended | It also turns contracts into Favors and gives −1% training/crafting time per level | [The Radley Pawn Shop](https://godfather5f.fandom.com/wiki/The_Radley_Pawn_Shop) |
| 77 | First Neighborhood has 12 exclusive buildings | Confirmed | Vault, Exchange, the five boxing arenas (Marnie Garden, St. Marco Arena, Duke Palace, Bolser's Arena, Rosales Arena), La Cugina's Suite, Rug, Bench, Mailbox, Chandelier | [First Neighborhood](https://godfather5f.fandom.com/wiki/First_Neighborhood) (2015-07-17) |
| 78 | Bronze Building Permit text; Silver/Gold permit effects not found | Confirmed; still not found | Silver and Gold Building Permits (and Bundles) appear only as Cornerstone Mystery Box and Brick and Mortar Box prizes (Jan 2016 listing) | [Bronze Building Permit](https://godfather5f.fandom.com/wiki/Bronze_Building_Permit) (2015-06-04); [GF5FCalc On Sale](https://www.gf5fcalc.com/sale) |
| 79 | Inference: cost(L) = cost(L1) × 2^(L−1), Hideout ~2,457,600 at L12 | Confirmed to L12 | It does not hold beyond L12 (row 55) | [Hideout](https://godfather5f.fandom.com/wiki/Hideout) |
| 80 | Inference: the Wall's L10 cement (1,536,000) "breaks the pattern" | **Corrected** | From L2 on, Wall cement **equals** Wall cash (6,000, 12,000 … 768,000, 1,536,000), so L10 fits. The outlier is **L1's 500 cement** against 3,000 cash | [Wall](https://godfather5f.fandom.com/wiki/Wall) |
| 81 | Inference: 56 land slots at Mansion L16 | **Corrected** | Documented total: 11 + 3 × 11 = **44** slots by Mansion L13 (47 if the undocumented L11 also adds 3). No slots are listed for L14–16 | [Mansion](https://godfather5f.fandom.com/wiki/Mansion) |
| 82 | Gap: can neighborhood buildings be demolished, and does the Wrecking Ball do it? | Now found | Buildings "can be torn down and rebuilt". The Wrecking Ball "destroys any Neighborhood Building". The Kabam-era blog: wrecking balls come from Lucky Chance, and "Even if the building is Lv9, you don't lose the respect or exp you've gained from that building" | [Getting Started](https://godfather5f.fandom.com/wiki/Getting_Started); [Wrecking Ball](https://godfather5f.fandom.com/wiki/Wrecking_Ball) (2014-12-21); [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html) |

**First-round §3: research**

| # | First-round claim | Verdict | Verified / corrected fact | Source |
|---|---|---|---|---|
| 83 | Research happens in the Library, one topic at a time; Library level gates research level | Confirmed | Only "one timer of each type can be active at any one time" | [Research](https://godfather5f.fandom.com/wiki/Research); [Getting Started](https://godfather5f.fandom.com/wiki/Getting_Started) |
| 84 | Topic effects (Logistics +1,000 march; Trafficking crew trades; Medicine +5% health; Muscle +5% attack; Bureaucracy +250 jail; Capacity +5%; Construction +2.5%; Cooking, Cementing and Steelwork +5%; Spying; Maneuver +10%; Proficiency; Quick Draw +0.5%; Mechanics +5%) | Confirmed, with additions | Missing from the first round: **Carjacking** (+10% combat speed), **Corruption** (−2.5% training time for Health and Operative units, −1.25% for Balanced/Support), **Barricade** (+0.5% entrench chance, Queens only) | [Research](https://godfather5f.fandom.com/wiki/Research); [Library](https://godfather5f.fandom.com/wiki/Library) (2015-11-04) |
| 85 | Proficiency: −2.5% training time for Damage units, −1.25% for Balanced | Confirmed and extended | Damage **and Shock** −2.5%; Balanced **and Support** −1.25% | [Library](https://godfather5f.fandom.com/wiki/Library) |
| 86 | Max levels: 40 for most; Bureaucracy 10; others not found | Confirmed, now complete | All topics 40, except BlackMail 10 and Bureaucracy 10; Barricade "?". The Carjacking page still says **25**, the pre-2015 cap. GF5FCalc (2017) allows Bureaucracy **25** | [Research](https://godfather5f.fandom.com/wiki/Research); [Carjacking](https://godfather5f.fandom.com/wiki/Carjacking); [GF5FCalc jail calc](https://www.gf5fcalc.com/jailcalc) |
| 87 | BlackMail (+1% troops trained) needs Muscle 21 + Medicine 21 + Library 12 | Confirmed | Max level 10 | [BlackMail](https://godfather5f.fandom.com/wiki/BlackMail); [Research](https://godfather5f.fandom.com/wiki/Research) |
| 88 | Cooking, Cementing and SteelWork existed in 2012 (BBGsite) | Confirmed by revision history **[Kabam]** | On 30 Dec 2012 the Research page had sections for Logistics, Cooking, Cementing, Steelwork, Spying, Trafficking, Capacity, Maneuver, Mechanics, Carjacking, Corruption, Construction, Proficiency, Medicine and Muscle (15 topics). Later additions: BlackMail by Sep 2013, Bureaucracy Aug 2014, Quick Draw Sep 2014, Barricade Jul 2015 | [Research history](https://godfather5f.fandom.com/wiki/Research?action=history) |
| 89 | Research grants respect "depending on what level the research is"; research respect is permanent (GuideScroll) | First part confirmed; "permanent" unverifiable | Logistics respect per level: 35, 43, 54 … 688 (Q2) | [Respect](https://godfather5f.fandom.com/wiki/Respect); [Logistics](https://godfather5f.fandom.com/wiki/Logistics) |
| 90 | Library bug: L7 shows Logistics 7 but allows 13 | Confirmed as printed | The Logistics cost table implies Library 7 allows Logistics **14** (row 92) | [Current bugs](https://godfather5f.fandom.com/wiki/Current_bugs) (2014-09-07) |
| 91 | Inference: "a flat list, not a branching tree" | **Corrected** | A prerequisite tree rooted in Logistics. Cooking, Cementing and Steelwork n need Logistics n plus their building at level ⌈n/2⌉. Trafficking and Capacity need all three at n. Mechanics needs Trafficking; Maneuver needs Spying; Construction needs Maneuver. Medicine needs Corruption + Construction; Muscle needs Proficiency + Mechanics. BlackMail needs Muscle 21 + Medicine 21 + Library 12. Quick Draw and Barricade are hood-locked (Q2) | [Research](https://godfather5f.fandom.com/wiki/Research) and topic pages |
| 92 | Inference: max research level ≈ 2 × Library level − 1 (so Library about 20) | **Corrected** | In the Logistics table, research levels 2k−1 and 2k **both** require Library k. So max research = **2 × Library level**, and level 40 implies Library 20 | [Logistics](https://godfather5f.fandom.com/wiki/Logistics) |
| 93 | Gap: Kabam-era caps; Quick Draw and BlackMail possibly later additions | Now found; **corrected** | Both are Kabam-era (BlackMail 2013, Quick Draw Sep 2014). Caps were 20 in Mar 2012 and 22 in Oct 2012 *(talk page)*; 25–30 in Sep 2014; 40 (BlackMail/Bureaucracy 10) on 18 May 2015 | [Talk:Research](https://godfather5f.fandom.com/wiki/Talk:Research); [Research history](https://godfather5f.fandom.com/wiki/Research?action=history) |
| 94 | What "crew trades" (Trafficking) means | Still unclear | 2012 players also guessed *(talk page)* | [Talk:Research](https://godfather5f.fandom.com/wiki/Talk:Research) |

**First-round §4: territory**

| # | First-round claim | Verdict | Verified / corrected fact | Source |
|---|---|---|---|---|
| 95 | Gangs are NPC neighborhoods, levels 1–10, attacked for loot | Confirmed | Troop counts and the loot table are in Q4. Murder Inc. adds levels 1–5 | [Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) (2014-09-16); [Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc) (2018-11-01) |
| 96 | Cityscapes: same troops as a gang of that level; production % and respect; collect respect after holding more than 6 h; timer resets | Confirmed | — | [Cityscapes](https://godfather5f.fandom.com/wiki/Cityscapes); [Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) |
| 97 | Ownership and limits of Cityscapes | Confirmed and extended **[Kabam]** | You need an open Cityscape slot. "u became owner automatically after u defat it, but u need to have empty slot" *(talk page, Jan 2012)*. The ABANDON button frees a slot, and its units return. Cityscapes drop no armor | [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html); [Talk:Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Talk:Gangs_%26_Cityscapes) |
| 98 | Slums cannot be attacked; used to place or move a neighborhood | Confirmed | Moving needs "the required items". Kabam's Super Move Bundle contained 8 Chosen Relocation and a Witness Protection Bundle | [Slum](https://godfather5f.fandom.com/wiki/Slum) (2015-08-10); [Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle) (2014-11-15) |
| 99 | Greenwich Village (Jan 2012) "doubles land and resources" (press) | Unverifiable as quoted; consistent | The deed's store text: "Use this item on a Slum to start your second Neighborhood" | [GF5FCalc On Sale](https://www.gf5fcalc.com/sale) |
| 100 | Deed sources for Greenwich Village, Brooklyn, Park Avenue, Chinatown and Harlem | Confirmed | Including Brooklyn = 1 Daily Token and Chinatown = 4 Daily Tokens | [Greenwich Village](https://godfather5f.fandom.com/wiki/Greenwich_Village); [Brooklyn](https://godfather5f.fandom.com/wiki/Brooklyn); [Park Avenue](https://godfather5f.fandom.com/wiki/Park_Avenue); [Chinatown](https://godfather5f.fandom.com/wiki/Chinatown); [Harlem](https://godfather5f.fandom.com/wiki/Harlem) |
| 101 | "Village Expansion bonds no longer drop" conflicts with GV bonds dropping from gangs L6+ | **Conflict** confirmed | — | [Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc); [Bonds](https://godfather5f.fandom.com/wiki/Bonds) |
| 102 | Harlem bonds: from L8+ gangs and Murder Inc., or Murder Inc. L2 only | **Conflict** confirmed | Harlem page: 100 bonds from gangs L8+ and Murder Inc. Bonds page: Harlem (and Harlem East) bonds from Murder Inc. L2 only | [Harlem](https://godfather5f.fandom.com/wiki/Harlem) (2016-02-03); [Bonds](https://godfather5f.fandom.com/wiki/Bonds) |
| 103 | Atlantic City, Doria Airport and Queens unlock methods not retrieved | Now found | **Atlantic City:** store (max 10 Diamonds), 1 Daily Token, Lucky Chance, 100 bonds. **Doria Airport:** store (max 30 Diamonds), bonds, or 31 Daily Tokens. **Queens:** store ("as little as 299 Diamonds"; regular 399 in Jan 2016) or the Rockaway Mystery Box. **Little Italy:** Wheel Game, or store at 149 Diamonds | [Atlantic City](https://godfather5f.fandom.com/wiki/Atlantic_City) (2016-02-03); [Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport); [Queens](https://godfather5f.fandom.com/wiki/Queens); [Little Italy](https://godfather5f.fandom.com/wiki/Little_Italy) (2016-04-04) |
| 104 | First Neighborhood: 2 expansions, 4 rackets, 4 exclusive troops, 12 exclusive buildings; 100 bonds unlock the East Expansion | Confirmed | The bonds are **Capital Bonds** (from gangs L6+ and all Murder Inc.) | [First Neighborhood](https://godfather5f.fandom.com/wiki/First_Neighborhood); [Bonds](https://godfather5f.fandom.com/wiki/Bonds) |
| 105 | Other expansions: GV East, Harlem East, AC East (3 buildings), Brooklyn (1 expansion, 3 buildings) | Confirmed and extended | Every East Expansion has the same regular buildings plus 2–3 hood-specific ones (Q4). Doria and Queens have none. By Nov 2017, GF5FCalc also lists **West** expansions for GV, Brooklyn, Park Avenue and Atlantic City **[RockYou]**; these are not on the wiki | [Atlantic City East Expansion](https://godfather5f.fandom.com/wiki/Atlantic_City_East_Expansion); [Greenwich Village East Expansion](https://godfather5f.fandom.com/wiki/Greenwich_Village_East_Expansion) (2018-06-23); [GF5FCalc jail calc](https://www.gf5fcalc.com/jailcalc) |
| 106 | A GuideScroll extract's "level 23, $27,200 every 18 h" racket is probably the Fat Cat Club, not Main Street Station | Confirmed | Rackets page: Fat Cat Club "level 23", $27,200/18 h; Main Street Station "level 1", $750/5 min | [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| 107 | Racket payout table | Confirmed with **corrections and conflicts** | Brooklyn's FDNY 3,800 versus 10,000 per 25 min is the 2013 page versus later pages (Q5). Brooklyn Bridge = $65,000/18 h with ×10/×50/×100 multipliers. Harlem's Striver's Row and Continental Club are **swapped** between the Rackets page and their own pages. Atlantic City: Boardwalk $10,000/25 min, Respectable Establishment $25,000/3.5 h. Park Avenue and Queens values now found (Q4) | [Rackets](https://godfather5f.fandom.com/wiki/Rackets); [Brooklyn](https://godfather5f.fandom.com/wiki/Brooklyn) (2017-10-03); [Harlem](https://godfather5f.fandom.com/wiki/Harlem) |
| 108 | First Neighborhood and GV rackets have no slot machine; later rackets can roll bonus cash or items | Confirmed | Multipliers are ×2/×3/×4 (Brooklyn Bridge ×10/×50/×100). Rackets can also roll troops, Favors or Kickbacks | [Rackets](https://godfather5f.fandom.com/wiki/Rackets); [Atlantic City](https://godfather5f.fandom.com/wiki/Atlantic_City) |
| 109 | New-player protection lasts one real-life week; attacking player targets breaks it, NPC attacks do not | Confirmed **[Kabam, 1 Jan 2012]** | "The timer is one real life week from the day you started playing"; attacking player-controlled Cityscapes "will break your protection status" | [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html) |
| 110 | Starting resource bonus during the 7-day protection (BBGsite); pick the smallest Family (GuideScroll) | Unverifiable | — | — |
| 111 | Inference: later neighborhoods "probably post-2012, possibly RockYou-era" | **Corrected** | Wiki page creation dates: Chinatown 30 Jan 2013; GV, Park Avenue and Doria 3 Dec 2013; Brooklyn racket pages 29 Oct 2013; Little Italy 27 Aug 2014; Atlantic City and Harlem 5 Sep 2014. A player asked in Aug 2013 where to get "park ave, atlantic city, chinatown and doria airport bonds" *(talk page)*. **Only Queens (page created 4 Nov 2015) is RockYou-era** | fandom API first revisions of each page; [Talk:Vault](https://godfather5f.fandom.com/wiki/Talk:Vault) |
| 112 | Gap: roles of the Imperial States Building and Wall Street | Now found | **Imperial States Building:** attack once per 10 h; 10 floors; floor 10 gives a Penthouse Mystery Box. **The Tower and Wall Street:** "Turf War" king-of-the-hill targets for Families, giving a respect bonus; a Family may not hold both | [Imperial States Building](https://godfather5f.fandom.com/wiki/Imperial_States_Building); [The Tower](https://godfather5f.fandom.com/wiki/The_Tower); [Wall Street](https://godfather5f.fandom.com/wiki/Wall_Street) |

**First-round §5–6: timers, items and front matter**

| # | First-round claim | Verdict | Verified / corrected fact | Source |
|---|---|---|---|---|
| 113 | One timer each for construction, research and training | Confirmed | Kabam-era player answer to "Can you train more then one lot at a time?": "no" *(talk page, Dec 2011)* | [Getting Started](https://godfather5f.fandom.com/wiki/Getting_Started); [Talk:Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Talk:Gangs_%26_Cityscapes) |
| 114 | Speed-ups of 5 min, 15 min, 1 h, 2.5 h, 8 h, 15 h, 1 day | **Corrected (incomplete)** | Also **1 min, 2.5 days, 4 days and 7 days**, with Diamond prices (Q2). They work on "any countdown": march, training, research, building, advisor jail | [Speedups](https://godfather5f.fandom.com/wiki/Speedups) (2014-12-06) |
| 115 | Construction research −2.5% time; Maneuver +10% speed toward friendly tiles; training reducers | Confirmed | Scopes corrected in rows 63, 65 and 85 | [Research](https://godfather5f.fandom.com/wiki/Research) |
| 116 | Crews of 1–50; certain store items can be bought for the whole crew; members can station units | Confirmed | GF5FCalc's store listing marks each item "Crew purchase: Yes/No" | [FAQs](https://godfather5f.fandom.com/wiki/FAQs); [GF5FCalc On Sale](https://www.gf5fcalc.com/sale) |
| 117 | No crew "help" button found | Still none found | The full wiki dump has no such feature | — |
| 118 | Diamond instant-finish pricing not found | Now found | Per-level "or N Diamonds" prices match the speed-up price tiers (Q2) | [Garage](https://godfather5f.fandom.com/wiki/Garage); [Restaurant](https://godfather5f.fandom.com/wiki/Restaurant) |
| 119 | Is the build queue per neighborhood or per account? | Still not stated | — | — |
| 120 | Don's Blessing: L9→10; a Lucky Chance prize | Confirmed and extended | **5 Diamonds** in the store. Drops from **L9 and L10 gangs**; also in Penthouse and Construction Mystery Boxes | [Don's Blessing](https://godfather5f.fandom.com/wiki/Don%27s_Blessing) (2018-01-16) |
| 121 | Don's Decree, Don's Appreciation, Kickbacks and Favors bundles; armory items only from attacking; Murder Inc. drops | Confirmed | Don's Appreciation costs 20 Diamonds | [Don's Decree](https://godfather5f.fandom.com/wiki/Don%27s_Decree); [Don's Appreciation](https://godfather5f.fandom.com/wiki/Don%27s_Appreciation); [Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc) |
| 122 | Functions of the Wrecking Ball and Car Parts not found | Now found | Wrecking Ball: row 82. **Car Parts** are Albern equipment. They upgrade for time only up to L5; L6–10 need a Bronze Toolbox, L10–15 a Silver Toolbox and L15–20 a Gold Toolbox. They come from Mystery Boxes or Diamond-spend rewards | [Car Parts](https://godfather5f.fandom.com/wiki/Car_Parts) (2018-02-17) |
| 123 | Lucky Chance mechanics; Daily Token redemption "at the discretion of RockYou" | Confirmed | Full redemption list in Q3 | [Lucky Chance](https://godfather5f.fandom.com/wiki/Lucky_Chance); [Daily Tokens](https://godfather5f.fandom.com/wiki/Daily_Tokens) |
| 124 | Free Diamonds from daily Lucky Chance and level-ups (AskMeFast) | Unverifiable | The Diamonds page lists free Diamonds from offers, events and tournament servers | [Diamonds](https://godfather5f.fandom.com/wiki/Diamonds) |
| 125 | "No purchasable shield/truce item was found" | **Wrong** | The **Olive Branch**: "all neighborhoods protected", you "cannot attack or be attacked". Prices: 12 h = 25 Diamonds, 24 h = 40 Diamonds; also a Lucky Chance prize. Page created 13 Sep 2014 **[Kabam]** | [Olive Branch](https://godfather5f.fandom.com/wiki/Olive_Branch) (2014-11-05) |
| 126 | 2012 store production boosts (BBGsite) | Unverifiable for 2012 | The Super Move Bundle (server merge, Nov 2014) contained 7-day Cash, Food, Cement and Steel boosts plus Attack and Health boosts **[Kabam]** | [Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle) |
| 127 | Inference: most items are RockYou-era monetization layers | **Corrected** | Kabam-era evidence: Lucky Chance and Wrecking Balls by 1 Jan 2012 (blog). Vault and bonds by Oct 2012. Don's Sanction by Mar 2013 (Talk:Vault: a Bearer Box "usually gives out… Don's Blessing/Sanction"). Kickbacks and Favors by Dec 2013. Olive Branch Sep 2014. Moneyman and Exchange Oct 2014. Tributes and Appointments Nov 2014. Daily Tokens also existed by Dec 2014: the Training Whistle page, last edited 6 Dec 2014, already lists "30% for 4 tokens". RockYou later ran the redemption list. Clearly 2015+: Queens (Nov 2015), Murder Inc. L5 (Jan 2017), advisor levels to 40 (2017) | [godfatherff](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html); [Talk:Vault](https://godfather5f.fandom.com/wiki/Talk:Vault); fandom API first revisions; [Bloody War](https://godfather5f.fandom.com/wiki/Bloody_War) |
| 128 | "The wiki's FAQ says RockYou bought the rights from Kabam in 2015" | **Corrected (location)** | The statement is on the **wiki main page** (edited 2020-01-28). The FAQs page is Kabam-era material (closed beta, Kabam Gold) | [wiki main page](https://godfather5f.fandom.com/wiki/The_Godfather_Five_Families_Wiki); [FAQs](https://godfather5f.fandom.com/wiki/FAQs) |

### Inferences
- **The first round's wiki-derived numbers were reliable; its inferences were the weak point.** These were the "flat research list", the Wall-cement "anomaly", 56 slots at Mansion L16, "probably RockYou-era" neighborhoods and items, and "no shield item". Each came from missing data, not from bad extracts.
- **The GuideScroll/BBGsite troop figures should not be used as Kabam-era fact** until they can be re-opened. Where they can be compared with the wiki, they disagree in a consistent direction: higher upkeep and Influence for mid/high-tier units. That fits a later rebalance, but could equally be extraction error. This is an inference only.

### Gaps
- Unverifiable without archive access: all GuideScroll, BBGsite, Gamezebo, Techulator, DevilsMMO, Joystiq/AOL and MMOHuts extracts quoted in round 1.
- The Category:Defensive Troops quote used in round 1 is not in the downloaded dump. Its substance is confirmed by the individual troop pages.

---

## 2. What are the full per-level tables for buildings and research (with queues, speed-ups, Diamond pricing and level-cap items)?

### Takeaway
Every Estate and slot building has a per-level wiki table, usually to L9–L12. They share one template:
- **Cost doubles every level** through L12, for each of cash, food, steel and cement.
- **Each production building is expensive in a different resource:**
  - Restaurant: steel
  - Steel Mill: cement
  - Cement Factory: food
  - Hideout and Warehouse: cash
- **Gating items replace doubling at the top:**
  - L10 needs a **Don's Blessing**
  - L11–L14 need **Don's Sanctions**
  - L15 needs a **Don's Permit**
  - from L12, a **Mansion of the same level**

**Hourly output follows a triangular series, base × n(n+1)/2:**
- 100 for food/steel/cement (to L8), with capacity = 100 × hourly output
- 80 for Apartment cash
- 120 for Hideout cash

The L9/L10 resource values were buffed in 2012–13 (Steel Mill L9 4,500 → 10,000/h; L10 5,500 → 30,000/h). L11 (100,000/h) and L12 (500,000/h) were added in 2015–16.

**Research is an 18-topic prerequisite tree rooted in Logistics.**
- Costs grow ×1.5 per level, then ×1.6, then about ×1.7.
- Times grow ×1.5 per level, then ×2 from L13.
- Each Library level unlocks two research levels.

**Queues:** one construction, one research and one training timer. Speed-ups run from 1 min (1 Diamond) to 7 days (400 Diamonds). The Diamond "finish now" price equals the price of the smallest speed-up that covers the remaining time.

### Cited Findings

**2.1 Upgrade rules and gating items**
- Getting Started: Estate and Neighborhood buildings "can be upgraded to level 10". Going from 9 to 10 needs a Don Blessing from the store. Buildings can be torn down and rebuilt, and placement does not matter — [Getting Started](https://godfather5f.fandom.com/wiki/Getting_Started) (2015-05-18).
- **Don's Blessing** (L9→10): store price 5 Diamonds. It is a Lucky Chance prize, drops from L9 and L10 gangs, and comes in the Penthouse and Construction Mystery Boxes. It was once redeemable for boarding passes at the airport — [Don's Blessing](https://godfather5f.fandom.com/wiki/Don%27s_Blessing) (2018-01-16).
- **Don's Sanction** "upgrade[s] buildings in any neighborhood from level 10 to level 11, 12, 13, or 14". It works on "all Estate buildings, as well as neighborhood buildings and neighborhood expansion buildings". Prices: 110 Diamonds, or 5 for 300. Also from Mystery Boxes, the Don's Ransom Bundle (50 Sanctions + 50 Blessings + 500 Boxing Tickets) and the Don's Sanction Bundle (5 Sanctions, in the Rockaway Mystery Box) — [Don's Sanction](https://godfather5f.fandom.com/wiki/Don%27s_Sanction) (2016-06-12).
- A Mar 2013 player comment *(talk page)* already names "Don's Blessing/Sanction" as Bearer Box prizes, so Sanctions existed in the **Kabam** era — [Talk:Vault](https://godfather5f.fandom.com/wiki/Talk:Vault).
- **Don's Permit** has no wiki page. Where it appears:
  - Hideout L15 requires it — [Hideout](https://godfather5f.fandom.com/wiki/Hideout)
  - Murder Inc. L4 drops it — [Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc)
  - it is a Wheel Game (Johnny Hacksaw box) prize — [Wheel Game](https://godfather5f.fandom.com/wiki/Wheel_Game) (2016-04-13)
  - Permits and "Permit Bundles" are Brick and Mortar Box and Cornerstone Mystery Box prizes (store listing of Jan 2016) — [GF5FCalc On Sale](https://www.gf5fcalc.com/sale)
- **Building Permits** (Doria Airport and expansions):
  - A Bronze Building Permit upgrades one Doria building, or a First Neighborhood West Expansion building or "establishment", "up to level 6-10". It comes from the store, Lucky Chance and the Doria Flight School — [Bronze Building Permit](https://godfather5f.fandom.com/wiki/Bronze_Building_Permit).
  - "Every Doria building needs Building Permits to upgrade to certain levels", while Sky Lounge upgrades "need only time" — [Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport).
  - Silver and Gold Building Permits (and Bundles) and **Zoning Permits** (5× or 10×) appear only as Cornerstone Mystery Box prizes; their effects are undocumented — [GF5FCalc On Sale](https://www.gf5fcalc.com/sale).
- **Wrecking Ball**: destroys any neighborhood building; sold for Diamonds and a Lucky Chance prize — [Wrecking Ball](https://godfather5f.fandom.com/wiki/Wrecking_Ball).
- Build times "may vary based on any advisors that decrease build times, or level of Construction research" (Hideout page, 2014 revision) — [Hideout](https://godfather5f.fandom.com/wiki/Hideout).

**2.2 Mansion (HQ)**: from [Mansion](https://godfather5f.fandom.com/wiki/Mansion) (2015-11-25). The page gives no costs or times. "Cumulative slots" is computed.

| Level | Cityscapes occupiable | Land slots added | Cumulative slots | Extra jailed troops | Cityscape respect | Cityscape respect cooldown | Other |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 11 | 11 | 2% | — | — | — |
| 2 | 2 | +3 | 14 | 4% | +3% | −3% | — |
| 3 | 3 | +3 | 17 | 6% | +6% | −6% | Armory and Vault unlock |
| 4 | 4 | +3 | 20 | 8% | +9% | −9% | Warehouse unlocks |
| 5 | 5 | +3 | 23 | 10% | +12% | −12% | Front Gate unlocks |
| 6 | 6 | +3 | 26 | 12% | +15% | −15% | Guest House unlocks |
| 7 | 7 | +3 | 29 | 14% | +18% | −18% | Workshop unlocks |
| 8 | 8 | +3 | 32 | 16% | +21% | −21% | Guard Post unlocks |
| 9 | 9 | +3 | 35 | 18% | +24% | −24% | Garage unlocks |
| 10 | 10 | +3 | 38 | 20% | +27% | −27% | — |
| 11 | *(no entry on the page)* | ? | 38 or 41 | ? | ? | ? | — |
| 12 | 12 | +3 | 41 or 44 | 24% | +33% | −33% | Prerequisite for all level-12 buildings |
| 13 | 13 | +3 | 44 or 47 | 26% | +36% | −36% | Prerequisite for all level-13 buildings |
| 14 | — | — | — | — | — | — | Prerequisite for L14 Estate buildings; −2% bail costs |
| 15 | — | — | — | — | — | — | Prerequisite for L15 Estate buildings; −4% bail costs |
| 16 | — | — | — | — | — | — | Prerequisite for L16 Estate buildings; −6% bail costs |

- Estate unlocks (Mansion level) are from [Estates](https://godfather5f.fandom.com/wiki/Estates); Mansion, Library and Wall unlock at 1.
- The Mansion is also where you "set your troops to defend or hide", and where a Don sends a "don's message" — [Mansion](https://godfather5f.fandom.com/wiki/Mansion).
- Kabam-era player claim *(user blog, 30 Dec 2011)*: "you need to upgrade your wall to unlock further leveling of your estate to be able to take control of more cityscapes", so a player's Cityscape count roughly equals their Wall level — [godfatherff: Advance Tips](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html).
- Page history: L10–14 subheadings were added 30 Sep 2014. The L14 information was deleted 26 Nov 2014. The L14–16 bail-cost lines are on the current (25 Nov 2015) version — [Mansion history](https://godfather5f.fandom.com/wiki/Mansion?action=history).
- **[RockYou]** GF5FCalc's jail calculator (Nov 2017) offers Mansion levels 1–33, each adding 2% jail ratio (66% at L33) — [GF5FCalc jail calc](https://www.gf5fcalc.com/jailcalc).

**2.3 Warehouse** (unlocks at Mansion 4): from [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse) (2015-11-25; page created 2012-10-06). Costs are cash / food / steel / cement.

| Level | Cash protected | Each other resource protected | Upkeep protection | Cost |
|---|---|---|---|---|
| 1 | 200,000 | 100,000 | — | 1,500 / 1,000 / 300 / 300 |
| 2 | 400,000 | 200,000 | — | 3,000 / 2,000 / 600 / 600 |
| 3 | 600,000 | 300,000 | — | 6,000 / 4,000 / 1,200 / 1,200 |
| 4 | 800,000 | 400,000 | — | 12,000 / 8,000 / 2,400 / 2,400 |
| 5 | 1,000,000 | 500,000 | — | 24,000 / 16,000 / 4,800 / 4,800 |
| 6 | 1,200,000 | 600,000 | — | 48,000 / 32,000 / 9,600 / 9,600 |
| 7 | 1,400,000 | 700,000 | — | 96,000 / 64,000 / 19,200 / 19,200 |
| 8 | 1,600,000 | 800,000 | — | 192,000 / 128,000 / 38,400 / 38,000 (sic) |
| 9 | 1,900,000 (sic; pattern gives 1,800,000) | 900,000 | — | 384,000 / 256,000 / 76,800 / 76,000 (sic) |
| 10 | 2,000,000 | 1,000,000 | 10% of cash protected from hourly upkeep | not listed |
| 11 | 2,200,000 | 1,100,000 | 25% | 1 Don's Sanction + 1,536,000 / 1,024,000 / 289,200 (sic) / 289,200 (sic) |

- "Each capacity research add[s] 5% more protection" — [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse).
- Player claim *(board thread, 2 Feb 2017)*: "At level 11 its 25%, level 12 is 50%, and I have to assume level 13 is 75%" — [board thread](https://godfather5f.fandom.com/wiki/Board_Thread%3AQuestions_and_answers/%40comment-104.13.23.63-20170202004339/%40comment-25340644-20170202062851).

**2.4 Wall** (unlocks at 1; trains defensive units and unlocks new ones each level): from [Wall](https://godfather5f.fandom.com/wiki/Wall) (2018-11-24). Costs are cash / food / steel / cement.

| Level | Cost | Wall health |
|---|---|---|
| 1 | 3,000 / 500 / 500 / 500 | 50,000 |
| 2 | 6,000 / 1,000 / 1,000 / 6,000 | 100,000 |
| 3 | 12,000 / 2,000 / 2,000 / 12,000 | 250,000 |
| 4 | 24,000 / 4,000 / 4,000 / 24,000 | 500,000 |
| 5 | 48,000 / 8,000 / 8,000 / 48,000 | 1,000,000 |
| 6 | 96,000 / 16,000 / 16,000 / 96,000 | 1,500,000 |
| 7 | 192,000 / 32,000 / 32,000 / 192,000 | 2,000,000 |
| 8 | 384,000 / 64,000 / 64,000 / 384,000 | 3,000,000 |
| 9 | 768,000 / 128,000 / 128,000 / 768,000 | 5,000,000 |
| 10 | Don's Blessing + 1,536,000 / 256,000 / 256,000 / 1,536,000 | 10,000,000, plus +10% health for defending offensive troops |

- **Conflict [Kabam]** *(talk page)*. On 13 Jan 2012 a player wrote that health "goes up 500k with each lvl, 5mill total for final lvl10". On 19 Feb 2012 a reply said "its 50k each level, meaning 500k at level 10" — [Talk:Estates](https://godfather5f.fandom.com/wiki/Talk:Estates).
- Kabam-era blog (30 Dec 2011): "you can only break the wall in the same attack. The wall gets full HP restore after each attack." It works an example against a 500k-HP wall: 334 Hitmen × 1.5k attack = 501k — [godfatherff: Advance Tips](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html).

**2.5 Front Gate** (unlocks at 5): from [Front Gate](https://godfather5f.fandom.com/wiki/Front_Gate) (2014-12-27). L10 needs a Don's Blessing; L11, L12 and L13 each need a Don's Sanction.

| Level | Intel / effect on incoming attacks |
|---|---|
| 1 | Spot approaching enemies |
| 2 | Spot a phony |
| 3 | Know when you are about to go down |
| 4 | Who the attackers work for |
| 5 | A sense of their number |
| 6 | Their weapons |
| 7 | Who is packing what |
| 8 | Exact count |
| 9 | The attacker boss's capability |
| 10 | "keen to the attacker's rackets and scams": +25% attacker march time |
| 11 | "hold off attackers for longer": +50% attacker march time |

- Kabam-era blog: a "lv9 Gate will tell you the estate coords of the person that attacke[d]" — [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html).

**2.6 Guest House** (unlocks at 6): from [Guest House](https://godfather5f.fandom.com/wiki/Guest_House) (2015-07-11).
- Level N (1–12) can house the troops of N crew members. Troops may come from crew members or from your own other neighborhoods. They defend only.
- L10 gives +10% attack to defending offensive troops, L11 +20%, L12 +50%.

**2.7 Workshop** (unlocks at 7): from [Workshop](https://godfather5f.fandom.com/wiki/Workshop) (2014-11-05).
- Levels 1–14: −2.5% training time per level for Health and Operative units, and −1.25% for Balance and Support units. At L14 that is −35% / −17.5% (computed).
- "Many units require a higher level workshop to be able to be trained."

**2.8 Guard Post** (unlocks at 8; every level needs Steel Mill L3): from [Guard Post](https://godfather5f.fandom.com/wiki/Guard_Post) (2014-09-11). Costs are cash / food / steel / cement.

| Level | Defensive training time | Unlocks (of each defensive unit) | Cost | Time |
|---|---|---|---|---|
| 1 | −5% | 250 | 1,500 / 300 / 300 / 1,000 | — |
| 2 | −10% | 500 | 3,000 / 600 / 600 / 2,000 | 22m 13s |
| 3 | −15% | 750 | 6,000 / 1,200 / 1,200 / 4,000 | 55m 33s |
| 4 | −25% (sic; pattern gives −20%) | 1,000 | 12,000 / 2,400 / 2,400 / 8,000 | 1h 51m 7s |
| 5 | −25% | 1,250 | 24,000 / 4,800 / 4,800 / 16,000 | — |
| 6 | −30% | 1,500 | 48,000 / 9,600 / 9,600 / 32,000 | — |
| 7 | −35% | 1,750 | 96,000 / 19,200 / 19,200 / 64,000 | — |

**2.9 Garage** (unlocks at 9): from [Garage](https://godfather5f.fandom.com/wiki/Garage) (2014-09-11).
- Per level: −2.5% training time for Damage and Shock units, and −1.25% for Balanced and Support units (including Couriers and Delivery Trucks).
- It "stacks additively" with the Workshop: Garage L10 + Workshop L10 gives −25% for Balanced units.

| Level | Requirement | Cost (cash / food / steel / cement) | Time | Instant-finish price |
|---|---|---|---|---|
| 1 | — | 2,000 / 300 / 1,000 / 300 | 9m 31s | 6 Diamonds |
| 2 | Restaurant L3 | 4,000 / 600 / 2,000 / 600 | 19m 3s | 10 Diamonds |
| 3 | Restaurant L5 | 8,000 / 1,200 / 4,000 / 1,200 | 47m 37s | 10 Diamonds |

**2.10 Armory** (unlocks at 3): from [Armory](https://godfather5f.fandom.com/wiki/Armory) (2016-04-08).
- **Four slots:** Melee, Ranged, Clothing, Vehicle. Originally 10 levels in 3 classes. Extra items can be sold for cash.
- **Item tiers:**
  - Bronze: Scarf, Nail Bat, Motorcycle, Molotov
  - Silver: Magnum, Stilettos, Fedora, Speedster
  - Gold: Piano Wire, Tommy Gun, Italian Suit, Caddy
  - Don's Armory: same names as Gold; needs Armory L11
  - Syndicate: Trench Knife, Sawed Off, Overcoat, Hot Rod
- **Set bonuses** (four items of the same tier and level):
  - Bronze: 5% per level to L10, then 10% per level (resources)
  - Silver: "Resource & Cash Production, 5% per level to lvl 10 then 10% per level"
  - Gold: "Earns more Respect from combat, from .5% at level 1 to 30% at level 13"
  - Don's: 30% more respect in all categories, excluding Cityscapes
  - Syndicate: 40%
- A "signature coupe" gives +35% health and attack.
- **Item-level bonus:** each item starts at +5% at level 1 and adds 5% per level, up to 50%.
- **[RockYou]** GF5FCalc's respect calculator (Nov 2017) uses gold-set respect bonuses of 0.5, 1, 2, 3, 4, 6, 8, 10, 13, 16, 20, 25 and 30% for set levels 1–13. It adds Kingpin 35%, Syndicate 40%, Cartel 45% and Omer'ta 50% sets — [GF5FCalc council room calc](https://www.gf5fcalc.com/councilroomcalc).

**2.11 Library** (unlocks at 1): from [Library](https://godfather5f.fandom.com/wiki/Library) (2015-11-04); [Research](https://godfather5f.fandom.com/wiki/Research).
- It hosts all research. The wiki has no Library cost table.
- Its level gates research levels: research levels 2k−1 and 2k both require Library k (Logistics table below).
- Kabam-era player answer *(talk page, 26 Apr 2012)*: Library L9 "takes 7d 17h 36m", and Construction research shortens it — [Talk:Estates](https://godfather5f.fandom.com/wiki/Talk:Estates).

**2.12 Vault and Council Room**
- **Vault**: First Neighborhood only. It stores Bearer, Capital and Neighborhood bonds; 100 of one type are exchanged for that deed or expansion permit. "Level 1-13: increases the drop rate of all items by an additional amount" — [Vault](https://godfather5f.fandom.com/wiki/Vault) (2014-11-05). Kabam-era player note: 100 Bearer Bonds give a Bearer Box *(talk page, Mar 2013)* — [Talk:Vault](https://godfather5f.fandom.com/wiki/Talk:Vault).
- **Council Room**:
  - Nine seats (War, Defense, Trade, Sabotage, Respect, Assault, Tactics, Barricade, Law), one advisor each.
  - "Previously, the player was required to unlock council room seats for 25 diamonds each. At that time only the War Advisor seat was free. Since then, all seats are free".
  - Advisors come from gangs L6+, from Murder Inc. at any level (Tactics advisors only from Murder Inc. L4) and from Mystery Boxes.

  — [Council Room](https://godfather5f.fandom.com/wiki/Council_Room) (2017-09-28)
- **Don's Decrees** raise advisor level (L1–18 on the 2016 page) — [Don's Decree](https://godfather5f.fandom.com/wiki/Don%27s_Decree).
- A **Greater Lucky Token** gives ×4 the chance to upgrade or promote an advisor and prevents advisor jail on failure — [Greater Lucky Token](https://godfather5f.fandom.com/wiki/Greater_Lucky_Token) (2015-07-11).
- **[RockYou]** GF5FCalc (Nov 2017): advisors go to level 40. Bonus at level l = bonus at level e × l(l+1) / (e(e+1)), so bonuses scale with triangular numbers — [GF5FCalc advisor bonus calc](https://www.gf5fcalc.com/bonuscalc). Economy advisors at L1:

  | Advisor | Bonus at L1 |
  |---|---|
  | Sean "Bambino" Lorenzetti | Resource Production V, 3.00% |
  | Joel "Babyface" Meier | Decreased Upkeep V, 0.17% |
  | Salvatore "Fat Sally" Accordo | Decreased Upkeep VI, 0.20% |

  — [GF5FCalc Infamous Advisors](https://www.gf5fcalc.com/advisors)

**2.13 Exchange** (First Neighborhood only; unlocked from the start; turns resources into respect): from [Exchange](https://godfather5f.fandom.com/wiki/Exchange) (2017-01-22).

| Level | Free respect per 24 h | Extra |
|---|---|---|
| 1 | 285 | — |
| 2 | 360 | — |
| 3 | 450 | — |
| 4 | 555 | — |
| 5 | 675 | — |
| 6 | 810 | — |
| 7 | 860 | — |
| 8 | 1,035 | — |
| 9 | 1,475 | — |
| 10 | 1,875 | Made Man's Safe |
| 11 | 2,085 | Capo's Safe |
| 12 | 2,310 | Underboss safe |

Tributes boost the Exchange's respect percentage for 24 h and slightly raise the safe-cracking chance — [Tributes](https://godfather5f.fandom.com/wiki/Tributes).

**2.14 Apartments** (slot building): from [Apartments](https://godfather5f.fandom.com/wiki/Apartments) (2016-12-27).
- L1 costs 500 cash and 100 each of food, steel and cement; it takes 7 s, or "Build Now" for 1 Diamond.
- Later costs are not listed beyond the note that L2 "costs double".

| Level | Cash/h | Influence | March size |
|---|---|---|---|
| 1 | 80 | 50 | — |
| 2 | 240 | 150 | — |
| 3 | 480 | 350 | — |
| 4 | 800 | 650 | — |
| 5 | 1,200 | 1,050 | — |
| 6 | 1,680 | 1,550 | — |
| 7 | 2,240 | 2,150 | — |
| 8 | 2,880 | 2,850 | — |
| 9 | 3,600 | 3,650 | +100 |
| 10 | 4,400 | 4,550 | +200 |
| 11 | 5,280 | 5,550 | +500 |
| 12 | 10,000 | 6,650 | +1,000 |
| 13 | 18,900 | 7,550 | +1,500 |
| 14 | 30,000 | 8,850 | +2,000 |

**2.15 Hideout** (slot building; trains offense, earns cash): from [Hideout](https://godfather5f.fandom.com/wiki/Hideout) (2016-11-10). Costs are cash / food, steel and cement each.

| Level | Unlocks training of | Cash/h | Cost | Extra requirement |
|---|---|---|---|---|
| 1 | Courier, Thug | 120 | 1,200 / 500 | — |
| 2 | Arsonist | 360 | 2,400 / 1,000 | — |
| 3 | Bruisers (Bruiser page says L4) | 720 | 4,800 / 2,000 | — |
| 4 | Demolitionist (Demolitionist page says L3) | 1,200 | 9,600 / 4,000 | — |
| 5 | Delivery Truck | 1,800 | 19,200 / 8,000 | — |
| 6 | Hitman | 2,520 | 38,400 / 16,000 | — |
| 7 | Enforcer | 3,360 | 76,800 / 32,000 | — |
| 8 | Tommy Gunner | 4,320 | 153,600 / 64,000 | — |
| 9 | Professional, Sniper, Assassin, Butcher (Black Widow page: L9; Trigger Man: L9 in First Neighborhood) | 5,400 | 307,200 / 128,000 | — |
| 10 | Pulitori and Johnny Law troops | 6,600 | 614,400 / 256,000 | Don's Blessing |
| 11 | Clean-Up Crew | 7,480 (sic) | 1,228,000 / 512,000 | 1 Don's Sanction |
| 12 | The Frontman (Frontman page) | 10,000 | 2,457,000 / 1,024,000 | 1 Sanction + Mansion 12 |
| 13 | — | 10,000 | 2,457,000 / 1,024,000 | 2 Sanctions + Mansion 13 |
| 14 | — | 10,000 | 2,457,000 / 1,024,000 | 2 Sanctions + Mansion 14; "reduces bail cost" |
| 15 | — | 10,000 | 2,457,000 / 1,024,000 | Don's Permit + Mansion 15 |

- Every level "reduces training time by an additional amount. (1%?)".
- A Hideout "can train any troops below it" *(talk page, Oct 2012)* — [Talk:Hideout](https://godfather5f.fandom.com/wiki/Talk:Hideout).
- The page cites Kabam forum thread 462004, "New-Building-Levels!".
- Page history: created 24 Dec 2011; L11–12 added 24 Aug 2014; "levels 13+" added 18 May 2015 — [Hideout history](https://godfather5f.fandom.com/wiki/Hideout?action=history).
- **[RockYou]** GF5FCalc's jail calculator counts Hideouts up to L33. Each adds jail capacity: L10 +25, L11 +100, then +250 per level above 11 (L12 +250, L13 +500, L15 +1,000, L20 +2,250, L33 +5,500). Measured by querying the live calculator — [GF5FCalc jail calc](https://www.gf5fcalc.com/jailcalc).

**2.16 Restaurant** (Food): from [Restaurant](https://godfather5f.fandom.com/wiki/Restaurant) (2016-02-12). Costs are cash / food / steel / cement.

| Level | Food/h | Capacity | Respect | Time | Cost (or Diamonds) |
|---|---|---|---|---|---|
| 1 | 100 | 10,000 | 5 | 12 s | 600 / 200 / 500 / 200 (or 1 D) |
| 2 | 300 | 30,000 | 35 (sic; pattern gives 10) | — | 1,200 / 400 / 1,000 / 400 (or 1 D) |
| 3 | 600 | "60,00" (sic) | 15 | — | — |
| 4 | 1,000 | 100,000 | 20 | 1m 54s | 4,800 / 1,600 / 4,000 / 1,600 (or 3 D) |
| 5 | 1,500 | 150,000 | 25 | 4m 46s | 9,600 / 3,200 / 8,000 / 3,200 (or 3 D) |
| 6 | 2,100 | 210,000 | 30 | 10m | 19,200 / 6,400 / 16,000 / 6,400 |
| 7 | 2,800 | 280,000 | 35 | 25m | 38,400 / 12,800 / 32,000 / 12,800 |
| 8 | 3,600 | 360,000 | 40 | 1h 1m 17s | 76,800 / 25,600 / 64,000 / 25,600 |
| 9 | 4,500 (pre-2013 value; see Steel Mill) | 450,000 | 45 | — | — |
| 10 | 5,500 (pre-2013 value) | 550,000 | 50 | — | Don's Blessing |
| 11 | 100,000 | 20,000,000 | — | — | Don's Sanction |
| 12 | 500,000 | 100,000,000 | — | — | Don's Sanction, "villa level 12", 1,228,000 / 409,600 / 1,024,000 / 409,600 |

**2.17 Steel Mill** (Steel): from [Steel Mill](https://godfather5f.fandom.com/wiki/Steel_Mill) (2015-08-09). Costs are cash / food / steel / cement.

| Level | Steel/h | Capacity | Respect | Time | Cost |
|---|---|---|---|---|---|
| 1 | 100 | 10,000 | 5 | — | 600 / 200 / 200 / 500 |
| 2 | 300 | 30,000 | 10 | — | 1,200 / 400 / 400 / 1,000 |
| 3 | 600 | 60,000 | 15 | 48 s | 2,400 / 800 / 800 / 2,000 |
| 4 | 1,000 | 100,000 | 20 | — | 4,800 / 1,600 / 1,600 / 4,000 |
| 5 | 1,500 | 150,000 | 25 | 4m | 9,600 / 3,200 / 3,200 / 8,000 |
| 6 | 2,100 | 210,000 | 30 | — | 19,200 / 6,400 / 6,400 / 16,000 |
| 7 | 2,800 | 280,000 | 35 | 25m | 38,400 / 12,800 / 12,800 / 32,000 |
| 8 | 3,600 | 360,000 | 40 | 1h 2m 30s (2012 revision) | 76,800 / 25,600 / 25,600 / 64,000 |
| 9 | **10,000** (4,500 in the Apr 2012 revision) | **1,000,000** (450,000) | 45 | 6h 51m 11s (2012 revision) | 153,600 / 51,200 / 51,200 / 128,000 |
| 10 | **30,000** (5,500 in Apr 2012, "No Further Upgrades") | **5,000,000** (550,000) | 50 | — | Don's Blessing + 307,200 / 102,400 / 102,400 / 256,000 |
| 11 | 100,000 | 20,000,000 | 55 | — | Don's Sanction + 614,400 / 204,800 / 204,800 / 512,000 |
| 12 | 500,000 | 100,000,000 | 60 | — | "1 Don's Blessing" (sic; Sanction elsewhere) + Mansion 12 + 1,228,800 / 409,600 / 409,600 / 1,024,000 |

Revision evidence: the 22 Apr 2012 revision has L9 4,500/h and L10 5,500/h. The 27 Apr 2013 revision has 10,000/h and 30,000/h. L11–12 were added 9 Aug 2015 — [Steel Mill history](https://godfather5f.fandom.com/wiki/Steel_Mill?action=history).

**2.18 Cement Factory** (Cement): from [Cement Factory](https://godfather5f.fandom.com/wiki/Cement_Factory) (2015-08-04). Production, capacity and respect are the same as the Steel Mill. Costs are cash / food / steel / cement.

| Level | Cost | Time |
|---|---|---|
| 1 | 600 / 500 / 200 / 200 | 12 s |
| 2 | 1,200 / 1,000 / 400 / 400 | 24 s |
| 3 | 2,400 / 2,000 / 800 / 800 | 48 s |
| 4 | 4,800 / 4,000 / 1,600 / 1,600 | 1m 36s |
| 5 | 9,600 / 8,000 / 3,200 / 3,200 | 4m |
| 6 | 19,200 / 16,000 / 6,400 / 6,400 | 10m |
| 7 | 38,400 / 32,000 / 12,800 / 12,800 | 25m |
| 8 | 76,800 / 64,000 / 25,600 / 25,600 | 1h 2m 30s |
| 9 | 153,600 / 128,000 / 51,200 / 51,200 | — |
| 10 | Don's Blessing + 307,000 (sic) / 256,000 / 102,400 (cement not listed) | 7 h |
| 11 | Don's Sanction | — |
| 12 | Don's Sanction + Mansion 12 + 1,228,800 / 1,024,000 / 409,600 / 409,600 | — |

**2.19 Research tree**: effects and max levels from [Research](https://godfather5f.fandom.com/wiki/Research) (2017-10-26) and [Library](https://godfather5f.fandom.com/wiki/Library). Prerequisites from each topic's page (e.g. [Cooking](https://godfather5f.fandom.com/wiki/Cooking), [Capacity](https://godfather5f.fandom.com/wiki/Capacity), [BlackMail](https://godfather5f.fandom.com/wiki/BlackMail), [Quick Draw](https://godfather5f.fandom.com/wiki/Quick_Draw), [Barricade](https://godfather5f.fandom.com/wiki/Barricade)). Cap history from [Research history](https://godfather5f.fandom.com/wiki/Research?action=history) (11 Sep 2014 and 18 May 2015 revisions).

| Topic | Effect per level | Max: Sep 2014 → May 2015 | Prerequisite for level n | L1 cost (cash / food / steel / cement), time |
|---|---|---|---|---|
| Logistics | +1,000 units per attack (march size) | 30 → 40 | Root; L1 done at start; Library ⌈n/2⌉ | see Logistics table |
| Cooking | +5% food production | 25 → 40 | Logistics n + Restaurant ⌈n/2⌉ | 150 / 200 / 100 / 100, 15 s |
| Cementing | +5% cement production | 25 → 40 | Logistics n + Cement Factory ⌈n/2⌉ | L1 respect 27 |
| Steelwork | +5% steel production | 25 → 40 | Logistics n + Steel Mill ⌈n/2⌉ | finish-now 1 D (L1–3), 3 D (L4–5) |
| Spying | More intel on enemy forces each level | 25 → 40 | Logistics n (+ Library 1) | 200 / 150 / 150 / 150 |
| Trafficking | + maximum crew trades at once | 25 → 40 | Cooking, Steelwork and Cementing at n | 200 / 150 / 150 / 150 (L2 "325" sic) |
| Capacity | +5% warehouse storage/protection | 30 → 40 | Cooking, Steelwork and Cementing at n | 250 / 175 / 175 / 175, 45 s |
| Maneuver | +10% combat-unit speed toward a friendly tile | 30 → 40 | Spying n | 250 / 175 / 175 / 175 |
| Mechanics | +5% unit load | 30 → 40 | Trafficking at the same level | — |
| Carjacking | +10% combat speed | 25 → 40 (topic page still says 25) | not documented | — |
| Corruption | −2.5% training time for Health and Operative units; −1.25% for Balanced/Support | 25 → 40 | not documented | — |
| Construction | +2.5% construction and upgrade speed | 25 → 40 | Maneuver 1 (for L1) | 400 / 200 / 200 / 200 |
| Proficiency | −2.5% training time for Damage and Shock units; −1.25% for Balanced and Support | 25 → 40 | not documented | — |
| Medicine | +5% unit health | 30 → 40 | Corruption 1 + Construction 1 (for L1) | 500 / 250 / 250 / 250, 1m 41s |
| Muscle | +5% attack | 30 → 40 | Proficiency 1 + Mechanics 1 (for L1) | 500 / 250 / 250 / 250, 1m 41s |
| BlackMail | +1% more troops trained | 5 → 10 | Muscle 21 + Medicine 21 + Library 12 | — |
| Bureaucracy | +250 jail size | 5 → 10 (25 in GF5FCalc, Nov 2017) | not documented | — |
| Quick Draw | +0.5% chance for Shock Troops to get a damage bonus; Little Italy only | "5?" → 40 | Construction 1 + Carjacking 1 | — |
| Barricade | +0.5% chance to entrench (+100% health); Queens only | "?" (added Jul 2015) | Medicine 1 + Construction 1 + owning Queens | — |

- Talk-page data on the Kabam-era caps *(talk page)*: "lvl 20 for the research and ten for the buildings" (13 Mar 2012); "lvl 22 research and lvl 11 buildings now" (25 Oct 2012) — [Talk:Research](https://godfather5f.fandom.com/wiki/Talk:Research).
- The Kabam-era blog says Corruption "decreases the training time of Thugs, Arsonists, Bruisers, Demolitionists, and Hitmen" — [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html).

**2.20 Logistics cost table**: from [Logistics](https://godfather5f.fandom.com/wiki/Logistics). Cooking, Cementing and Steelwork use the same curve, with a different resource as the largest cost (Cooking: food).

| Level | Cash | Food | Steel | Cement | Respect | Time | Library needed |
|---|---|---|---|---|---|---|---|
| 2 | 225 | 150 | 300 | 150 | 35 | 30 s | 1 |
| 3 | 338 | 225 | 450 | 225 | 43 | 45 s | 2 |
| 4 | 506 | 338 | 675 | 338 | 54 | 1m 08s | 2 |
| 5 | 759 | 506 | 1,013 | 506 | 70 | 1m 41s | 3 |
| 6 | 1,139 | 759 | 1,519 | 759 | 92 | 2m 31s | 3 |
| 7 | 1,709 | 1,139 | 2,278 | 1,139 | 124 | 3m 48s | 4 |
| 8 | 2,563 | 1,709 | 3,417 | 1,709 | 164 | 5m 42s | 4 |
| 9 | 3,844 | 2,563 | 5,126 | 2,563 | 210 | 8m 33s | 5 |
| 10 | 6,151 | 4,101 | 8,201 | 4,101 | 246 | 12m 49s | 5 |
| 11 | 9,842 | 6,561 | 13,122 | 6,561 | 344 | 19m 13s | 6 |
| 12 | 15,746 | 10,498 | 20,995 | 10,498 | 379 | 28m 50s | 6 |
| 13 | 25,194 | 16,796 | 33,592 | 16,796 | 482 | 57m 40s | 7 |
| 14 | 40,311 | 26,874 | 53,748 | 26,874 | 688 | 1h 55m 20s | 7 |
| "15" (as printed) | 109,645 | 73,097 | 146,194 | 73,097 | — | — | 8 |
| "18" (as printed) | 186,397 | 124,265 | 248,529 | 124,265 | — | — | 9 |

Capacity's per-level costs follow the same ×1.5 curve: L3 563 / 394, L4 844 / 591, L5 1,266 / 886 (cash / each other resource), taking 1m 41s, 2m 32s and 3m 48s, each "or 3 diamonds" — [Capacity](https://godfather5f.fandom.com/wiki/Capacity).

**2.21 Queues, speed-ups and Diamond finish prices**
- "You can only have one construction timer active at a time", and "only one timer of each type can be active at any one time" for constructing, researching and training — [Getting Started](https://godfather5f.fandom.com/wiki/Getting_Started).
- Kabam-era player answer to "Can you train more then one lot at a time?": "no" *(talk page, 8–9 Dec 2011)* — [Talk:Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Talk:Gangs_%26_Cityscapes).
- **Speed-ups** work on "any countdown (march, train, research, build, advisor jail)". Regular (non-sale) prices are below; "D/h" is computed — [Speedups](https://godfather5f.fandom.com/wiki/Speedups) (2014-12-06); [5min Speed Up](https://godfather5f.fandom.com/wiki/5min_Speed_Up).

| Tier | Duration | Price (Diamonds) | D per hour saved |
|---|---|---|---|
| Bronze | 1 min | 1 | 60 |
| Bronze | 5 min | 3 | 36 |
| Bronze | 15 min | 6 | 24 |
| Silver | 1 h | 10 | 10 |
| Silver | 2.5 h | 15 | 6 |
| Silver | 8 h | 40 | 5 |
| Silver | 15 h | 65 | 4.3 |
| Gold | 1 day | 95 | 4.0 |
| Gold | 2.5 days | 210 | 3.5 |
| Gold | 4 days | 285 | 3.0 |
| Gold | 7 days | 400 | 2.4 |

- **Training Whistles** cut training time by 30%, 50% or 99%. Prices: 30% = 25 Diamonds, 50% = 60 Diamonds; 99% is not sold (Mystery Box prizes only). The 30% whistle also costs 4 Daily Tokens and comes from Lucky Chance and tournaments — [Training Whistle](https://godfather5f.fandom.com/wiki/Training_Whistle) (2014-12-06); [Daily Tokens](https://godfather5f.fandom.com/wiki/Daily_Tokens).
- **"Finish now" Diamond prices** printed on building and research pages:

  | Item | Base time | Diamonds | Speed-up tier with the same price |
  |---|---|---|---|
  | Apartments L1 | 7 s | 1 | 1 min |
  | Restaurant L1 and L2; Steelwork L1–L3 | 12 s to under 1 min | 1 | 1 min |
  | Restaurant L4 | 1m 54s | 3 | 5 min |
  | Restaurant L5 | 4m 46s | 3 | 5 min |
  | Capacity L3–L5 | 1m 41s – 3m 48s | 3 | 5 min |
  | Steelwork L4–L5 | — | 3 | 5 min |
  | Garage L1 | 9m 31s | 6 | 15 min |
  | Garage L2 | 19m 3s | 10 | 1 h |
  | Garage L3 | 47m 37s | 10 | 1 h |

  Sources: [Apartments](https://godfather5f.fandom.com/wiki/Apartments); [Restaurant](https://godfather5f.fandom.com/wiki/Restaurant); [Garage](https://godfather5f.fandom.com/wiki/Garage); [Steelwork](https://godfather5f.fandom.com/wiki/Steelwork); [Capacity](https://godfather5f.fandom.com/wiki/Capacity).

### Inferences
- **Instant-finish rule.** All ten data points fit one rule: the Diamond price to finish now equals the price of the cheapest single speed-up whose duration covers the remaining time. That gives 1 D up to 1 min, 3 D up to 5 min, 6 D up to 15 min and 10 D up to 1 h, presumably continuing up the tiers. Since speed-up value falls from 60 to 2.4 Diamonds per hour, long timers were by far the cheapest to skip per hour. This is an inference; no page states the rule.
- **Production series.** Resource buildings follow 100 × n(n+1)/2 per hour to L8, with capacity = 100 h of output. After the 2013 buff, L9/L10 output (10,000/30,000) is 2.2× and 5.5× the old curve. L11/L12 (100,000/500,000) are a separate RockYou-era power curve. The Restaurant page never received the 2013 buff, so its L9/L10 numbers are stale; the Cement Factory says it matches the Steel Mill.
- **Research cost curve.** Logistics costs grow exactly ×1.5 per level to L9, then ×1.6 from L10. The two extra rows match ×1.6 then ×1.7, but only if the rows labelled "15" and "18" are really L16 and L17: 40,311 × 1.6 × 1.7 ≈ 109,646, and × 1.7 ≈ 186,397. Their Library requirements (8 and 9) fit L15–16 and L17–18. So these labels are probably mis-numbered. Times grow ×1.5 to L12, then ×2.
- **Hideout and Apartment cash.** Both follow 120 × or 80 × n(n+1)/2 to L10–L11. Hideout L11 should then be 7,920, so the page's 7,480 is probably a typo. Both curves are flattened (Hideout capped at 10,000) or replaced (Apartments 10,000/18,900/30,000) at L12+.
- **Cost doubling to L12, flat afterwards.** Hideout L12–L15 cost the same resources but need 1→2→2 Sanctions and then a Permit. In other words, late upgrades are priced in premium items, not resources.

### Gaps
- No Mansion, Library, Armory, Front Gate, Guest House or Workshop costs or build times are on the wiki. There is no Mansion L11 entry, and no Garage or Guard Post data above L3 and L7 respectively.
- Hideout training-time reduction per level is unknown; even the page marks it "(1%?)".
- Prerequisites for Carjacking, Corruption, Proficiency and Bureaucracy, and costs for most non-Logistics topics above L1, are not documented.
- The effects of Silver/Gold Building Permits and Zoning Permits, and the exact rule for which levels need a Don's Permit (only Hideout L15 is documented), are unknown.
- Mansion and Hideout levels above 16 (up to 33 in GF5FCalc, Nov 2017) have no per-level tables anywhere reachable.

---

## 3. How do upkeep, storage caps, Warehouse/Vault protection and production bonuses stack, and what happens when upkeep exceeds income?

### Takeaway
- **The economy runs per neighborhood ("hood").** Each hood produces, stores, is looted and pays upkeep on its own. Resources move between hoods only on Load-carrying troops; in the late game the Queens Crew Bank also moved them.
- **Production** = building base output (a triangular series per level) plus percentage bonuses:
  - research: +5% per level, up to +200% at L40
  - Cityscapes held: +5% × each one's level, with "no cap" in 2012
  - Bronze/Silver armory sets
  - Crew-ranking perks
  - advisors
  - store boosts

  No source says whether these add or multiply. The only documented stacking rule is for training time: Garage + Workshop are additive.
- **Storage:**
  - Each production building raises capacity by 100 hours of its own output.
  - Cash is hard-capped at **$2,147,000,000 per hood**.
  - The Warehouse does not add storage. It **protects** a linear amount per level from looting (200,000 cash and 100,000 of each other resource per level), +5% per Capacity research level.
  - The First-Neighborhood-only Vault holds Bonds and raises item drop rates.
- **Upkeep** is an hourly cash charge for offensive troops: $20/h (Courier) up to $10,000/h (Jazz Man). Trainable defensive troops cost nothing; the non-trainable Mastermind costs $1,000/h. Cash shielded from upkeep ("Upkeep Exempt") comes from:
  - Warehouse L10: 10% of cash; L11: 25% (players report 50% at L12)
  - $8,000 per Moneyman
  - "Decreased Upkeep" advisors
- **When upkeep exceeds income, cash simply drains each hour**: "My money… instead of it going up its going down". It falls toward zero, or toward the exempt floor ("Your cash supply can never fall below this number"). The result is being "Completely out of Cash and unable to fight": no bail, no training, no upgrades. No source mentions desertion, troop loss or debt.

### Cited Findings

**3.1 Resources and currencies**

| Resource / currency | Produced or obtained by | Main uses | Storage / protection | Source |
|---|---|---|---|---|
| Cash | Apartments, Hideouts, rackets, loot (gang L1 $3,374 … L10 $907,440; Murder Inc. L1/L2/L3 $5M/$10M/$15M); store packs 80,000 = 2 D, 250,000 = 6 D, 500,000 = 10 D | Upkeep, bail, training, construction, research | "$2,147,000,000 can be stored in each of a player's hoods"; Warehouse protection | [Cash](https://godfather5f.fandom.com/wiki/Cash) (2014-12-27) |
| Food | Restaurants; loot; store | Training (the bulk input), construction, research | Restaurant capacity | [Resources](https://godfather5f.fandom.com/wiki/Resources); [Food](https://godfather5f.fandom.com/wiki/Food) |
| Steel | Steel Mills; loot; store packs as for cash | Training, construction, research | Steel Mill capacity | [Steel](https://godfather5f.fandom.com/wiki/Steel); [Steel Mill](https://godfather5f.fandom.com/wiki/Steel_Mill) |
| Cement | Cement Factories; loot; store packs as for cash | Mainly construction; "all Defensive Units use 2x as much cement as other resources to train" | Cement Factory capacity | [Cement](https://godfather5f.fandom.com/wiki/Cement); [Resources](https://godfather5f.fandom.com/wiki/Resources) |
| Diamonds | Real money (7 bundles); "special offers"; events; tournament servers | Store, speed-ups, finish-now, Lucky Chance plays, bail | — | [Diamonds](https://godfather5f.fandom.com/wiki/Diamonds) (2015-04-04) |
| Kabam Gold | Bought with money from Open Beta (2011) | Store purchases | — | [FAQs](https://godfather5f.fandom.com/wiki/FAQs) |
| Influence | Apartments (table in Q2) | Caps how many troops one training batch can hold (e.g. 36,650 Influence → 3,665 Thugs) | — | [Influence](https://godfather5f.fandom.com/wiki/Influence) |
| Respect | Upgrades, research, training (temporary), combat, Exchange, Restaurants, Decrees | Rank score | Troop respect is lost with the troops (Kabam, 16 Nov 2011) | [Respect](https://godfather5f.fandom.com/wiki/Respect) |
| Power | Training only | Ranking | Lost when troops die; not when sacrificed | [Power](https://godfather5f.fandom.com/wiki/Power) |
| Load | Every non-defensive troop | Carrying loot; moving resources between hoods | — | [Load](https://godfather5f.fandom.com/wiki/Load) |
| Bonds | Gangs L6–10 and Murder Inc. | 100 = a deed, expansion, or Bearer Box (Q4) | Kept in the First Neighborhood Vault | [Bonds](https://godfather5f.fandom.com/wiki/Bonds) |
| Daily Tokens | 1 per 24 h login; saved up | Redemption list below | — | [Daily Tokens](https://godfather5f.fandom.com/wiki/Daily_Tokens) (2016-11-13) |
| Kickbacks / Favors | Johnny Law / Pulitori troop training; Lucky Chance; Daily Tokens; Flight School boarding passes; store; racket slots; gang loot | 1 per Johnny Law / Pulitori troop trained | — | [Kickbacks](https://godfather5f.fandom.com/wiki/Kickbacks) (2014-12-08); [Favors](https://godfather5f.fandom.com/wiki/Favors) (2016-03-29) |
| Appointments | Bundles 50–5,000; 100 for 2 Daily Tokens; store packs of 300 / 500 / 3,000; Mystery Boxes; Murder Inc. L2 (100) and L3 (250) | Training Clean-Up Crew and Frontmen during Train-A-Thons | — | [Appointments](https://godfather5f.fandom.com/wiki/Appointments) |
| Tributes | 5 D each or 25 for 50 D; Murder Inc. L3 | Raise the Exchange's respect tier for 24 h | — | [Tributes](https://godfather5f.fandom.com/wiki/Tributes) (2014-11-13) |

**Diamond bundles** (as listed in 2015) — [Diamonds](https://godfather5f.fandom.com/wiki/Diamonds):

| Diamonds | Price (USD) | Bonus |
|---|---|---|
| 65 | $9.99 | — |
| 155 | $19.99 | — |
| 225 | $29.99 | +15 Bonus Diamonds |
| 400 | $49.99 | +25 Bonus Diamonds + 10 Free Bonus Items |
| 1,000 | $99.99 | +100 Bonus Diamonds + 20 Bonus Diamonds |
| 2,500 | $249.99 | +500 Bonus Diamonds + 50 Bonus Diamonds |
| 5,000 | $399.99 | +1,000 Bonus Diamonds + 80 Bonus Diamonds |

**3.2 Production and how bonuses stack**
- **Base output per building, per hood:**
  - Restaurant, Steel Mill and Cement Factory: 100 → 3,600/h for L1–L8. Steel Mill and Cement Factory then give 10,000 (L9), 30,000 (L10), 100,000 (L11) and 500,000 (L12).
  - Apartments: 80 → 30,000 cash/h.
  - Hideouts: 120 → 10,000 cash/h.

  Tables in Q2.
- **Research:** Cooking, Cementing and Steelwork each give +5% of that resource per level, max 40 (+200%) — [Research](https://godfather5f.fandom.com/wiki/Research).
- **Cityscapes:**
  - Each held Cityscape adds about 5% per Cityscape level; you must hold it more than 6 h to collect its respect, and the timer then resets — [Cityscapes](https://godfather5f.fandom.com/wiki/Cityscapes) (2014-12-09; cites Kabam forum thread 151973, "Updated Feature: Cityscapes").
  - Kabam-era blog: "They're mini cities you can take over to get more resources and cash boost… There is currently no cap to the % boost in resources… Lv1=5%, Lv10=50%" — [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html) **[Kabam, 1 Jan 2012]**.
  - The number held is capped by Mansion level (Q2).
- **Armory sets:** Bronze set = resource production; Silver set = "Resource & Cash Production, 5% per level to lvl 10 then 10% per level" — [Armory](https://godfather5f.fandom.com/wiki/Armory).
- **Crew ranking:** "The ranking of your Crew determines the bonuses and perks that your Crew gains to resource and Cash production." Crews in a Family are ranked by Respect — [FAQs](https://godfather5f.fandom.com/wiki/FAQs).
- **Advisors [RockYou]:** e.g. Sean "Bambino" Lorenzetti, Resource Production V, 3.00% at advisor L1. Advisor levels run to 40 — [GF5FCalc Infamous Advisors](https://www.gf5fcalc.com/advisors).
- **Store boosts:** the Kabam server-merge Super Move Bundle (Nov 2014) included 7-day Cash, Food, Cement and Steel boosts — [Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle).
- **Scale reference [Kabam, Jan 2012]:** "all your resources will be 100k+ an hr with research and lv9 Resource buildings" — [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html).
- **The only explicit stacking rule** in the wiki covers training time: Garage and Workshop "stack additively" (L10 + L10 = −25% for Balanced units) — [Garage](https://godfather5f.fandom.com/wiki/Garage).

**3.3 Storage caps and loot protection**
- **Capacity:**
  - Each Restaurant, Steel Mill and Cement Factory adds capacity: L1 10,000 … L8 360,000, then 1M (L9), 5M (L10), 20M (L11), 100M (L12).
  - The Restaurant page still shows the pre-2013 values of 450,000/550,000 at L9/L10.
  - Cash per hood is capped at $2,147,000,000.
  - Sources: [Steel Mill](https://godfather5f.fandom.com/wiki/Steel_Mill); [Restaurant](https://godfather5f.fandom.com/wiki/Restaurant); [Cash](https://godfather5f.fandom.com/wiki/Cash).
- **Warehouse protection** is linear (Q2 table). Raiders who break the wall take only the excess: "that player will only be able to take any cash or resources your warehouse is not able to hold to protect". The blog calls the Warehouse a "safety net", so that later defensive units are needed — [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html); [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse).
- **Capacity research:** +5% per level, max 40; worded as "storage" on Research and as "protection" on Warehouse — [Research](https://godfather5f.fandom.com/wiki/Research); [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse).
- **Hide vs Defend:**
  - The Mansion lets you set troops to "defend or hide" — [Mansion](https://godfather5f.fandom.com/wiki/Mansion).
  - Kabam-era blog: "If you select Hidden, You will not lose any units while a player is attacking you. Keep in mind a player can still break your wall and take any resources your Warehouse is not protecting" — [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html).
- **Vault** (First Neighborhood only): stores Bearer, Capital and Neighborhood bonds. Vault levels 1–13 "increase the drop rate of all items" — [Vault](https://godfather5f.fandom.com/wiki/Vault).

**3.4 Upkeep per troop (cash per hour)**: from each troop page's "Upkeep: $X/hour per unit" line.

| Group | Upkeep ($/h per unit) | Pages |
|---|---|---|
| Hideout offense L1–L9 | Courier 20; Thug 50; Arsonist 60; Demolitionist 75; Bruiser 100; Delivery Truck 100; Hitman 100; Enforcer 140; Tommy Gunner 190; Professional 250; Sniper 325; Butcher 480; Assassin 550; Black Widow 550 | [Courier](https://godfather5f.fandom.com/wiki/Courier); [Thug](https://godfather5f.fandom.com/wiki/Thug); [Arsonist](https://godfather5f.fandom.com/wiki/Arsonist); [Demolitionist](https://godfather5f.fandom.com/wiki/Demolitionist); [Bruiser](https://godfather5f.fandom.com/wiki/Bruiser); [Delivery Truck](https://godfather5f.fandom.com/wiki/Delivery_Truck); [Hitman](https://godfather5f.fandom.com/wiki/Hitman); [Enforcer](https://godfather5f.fandom.com/wiki/Enforcer); [Tommy Gunner](https://godfather5f.fandom.com/wiki/Tommy_Gunner); [Professional](https://godfather5f.fandom.com/wiki/Professional); [Butcher](https://godfather5f.fandom.com/wiki/Butcher); [Assassin](https://godfather5f.fandom.com/wiki/Assassin); [Black Widow](https://godfather5f.fandom.com/wiki/Black_Widow); [Sniper](https://godfather5f.fandom.com/wiki/Sniper) |
| First Neighborhood specials | Goon 50; Freight Train 200; Trigger Man 300 | [Goon](https://godfather5f.fandom.com/wiki/Goon); [Freight Train](https://godfather5f.fandom.com/wiki/Freight_Train); [Trigger Man](https://godfather5f.fandom.com/wiki/Trigger_Man) |
| Pulitori (need Favors) | Smuggler, Undertaker, Loan Shark, Hatchet Man, Heavyweight, Bartender, Foreman: 600 each | [Smuggler](https://godfather5f.fandom.com/wiki/Smuggler); [Undertaker](https://godfather5f.fandom.com/wiki/Undertaker); [Loan Shark](https://godfather5f.fandom.com/wiki/Loan_Shark); [Hatchet Man](https://godfather5f.fandom.com/wiki/Hatchet_Man); [Heavyweight](https://godfather5f.fandom.com/wiki/Heavyweight); [Bartender](https://godfather5f.fandom.com/wiki/Bartender); [The Foreman](https://godfather5f.fandom.com/wiki/The_Foreman) |
| Johnny Law (need Kickbacks) | Crooked Cop, DRC, P.I. Gumshoe, Highbinder, G-Man, Bookie, Captain: 600 each; Hardliner 615 | [Crooked Cop](https://godfather5f.fandom.com/wiki/Crooked_Cop); [DRC](https://godfather5f.fandom.com/wiki/DRC); [P.I. Gumshoe](https://godfather5f.fandom.com/wiki/P.I._Gumshoe); [Highbinder](https://godfather5f.fandom.com/wiki/Highbinder); [G-Man](https://godfather5f.fandom.com/wiki/G-Man); [Bookie](https://godfather5f.fandom.com/wiki/Bookie); [Captain](https://godfather5f.fandom.com/wiki/Captain); [The Hardliner](https://godfather5f.fandom.com/wiki/The_Hardliner) |
| Expansion and special troops | Death Squad, Delivery Bomber, Medical Courier: 650; Mister Haul, Mister Snip, Mister Pao, Mister Split, Mister Kippy, Mister Fixit, Missus Patch, Misses Neat: 700 | [Death Squad](https://godfather5f.fandom.com/wiki/Death_Squad); [Mister Haul](https://godfather5f.fandom.com/wiki/Mister_Haul); [Missus Patch](https://godfather5f.fandom.com/wiki/Missus_Patch) |
| Premium "super" troops | The Frontman, Romeo, The Bassist, The Car Bomber, The Man-Eater, The Skinner: 1,000; Bonnie, Clyde, Getaway Driver: 1,200; The Bootlegger, The Gravedigger: 1,300; Jazz Man: 10,000 | [The Frontman](https://godfather5f.fandom.com/wiki/The_Frontman); [Bonnie](https://godfather5f.fandom.com/wiki/Bonnie); [The Bootlegger](https://godfather5f.fandom.com/wiki/The_Bootlegger); [Jazz Man](https://godfather5f.fandom.com/wiki/Jazz_Man) |
| Defensive troops | None (Barbed Wire, Booby Traps, Guard Dog, Armed Guard, Bodyguard, John Doe, Leather Head, Don's Companion, Moneyman); **Mastermind: 1,000** | [Guard Dog](https://godfather5f.fandom.com/wiki/Guard_Dog); [The Moneyman](https://godfather5f.fandom.com/wiki/The_Moneyman); [Mastermind](https://godfather5f.fandom.com/wiki/Mastermind) |

- An early talk remark *(talk page, 18 Feb 2012)*, "i was told the upkeep for snipers is 325", matches the Sniper page's "$325/Hour". So at least this unit's upkeep was unchanged from the Kabam era to the page's last edit — [Talk:Troops](https://godfather5f.fandom.com/wiki/Talk:Troops); [Sniper](https://godfather5f.fandom.com/wiki/Sniper).
- Kabam-era blog (30 Dec 2011): "Defensive Units — Zero upkeep." An army of Professionals or Hitmen big enough for late play "will cost you a upkeep of 1-2mil per hour. You will need by then at least 10 Lv10 Cityscapes" — [godfatherff: Advance Tips](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html).

**3.5 Upkeep Exempt and what happens when upkeep exceeds income**
- **Warehouse:** L10 protects 10% of cash from hourly upkeep; L11 25% — [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse).
- **Player explanation** *(board thread, 2 Feb 2017, answering "I keep running out of cash before I can do anything")*: "At level 10, 10% of your cash is 'protected' from upkeep. For example, if your upkeep is $1,000,000 then 10% of that is protected ($100,000). Your cash supply can never fall below this number… At level 11 its 25%, level 12 is 50%, and I have to assume level 13 is 75%."

  The same reply adds: "keep cash in a hood that has minimal upkeep. If you keep most of your troops in FN… keep your cash in GV… and only ship money over to FN when it is needed" — [question](https://godfather5f.fandom.com/wiki/Board_Thread%3AQuestions_and_answers/%40comment-104.13.23.63-20170202004339); [answer](https://godfather5f.fandom.com/wiki/Board_Thread%3AQuestions_and_answers/%40comment-104.13.23.63-20170202004339/%40comment-25340644-20170202062851).
- **Player Q&A** *(board thread, 13 Feb 2017)*: "My money in the game... instead of it going up its going down!!!! why???" → "its because of your troops ur upkeep is greater than your income" — [question](https://godfather5f.fandom.com/wiki/Board_Thread%3AQuestions_and_answers/%40comment-49.146.71.84-20170213123037); [answer](https://godfather5f.fandom.com/wiki/Board_Thread%3AQuestions_and_answers/%40comment-49.146.71.84-20170213123037/%40comment-64.88.204.88-20170213193633).
- **Moneyman [Kabam, Oct 2014]:**
  - Each Moneyman "protects 8,000 Cash", adding 8,000 to "that Neighborhood's Upkeep Exempt". This stacks "on top of any Upkeep Exempt protection provided by that Neighborhood's Warehouse".
  - The rationale: "Most Players with mid to large sized armies are constantly running out of Cash… it's still a pretty small threshold between 'Rich and ready to fight' and 'Completely out of Cash and unable to fight'".

  — [User blog: New Troop: The Money Man](https://godfather5f.fandom.com/wiki/User_blog%3AStarkiller131/New_Troop%3A_The_Money_Man); [The Moneyman](https://godfather5f.fandom.com/wiki/The_Moneyman)
- **Advisors [RockYou]:** "Decreased Upkeep V" (Joel "Babyface" Meier, 0.17% at L1) and "Decreased Upkeep VI" (Salvatore "Fat Sally" Accordo, 0.20% at L1) — [GF5FCalc Infamous Advisors](https://www.gf5fcalc.com/advisors).
- **"Cash glitch" [Kabam, page of 2014]:** it "makes the player lose all of their money. Some say it is due to the number of troops… However, this can still happen if there are no troops at all (if you reinforce cityscapes and/or any other territory of yours, with no troops in your First Neighborhood you will still lose money)" — [Current bugs](https://godfather5f.fandom.com/wiki/Current_bugs).
- **Upkeep reduction asked about [RockYou]:** "How to decrease upkeep to station so many troops?" (2018). "is there any way to remove defensive troops the mastermind upkeep is killing me" (2018). The dump has no answers about dismissing troops *(board threads)* — [2018-08-21 thread](https://godfather5f.fandom.com/wiki/Board_Thread%3AQuestions_and_answers/%40comment-103.38.192.249-20180821151648); [2018-11-11 thread](https://godfather5f.fandom.com/wiki/Board_Thread%3AQuestions_and_answers/%40comment-67.61.152.115-20181111223946).

**3.6 Jail and bail: the second cash drain**
- **Kabam announcement** (quoted on the Gangs & Cityscapes page) — [Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes):
  - A percentage of lost units goes to jail instead of dying (Mansion L10 = 20%).
  - You bail them out with Cash or Diamonds; the cost depends on the unit's Respect value.
  - The jail holds 2,000 units; overflow replaces the lowest-level units.
  - Goons, Couriers, Delivery Trucks and defensive units are never jailed.
- **Jail ratio from the Mansion:** +2% jailed per Mansion level — [Mansion](https://godfather5f.fandom.com/wiki/Mansion).
- **Bail-cost cuts:** Mansion L14/15/16 cut bail costs by 2/4/6%; Hideout L14 "reduces bail cost" — [Mansion](https://godfather5f.fandom.com/wiki/Mansion); [Hideout](https://godfather5f.fandom.com/wiki/Hideout).
- **Jail size:** Bureaucracy research +250 per level — [Research](https://godfather5f.fandom.com/wiki/Research). Safe House (East Expansion) +100 per level, all hoods — [Safe House](https://godfather5f.fandom.com/wiki/Safe_House).
- **[RockYou] GF5FCalc jail model** (live calculator, Nov 2017 data) — [GF5FCalc jail calc](https://www.gf5fcalc.com/jailcalc):

  | Component | Effect |
  |---|---|
  | Base jail size | 2,000 |
  | Mansion | 2% bail ratio per level, L1–33 |
  | Bureaucracy | +250 size per level, L0–25 |
  | Safe House (each East/West expansion) | +100 size per level above 1, L1–33 |
  | Law Firm (each expansion) | +0.5% ratio per level above 1, L1–33 |
  | Hideouts (attacking hood only) | +25 size each at L10, +100 at L11, +250 per level above 11 (L33 = +5,500) |
  | Council "Increased Jail Size" | Multiplies size by that % |
  | "Jail Buff" / opponent "Jail Debuff" | Add / subtract ratio points |
  | "Meat troops" (cheap troops sent so that expensive ones land in jail) | Jail size × 100 / ratio − jail size |

  The calculator lists Law Firm and Safe House inputs for First Neighborhood, GV East and West, Brooklyn East and West, Park Avenue East and West, Atlantic City East and West, Chinatown, Harlem, Little Italy and Queens.

**3.7 Protection, boosts and daily items** (economy-relevant consumables)

| Item | Effect | Price / source | Source |
|---|---|---|---|
| Olive Branch | All neighborhoods protected; cannot attack or be attacked | 12 h = 25 D; 24 h = 40 D; Lucky Chance | [Olive Branch](https://godfather5f.fandom.com/wiki/Olive_Branch) |
| New-player protection | One real-life week; broken by attacking players' holdings | Automatic | [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html) |
| Attack Boost | +20% attack for all units | 7 days 35 D; 24 h 10 D | [Attack Boost](https://godfather5f.fandom.com/wiki/Attack_Boost); [24hr Attack Boost](https://godfather5f.fandom.com/wiki/24hr_Attack_Boost) |
| Health Boost | +20% health (24 h / 7 days) | Store | [Health boost](https://godfather5f.fandom.com/wiki/Health_boost) |
| Don's Grudge | +100% attack and health for one attack | 49 D | [Don's Grudge](https://godfather5f.fandom.com/wiki/Don%27s_Grudge) (2014-12-04) |
| Cash, Food, Cement and Steel boosts (7-day) | Resource production boosts | In the Super Move Bundle (server merge) | [Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle) |
| Super Move Bundle | 8 Chosen Relocation, 1 Witness Protection Bundle, 4 × 8 h speed-ups, the 7-day boosts above, 5 Lucky Chance tickets | Free after the Kabam server merge (forum thread 140351) | [Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle) |
| Intiate Package | 3 × 1-min speed-ups, a 15-min speed-up, a Lucky Chance ticket | Store, only while under protection | [Intiate Package](https://godfather5f.fandom.com/wiki/Intiate_Package) |
| Lucky Chance | One free play per 24 h; extra plays 5 D. 8 face-down cards; exit and re-enter to reroll. Prizes "weighted by their in-store value", from "25 bruisers to City Deeds, to Bundles, to speed ups" | Daily | [Lucky Chance](https://godfather5f.fandom.com/wiki/Lucky_Chance) |
| Wheel Game | 8 prizes, including the Johnny Hacksaw Mystery Box (Don's Permit, Decrees +17 to +19, 7-day speed-up…) | 5 D per spin (Apr 2016) | [Wheel Game](https://godfather5f.fandom.com/wiki/Wheel_Game) |
| Daily Tokens | 1 per 24 h, saveable. Token prices listed on the wiki: Brooklyn deed 1; Atlantic City deed 1; Harlem deed 1; 100 Appointments 2; Chinatown deed 4; 30% Training Whistle 4 (already listed in Dec 2014); Keys to the Albern 5; Eileen Hu and Helene Rockfeller (advisors) 17 each; Aradia "The Siren" Roselli 21; Bryan "Think Tank" Ho 25; Little Italy deed 26; Doria Airport deed 31 | List "change[s] occasionally (usually every few months) at the discretion of RockYou" | [Daily Tokens](https://godfather5f.fandom.com/wiki/Daily_Tokens); [Brooklyn](https://godfather5f.fandom.com/wiki/Brooklyn); [Atlantic City](https://godfather5f.fandom.com/wiki/Atlantic_City); [Harlem](https://godfather5f.fandom.com/wiki/Harlem); [Appointments](https://godfather5f.fandom.com/wiki/Appointments); [Chinatown](https://godfather5f.fandom.com/wiki/Chinatown); [Training Whistle](https://godfather5f.fandom.com/wiki/Training_Whistle) (2014-12-06); [The Albern](https://godfather5f.fandom.com/wiki/The_Albern); [Eileen Hu](https://godfather5f.fandom.com/wiki/Eileen_Hu); [Helene Rockfeller](https://godfather5f.fandom.com/wiki/Helene_Rockfeller); [Aradia "The Siren" Roselli](https://godfather5f.fandom.com/wiki/Aradia_%22The_Siren%22_Roselli); [Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport) |

### Inferences
- **Upkeep works as a drain with a floor, not a penalty system.** Every source describes cash going down and players being unable to act. None mentions desertion or debt. Upkeep Exempt (Warehouse %, Moneymen, advisors) sets a floor of cash that upkeep cannot touch, so the binding constraint is liquidity for bail and training. That is a softer, more forgiving design than troop starvation, and it fits a mafia theme well: unpaid crews do not walk out; the boss simply cannot fund the next job.
- **Upkeep appears to be charged per neighborhood.** Two pieces of evidence point this way: the advice to keep cash in a hood with few troops, and Moneymen protecting "that Neighborhood's" cash. The "cash glitch" report suggests troops stationed on Cityscapes still cost money even with no troops at home. This is an inference.
- **Warehouse percentages and the Moneyman are anti-frustration valves**, added in 2014 once armies grew large. Big armies otherwise made the late game a permanent "out of cash" state.
- **The cash cap per hood (2,147,000,000) is almost exactly 2³¹ − 1 (2,147,483,647)**, the largest signed 32-bit integer. A new game should store currencies as 64-bit values from the start.
- **Production bonuses** are described only as percentages from separate sources. The usual convention would be additive percentages on base output, but this is unconfirmed. The Garage + Workshop note is the only explicit "additive" statement.

### Gaps
- No source explains how the hourly upkeep tick handles a cash shortfall beyond "money goes down". It is unknown whether cash can go negative, whether it is clamped at 0, or whether the exempt floor is applied before or after production.
- It is unconfirmed whether upkeep is charged per hood or account-wide, and how troops stationed on Cityscapes or in crewmates' Guest Houses are billed.
- The additive vs multiplicative stacking of research, Cityscape, armory, crew-rank, advisor and boost percentages is unknown. So is the size of crew-rank perks.
- The BBGsite claim "cash boosts are calculated after upkeep" remains unverifiable.
- Bail price per unit (the "Respect value" formula) is not documented.

---

## 4. How does territory expand, and what does each piece produce or unlock?

### Takeaway
Territory grows in six layers:
1. **The First Neighborhood (FN).** It is free and has the full Estate and land slots, plus the account-wide Vault and Exchange, 4 rackets, 4 exclusive troops and 12 exclusive buildings. It has two expansions: **East** (100 Capital Bonds; boxing arenas plus the standard East buildings) and **West** (permit; La Cugina's suite).
2. **Up to nine more neighborhoods**, each placed on an empty **Slum** with a **Deed**. Deeds cost Diamonds (regular price 10 for most hoods; 30 Doria; 149 Little Italy; 399 Queens), 100 Bonds, Daily Tokens, Lucky Chance or Mystery Boxes. Each hood is a full second base: its own Estate, slots, research, troops, upkeep and 4 rackets. Each also adds a troop specialty (3 exclusive troops) and, except Doria and Queens, an **East Expansion** with the standard buildings plus 2–3 unique ones. Doria Airport is a special non-combat hood; Queens adds crew-banking.
3. **Cityscapes**: NPC tiles you defeat and garrison. They give +5% production per Cityscape level and periodic respect. The number held is capped by Mansion level. Other players can knock you off them.
4. **Rackets**: four timed cash collectors per hood, unlocked by the deed and Mansion levels 3/5/7. Payouts run from $750/5 min to $200,000/2.25 days. In later hoods a slot-machine collect can multiply the payout (×2 to ×100) or add troops, Favors or Kickbacks.
5. **PvE loot targets**: gangs L1–10, Murder Inc. L1–5, the Imperial States Building. They supply cash, resources, Bonds, Don's Blessings and Permits, advisors and armory items.
6. **Family "Turf War" objectives**: The Tower and Wall Street, king-of-the-hill tiles that give a Family-wide respect bonus.

No mechanic for conquering another player's neighborhood exists. Hoods can be raided (looting above Warehouse protection) and relocated with items, but not taken.

### Cited Findings

**4.1 The ten neighborhoods** (in-game order as numbered on the wiki pages; "wiki first appeared" = first revision of the page, from the fandom API)

| # | Neighborhood | Wiki first appeared | How to unlock | Troop specialty / exclusives | Expansion and special buildings | Source |
|---|---|---|---|---|---|---|
| 1 | First Neighborhood | — | Free; "only place for boxing" | Trigger Man, Moneyman, La Cugina, The Albern | East (100 Capital Bonds): boxing arenas plus the standard East buildings. West: La Cugina's Suite, Rug, Bench, Mailbox, Chandelier, plus room for regular buildings | [First Neighborhood](https://godfather5f.fandom.com/wiki/First_Neighborhood); [First Neighborhood West Expansion](https://godfather5f.fandom.com/wiki/First_Neighborhood_West_Expansion) (2015-11-04) |
| 2 | Greenwich Village | 2013-12-03 (press: Jan 2012) | Store "max 10 D", Lucky Chance, 100 GV bonds (gangs 6–10 and Murder Inc.) | Health troops: Smuggler, Crooked Cop, Mister Snip | GV East: Garden Canter (Mister Snip at L7; page says −5% march time), Line Laboratory ("Increase influence and march size of Greenwich Village"), plus the standard East buildings | [Greenwich Village](https://godfather5f.fandom.com/wiki/Greenwich_Village) (2016-02-03); [Greenwich Village East Expansion](https://godfather5f.fandom.com/wiki/Greenwich_Village_East_Expansion) |
| 3 | Brooklyn | 2014-11-09 (racket pages 2013-10-29) | Store "max 10 D", Lucky Chance, 100 Brooklyn bonds, or 1 Daily Login Token | Damage troops: Undertaker, DRC, Mister Haul; also The Gravedigger | Brooklyn East: Lawrence Notary (refunds Favors/Kickbacks; +1% refund and +1% troops per level), The Radley Pawn Shop (−1% training/crafting time per level; contracts→Favors, Favors→Kickbacks), Stipes Company Dump (Mister Haul at L7) | [Brooklyn](https://godfather5f.fandom.com/wiki/Brooklyn) (2017-10-03); [The Radley Pawn Shop](https://godfather5f.fandom.com/wiki/The_Radley_Pawn_Shop) |
| 4 | Park Avenue | 2013-12-03 | Store "max 10 D", daily Lucky Chance, 100 PA bonds | Doctor, P.I. Gumshoe, Mister Split | PA East: Morris Opera House (+1% Favor/Kickback refund per level), Park-o-Matic (−0.5% march time per level; Mister Split at L7). Murder Inc. L4 drops PA East permits | [Park Avenue](https://godfather5f.fandom.com/wiki/Park_Avenue) (2016-04-11); [Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc) |
| 5 | Atlantic City | 2014-09-05 | Store "max 10 D", 1 Daily Login Token, Lucky Chance, 100 bonds | 3 Damage-Support troops | AC East: Hotel (+1% troops trained per level), Convention Center (+1% refund per level), Ferris Wheel (Mister Kippy at L7) | [Atlantic City](https://godfather5f.fandom.com/wiki/Atlantic_City); [Atlantic City East Expansion](https://godfather5f.fandom.com/wiki/Atlantic_City_East_Expansion) |
| 6 | Chinatown | 2013-01-30 | Deed placed "on an empty slum": store "max 25 D", 4 Daily Tokens, Lucky Chance, 100 Chinatown bonds | Operative (debuff) troops: Hatchet Man, Highbinder, Mister Pao | CT East: Clip Joint, Deputy Mayor's Office, Chow's Seafood (Mister Pao at L7; page says "decreases march size by 5%", sic) | [Chinatown](https://godfather5f.fandom.com/wiki/Chinatown) (2017-01-29) |
| 7 | Doria Airport | 2013-12-03 | Store "max 30 D", Doria bonds (Murder Inc. L1 and L2), or 31 Daily Tokens | Il Cugino "super troop"; troop crafting in Hangar and Tower | Sky Lounge, Departure Gate, Captain's Bar, Coffee Shop, Tower, Flight School, Hangar. General Aviation Terminal unlocks at Sky Lounge L7 and gives boarding passes. "No resources needed"; cannot attack or be attacked; march size capped at 10,000; no expansion; buildings need Building Permits | [Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport) (2017-09-19) |
| 8 | Harlem | 2014-09-05 | Lucky Chance; 100 bonds from gangs L8+ and Murder Inc. (Bonds page: Murder Inc. L2 only); store "usually 15 D"; 1 Daily Login Token | Bookie, Bartender, Mister Fixit | Harlem East: Pool Hall (+1% refund per level), Gas Station (−0.5% march time per level in all hoods; Mister Fixit at L7) | [Harlem](https://godfather5f.fandom.com/wiki/Harlem); [Bonds](https://godfather5f.fandom.com/wiki/Bonds) |
| 9 | Little Italy | 2014-08-27 | Wheel Game, or store 149 D; Murder Inc. L4 drops the deed and the East Expansion | Shock troops (Heavyweight, Captain); Quick Draw research | LI East: The Den Taproom, St. Steven's Church, Angie's Maids Inc (effects not documented), plus the standard East buildings | [Little Italy](https://godfather5f.fandom.com/wiki/Little_Italy); [Little Italy East Expansion](https://godfather5f.fandom.com/wiki/Little_Italy_East_Expansion) |
| 10 | Queens | 2015-11-04 | Store ("as little as 299 D"; 399 regular, Jan 2016); Rockaway Mystery Box | The Foreman, The Hardliner, Missus Patch; Barricade research | **Crew Bank**: deposit or withdraw resources in any hood. L1 = 1 transfer of $2M cash / 1M of each resource; L2 = 2 transfers of $4M / 2M; capacity grows with crew members who own Queens. **Financier's Office**: items → Stock Certificates → items or respect. No expansion | [Queens](https://godfather5f.fandom.com/wiki/Queens) (2017-10-12); [GF5FCalc On Sale](https://www.gf5fcalc.com/sale) |

- Deed store text (Jan 2016 listing) — [GF5FCalc On Sale](https://www.gf5fcalc.com/sale):
  - Greenwich: "Use this item on a Slum to start your second Neighborhood."
  - Brooklyn: "Use this Deed on a Slum to start your Brooklyn Neighborhood."
  - Regular prices: GV, Brooklyn, Park Avenue, Atlantic City, Chinatown and Harlem 10 D (sale 3); Doria 30 (sale 10); Little Italy 149 (sale 50); Queens 399 (sale 149).
- "Doria Airport and Queens are the only neighborhoods without expansions so far in the game" — [Don's Sanction](https://godfather5f.fandom.com/wiki/Don%27s_Sanction).

**4.2 Slums and relocation**
- "Slums can not be attacked, nor reinforced with units, similar to parks. They are used as locations to place or move a neighborhood". You can place a new hood with a deed, or move an existing hood "if you have the required items" — [Slum](https://godfather5f.fandom.com/wiki/Slum).
- **Relocation items:** after the Kabam server merge, the free Super Move Bundle included 8 Chosen Relocation and a Witness Protection Bundle — [Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle).
- A Jan 2012 player asked whether moving an existing neighborhood to a slum changes anything *(talk page)* — [Talk:Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Talk:Gangs_%26_Cityscapes).

**4.3 Bonds: the free path to deeds and expansions** — from [Bonds](https://godfather5f.fandom.com/wiki/Bonds) (2017-08-01) and [Vault](https://godfather5f.fandom.com/wiki/Vault).
- Bonds drop from gangs L6–10 and "more commonly" from all Murder Inc. tiles.
- 100 of one type are redeemed in the First Neighborhood Vault.

| Bond type | Where it drops | 100 bonds give |
|---|---|---|
| Bearer | Gangs L6–10, Murder Inc. (MI3 and MI4 listed) | Bearer Box (speed-ups, Training Whistles; players add Don's Blessing/Sanction and troop bundles) |
| Greenwich Village | Gangs L6+ (Gangs & Cityscapes page: chance from L6+ gangs); Murder Inc. | GV deed |
| Brooklyn | Murder Inc. L2 | Brooklyn deed |
| Park Avenue, Atlantic City, Chinatown | Gangs / Murder Inc. | That hood's deed |
| Doria Airport | Murder Inc. L1 and L2 | Doria deed |
| Harlem | Murder Inc. L2 only (Harlem page: gangs L8+ and Murder Inc.) | Harlem deed |
| Little Italy, Queens | No bonds; Mystery Boxes or store only | — |
| Capital | Gangs L6+ and all Murder Inc. | First Neighborhood East Expansion |
| GV East | Murder Inc. and gangs L6–10 | GV East Expansion |
| Brooklyn East | Gangs L6+ and Murder Inc. | Brooklyn East Expansion |
| PA East, AC East, CT East | (not specified) | That East Expansion |
| Harlem East | Murder Inc. L2 only | Harlem East Expansion |
| Little Italy East | Store only | LI East Expansion |

- Conflict: Murder Inc. page says "Village Expansion bonds no longer drop" — [Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc).
- Kabam-era evidence *(talk page)*: 100 Bearer Bonds → Bearer Box (Mar 2013); a player asks where Park Avenue, Atlantic City, Chinatown and Doria bonds drop (Aug 2013) — [Talk:Vault](https://godfather5f.fandom.com/wiki/Talk:Vault).

**4.4 Expansion buildings**

Standard East Expansion buildings (in every East Expansion) — [Greenwich Village East Expansion](https://godfather5f.fandom.com/wiki/Greenwich_Village_East_Expansion); individual building pages such as [Safe House](https://godfather5f.fandom.com/wiki/Safe_House) and [Edna's Laundry Service](https://godfather5f.fandom.com/wiki/Edna%27s_Laundry_Service):

| Building | Effect per level |
|---|---|
| Safe House | +100 jail size (all hoods) |
| Hospital | +5% attack for Health-Support and Shock units |
| Picalilly Pharmacy | +5% health for Health-Support and Shock units |
| Edna's Laundry Service | +5% health for Health units |
| Headquarters | +500 march size (all hoods) |
| Pearson's Gym | +5% attack for Balance and Health units |
| Law Firm | No wiki page; GF5FCalc models +0.5% jail (bail) ratio per level above 1 |
| Black Market, Shooting Range, Morgue | No wiki pages; effects unknown |

First Neighborhood specials — [Boxing Arena](https://godfather5f.fandom.com/wiki/Boxing_Arena) (2017-07-31); [First Neighborhood West Expansion](https://godfather5f.fandom.com/wiki/First_Neighborhood_West_Expansion):
- **FN East, boxing arenas:** troops are sacrificed for stat points. Marnie Garden = Damage; St. Marco Arena = Health; Bolser's Arena = Defense (Moneymen at L12); Duke Palace = Balance and Support; Rosales Arena = Debuff.
- **FN West:** unlocks La Cugina. La Cugina's Suite (upgrades cost time only); Rug (max attire level); Bench (−1% cooldown per level); Mailbox (+2.5% La Cugina attack per level); Chandelier (+2.5% health per level).

**[RockYou]** GF5FCalc's jail calculator (Nov 2017) has separate Law Firm and Safe House inputs for **West** expansions of Greenwich Village, Brooklyn, Park Avenue and Atlantic City. The wiki does not document these — [GF5FCalc jail calc](https://www.gf5fcalc.com/jailcalc).

**4.5 Rackets: timed cash per hood**
- The Rackets page lists 29 rackets (Apr 2016). First Neighborhood and GV rackets "do not have the slot machine interface". Later ones roll ×2/×3/×4 (Brooklyn Bridge ×10/×50/×100) and can give troops, Favors or Kickbacks.
- "Per hour" below is computed as payout ÷ timer, i.e. the rate if collected the moment the timer ends.

| Hood | Racket | Unlock | Payout / timer | Per hour (computed) | Source |
|---|---|---|---|---|---|
| First Neighborhood | Main Street Station | "level 1" | $750 / 5 min | $9,000 | [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| First Neighborhood | Fleming Theatre | "level 5" | $2,375 / 15 min | $9,500 | [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| First Neighborhood | Tony's Auto Body | "level 11" | $13,525 / 6 h | $2,254 | [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| First Neighborhood | The Fat Cat Club | "level 23" | $27,200 / 18 h | $1,511 | [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| Greenwich Village | Green Street Station | Deed | $75,000 / 24 h (GV page: 25 h) | $3,125 | [Rackets](https://godfather5f.fandom.com/wiki/Rackets); [Greenwich Village](https://godfather5f.fandom.com/wiki/Greenwich_Village) |
| Greenwich Village | Trinity Church | Mansion 3 (can be bought earlier with Diamonds) | $1,250 / 10 min | $7,500 | [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| Greenwich Village | The Docks | Mansion 5 | $3,000 / 20 min (GV page: 30 min) | $9,000 (or $6,000) | [Rackets](https://godfather5f.fandom.com/wiki/Rackets); [Greenwich Village](https://godfather5f.fandom.com/wiki/Greenwich_Village) |
| Greenwich Village | District Courthouse | Mansion 7 | $20,000 / 7.5 h | $2,667 | [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| Brooklyn | Hillside Cemetery | 1st racket | $1,000 / 7 min ($950 on the 2013 page) | $8,571 | [Brooklyn](https://godfather5f.fandom.com/wiki/Brooklyn); [Hillside Cemetary](https://godfather5f.fandom.com/wiki/Hillside_Cemetary) |
| Brooklyn | FDNY Station 34 | Mansion 3 | $10,000 / 25 min ($3,800 on the 2013 page) | $24,000 | [Brooklyn](https://godfather5f.fandom.com/wiki/Brooklyn); [FDNY Station 34](https://godfather5f.fandom.com/wiki/FDNY_Station_34) |
| Brooklyn | Cigar Factory | — | $25,000 / 3.5 h (×2/×3/×4) | $7,143 | [Brooklyn](https://godfather5f.fandom.com/wiki/Brooklyn) |
| Brooklyn | Brooklyn Bridge | — | $65,000 / 18 h (×10/×50/×100) | $3,611 | [Brooklyn](https://godfather5f.fandom.com/wiki/Brooklyn); [Brooklyn Bridge](https://godfather5f.fandom.com/wiki/Brooklyn_Bridge) (2015-12-07) |
| Park Avenue | McLellan Tower | 1st racket | $1,000 / 7 min (Rackets page: $950 per 7 "hours", sic) | $8,571 | [Park Avenue](https://godfather5f.fandom.com/wiki/Park_Avenue); [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| Park Avenue | Park Plaza Hotel | — | $10,000 / 25 min (Rackets page: $3,800) | $24,000 | [Park Avenue](https://godfather5f.fandom.com/wiki/Park_Avenue) |
| Park Avenue | Memorial Library | — | $25,000 / 3.5 h (Rackets page: $12,500) | $7,143 | [Park Avenue](https://godfather5f.fandom.com/wiki/Park_Avenue) |
| Park Avenue | Business District | Mansion 7 | $65,000 / 18 h (Rackets page: $37,500) | $3,611 | [Park Avenue](https://godfather5f.fandom.com/wiki/Park_Avenue); [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| Atlantic City | Genco Speakeasy | 1st racket | $1,000 / 7 min | $8,571 | [Atlantic City](https://godfather5f.fandom.com/wiki/Atlantic_City) |
| Atlantic City | Boardwalk | Mansion 3 | $10,000 / 25 min | $24,000 | [Atlantic City](https://godfather5f.fandom.com/wiki/Atlantic_City) |
| Atlantic City | Respectable Establishment | Mansion 5 | $25,000 / 3.5 h | $7,143 | [Atlantic City](https://godfather5f.fandom.com/wiki/Atlantic_City) |
| Atlantic City | Denmark Pier | Mansion 7 | $65,000 / 18 h | $3,611 | [Atlantic City](https://godfather5f.fandom.com/wiki/Atlantic_City) |
| Chinatown | Tuxedo Restaurant | Deed | $1,000 / 7 min | $8,571 | [Chinatown](https://godfather5f.fandom.com/wiki/Chinatown) |
| Chinatown | Canton | Mansion 3 | $10,000 / 25 min | $24,000 | [Chinatown](https://godfather5f.fandom.com/wiki/Chinatown) |
| Chinatown | The Tombs | Mansion 5 | $25,000 / 3.5 h | $7,143 | [Chinatown](https://godfather5f.fandom.com/wiki/Chinatown) |
| Chinatown | Columbus Park | Mansion 7 | $65,000 / 18 h | $3,611 | [Chinatown](https://godfather5f.fandom.com/wiki/Chinatown) |
| Harlem | La Fayette Theater | Deed | $1,000 / 7 min | $8,571 | [La Fayette Theater](https://godfather5f.fandom.com/wiki/La_Fayette_Theater) |
| Harlem | Burgess Bank | Mansion 3 | $10,000 / 25 min | $24,000 | [Burgess Bank](https://godfather5f.fandom.com/wiki/Burgess_Bank) |
| Harlem | Striver's Row | Mansion 5 | $25,000 / 3.5 h (Rackets page swaps it with Continental Club) | $7,143 | [Striver's Row](https://godfather5f.fandom.com/wiki/Striver%27s_Row); [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| Harlem | Continental Club | Mansion 7 | $65,000 / 18 h | $3,611 | [Continental Club](https://godfather5f.fandom.com/wiki/Continental_Club) |
| Little Italy | Marichetti's Deli | Mansion 1 | $1,000 / 7 min | $8,571 | [Little Italy](https://godfather5f.fandom.com/wiki/Little_Italy) |
| Little Italy | Crow's Night Club | Mansion 3 | $10,000 / 25 min | $24,000 | [Little Italy](https://godfather5f.fandom.com/wiki/Little_Italy) |
| Little Italy | Mayflower Park | Mansion 5 | $25,000 / 3.5 h | $7,143 | [Little Italy](https://godfather5f.fandom.com/wiki/Little_Italy) |
| Little Italy | Police HQ | Mansion 7 | $65,000 / 18 h | $3,611 | [Little Italy](https://godfather5f.fandom.com/wiki/Little_Italy) |
| Queens | Hell Gate Bridge | — | $3,000 / 21 min | $8,571 | [Queens](https://godfather5f.fandom.com/wiki/Queens) |
| Queens | Piano Factory | — | $30,000 / 1.25 h | $24,000 | [Queens](https://godfather5f.fandom.com/wiki/Queens) |
| Queens | Officers Club | — | $75,000 / 10.5 h | $7,143 | [Queens](https://godfather5f.fandom.com/wiki/Queens) |
| Queens | Race Track | — | $200,000 / 2.25 days | $3,704 | [Queens](https://godfather5f.fandom.com/wiki/Queens) |
| Doria Airport | General Aviation Terminal | Sky Lounge L7 | Boarding passes, not cash | — | [Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport) |

**4.6 Cityscapes and gangs**
- **Cityscapes** "have the same amount of troops as a gang of the same level". Holding one gives production % and respect; respect can be collected after more than 6 h — [Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes); [Cityscapes](https://godfather5f.fandom.com/wiki/Cityscapes).
- **Holding rules [Kabam]:**
  - You need an open slot; the cap equals Mansion level.
  - "ABANDON" frees a slot and returns its units.
  - Attacking player-held Cityscapes "will break your protection status".
  - Cityscapes give no armor drops; armor drops come "from Gangs only", with item level = gang level.

  — [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html)
- **Respawn:** gangs and Cityscapes respawn in "around 30 min" *(talk page, Jan 2012)* — [Talk:Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Talk:Gangs_%26_Cityscapes).
- **Mansion effects:** each Mansion level adds +3% Cityscape respect and −3% Cityscape respect cooldown — [Mansion](https://godfather5f.fandom.com/wiki/Mansion).

**Gang (and Cityscape) garrisons** — [Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) (2014-09-16):

| Level | Thug | Arsonist | Demolitionist | Bruiser | Hitman | Enforcer | Tommy Gunner | Professional | Total |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | — | — | — | — | — | — | — | 5 |
| 2 | 10 | 5 | — | — | — | — | — | — | 15 |
| 3 | 15 | 10 | 5 | — | — | — | — | — | 30 |
| 4 | 50 | 20 | 10 | 5 | — | — | — | — | 85 |
| 5 | 100 | 75 | 30 | 10 | 5 | — | — | — | 220 |
| 6 | — | — | — | 75 | 25 | 5 | 5 | 10 | 120 |
| 7 | — | — | — | — | — | 10 | 10 | 35 | 55 |
| 8 | — | — | — | — | — | 20 | 20 | 70 | 110 |
| 9 | — | — | — | — | — | 40 | 40 | 140 | 220 |
| 10 | — | — | — | — | — | 80 | 80 | 280 | 440 |

**Gang loot** — [Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes). Gangs L6+ can also drop GV bonds; L9–10 drop Don's Blessings; L6+ drop advisors.

| Level | Cash | Food | Steel | Cement | Total | Respect |
|---|---|---|---|---|---|---|
| 1 | 3,375 | 1,265 | 2,534 | 1,265 | 8,439 | 0 |
| 2 | 9,750 | 5,202 | 5,772 | 3,657 | 24,381 | 0 |
| 3 | 15,357 | 7,828 | 9,476 | 5,768 | 38,429 | 0 |
| 4 | 19,800 | 10,353 | 11,929 | 7,426 | 49,508 | +1 |
| 5 | 25,450 | 13,887 | 14,516 | 9,785 | 63,638 | +3 |
| 6 | 69,790 | 40,698 | 36,144 | 27,841 | 174,473 | +9 |
| 7 | 95,520 | 40,921 | 66,501 | 35,822 | 238,764 | +17 |
| 8 | 202,980 | 86,957 | 141,314 | 76,121 | 507,372 | +34 |
| 9 | 429,840 | 184,144 | 299,254 | 161,198 | 1,074,436 | +68 |
| 10 | 907,440 | 388,748 | 631,758 | 340,306 | 2,268,252 | +136 |

- In Dec 2011 a player complained of getting only "8k of each resource" from a level-8 target *(talk page)*. Another answered that you "need to send trucks or couriers, the load for most units now is low". So haul is limited by Load, not by the loot table — [Talk:Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Talk:Gangs_%26_Cityscapes).

**4.7 Murder Inc., Imperial States Building and Turf War**
- **Murder Inc.** — [Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc) (2018-11-01); [Cash](https://godfather5f.fandom.com/wiki/Cash):

  | Level | Defenders | Bonus | Notes |
  |---|---|---|---|
  | MI1 | 11,000 units | +50% | Cash loot $5M |
  | MI2 | 13,410 | +100% | Cash loot $10M |
  | MI3 | 22,000 | +250% | Cash loot $15M. Drops Bearer Bonds, L13 armory, advisors, Favors, 500 or 1,000 Kickbacks, 500 Appointments, Tributes, Decrees |
  | MI4 | 42,000 | +500% | An item every 4 h; 8 per server. Drops Bearer Bonds, Don's Permit, Grudges, Sanctions, bail orders, Kickbacks, Appointments, advisors, PA East permits, LI deed and LI East |
  | MI5 | — | — | Only during Bloody War; 8 per server |

- **Murder Inc. dating:**
  - MI L1 and L2 compositions were posted in Aug 2012 *(talk page)*.
  - "seem kabam add new MI lvl 3" was posted on 22 Oct 2013 *(talk page)*.
  - An Oct 2013 talk post lists all 200 MI L1 coordinates (e.g. 55/749, 733/4).

  — [Talk:Murder Inc](https://godfather5f.fandom.com/wiki/Talk:Murder_Inc)
- **Bloody War:** ran 4–11 Jan 2017 and launched "brand new Murder Inc. Level 5 tiles" and "Law" **[RockYou]** — [Bloody War](https://godfather5f.fandom.com/wiki/Bloody_War).
- **Imperial States Building:** attack once per 10 h; 10 floors; floor 10 gives a Penthouse Mystery Box — [Imperial States Building](https://godfather5f.fandom.com/wiki/Imperial_States_Building).
- **The Tower and Wall Street:** "Turf War" king-of-the-hill tiles for Families, giving a respect bonus. They reset randomly, and a Family may not own both — [The Tower](https://godfather5f.fandom.com/wiki/The_Tower); [Wall Street](https://godfather5f.fandom.com/wiki/Wall_Street). GF5FCalc's respect calculator offers "Turf Bonus" values of 0, 2.5, 5, 10 and 20% — [GF5FCalc council room calc](https://www.gf5fcalc.com/councilroomcalc).

### Inferences
- **Horizontal growth beat vertical growth.** A later hood's four rackets earn about $43,000/h if collected the moment each timer ends; the First Neighborhood's earn about $22,000/h (computed above). Its buildings earn tens of thousands to hundreds of thousands per hour. Every new hood also adds a whole Estate, 38–44 land slots and another research queue. Since upgrade costs double per level, buying or earning a new hood for 10 Diamonds or 100 bonds was by far the cheapest growth. That explains why deeds were priced so low and handed out through Daily Tokens and Lucky Chance.
- **Racket timers reward attention, not size.** Short rackets (5–25 min) pay about 2–7× more per hour than 18 h ones, but only if collected constantly. Long rackets suit casual players. This is a clean two-speed "collect" loop to copy.
- **Specialization by district.** Each later hood sells a troop class (Health, Damage, Operative/Debuff, Damage-Support, Shock), and its East Expansion buffs or produces that class. That is a strong pattern for a home → neighborhood → city design: each new district unlocks a crew type and a building set themed around it.
- **Map scale.** Murder Inc. coordinates run to roughly 750 on both axes (e.g. 55/749, 733/4) with 200 L1 tiles. This suggests each server map was about 750 × 750 tiles. This is an inference from player-posted coordinates.

### Gaps
- No source states the Cityscape level range beyond 10, any per-tile cap on Cityscape production, or whether a Cityscape bonus applies to one hood or to all.
- Unlock levels for some later rackets (Brooklyn's Cigar Factory and Bridge; Park Avenue's first three; Queens) are not given. What "level" means for First Neighborhood rackets (1/5/11/23) is not given; it may be Mansion or player level.
- The effects of the Den Taproom, St. Steven's Church, Angie's Maids Inc, Clip Joint, Deputy Mayor's Office, Black Market, Shooting Range, Law Firm and Morgue are undocumented on the wiki. Law Firm's +0.5% jail ratio per level comes only from GF5FCalc.
- West expansions outside the First Neighborhood appear only in GF5FCalc. Their buildings and unlock items are unknown.
- Atlantic City's exclusive troop names are not given in the downloaded text (images only).

---

## 5. Which values changed between the Kabam (2011–2014) and RockYou (2015–2019) eras?

### Takeaway
**The core economy existed at launch under Kabam (late 2011):**
- the four resources and the Estate/Neighborhood split
- Mansion-gated land slots and Cityscapes, with Cityscapes giving +5% per level
- rackets
- Warehouse loot protection
- cash upkeep on offensive troops only
- the Diamond store, Lucky Chance and Wrecking Balls
- a level-10 cap behind the Don's Blessing

**Kabam then added most of the "late-game" systems in 2012–2014**, which the first round assumed were RockYou-era:
- Greenwich Village, Brooklyn and the other neighborhoods except Queens
- Murder Inc. L1–3, the Vault and Bonds, jail and bail
- Don's Sanction; slot-machine rackets; Kickbacks and Favors
- the Olive Branch shield; Moneyman and Upkeep Exempt; the Exchange; the Council Room; Daily Tokens

**Numeric inflation also began under Kabam:** Steel Mill and Cement Factory L9/L10 output was raised 2–5×, and caps went from 20 to 30 for research and from 10 to 12–14 for buildings.

**2015 (publisher uncertain)** brought:
- research caps of 40
- Hideout L13–15 (Don's Permit)
- resource buildings L11–12 at 100,000 and 500,000/h
- Barricade research
- Queens

**RockYou (2016–2019)** extended the power curve and the premium layer:
- the Wheel Game
- Murder Inc. L5 and "Law" (Jan 2017)
- advisors to L40
- Bureaucracy to 25
- Mansion and Hideout levels to 33
- West expansions for four more hoods
- new armory sets (Kingpin, Cartel, Omer'ta)
- deed prices from 10 Diamonds to 399

### Cited Findings

**5.1 Dated timeline.** "Wiki first appeared" dates are first revisions from the fandom API; they show a feature existed by that date.

| Date | Era | Change or first evidence | Source |
|---|---|---|---|
| 12–28 Sep 2011 | Kabam | Closed beta; daily beta Diamonds; data wiped after beta. Open-beta purchases in "Kabam Gold" | [FAQs](https://godfather5f.fandom.com/wiki/FAQs) |
| 16 Nov 2011 | Kabam | Respect update: training offensive troops gives (temporary) respect | [Respect](https://godfather5f.fandom.com/wiki/Respect) |
| Dec 2011 | Kabam | One training batch at a time *(talk page)*; Hideout page created 24 Dec 2011 | [Talk:Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Talk:Gangs_%26_Cityscapes); [Hideout history](https://godfather5f.fandom.com/wiki/Hideout?action=history) |
| 30 Dec 2011 – 1 Jan 2012 | Kabam | Already in place: Cityscapes (5%/level, no cap, "ABANDON"); Warehouse loot protection; one-week new-player protection; Lucky Chance; Wrecking Balls; defensive units with zero upkeep; wall fully healed after each attack. Players cite a patch dated 1.05.2012 | [godfatherff: Game Basic Tips](http://godfatherff.blogspot.com/2012/01/game-basic-tips-still-being-updated.html); [godfatherff: Advance Tips](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html) |
| Jan 2012 | Kabam | Greenwich Village, the second neighborhood (press, per round 1) | round-1 press citations (not re-opened) |
| Mar 2012 | Kabam | Caps: research 20, buildings 10 *(talk page)* | [Talk:Research](https://godfather5f.fandom.com/wiki/Talk:Research) |
| 22 Apr 2012 | Kabam | Steel Mill L9 4,500/h (450k capacity); L10 5,500/h (550k), "No Further Upgrades" | [Steel Mill history](https://godfather5f.fandom.com/wiki/Steel_Mill?action=history) |
| 2 May 2012 | Kabam | A player mentions moving resources "from you first neighborhood to your brooklyn or greenwich village", so Brooklyn existed by May 2012 *(talk page)* | [Talk:Research](https://godfather5f.fandom.com/wiki/Talk:Research) |
| Jul–Aug 2012 | Kabam | Murder Inc. page created 3 Jul 2012; MI L1 and L2 compositions posted Aug 2012 *(talk page)* | [Talk:Murder Inc](https://godfather5f.fandom.com/wiki/Talk:Murder_Inc) |
| Oct 2012 | Kabam | Warehouse page (6 Oct) and Vault page (22 Oct) created; caps now "lvl 22 research and lvl 11 buildings" *(talk page, 25 Oct)* | fandom API; [Talk:Research](https://godfather5f.fandom.com/wiki/Talk:Research) |
| 30 Dec 2012 | Kabam | 15 research topics documented (Logistics … Muscle) | [Research history](https://godfather5f.fandom.com/wiki/Research?action=history) |
| Jan 2013 | Kabam | Chinatown page created (30 Jan) | fandom API |
| Mar 2013 | Kabam | Bearer Box from 100 Bearer Bonds, prizes including Don's Blessing/**Sanction** *(talk page)* | [Talk:Vault](https://godfather5f.fandom.com/wiki/Talk:Vault) |
| 27 Apr 2013 | Kabam | Steel Mill L9 → 10,000/h (1M capacity); L10 → 30,000/h (5M) | [Steel Mill history](https://godfather5f.fandom.com/wiki/Steel_Mill?action=history) |
| Aug 2013 | Kabam | Players ask for Park Avenue, Atlantic City, Chinatown and Doria bonds, so those hoods existed *(talk page)* | [Talk:Vault](https://godfather5f.fandom.com/wiki/Talk:Vault) |
| Sep 2013 | Kabam | Bonds and Boxing Arena pages created (5 Sep); BlackMail research documented | fandom API; [Research history](https://godfather5f.fandom.com/wiki/Research?action=history) |
| Oct 2013 | Kabam | Brooklyn slot rackets documented (Hillside $950/7 min, FDNY $3,800/25 min); "kabam add new MI lvl 3" (22 Oct) | fandom API; [Talk:Murder Inc](https://godfather5f.fandom.com/wiki/Talk:Murder_Inc) |
| Dec 2013 | Kabam | GV, Park Avenue and Doria Airport pages (3 Dec); Favors (3 Dec) and Kickbacks (4 Dec) pages | fandom API |
| Feb 2014 | Kabam | Wrecking Ball (8 Feb) and Lucky Chance (15 Feb) pages | fandom API |
| Aug–Sep 2014 | Kabam | Little Italy (27 Aug), Atlantic City and Harlem (5 Sep) pages; Speedups (26 Aug) and Cityscapes (29 Aug) pages. Hideout L11–12 added (24 Aug). Bureaucracy (23 Aug) and Quick Draw (11 Sep) research. Research caps 25–30, BlackMail/Bureaucracy 5 (11 Sep). Olive Branch (13 Sep). Mansion L10–14 (30 Sep) | fandom API; [Research history](https://godfather5f.fandom.com/wiki/Research?action=history); [Mansion history](https://godfather5f.fandom.com/wiki/Mansion?action=history) |
| Oct 2014 | Kabam | Don's Sanction page (3 Oct); FN West Expansion page (3 Oct); **Moneyman / Upkeep Exempt** (reposted Kabam forum thread 360137); Exchange page (21 Oct) | [User blog: Money Man](https://godfather5f.fandom.com/wiki/User_blog%3AStarkiller131/New_Troop%3A_The_Money_Man); fandom API |
| Nov 2014 | Kabam | Appointments (1 Nov) and Tributes (13 Nov) pages; server merges with a free Super Move Bundle (Kabam thread 140351) | fandom API; [Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle) |
| Dec 2014 | Kabam | Council Room page (26 Dec); Daily Tokens in use (Training Whistle page: "30% for 4 tokens", 6 Dec); speed-up price list | fandom API; [Training Whistle](https://godfather5f.fandom.com/wiki/Training_Whistle); [Speedups](https://godfather5f.fandom.com/wiki/Speedups) |
| 18 May 2015 | 2015 | "updated new level caps": research 40 (BlackMail and Bureaucracy 10); Hideout "levels 13+" added | [Research history](https://godfather5f.fandom.com/wiki/Research?action=history); [Hideout history](https://godfather5f.fandom.com/wiki/Hideout?action=history) |
| Jul–Aug 2015 | 2015 | Barricade research (27 Jul); Steel Mill L11–12 (9 Aug); Daily Tokens page (11 Aug) | [Research history](https://godfather5f.fandom.com/wiki/Research?action=history); [Steel Mill history](https://godfather5f.fandom.com/wiki/Steel_Mill?action=history); fandom API |
| Nov 2015 | 2015 | Queens page (4 Nov); Mansion page with the L14–16 bail-cost lines (25 Nov) | fandom API; [Mansion](https://godfather5f.fandom.com/wiki/Mansion) |
| Jan 2016 | RockYou | Store list: deeds 10 D (GV, BK, PA, AC, CT, Harlem), Doria 30, Little Italy 149, Queens 399; Cornerstone and Brick and Mortar boxes with Permits, Zoning Permits and Silver/Gold Building Permits | [GF5FCalc On Sale](https://www.gf5fcalc.com/sale) |
| Feb–Apr 2016 | RockYou | Restaurant L11–12 (12 Feb); Wheel Game at 5 D per spin (Apr); 29 rackets on the Rackets page (13 Apr) | [Restaurant history](https://godfather5f.fandom.com/wiki/Restaurant?action=history); [Wheel Game](https://godfather5f.fandom.com/wiki/Wheel_Game); [Rackets](https://godfather5f.fandom.com/wiki/Rackets) |
| Nov 2016 | RockYou | Daily Token rewards "at the discretion of RockYou" | [Daily Tokens](https://godfather5f.fandom.com/wiki/Daily_Tokens) |
| 4–11 Jan 2017 | RockYou | Bloody War: Murder Inc. L5 and "Law" added | [Bloody War](https://godfather5f.fandom.com/wiki/Bloody_War) |
| 14–21 Nov 2017 | RockYou | GF5FCalc models: advisors L1–40; Bureaucracy 25; Mansion, Hideout, Law Firm and Safe House to L33; West expansions for GV, Brooklyn, Park Avenue and Atlantic City; Kingpin, Cartel and Omer'ta armory sets; Turf bonus up to 20% | [GF5FCalc](https://www.gf5fcalc.com/jailcalc); [advisor bonus calc](https://www.gf5fcalc.com/bonuscalc); [council room calc](https://www.gf5fcalc.com/councilroomcalc) |
| Feb 2019 | RockYou | Game shut down | [wiki main page](https://godfather5f.fandom.com/wiki/The_Godfather_Five_Families_Wiki) |

**5.2 Values that changed**

| Value | Earlier | Later | Source |
|---|---|---|---|
| Research max level | 20 (Mar 2012) → 22 (Oct 2012) → 25/30 (Sep 2014) | 40 (May 2015) | [Talk:Research](https://godfather5f.fandom.com/wiki/Talk:Research); [Research history](https://godfather5f.fandom.com/wiki/Research?action=history) |
| BlackMail / Bureaucracy max | 5 / 5 (Sep 2014) | 10 / 10 (May 2015); Bureaucracy 25 (Nov 2017) | [Research history](https://godfather5f.fandom.com/wiki/Research?action=history); [GF5FCalc jail calc](https://www.gf5fcalc.com/jailcalc) |
| Carjacking max | 25 (topic page, not updated) | 40 (Research page) | [Carjacking](https://godfather5f.fandom.com/wiki/Carjacking); [Research](https://godfather5f.fandom.com/wiki/Research) |
| Building max level | 10 (2011–Apr 2012) → 11 (Oct 2012, player claim) → 12 (Hideout, Aug 2014) → 14 (Mansion, Sep 2014) | 15 (Hideout, May 2015) → 16 (Mansion, Nov 2015) → 33 (Mansion and Hideout, GF5FCalc Nov 2017) | [Steel Mill history](https://godfather5f.fandom.com/wiki/Steel_Mill?action=history); [Talk:Research](https://godfather5f.fandom.com/wiki/Talk:Research); [Hideout history](https://godfather5f.fandom.com/wiki/Hideout?action=history); [GF5FCalc jail calc](https://www.gf5fcalc.com/jailcalc) |
| Steel/Cement L9 and L10 output | 4,500/h and 5,500/h (Apr 2012) | 10,000/h and 30,000/h (by Apr 2013); L11 100,000 and L12 500,000 (Aug 2015) | [Steel Mill history](https://godfather5f.fandom.com/wiki/Steel_Mill?action=history) |
| Brooklyn rackets | Hillside $950/7 min; FDNY $3,800/25 min (Oct 2013 pages) | $1,000/7 min; $10,000/25 min | [Brooklyn](https://godfather5f.fandom.com/wiki/Brooklyn); [FDNY Station 34](https://godfather5f.fandom.com/wiki/FDNY_Station_34) |
| Park Avenue rackets | $950 / $3,800 / $12,500 / $37,500 (Rackets page) | $1,000 / $10,000 / $25,000 / $65,000 (Park Avenue page) | [Rackets](https://godfather5f.fandom.com/wiki/Rackets); [Park Avenue](https://godfather5f.fandom.com/wiki/Park_Avenue) |
| Council Room seats | 25 Diamonds each (War seat free) | Free | [Council Room](https://godfather5f.fandom.com/wiki/Council_Room) |
| Advisor max level | 18 (Don's Decree page) | 40 (GF5FCalc, Nov 2017) | [Don's Decree](https://godfather5f.fandom.com/wiki/Don%27s_Decree); [GF5FCalc advisor bonus calc](https://www.gf5fcalc.com/bonuscalc) |
| Armory top set | Gold L13 / Don's 30% respect; Syndicate 40% | Kingpin 35%, Cartel 45%, Omer'ta 50% | [Armory](https://godfather5f.fandom.com/wiki/Armory); [GF5FCalc council room calc](https://www.gf5fcalc.com/councilroomcalc) |
| Deed prices | GV/BK/PA "up to 10", Harlem "usually 15", Chinatown "up to 25", Queens "as little as 299" (hood pages) | 10 for six hoods, Doria 30, Little Italy 149, Queens 399 regular (Jan 2016) | hood pages; [GF5FCalc On Sale](https://www.gf5fcalc.com/sale) |
| Troop upkeep / Influence | GuideScroll (Oct 2011, unverifiable): Professional $360/h; Tommy Gunner $240/h, Influence 80. BBGsite: Hitman Influence 60, Professional 100 | Wiki (2016): Professional $250/h; Tommy Gunner $190/h, Influence 40; Hitman Influence 30, Professional 40. The Sniper's $325/h is unchanged from a Feb 2012 player remark | [Professional](https://godfather5f.fandom.com/wiki/Professional); [Tommy Gunner](https://godfather5f.fandom.com/wiki/Tommy_Gunner); [Sniper](https://godfather5f.fandom.com/wiki/Sniper); [Talk:Troops](https://godfather5f.fandom.com/wiki/Talk:Troops) |
| Wall health | Players in Jan/Feb 2012 disagreed: "500k with each lvl, 5mill… lvl10" versus "50k each level… 500k at level 10" | 50,000 (L1) → 10,000,000 (L10) | [Talk:Estates](https://godfather5f.fandom.com/wiki/Talk:Estates); [Wall](https://godfather5f.fandom.com/wiki/Wall) |
| Upkeep Exempt | None documented before Oct 2014 | Moneyman +8,000 each (Oct 2014); Warehouse L10/L11 10%/25%; players report 50% at L12 (2017) | [User blog: Money Man](https://godfather5f.fandom.com/wiki/User_blog%3AStarkiller131/New_Troop%3A_The_Money_Man); [Warehouse](https://godfather5f.fandom.com/wiki/Warehouse) |

### Inferences
- **For design purposes, "Kabam vs RockYou" is mostly a split between launch-era and late-game content, not between publishers.** Nearly every system was in by end 2014. RockYou's changes were mainly numeric: higher caps, bigger outputs, more premium gates and more expensive deeds for the newest hoods.
- **Each cap raise followed the same pattern:** a new gating item (Blessing → Sanction → Permit), flat resource costs at the top, and production jumps of 3–10× per new level. Each raise therefore re-opened the vertical-growth race. It also devalued earlier progress, which is a known cause of late-life churn.
- **The 2013 L9/L10 buff (2–5×) is the first big inflation step.** It made "lv9 resource buildings" the threshold for self-sufficiency (the blog's "100k+ an hr").

### Gaps
- No Kabam or RockYou patch notes could be opened (Kabam forums and web.archive.org were unreachable). Dates are therefore "first seen on the wiki", not release dates.
- The month of the 2015 handover is unknown, so May–Nov 2015 changes cannot be attributed to a publisher.
- No dated source covers when Council Room seats became free, when bail was introduced, or when slot-machine rackets got their current payouts.
- Several Kabam-era press and guide numbers (GuideScroll/BBGsite) remain unverifiable, so some apparent "changes" (troop upkeep and Influence) may be extraction errors rather than rebalances.
