# The Godfather: Five Families — Units, Combat, Leaders, PvE and World Map (verified second pass)

**Sources, eras and conventions.**

*Sources*
- **The fan wiki, read in full from a local dump.** The dump covers every content page plus 1,416 talk, discussion and user pages. Every fact is cited by the page's live URL ("wiki: Title"). Player comments are labelled **(talk page)**.
- **GF5FCalc** (gf5fcalc.com), a RockYou-era fan calculator site whose last data update was 17 Feb 2019. Its calculators still respond.
  - Unit data was read from the option values embedded in its pages.
  - Formulas were reverse-engineered by sending test inputs to its public calculator endpoints. Those are marked "GF5FCalc probe".
- **One review re-fetched live:** Gamezebo, 21 Nov 2011.

*Eras*
- Wiki pages are tagged with the date of their last edit.
- **[K]** marks the Kabam era (2011–2014). **[R]** marks the RockYou era (2015–Feb 2019). The wiki main page says RockYou "bought the rights to the game from Kabam in 2015" and that "as of Feb 2019, the game is officially dead" ([wiki: main page](https://godfather5f.fandom.com/wiki/The_Godfather_Five_Families_Wiki)).
- Pages last edited in 2015–2016 show the late-Kabam / early-RockYou balance.

*Sources that could not be reached this run*
- GuideScroll (site down).
- web.archive.org (two attempts, both connection resets).
- The "Unofficial User's Manual" linked from GF5FCalc (a Google Drive file that requires sign-in).
- straccithugs.tk, a 2012 PvP/PvE calculator mentioned on a talk page.

First-round claims that rest only on those sources are marked UNVERIFIABLE. Nothing here comes from EA's console Godfather games or later mobile Godfather titles.

---

## 1. Which first-round claims are confirmed, which are wrong, and which remain unverifiable?

### Takeaway

**Wiki-sourced claims.** Most first-round claims taken from the wiki survive a full-page check. The main corrections:

- **Hitman stats.** The Hitman is 700 health / 75 attack / 150 load / 650 speed / $100 per hour. The "7,000 / 7,500 / 1,500 load" on its own page is a typo.
- **Doria Airport** is a crafting hangar for all attack troops, not a Hitman factory.
- **Influence** caps how many troops you can train at one time. It is not a standing army or population cap.
- **The Armory's "5% → 10% per level"** describes set bonuses, not item stat boosts.
- **Item caps.** Items cap at 75% (gold level 10), later 105–135% with higher tiers. Set bonuses cap at 50%.
- **The Car Bomber's flavour text** ("highest damage, lowest health") contradicts its own numbers.
- **The map** is 750 × 750 tiles, not "at least 450".
- **Relocation items exist:** Chosen Relocation and Witness Protection.
- **The Olive Branch** is a paid protection shield, but no mutual truce existed.
- **"Made Men"** exist, but as a RockYou-era troop line, not as heroes.

**Press-sourced claims** (Adweek, both Gamezebo pieces, DevilsMMO and Gamelytic were re-fetched in this pass):
- **Combat was asynchronous.** The cited Adweek article does not contain the "synchronous … combat each other in real time" pitch. It says "Combat in the game is asynchronous".
- **Family advantages never shipped.** Adweek's pre-launch "certain families have advantages over others" did not reach the live game, which had no family-specific bonuses.
- **Setting.** It is 1935-era New York, ten years before the novel and film.
- **Unreachable sources.** Claims resting only on GuideScroll, the godfatherff blog, AOL/Games.com, PvP Calculator V1.17 or the Mad Dog Crew site remain unverifiable.

**Flagged conflicts**, all resolved:

| Conflict | Resolution |
|---|---|
| Hitman stats | 700/75 is correct. |
| Upkeep figures | The 2012 guide's upkeep figures are launch or unverified values. The wiki's later table is internally consistent. |
| Guard Post | Training-time reduction is 5% per level; the "25% at level 4" is a typo for 20%. |
| Armory percentages | Bronze 5%, Silver 6%, Gold 7.5% per item level; gold sells for $15,000 × level, not $12,000. |
| Launch vs later stats | Every 2011–2012 guide number (e.g. Tommy Gunner 2,000/1,500, Thug 500/200) is unverifiable and disagrees with all later data. The wiki itself records a "new combat system" and a reported "combat system bug" in the Kabam era, so treat the guide numbers as a different, earlier balance. |

### Cited Findings

#### Flagged conflicts resolved

**(a) Hitman.**
- The [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) table (2015) and [wiki: Quick Guide: Units](https://godfather5f.fandom.com/wiki/Quick_Guide%3A_Units) (2015) both give 700 health, 75 attack, 150 load, 650 speed, $100/h upkeep, 30 influence, 1 respect and 100 exp.
- The Boxing chart on [wiki: Boxing Arena](https://godfather5f.fandom.com/wiki/Boxing_Arena) (2017) gives base 75 attack / 700 health and max 435 / 4,060.
- [GF5FCalc sacchart](https://www.gf5fcalc.com/sacchart) [R] gives max 4,060 health / 435 attack and a maximum sacrifice of 279,000 at 75 troops per point.
  - That total is exactly ((4,060 − 700) + (435 − 75)) × 75 = 3,720 × 75 = 279,000. The calculator's arithmetic only works from a 700/75 base.
- The [wiki: Hitman](https://godfather5f.fandom.com/wiki/Hitman) page (2016) lists 7,000 health / 7,500 attack / 1,500 load. That is an outlier with extra zeros:
  - its own power line ("9 per 100") matches the table's 0.09;
  - its own text puts Hitmen between Bruisers (562/28) and Enforcers (1,177/235).
- **Verdict:** 700/75/150/650 is CONFIRMED; 7,000/7,500/1,500 is CORRECTED as a typo.

**(b) Upkeep.** Cash per hour per unit. The two GuideScroll columns are the 2012 Gameplay Guide and the 2011 cost list (both unverifiable, site down); the wiki column is [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops), Dec 2015. Thug and Arsonist match in both eras. All other early values differ, so either the balance changed or the guide was wrong.

| Unit | GuideScroll 2012 guide | GuideScroll 2011 cost list | Wiki Troops table, Dec 2015 | Individual wiki page |
|---|---|---|---|---|
| Thug | 50 | – | 50 | 50 |
| Arsonist | 60 | – | 60 | 60 |
| Bruiser | 60 | – | 100 | 100 |
| Demolitionist | 90 | – | 75 | 75 |
| Hitman | 240 | – | 100 | 100 |
| Enforcer | 240 | – | 140 | 140 |
| Tommy Gunner | – | 240 | 190 | 190 |
| Professional | – | – | 250 | 250 |

Upkeep conflicts among later units, page vs table:
- The Hardliner page gives $615 (table $600).
- The [wiki: Jazz Man](https://godfather5f.fandom.com/wiki/Jazz_Man) page gives $10,000 (table $1,000; the page figure is a typo).
- The [wiki: The Car Bomber](https://godfather5f.fandom.com/wiki/The_Car_Bomber) page gives $1,000 (table $650).

Defensive units cost no upkeep: Barbed Wire "do not require any upkeep at all" ([wiki: Barbed Wire](https://godfather5f.fandom.com/wiki/Barbed_Wire)). The non-trainable Mastermind is the exception at $1,000/h ([wiki: Mastermind](https://godfather5f.fandom.com/wiki/Mastermind)).

**(c) Guard Post training-time reduction.** [wiki: Guard Post](https://godfather5f.fandom.com/wiki/Guard_Post) (2014) [K] lists, for levels 1–7: 5%, 10%, 15%, 25%, 25%, 30%, 35%.
- Every other step is +5%, and levels 4 and 5 repeat 25%. The level-4 entry is almost certainly a typo for 20%.
- The real rule is −5% defensive training time per level, matching the first round's Gamelytic "5% per upgrade".
- The same page also says each Guard Post level lets you train 250 × level of each defensive unit.
- **Verdict:** CONFLICT RESOLVED (5% per level).

**(d) Armory percentages.**
- [wiki: Lootable Items](https://godfather5f.fandom.com/wiki/Lootable_Items) (Oct 2013) [K]:
  - items boost health or attack "by a maximum of 75%";
  - base boost per item level: Bronze +5%, Silver +6%, Gold +7.5%;
  - sale value per level: $100 / $1,200 / $15,000;
  - set categories start at 5% and rise 5% per level, "with a maximum of 50% for each bonus";
  - the Signature Coupe gives +35% to both health and attack (gold only).
- Gold item pages (e.g. [wiki: Tommy Gun](https://godfather5f.fandom.com/wiki/Tommy_Gun), 2016) give 7.5% × level: L10 75%, L11 82.5%, L11X 90%, L12 97.5%, L13 105%, Don's 120%.
- The Bronze and Silver item pages show irregular, shifted lists (e.g. Bronze L4 15%, L10 60%), most likely copy errors.
- The [wiki: Armory](https://godfather5f.fandom.com/wiki/Armory) phrase "5% per level to lvl 10 then 10% per level" belongs to the **Bronze set bonus** (resource production), not to item stats.
- **Verdict:** Gamelytic's 5/6/7.5% per level is CONFIRMED. Its gold sell price of 12,000 × level is CORRECTED to 15,000 × level. The first round's "maximum of 50%" is CORRECTED: 50% is the set-bonus cap; the item-stat cap was 75% in 2013 and higher tiers were added later.

**(e) Launch-era vs later stats.**
- The wiki states that "in the new combat system, use cheaper units to avoid losing more expensive units" ([wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes), 2014) [K].
- A [wiki: Current bugs](https://godfather5f.fandom.com/wiki/Current_bugs) page (2014) [K] records "many reports on the forums and ingame that the combat system is not working the way it is supposed to", with "no sources from Kabam".
- No 2011–2012 stat figure appears anywhere in the wiki or talk corpus:
  - GuideScroll's Thug 500/200;
  - Good-Fellas' Tommy Gunner 2,000/1,500/100/600;
  - GuideScroll's Professional 2,100 attack / 4,000 defence;
  - Armed Guard 200/150 or "2k/1.5k".
- The one checkable overlap: the 2011 cost list's Tommy Gunner "300 experience" equals the wiki's 300 exp, while its costs (12,600 cash, 80 influence, −240 upkeep) differ from the wiki's 8,500 cash, 40 influence and −190 upkeep.
- **Verdict:** UNVERIFIABLE launch balance. It differs from every later value.

#### Verdicts on each first-round claim (grouped by the first-round section)

**Preamble and section 1 (units and counters)**

| # | First-round claim | Verdict | Verified or corrected fact | Source |
|---|---|---|---|---|
| 0a | RockYou bought the game in 2015; shut down Feb 2019 (cited to "wiki FAQs") | CONFIRMED, source corrected | The statement is on the wiki **main page**, not the FAQs | [wiki: main page](https://godfather5f.fandom.com/wiki/The_Godfather_Five_Families_Wiki) |
| 0b | Launch-era stats differ by up to an order of magnitude from wiki stats | UNVERIFIABLE | Launch figures exist only in unreachable 2011–12 guides. A combat rework is evidenced (see (e) above) | [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes); [wiki: Current bugs](https://godfather5f.fandom.com/wiki/Current_bugs) |
| 1 | 10 original offensive troops (Thug, Courier, Arsonist, Bruiser, Demolitionist, Delivery Truck, Hitman, Tommy Gunner, Enforcer, Professional) + 4 defensive (Barbed Wire, Booby Traps, Guard Dog, Armed Guard) | CONFIRMED (consistent) | Hideout unlocks L1–L9 cover exactly these ten offensive units before the Elite/Femme units. "When the game was first released, Professional used to be the best troop." The four basic defensive units form one boxing class (15.4× cap) | [wiki: Hideout](https://godfather5f.fandom.com/wiki/Hideout); [wiki: Professional](https://godfather5f.fandom.com/wiki/Professional); [wiki: Boxing Arena](https://godfather5f.fandom.com/wiki/Boxing_Arena) |
| 2 | Influence per unit (2011): Thug 10, Courier 10, Arsonist 10, Bruiser 20, Demolitionist 30, Truck 40, Hitman 60, TG 80, Enforcer 50, Pro 100 | CONFLICT (era) | Later: Thug 10, Courier 10, Arsonist 10, Demolitionist 20, Bruiser 20, Hitman 30, Enforcer 30, TG 40, Pro 40, Truck 15. The four values that match the 2011 list are Thug, Courier, Arsonist and Bruiser. The 2011 list itself is unverifiable | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 3 | Defensive units cannot attack any tile | CONSISTENT, exact quote not re-found | The Wall trains defensive units "that will defend your Estate". Defensive pages list only defensive roles. The dump has no Category pages, so the first round's Category-page sentence could not be re-read | [wiki: Wall](https://godfather5f.fandom.com/wiki/Wall); [wiki: Bodyguard](https://godfather5f.fandom.com/wiki/Bodyguard) |
| 4 | Role types: Damage = Thug, Demolitionist, Enforcer, Professional; Health = Arsonist, Bruiser | CONFIRMED | GF5FCalc class tags: Thug, Demolitionist, Enforcer, Professional, Assassin = damage; Arsonist, Bruiser, Tommy Gunner, Butcher, Black Widow = health; Hitman, Sniper = balance | [GF5FCalc rpcalc](https://www.gf5fcalc.com/rpcalc) |
| 5 | Armed Guards and Booby Traps are "defensive damage units" | CONFIRMED (as anti-Damage) | Booby Traps +50% vs Demolitionist, Enforcer, Professional, Assassin; Armed Guard +50% vs Demolitionist, Enforcer, Assassin, Professional, Black Widow. Barbed Wire and Guard Dog instead counter Health troops | [wiki: Booby Traps](https://godfather5f.fandom.com/wiki/Booby_Traps); [wiki: Armed Guard](https://godfather5f.fandom.com/wiki/Armed_Guard) |
| 6 | Hitman = first Balance troop, Advanced tier; Enforcer = third Damage troop, Advanced; TG and Pro = Expert | CONFIRMED | Same on the pages and in GF5FCalc tier tags (advancedtroop, experttroop) | [wiki: Hitman](https://godfather5f.fandom.com/wiki/Hitman); [wiki: Enforcer](https://godfather5f.fandom.com/wiki/Enforcer); [GF5FCalc rpcalc](https://www.gf5fcalc.com/rpcalc) |
| 7 | Professional was the best troop at release | CONFIRMED | Quoted on the page | [wiki: Professional](https://godfather5f.fandom.com/wiki/Professional) |
| 8 | Ranking "pro > tommy > enfor > hitman > … > thug" (2012 guide) | UNVERIFIABLE (source down); consistent | Later power per unit: Pro 0.5 > TG 0.4 > Enforcer 0.15 > Hitman 0.09 > … > Thug 0.05 | [GF5FCalc rpcalc](https://www.gf5fcalc.com/rpcalc) |
| 9 | Thug 111/22/300/300, $50/h | CONFIRMED | Cost $750, 281 food, 563 steel, 281 cement; 10 influence | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 10 | Courier 100/1, load and speed unknown | COMPLETED | Load 2,000, speed 325, $20/h; cost 500/188/188/375; 10 influence | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 11 | Arsonist 224/11, $60/h | CONFIRMED | Load 300, speed 350 | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 12 | Bruiser 562/28, $60/h (2012) | CONFIRMED stats; upkeep CORRECTED for later era | $100/h; load 300, speed 575 | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 13 | Demolitionist 257/51/300/450, $90/h (2012) | CONFIRMED stats; upkeep CORRECTED | $75/h | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 14 | Hitman conflict | RESOLVED: 700/75/150/650, $100/h | See (a) | as above |
| 15 | Enforcer 1,177/235, $240/h (2012) | CONFIRMED stats; upkeep CORRECTED | $140/h; load 150, speed 825 | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 16 | Tommy Gunner 2,836/142/150/1,000, $190/h | CONFIRMED | Cost 8,500/6,375/3,188/3,188 | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops); [wiki: Tommy Gunner](https://godfather5f.fandom.com/wiki/Tommy_Gunner) |
| 17 | Professional 3,779/754 | CONFIRMED | Load 150, speed 950, $250/h | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 18 | Delivery Truck stats not found | COMPLETED | 800/2, load 50,000, speed 625, $100/h; cost 3,800/1,425/1,425/2,850; 15 influence | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops); [wiki: Delivery Truck](https://godfather5f.fandom.com/wiki/Delivery_Truck) |
| 19 | Barbed Wire 40/100, power 1 per 50, bonus vs Health troops | CONFIRMED | +50% vs Arsonist, Bruiser, TG, Butcher (all Health-class) | [wiki: Barbed Wire](https://godfather5f.fandom.com/wiki/Barbed_Wire) |
| 20 | Booby Traps 65/160, "deter car based units" | CONFIRMED | "Car" = Damage-class units, which the Garage trains | [wiki: Booby Traps](https://godfather5f.fandom.com/wiki/Booby_Traps); [wiki: Garage](https://godfather5f.fandom.com/wiki/Garage) |
| 21 | Guard Dog 92/230, speed 575 | CONFIRMED | Counters Butcher, TG, Arsonist, Bruiser | [wiki: Guard Dog](https://godfather5f.fandom.com/wiki/Guard_Dog) |
| 22 | Armed Guard 139/350 | CONFIRMED | – | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 23 | Assassin 12,980/2,600, 3 power per 2, load 150, speed 1,000 | CONFIRMED | – | [wiki: Assassin](https://godfather5f.fandom.com/wiki/Assassin) |
| 24 | Mister Haul 65,000/6,500/150/1,200 | CONFIRMED | The page's 95,000 cement is a typo for 9,500 | [wiki: Mister Haul](https://godfather5f.fandom.com/wiki/Mister_Haul) |
| 25 | Goon = level-0 Thug stats; slowest with Thugs | CONFIRMED | Obtained only under Olive Branch protection with fewer than 10 attack units | [wiki: Goon](https://godfather5f.fandom.com/wiki/Goon) |
| 26 | Enforcer better than Hitmen, "lower than TG" only for health | CONFIRMED | 1,177/235 vs TG 2,836/142 | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 27 | Launch-era: TG 2,000/1,500/100/600; Guard Dog and Armed Guard 2k/1.5k; Armed Guard 200/150; Pro 2,100/4,000; Thug 500 def/200 atk; unlabeled 500/175/30/300 | Blog figure CONFIRMED (re-fetched); GuideScroll figures UNVERIFIABLE; all CONFLICT with later tables | **Blog (30 Dec 2011 [K]):** "Guard Dog and Armed Guard both have 2k health and 1.5k attack". The same blog gives two more launch values: Hitman "1.5k Attack" (wall-breaking example) and Tommy Gunner "1200 attack base" (1 Jan 2012). **Later tables:** Guard Dog 92 health / 230 attack; Armed Guard 139 / 350; Hitman attack 75; TG attack 142. The GuideScroll figures are not in the wiki or talk corpus. The blog's TG figure also differs from the GuideScroll TG figure, so even the launch-era sources disagree | [godfatherff blog: Advance Tips (30 Dec 2011)](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html); [godfatherff blog: Game Basic Tips (1 Jan 2012)](http://godfatherff.blogspot.com/) |
| 28 | Bruiser +50% vs Demolitionists and Arsonists; Arsonist weak vs Demolitionists and Bruisers | CONFIRMED | – | [wiki: Bruiser](https://godfather5f.fandom.com/wiki/Bruiser); [wiki: Demolitionist](https://godfather5f.fandom.com/wiki/Demolitionist) |
| 29 | Courier "weaker against arsonists" | CONFIRMED | – | [wiki: Courier](https://godfather5f.fandom.com/wiki/Courier) |
| 30 | Enforcer strong vs Bruisers and Hitmen | CONFIRMED (+50%) | – | [wiki: Enforcer](https://godfather5f.fandom.com/wiki/Enforcer) |
| 31 | Demolitionist good "against car-based units" (Quick Guide flavour) | CORRECTED (later counter list) | The later counter list gives Demolitionist +50% vs Thugs and Arsonists only (both foot units) | [wiki: Demolitionist](https://godfather5f.fandom.com/wiki/Demolitionist) |
| 32 | Launch blog: TG boost vs Professional and Enforcer; Hitman boost vs Arsonist | Blog CONFIRMED (re-fetched, 1 Jan 2012 [K]); CONFLICT (era) with the later wiki | **Blog:** "Tommy Gunner gets a Attack Boost Vs Professionals (not counting in your research & armor) making Tommy Gunner attack 1200 to 2400 vs Professionals & Enforcers, 1200 attack base vs Hitmen". That is a **×2** counter, against +50% later. The blog also says "Hitmen get a Attack Boost vs Arsonist", "Hitmen are weak to Bruisers", and the TG's "only weakness being Demolitionist" ([godfatherff blog](http://godfatherff.blogspot.com/)). Later: TG +50% vs Hitman and Enforcer; Hitman +50% vs Bruiser and Demolitionist; Professional +50% vs TG and Enforcer | [wiki: Tommy Gunner](https://godfather5f.fandom.com/wiki/Tommy_Gunner); [wiki: Hitman](https://godfather5f.fandom.com/wiki/Hitman) |
| 33 | G-Man +50% vs all Pulitori except Trigger Man and Foreman | CONFIRMED | Same rule for Crooked Cop, DRC, Gumshoe, Bookie, Captain | [wiki: G-Man](https://godfather5f.fandom.com/wiki/G-Man) |
| 34 | Car Bomber +200% vs Albern, non-trainable, "highest damage, lowest health in category" | +200% CONFIRMED; flavour text CORRECTED | Its numbers (95,000 HP / 7,750 atk) are the **highest health and lowest attack** of the three Specialists (Romeo 90,000/9,250; Man-Eater 92,500/8,000). Specialists also hit their target first | [wiki: The Car Bomber](https://godfather5f.fandom.com/wiki/The_Car_Bomber); [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 35 | DRC gets health with Gumshoe and damage with G-Man | CONFIRMED | Gumshoe gives +50% health and G-Man +50% attack to DRC, Bookie and Crooked Cop | [wiki: P.I. Gumshoe](https://godfather5f.fandom.com/wiki/P.I._Gumshoe); [wiki: G-Man](https://godfather5f.fandom.com/wiki/G-Man) |
| 36 | Johnny Law = Captain, G-Man, DRC, Gumshoe; "no longer dominant" | Names CONFIRMED and COMPLETED; the quote was not found in the dump | Full line: Crooked Cop, DRC, P.I. Gumshoe, G-Man, Highbinder, Bookie, Captain, Hardliner (+ defensive Moneyman). "DRC = Dirty Rotten Cop" confirmed | [wiki: DRC](https://godfather5f.fandom.com/wiki/DRC); [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 37 | Pulitori include Bartender, Trigger Man, Foreman; Bartender best health, 2nd-lowest Pulitori damage | CONFIRMED | Bartender 36,500 HP is the highest Pulitori health; attack 1,800 is second-lowest after Smuggler's 1,755. It beats 5 of the 8 Johnny Law troops on health | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 38 | Super-Troops: Il Cugino, La Cugina, Albern, "very high attack and health" | CONFIRMED; base stats still not found | – | [wiki: Super-Troops](https://godfather5f.fandom.com/wiki/Super-Troops) |

**Section 2 (training and upkeep)**

| # | First-round claim | Verdict | Verified or corrected fact | Source |
|---|---|---|---|---|
| 39 | Offensive units trained in Hideouts; defensive at Wall and Guard Post | CONFIRMED and EXTENDED | Wall: "Here you can train Defensive Units". Guard Post cuts their training time. Troops can also be **crafted** from lower troops at the Doria Airport Hangar (attack) or the Tower (defence) | [wiki: Wall](https://godfather5f.fandom.com/wiki/Wall); [wiki: Guard Post](https://godfather5f.fandom.com/wiki/Guard_Post); [wiki: Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport) |
| 40 | Influence works like a population cap | CORRECTED | Influence "governs the number of troops you can train at one time". Example: "if you have 36650 influence, you can train 3665 thugs at once". It is a per-batch training limit | [wiki: Influence](https://godfather5f.fandom.com/wiki/Influence); [wiki: Apartments](https://godfather5f.fandom.com/wiki/Apartments) |
| 41 | Influence raised by Apartments; Apartments +2,000 march size at L14 | CONFIRMED | Influence per Apartment level: 50 … 8,850 (L14). March size +100 (L9) … +2,000 (L14) | [wiki: Apartments](https://godfather5f.fandom.com/wiki/Apartments) |
| 42 | Every offensive unit pays cash upkeep per hour | CONFIRMED | Warehouse L10 "Protect 10% of your cash from hourly upkeep costs", L11 25% | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops); [wiki: Warehouse](https://godfather5f.fandom.com/wiki/Warehouse) |
| 43 | Upkeep > production → cash 0 (GuideScroll FAQ); boost computed after upkeep (BBGsite) | UNVERIFIABLE | Not re-fetchable; no wiki statement | – |
| 44 | TG cost 2011: 12,600 cash, 3,500 cement, 6,500 steel, 3,500 food, 80 influence, 300 exp, −240 | PARTLY CONFIRMED (exp) / CONFLICT (era) | Later: $8,500, 6,375 food, 3,188 steel, 3,188 cement, 40 influence, $190/h, 300 exp | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 45 | 2012 upkeep list | See (b) | Thug and Arsonist match; others differ | as above |
| 46 | Upkeep efficiency: Enforcer best attack per upkeep (0.16); Pro best defence (0.09) | UNVERIFIABLE (2012); CONTRADICTED by later stats | Later upkeep per attack point: Professional 0.33 < Enforcer 0.60 < Hitman 1.33. Upkeep per health point: Pro 0.066 ≈ TG 0.067 | computed from [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 47 | Defensive units have zero upkeep | CONFIRMED (Mastermind excepted) | The blog (re-fetched): "Zero upkeep. There is no currently known limit to the amount". It also confirms the first round's "Professionals or Hitmen … will cost you a upkeep of 1-2mil per hour" for a wall-breaking force of about 2k Pros or 3k Hitmen. That is about $330–1,000 per unit per hour [K], against the later Hitman $100/h | [wiki: Barbed Wire](https://godfather5f.fandom.com/wiki/Barbed_Wire); [godfatherff blog: Advance Tips (30 Dec 2011)](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html) |
| 48 | Moneyman +$8,000 upkeep exemption per unit in its hood | CONFIRMED and EXTENDED | Moneymen sent to a friend's hood give the exemption to **that** hood. At Doria Airport they do nothing (no cash there) | [wiki: The Moneyman](https://godfather5f.fandom.com/wiki/The_Moneyman) |
| 49 | TG, Pro and Enforcer training cut by Garage and Proficiency (BBGsite) | PARTLY CORRECTED | Garage/Proficiency: −2.5% per level for Damage and Shock units (Enforcer, Pro), −1.25% for Balanced/Support. The TG is a **Health** unit, cut by Workshop/Corruption | [wiki: Garage](https://godfather5f.fandom.com/wiki/Garage); [wiki: Workshop](https://godfather5f.fandom.com/wiki/Workshop); [wiki: Corruption](https://godfather5f.fandom.com/wiki/Corruption) |
| 50 | Proficiency −2.5% Damage / −1.25% Balanced; Muscle +5% attack; Medicine +5% health; max level 40 | CONFIRMED (2017) with era note | Research max was 20, then "lvl 22 research and lvl 11 buildings now" (Oct 2012, talk page) [K]. Logistics went "only to level 22" per the 2015 Quick Guide | [wiki: Research](https://godfather5f.fandom.com/wiki/Research); [Talk:Research (talk page)](https://godfather5f.fandom.com/wiki/Talk%3AResearch/%40comment-67.213.42.222-20120313231143/%40comment-184.39.173.48-20121025014405); [wiki: Quick Guide: Units](https://godfather5f.fandom.com/wiki/Quick_Guide%3A_Units) |
| 51 | Wall unlocks at L1; Guard Post at estate L8 | CONFIRMED | – | [wiki: Estates](https://godfather5f.fandom.com/wiki/Estates) |
| 52 | Guard Post 5%/level vs 25% at L4 | RESOLVED: 5%/level | See (c) | as above |
| 53 | Guard Dog needs Logistics 12, Guard Post 6, Wall 6; costs $3,800 | Requirements CONFIRMED; cost CONFLICT | The page gives $3,800/1,425/1,425/2,850; the Troops table gives $8,000 cash / 6,000 food / 4,000 steel / 1,000 cement | [wiki: Guard Dog](https://godfather5f.fandom.com/wiki/Guard_Dog); [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 54 | Johnny Law ("The Johnies") need Muscle and Medicine 16 | CONFIRMED | Also Garage, Hideout and Workshop 10, 17,500 influence and 1 Kickback each | [wiki: The Johnies](https://godfather5f.fandom.com/wiki/The_Johnies) |
| 55 | Doctor needs Muscle 12 and Medicine 12 "at Park Avenue" (research is per hood) | CONFIRMED | – | [wiki: Doctor](https://godfather5f.fandom.com/wiki/Doctor) |
| 56 | DRC: Brooklyn only, needs a Kickback, high upkeep | CONFIRMED | $600/h | [wiki: DRC](https://godfather5f.fandom.com/wiki/DRC) |
| 57 | Bartender needs 1 Favor | CONFIRMED | Every Pulitori unit needs 1 Favor | [wiki: Bartender](https://godfather5f.fandom.com/wiki/Bartender) |
| 58 | Hitmen "made at Doria Airport" | CORRECTED | Hitmen train in any Hideout ≥ L6 (needs Proficiency 7, Corruption 7, Garage 5, Workshop 5). The Doria Airport Hangar L3 can *also* craft them from 2 Thugs + 1 Demolitionist + 1 Bruiser. The Hangar (levels 1–20) crafts nearly every attack troop | [wiki: Hitman](https://godfather5f.fandom.com/wiki/Hitman); [wiki: Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport) |
| 59 | Albern needs Keys to the Albern (5 daily tokens) + Garage 10 in the First Neighborhood | CONFIRMED | – | [wiki: The Albern](https://godfather5f.fandom.com/wiki/The_Albern) |
| 60 | DRCs are needed for Mister Haul and Death Squad | CONFIRMED | Haul = 8 Thugs + 1 Undertaker + 1 DRC. Death Squad = 8 Thugs + 1 each Crooked Cop, DRC, Gumshoe, G-Man, Highbinder | [wiki: Mister Haul](https://godfather5f.fandom.com/wiki/Mister_Haul); [wiki: Death Squad](https://godfather5f.fandom.com/wiki/Death_Squad) |
| 61 | Enforcer craft = 3 Thugs + 3 Demolitionists + 1 Bruiser at Hangar L4 | CONFIRMED | – | [wiki: Enforcer](https://godfather5f.fandom.com/wiki/Enforcer) |
| 62 | Boxing: Marnie = attack troops, St. Marco = health; sacrifice per point Hitman 75, Pro 10, TG 10, Demolitionist 500; max Hitman 435/4,060, Pro 1,960/9,825, TG 596/11,911 | CONFIRMED (wiki and GF5FCalc agree) | Also Duke Palace (Balance/Support), Rosales Arena (Operative/debuff), Bolser's Arena (Defence) | [wiki: Boxing Arena](https://godfather5f.fandom.com/wiki/Boxing_Arena); [GF5FCalc sacchart](https://www.gf5fcalc.com/sacchart) |
| 63 | 2013 blog caps: Hitman 225/2,100; Pro 1,508/7,558 | UNVERIFIABLE; arithmetically consistent | These are exactly 3× (Hitman) and 2× (Pro) base stats. That suggests a lower Kabam-era cap, later raised to 5.8× and 2.6× | (inference from base stats) |
| 64 | No training-time formula known | CONFIRMED | The wiki gives only Short/Medium/Long labels; no numeric times anywhere in the dump | e.g. [wiki: Sniper](https://godfather5f.fandom.com/wiki/Sniper) |

**Section 3 (leaders, gear, Council)**

| # | First-round claim | Verdict | Verified or corrected fact | Source |
|---|---|---|---|---|
| 65 | No capo/lieutenant hero leads marches; leader layer = advisors, Super-Troops, Armory | CONFIRMED, with one CORRECTION | "Made Men" do exist, as a late **troop class** (Bootlegger, Gravedigger; GF5FCalc also lists "lupara" and the defensive "addiopizzo"). They need a "Promotion" token, "take damage last in battle" and are not heroes | [wiki: The Bootlegger](https://godfather5f.fandom.com/wiki/The_Bootlegger); [GF5FCalc rpcalc](https://www.gf5fcalc.com/rpcalc) |
| 66 | Council Room: 9 seats (War, Defense, Trade, Sabotage, Respect, Assault, Tactics, Barricade, Law); seats once cost 25 diamonds except War | CONFIRMED | GF5FCalc lists a 10th group, "Senator" advisors | [wiki: Council Room](https://godfather5f.fandom.com/wiki/Council_Room); [GF5FCalc advisors](https://www.gf5fcalc.com/advisors) |
| 67 | Advisors drop from L6+ gangs and any Murder Inc (no Tactics; MI4 can give Tactics); promoted to 5 bonuses, upgraded for % | CONFIRMED | Value at level n = base × n(n+1)/2 (GF5FCalc) | [wiki: Council Room](https://godfather5f.fandom.com/wiki/Council_Room); [GF5FCalc advisors](https://www.gf5fcalc.com/advisors) |
| 68 | Eileen Hu: all five slots March Size | CONFLICT | Wiki: March Size I, II, II, IV, V. GF5FCalc: March Size I–IV + **March Speed V** | [wiki: Eileen Hu](https://godfather5f.fandom.com/wiki/Eileen_Hu); [GF5FCalc advisors](https://www.gf5fcalc.com/advisors) |
| 69 | Sean Lorenzetti: March Size II, III, V, March Speed V, resource production | CONFIRMED | Resource Production V base 3% | [GF5FCalc advisors](https://www.gf5fcalc.com/advisors) |
| 70 | Respect advisors Sloane Dietrich, Giada Valenti; Lisa Aquino page | CONFIRMED | Full list in section 3 | [GF5FCalc advisors](https://www.gf5fcalc.com/advisors) |
| 71 | Super-Troops: shorter cooldown if they survive; kill respect depends on their stats; Kabam quote | CONFIRMED | An Albern that survives while defending has 0 cooldown | [wiki: Super-Troops](https://godfather5f.fandom.com/wiki/Super-Troops) |
| 72 | La Cugina's Suite is in FN West Expansion; its Bench cuts cooldown 1%/level | CONFIRMED | "Bench - reduces cooldown by 1% per level" | [wiki: First Neighborhood West Expansion](https://godfather5f.fandom.com/wiki/First_Neighborhood_West_Expansion) |
| 73 | Attire slots; max attire level = Suite / Sky Lounge level | CONFIRMED | Il Cugino's slots: Hat, Pants, Ring, Shirt, Shoes, Watch, Weapon | [wiki: Attire](https://godfather5f.fandom.com/wiki/Attire) |
| 74 | Albern can defend; Hood Ornament raises march size | CONFIRMED | – | [wiki: The Albern](https://godfather5f.fandom.com/wiki/The_Albern); [wiki: Car Parts](https://godfather5f.fandom.com/wiki/Car_Parts) |
| 75 | Armory: Bronze/Silver/Gold over 10 levels; 4 slots (Melee, Ranged, Clothing, Vehicle); max item level = Armory level | CONFIRMED [K] and EXTENDED | Later levels 11, 11X, 12, 13 and Don's / Syndicate tiers | [wiki: Armory](https://godfather5f.fandom.com/wiki/Armory); [wiki: FAQs](https://godfather5f.fandom.com/wiki/FAQs) |
| 76 | Gear % values (Gamelytic vs wiki vs Lootable Items) | RESOLVED | See (d) | as above |
| 77 | Gear stripped from rivals adds damage/defence | CONFIRMED | Re-fetched: "unlocked and/or stripped off of rivals" | [Gamezebo review, 21 Nov 2011](https://www.gamezebo.com/reviews/the-godfather-five-families-review/) |
| 78 | ISB bosses on floors 5, 8, 10 (Strauss, Jackie "Legs" Diamond, Albert Anastasia) | CONFIRMED | Jackie 429,885 HP / 85,977 atk; Albert 526,500 / 105,300 | [wiki: Imperial States Building](https://godfather5f.fandom.com/wiki/Imperial_States_Building) |
| 79 | Consigliere tutorial figure; player is a single person (Adweek) | CONFIRMED (both re-checked) | Consigliere: "Your Consigliere, or advisor, is always there to help you with a recommended Job … He will inform you of when a new Job is available". Adweek (re-fetched): "Players control a single person within one of the five mafia families". **Conflict:** Adweek's pre-launch line "Each family is meant to have its own benefits and strengths" vs the live wiki: "no specific bonuses for picking any certain family". Family *ranking* by territory gives up to +4% resource production | [wiki: Getting Started](https://godfather5f.fandom.com/wiki/Getting_Started) (2015); [Adweek, 25 Aug 2011](https://www.adweek.com/performance-marketing/kabam-announces-the-godfather-five-families-for-facebook-under-paramount-pictures/); [wiki: Family](https://godfather5f.fandom.com/wiki/Family) (2016) |

**Section 4 (actions and combat)**

| # | First-round claim | Verdict | Verified or corrected fact | Source |
|---|---|---|---|---|
| 80 | Attack players, gangs, cityscapes, landmarks; any attack troop; march size limits | CONFIRMED | – | [wiki: Attack](https://godfather5f.fandom.com/wiki/Attack) |
| 81 | PvP gives "pvp respect" and resources | CONFIRMED | – | [wiki: Attack](https://godfather5f.fandom.com/wiki/Attack) |
| 82 | Reinforce own hoods / crew via Guest House; crews ≤ 50; one crew at a time | CONFIRMED | Guest House level N holds N crew members' troops; they defend only | [wiki: Guest House](https://godfather5f.fandom.com/wiki/Guest_House); [wiki: Crew FAQ](https://godfather5f.fandom.com/wiki/Crew_FAQ) |
| 83 | Couriers used as scouts | CONFIRMED | Freight Trains, thanks to their speed, are also "commonly utilized as scout units" | [wiki: Courier](https://godfather5f.fandom.com/wiki/Courier); [wiki: Freight Train](https://godfather5f.fandom.com/wiki/Freight_Train) |
| 84 | La Cugina alone → spy report; Albern reports spies | CONFIRMED | – | [wiki: La Cugina](https://godfather5f.fandom.com/wiki/La_Cugina); [wiki: The Albern](https://godfather5f.fandom.com/wiki/The_Albern) |
| 85 | Front Gate: unlocks estate L5, reveals size and unit types; high level reveals attacker coordinates | First part CONFIRMED; coordinates CONFIRMED for the Kabam era (blog re-fetched); CONFLICT with the later wiki list | Blog (1 Jan 2012): "lv9 Gate will tell you the estate coords of the person that attacked your estate so you can give those coords to your crew". The wiki's level list (L1–L11) never mentions coordinates; its L9 is "what the attackers' boss is capable of". L10 and L11 add +25% / +50% to attacker march time | [wiki: Front Gate](https://godfather5f.fandom.com/wiki/Front_Gate) |
| 86 | Combat automatic; "mostly a matter of intelligence" | CONFIRMED (preview re-fetched) | Preview: "will use the automatic combat found in past Kabam games as opposed to the newer, more involved combat from Edgeworld". Results arrive as inbox battle reports | [Gamezebo preview, 25 Aug 2011](https://www.gamezebo.com/upcoming/the-godfather-five-families-preview/); [wiki: Battle Reports](https://godfather5f.fandom.com/wiki/Battle_Reports); [Gamezebo review](https://www.gamezebo.com/reviews/the-godfather-five-families-review/) |
| 86a | A reviewer called the battle "practically non-existent" (DevilsMMO) | CONFIRMED (re-fetched) | Full context: "the waiting really is endless, the maps fairly static, the cities all the same, the battle practically non-existent". The review also says PvP battles "boil down to sitting and waiting to hear the results". It is dated 26 Mar 2012 but says the game is "still in beta" | [DevilsMMO review (Mat Growcott)](https://www.devilsmmo.com/review/godfather-five-families-review) |
| 86b | Real-time pitch: "synchronous gameplay where millions of players can play and combat each other in real time" (attributed to 2011 coverage such as Adweek) | CORRECTED (attribution) / quote UNVERIFIABLE | The re-fetched Adweek article does not contain the quote. It says the opposite about fights: "Combat in the game is asynchronous". Adweek also says combat has "a rock-paper-scissors balancing dynamic where certain families have advantages over others, much as certain unit types have advantages over others". The family half did not survive to the live game (see #79) | [Adweek, 25 Aug 2011](https://www.adweek.com/performance-marketing/kabam-announces-the-godfather-five-families-for-facebook-under-paramount-pictures/) |
| 87 | Fan PvP calculators existed (V1.17, Mad Dog Crew, Gamelytic) | Existence CONFIRMED; Gamelytic page CONFIRMED; V1.17 and Mad Dog Crew now UNVERIFIABLE | **Gamelytic** page (re-fetched; posted 19 Jan 2012 [K]): inputs and the "not accurate because the calculator does not currently take into account of enemy player bonuses" quote are verbatim. The calculator is an embedded OneDrive Excel sheet that Microsoft now blocks. **V1.17** host returns HTTP 530. The **Mad Dog Crew** page redirects to a Google sign-in. **Wiki corpus:** a 2012 player built a private "pvp & pve calculator" (talk page, 11 May 2012); straccithugs.tk was advertised as "the one and only PvP / PvE Calculator" (talk page, 20 Jun 2012). The wiki main page lists GF5F Calculator ("Respect, Jail, Sacrafice, and Council Room calculators, as well as coord locators (PvE + PvP)"). GF5FCalc's to-do list still had "Create theoretical PvP calc" planned, so even late fan tooling never published a battle formula | [Gamelytic Units Battle Calculator](https://gamelytic.com/gamelytics-godfather-five-family-units-battle-calculator/); [Talk:Gangs & Cityscapes (talk page, 2012-05-11)](https://godfather5f.fandom.com/wiki/Talk%3AGangs_%26_Cityscapes/%40comment-82.75.239.131-20120511183042); [Talk:Gangs & Cityscapes (talk page, 2012-06-20)](https://godfather5f.fandom.com/wiki/Talk%3AGangs_%26_Cityscapes/%40comment-80.143.5.110-20120620131542); [wiki: main page](https://godfather5f.fandom.com/wiki/The_Godfather_Five_Families_Wiki); [GF5FCalc todo](https://www.gf5fcalc.com/todo) |
| 88 | Offensive death order "thug through Professional to delivery truck"; on defence "first to die is your Defensive Units" | Defence order CONFIRMED (blog re-fetched, 1 Jan 2012 [K]); offence order PARTLY CONFIRMED / UNVERIFIABLE | Blog: "First to die is your Defensive Units. Then Your Offensive Units step in to Defend your estate and then your last line of defense is your wall". GuideScroll's offensive list could not be re-read. Wiki: "First you lose combat units, then transport". Couriers and Trucks "will not take hit before all offensive troops die". Freight Train is "the last troop that takes damage". Made Men, Jazz Man and the Bosses die last; Leather Head "dies before any other troops". The cheap-first order and defensive-first claim are not stated on the wiki | [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes); [wiki: Freight Train](https://godfather5f.fandom.com/wiki/Freight_Train); [wiki: Leather Head](https://godfather5f.fandom.com/wiki/Leather_Head) |
| 89 | "Three Thugs kill one" example (500 def / 200 atk) | UNVERIFIABLE (launch era) | – | – |
| 90 | "Promos" no-loss chart: L1 gang with 20 Arsonists / 100 Bruisers / 40 Hitmen / 10 TG / 1 Pro | UNVERIFIABLE; differs from the 2014 wiki table | Wiki: an L1 gang (5 Thugs) is cleared loss-free by 5 Arsonists at Medicine/Muscle 11 with Gold 2 armory | [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) |
| 91 | Randomness exists even in "always win" setups | CONFIRMED (talk page) | "You will always have a loss past 7" (gang level) | [Talk:Gangs & Cityscapes (talk page, May 2012)](https://godfather5f.fandom.com/wiki/Talk%3AGangs_%26_Cityscapes/%40comment-50.102.230.210-20120523162404/%40comment-109.128.240.79-20120525023458) |
| 92 | Respect from offensive troops lost when they die | CONFIRMED | Rule introduced 16 Nov 2011 [K] | [wiki: Respect](https://godfather5f.fandom.com/wiki/Respect) |
| 93 | Non-trainable troops never jailed unless a Bail Order is active; bail cost by respect value; cash or diamonds; Mansion +2% jailed share per level | CONFIRMED | Mansion L14–16 cut bail costs by 2/4/6% | [wiki: Mansion](https://godfather5f.fandom.com/wiki/Mansion); [wiki: Special Troops Bail Order](https://godfather5f.fandom.com/wiki/Special_Troops_Bail_Order) |
| 94 | Jail holds 2,000 | CONFIRMED [K], EXTENDED [R] | 2,000 + 250/Bureaucracy level + Safe Houses + Hideouts (formula in section 3) | [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes); [GF5FCalc jailcalc](https://www.gf5fcalc.com/jailcalc) |
| 95 | ~15–20% of lost troops jailed; jailed units "lost forever if you enter another battle" | First part CONFIRMED; second UNVERIFIABLE | 20% = Mansion L10. The Kabam FAQ only says that when the jail is full, the lowest-level jailed units are replaced by new ones | [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) |
| 96 | Gang loot: L1 ≈ $3,374, L10 ≈ $907,440; L6+ GV bond; weapons | CONFIRMED | $3,375 on the Gangs page vs $3,374 on the Cash page | [wiki: Cash](https://godfather5f.fandom.com/wiki/Cash); [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) |
| 97 | Load examples (Thug 300, Demolitionist 300, TG 150, Assassin 150, Haul 150) | CONFIRMED | – | [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) |
| 98 | Murder Inc L1–5; Bloody War 4–11 Jan 2017 [R]; respect 10 → 500,000; DRC garrisons; advisor drops | CONFIRMED | – | [wiki: Bloody War](https://godfather5f.fandom.com/wiki/Bloody_War); [wiki: Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc) |
| 99 | ISB: once per 10 h, 10 floors, Assassins/Black Widows early, Penthouse Mystery Box on floor 10 | CONFIRMED | – | [wiki: Imperial States Building](https://godfather5f.fandom.com/wiki/Imperial_States_Building) |
| 100 | ISB repeat attacks cost 5, 10, 15 … diamonds | UNVERIFIABLE (not in wiki) | – | – |
| 101 | Tournaments with respect multipliers | CONFIRMED | 2–4 days, ×2 to ×5, 2–7 tiers | [wiki: Tournaments](https://godfather5f.fandom.com/wiki/Tournaments) |

**Sections 5–6 (protection, losses, map)**

| # | First-round claim | Verdict | Verified or corrected fact | Source |
|---|---|---|---|---|
| 102 | Beginner protection lasts "a few days" | CONFIRMED (re-fetched) and made exact by a fan source | Gamezebo: "During the few days the game prevents you from being attacked by opponent players". The godfatherff blog (1 Jan 2012 [K]) gives the length: "Let timer wear off (The timer is one real life week from the day you started playing)". No wiki or talk page states a duration, and nothing shows whether RockYou changed it | [godfatherff blog](http://godfatherff.blogspot.com/); [Gamezebo review, 21 Nov 2011](https://www.gamezebo.com/reviews/the-godfather-five-families-review/) |
| 103 | Attacking player targets breaks protection; NPC attacks do not | CONFIRMED (blog re-fetched, 1 Jan 2012 [K]) | On cityscapes: "It may trigger a war and you may become a target and it will break your protection status if you attack ones under player control only". The wiki has no statement | [godfatherff blog](http://godfatherff.blogspot.com/) |
| 104 | Warehouse 200k cash + 100k per resource × level; Capacity +5%/level | CONFIRMED and EXTENDED | L10: 2M/1M + 10% of cash safe from upkeep; L11: 2.2M/1.1M + 25% | [wiki: Warehouse](https://godfather5f.fandom.com/wiki/Warehouse); [wiki: Capacity](https://godfather5f.fandom.com/wiki/Capacity) |
| 105 | Estate defence by stationed units, Wall, Guard Post | CONFIRMED and EXTENDED | The Wall has a health pool (50,000 at L1 → 10,000,000 at L10) | [wiki: Wall](https://godfather5f.fandom.com/wiki/Wall) |
| 106 | Hide/stash mechanic implied but unknown | RESOLVED for troops; resources are protected only by the Warehouse | Mansion → Protection tab → "hidden" protects troops at home; "defending" exposes them. Blog [K]: with Hidden "You will not lose any units while a player is attacking you. Keep in mind a player can still break your wall and take any resources your Warehouse is not protecting." Defensive and offensive units both count toward the home force. La Cugina's spy report shows "stashed resources", but no player-controlled stash action was found | [godfatherff blog](http://godfatherff.blogspot.com/); [wiki: Terms N Tips](https://godfather5f.fandom.com/wiki/Terms_N_Tips); [wiki: Combat FAQ](https://godfather5f.fandom.com/wiki/Combat_FAQ) |
| 107 | Walls can be "broken" | CONFIRMED as a combat health pool; Kabam-era breaking rules from the blog | "Freight Trains … will not break over your opponent's wall". Blog (30 Dec 2011): the attacking force's total attack must reach the wall's HP "in the same attack". "The wall gets full HP restore after each attack." A wall "can only be broken if the person you are attacking is hiding their units or have zero defensive units". Breaking it lets the attacker take whatever the Warehouse does not protect (details in section 3.3) | [godfatherff blog: Advance Tips](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html); [wiki: Freight Train](https://godfather5f.fandom.com/wiki/Freight_Train); [wiki: Wall](https://godfather5f.fandom.com/wiki/Wall) |
| 108 | No paid peace shield or truce mechanic | CORRECTED | The **Olive Branch** (12 h for 25 diamonds, 24 h for 40) protects all hoods but stops you attacking. There is still no mutual truce | [wiki: Olive Branch](https://godfather5f.fandom.com/wiki/Olive_Branch) |
| 109 | Estate buildings cannot be demolished | CONFIRMED and EXTENDED | **Neighbourhood** buildings can be: a Wrecking Ball "destroys any Neighborhood Buildings in your neighborhood". Wrecking Balls come from Lucky Chance or diamonds, and demolishing keeps the respect and exp already earned (blog, 2012 [K]) | [wiki: Estates](https://godfather5f.fandom.com/wiki/Estates); [wiki: Wrecking Ball](https://godfather5f.fandom.com/wiki/Wrecking_Ball) (2014); [godfatherff blog](http://godfatherff.blogspot.com/) |
| 110 | Map is a coordinate grid "x/y"; ISB at 375/450 (fan page) | Grid CONFIRMED; ISB coordinate UNVERIFIABLE | The map is 750 × 750 (0–749 on both axes); see section 5 | [GF5FCalc pvelocator](https://www.gf5fcalc.com/pvelocator) |
| 111 | New hoods founded with deeds/bonds; Reinforce moves troops | CONFIRMED (wiki and re-fetched blog) | A new hood is placed on a Slum using a deed. 100 bonds = a deed or expansion permit. Blog (2 Jul 2014 [K]): "So you have acquired a deed and placed it on the map". Troops move with [Reinforce], and "You can send resources and cash the same way, just select the [Send Supplies] button" | [godfatherfivefamilies1 blog](http://godfatherfivefamilies1.blogspot.com/); [wiki: Slum](https://godfather5f.fandom.com/wiki/Slum); [wiki: Bonds](https://godfather5f.fandom.com/wiki/Bonds) |
| 112 | Marches capped by march size and move at unit speed; Thug/Goon slowest at 300 | CONFIRMED | March time is "calculated based on the slowest unit sent" | [wiki: Speed](https://godfather5f.fandom.com/wiki/Speed) |
| 113 | No heat/wanted meter; police appear as the Johnny Law line, jail and the Law seat | CONFIRMED (full corpus) | Law-seat bonuses = jail buff/debuff, jail size, influence, march size | [GF5FCalc advisors](https://www.gf5fcalc.com/advisors) |
| 114 | Inference: map ≥ 450 per axis | CORRECTED | 750 × 750 | [GF5FCalc pvelocator](https://www.gf5fcalc.com/pvelocator) |
| 115 | Inference: march time set by the slowest unit | CONFIRMED as fact | – | [wiki: Speed](https://godfather5f.fandom.com/wiki/Speed) |
| 116 | Gap: no relocation item | CORRECTED | Super Move Bundle = 8 Chosen Relocation + 1 Witness Protection Bundle. A hood can move to a Slum "only if you have the required items" | [wiki: Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle); [wiki: Slum](https://godfather5f.fandom.com/wiki/Slum) |
| 117 | Doria Airport = Hitman production | CORRECTED | Crafting hangar for all attack troops; Il Cugino unlock. The Airport cannot attack or be attacked; march size capped at 10,000 | [wiki: Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport) |
| 118 | Greenwich Village update Jan 2012; setting 1930s NY; family choice | GV date UNVERIFIABLE; setting CONFIRMED and refined; family choice CONFIRMED and EXTENDED | **GV:** the AOL/Games.com article now returns 404. The wiki says only that GV is "the second neighborhood introduced in the game", gives no date, and lists three GV-exclusive Health troops. **Setting:** Adweek says "1935-era New York" and Paramount allowed setting the game "10 years before the events of the novel and … film trilogy". **Family choice:** chosen at start, with no family-specific bonus. Families are ranked by members' territory for up to +4% resource production. Crews are single-family, and each family has a chat channel. A later Store "family change" cost 395 diamonds, could not target the server's top family, and was free in post-merge bundles | [wiki: Greenwich Village](https://godfather5f.fandom.com/wiki/Greenwich_Village) (2016); [Adweek, 25 Aug 2011](https://www.adweek.com/performance-marketing/kabam-announces-the-godfather-five-families-for-facebook-under-paramount-pictures/); [wiki: Family](https://godfather5f.fandom.com/wiki/Family) (2016) [R] |

### Inferences
- **The two data sets are two balances.**
  - The 2011–2012 guide numbers (hundreds to thousands of attack for basic units) and the 2014–2019 wiki numbers (Thug 22 attack, Professional 754) cannot both describe one balance.
  - The wiki's mention of a "new combat system" and the 2014 "combat system bug" note show a Kabam-era combat rework.
  - The later table is internally consistent across three wiki pages and GF5FCalc's sacrifice arithmetic, so it should be the design reference.
- **Individual troop pages are error-prone.** They contain extra zeros, swapped resource columns and copied text. Where a troop page disagrees with the Troops table, the table plus GF5FCalc arithmetic is the safer value. Exceptions are flagged in section 2.

### Gaps
- Launch-era (2011–2012) unit stats, costs and upkeep cannot be checked. GuideScroll is down and the Wayback Machine refused both connections.
- No changelog dates the combat rework or the stat rescale.
- Sources now unreachable: the AOL/Games.com Greenwich Village article (404), PvP Calculator V1.17 (HTTP 530), the Mad Dog Crew Google Site (sign-in wall), and Gamelytic's embedded OneDrive workbook (blocked by Microsoft). Claims resting only on them stay UNVERIFIABLE.

---

## 2. What are the complete stat and cost tables for every unit?

### Takeaway
- **Roster.** Over 70 unit types in about 12 lines.
  - Original 8 combat troops plus 2 transports.
  - Elite (Sniper, Butcher) and Femme Fatale (Assassin, Black Widow).
  - Pulitori: 9 units, each needs a Favor.
  - Johnny Law: 8 units, each needs a Kickback.
  - Clean-Up Crew: 8 units, each needs an Appointment.
  - Made Men, plus the RockYou-era "Big Shots".
  - Non-trainable Special Attack, Band, Specialist and Outlaw troops.
  - 10+ defensive units and 3 Super-Troops.
- **What each unit has.**
  - Base stats: health, attack, load and speed.
  - Costs: cash, food, steel, cement, influence and a token for the later lines.
  - Hourly cash upkeep.
  - Respect and power per unit trained.
  - A class: Damage, Health, Balance, Damage-Support, Health-Support, Operative, Shock, Entrenching, Transport, Defence, Full-Support.
- **Counters.** Flat **+50% damage** against 2–5 named enemy troops. Specialists get **+200%** against one Super-Troop. Supports give +50% health or attack to named partners.
- **Gates.**
  - Research levels in the specific neighbourhood (Muscle/Medicine 12/16/20/21 for the later lines).
  - Hideout, Garage, Workshop and expansion-building levels.
  - Influence, which caps how many units go into one training batch.
  - A per-unit token.
- **Other ways to get or improve units.** Crafting from cheaper troops (Doria Airport Hangar for attack troops, Tower for defence), and sacrificing troops in five Boxing Arenas to raise a type's base stats permanently.
- **Gear and tables.** Armory gear adds army-wide percentages. Complete tables follow. Where the wiki table, individual troop pages and GF5FCalc disagree, all values are shown.

### Cited Findings

#### 2.1 Offensive troop master table
- **Main source:** [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) (last edit 1 Dec 2015, late Kabam / early RockYou).
- **"RP" and "PP"** are respect and power earned per unit trained, from [GF5FCalc rpcalc](https://www.gf5fcalc.com/rpcalc) [R, 2017].
  - The wiki table's "Respect" and "Power" columns are rounded versions of these, e.g. Thug 0 vs 0.1, Assassin power 2 vs 1.5.
  - Where the two differ, the table value is shown in brackets.
- **Class and tier tags** come from GF5FCalc's CSS class tags.
- All costs are per unit. Upkeep is cash per hour.

**Original, Elite and Femme Fatale troops** (no token needed)

| Unit | Tier / class | Health | Attack | Load | Speed | Cash | Food | Steel | Cement | Influence | Upkeep | RP | PP | Exp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thug | Basic / Damage | 111 | 22 | 300 | 300 | 750 | 281 | 563 | 281 | 10 | 50 | 0.1 [0] | 0.05 [0.06] | 13 |
| Arsonist | Basic / Health | 224 | 11 | 300 | 350 | 1,100 | 825 | 413 | 413 | 10 | 60 | 0.1 [0] | 0.06 | 19 |
| Demolitionist | Intermediate / Damage | 257 | 51 | 300 | 450 | 1,700 | 638 | 1,275 | 638 | 20 | 75 | 0.2 [0] | 0.07 | 30 |
| Bruiser | Intermediate / Health | 562 | 28 | 300 | 575 | 2,700 | 2,025 | 1,013 | 1,013 | 20 | 100 | 0.3 [0] | 0.08 | 30 |
| Hitman | Advanced / Balance | 700 | 75 | 150 | 650 | 3,800 | 1,900 | 1,900 | 1,900 | 30 | 100 | 0.5 [1] | 0.09 | 100 |
| Enforcer | Advanced / Damage | 1,177 | 235 | 150 | 825 | 5,700 | 2,138 | 4,250 | 2,138 | 30 | 140 | 1 | 0.15 | 200 |
| Tommy Gunner | Expert / Health | 2,836 | 142 | 150 | 1,000 | 8,500 | 6,375 | 3,188 | 3,188 | 40 | 190 | 2 | 0.4 | 300 |
| Professional | Expert / Damage | 3,779 | 754 | 150 | 950 | 13,000 | 4,875 | 9,750 | 4,875 | 40 | 250 | 4 | 0.5 | 420 |
| Sniper | Elite / Balance | 6,750 | 700 | 150 | 1,000 | 15,600 | 7,800 | 7,800 | 7,800 | 40 | 325 | 7 | 0.6 | – |
| Butcher | Elite / Health | 12,550 | 650 | 150 | 1,000 | 17,160 | 12,870 | 6,435 | 6,435 | 35 | 480 | 11 | 1 | – |
| Assassin | Femme Fatale / Damage | 12,980 | 2,600 | 150 | 1,000 | 18,876 | 7,079 | 14,157 | 7,079 | 35 | 550 | 16 | 1.5 [2] | – |
| Black Widow | Femme Fatale / Health | 26,000 | 1,298 | 150 | 1,000 | 18,876 | 14,157 | 7,079 | 7,079 | 35 | 550 | 16 | 1.25 [2] | – |

- **Cost pattern.** Health troops pay most in food, Damage troops in steel and Balance troops evenly. See the Smuggler, Undertaker and Hitman rows.
- **Sniper, Butcher, Assassin and Black Widow** "once needed Contracts" (an earlier token). Pages: [wiki: Sniper](https://godfather5f.fandom.com/wiki/Sniper), [wiki: Butcher](https://godfather5f.fandom.com/wiki/Butcher), [wiki: Assassin](https://godfather5f.fandom.com/wiki/Assassin), [wiki: Black Widow](https://godfather5f.fandom.com/wiki/Black_Widow).

**Pulitori** — 1 Favor each; load 150; speed 1,000; influence 35; trainable only in their home neighbourhood ([wiki: Troops](https://godfather5f.fandom.com/wiki/Troops); [wiki: Favors](https://godfather5f.fandom.com/wiki/Favors))

| Unit | Home hood | Class | Health | Attack | Cash | Food | Steel | Cement | Upkeep | RP | PP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Smuggler | Greenwich Village | Health | 35,100 | 1,755 | 20,764 | 15,573 | 17,786 (probably 7,786) | 7,786 | 600 | 32 | 4 |
| Undertaker | Brooklyn | Damage | 17,550 | 3,510 | 20,764 | 7,786 | 15,573 | 7,786 | 600 | 32 | 4 |
| Doctor | Park Avenue | Health-Support | 25,350 | 2,430 | 20,764 | 20,764 | 7,786 | 7,786 | 600 | 32 | 4 |
| Loan Shark | Atlantic City | Damage-Support | 25,350 | 2,430 | 20,764 | 20,764 | 7,786 | 7,786 | 600 | 32 | 4 |
| Hatchet Man | Chinatown | Operative | 25,350 | 2,430 | 20,764 | 7,786 | 7,786 | 15,573 | 600 | 32 | 4 |
| Trigger Man | First Neighborhood | Damage | 20,000 | 2,430 | 18,876 | 14,157 | 7,786 | 7,786 | 300 | 32 | 4 |
| Bartender | Harlem | Health | 36,500 | 1,800 | 21,500 | 16,000 | 8,000 | 8,000 | 600 | 32 | 4 |
| Heavyweight | Little Italy | Shock | 23,000 | 2,795 | 22,000 | 16,050 | 8,250 | 8,250 | 600 | 34 [32] | 4 |
| The Foreman | Queens | Entrenching | 27,750 | 2,369 | ? | ? | ? | ? | 600 | 34 [32] | 4 |

**Johnny Law** ("The Johnies", added Nov 2012 [K]) — 1 Kickback each; load 150; speed 1,000; influence 35 ([wiki: Troops](https://godfather5f.fandom.com/wiki/Troops); [wiki: The Johnies](https://godfather5f.fandom.com/wiki/The_Johnies); [wiki: Kickbacks](https://godfather5f.fandom.com/wiki/Kickbacks))

| Unit | Home hood | Class | Health | Attack | Cash | Food | Steel | Cement | Upkeep | RP | PP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Crooked Cop | Greenwich Village | Health | 49,640 | 2,482 | 22,840 | 17,130 | 8,565 | 8,565 | 600 | 40 | 7 |
| DRC ("Dirty Rotten Cop") | Brooklyn | Damage | 24,820 | 4,964 | 22,840 | 8,565 | 17,130 | 8,565 | 600 | 40 | 7 |
| P.I. Gumshoe (GF5FCalc id "pig") | Park Avenue | Health-Support | 35,102 | 3,510 | 22,840 | 8,565 | 8,565 | 17,130 | 600 | 40 | 7 |
| G-Man | Atlantic City | Damage-Support | 35,102 | 3,510 | 22,840 | 8,565 | 8,565 | 17,130 | 600 | 40 | 7 |
| Highbinder | Chinatown | Operative | 35,102 | 3,510 | 22,840 | 8,565 | 8,565 | 17,130 | 600 | 40 | 7 |
| Bookie | Harlem | Damage | 25,000 | 5,000 | 23,000 | 9,000 | 17,500 | 9,000 | 600 | 40 | 7 |
| Captain | Little Italy | Shock | 57,000 | 2,850 | ? | ? | ? | ? | 600 | 42 [40] | 7 |
| The Hardliner | Queens | Entrenching | 60,982 | 2,750 | ? | ? | ? | ? | 600 (page 615) | 42 [40] | 7 |

**Clean-Up Crew** — 1 Appointment each; load 150; speed 1,200; influence 40 ([wiki: Troops](https://godfather5f.fandom.com/wiki/Troops); [wiki: Appointments](https://godfather5f.fandom.com/wiki/Appointments); [wiki: Missus Patch](https://godfather5f.fandom.com/wiki/Missus_Patch))

| Unit | Home hood | Class | Health | Attack | Cash | Food | Steel | Cement | Upkeep | RP | PP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mister Snip | Greenwich Village | Health | 70,000 | 3,500 | 25,000 | 20,000 | 9,500 | 9,500 | 700 | 50 | 9 |
| Mister Haul | Brooklyn | Damage | 65,000 | 6,500 | 25,000 | 9,500 | 20,000 | 9,500 | 700 | 50 | 9 |
| Mister Fixit | Harlem | Damage | 32,500 | 5,000 | ? | ? | ? | ? | 700 | 50 | 9 |
| Mister Split | Park Avenue | Health-Support | 60,000 | 5,500 | 20,674 | 20,684 | 7,786 | 7,786 | 700 | 50 | 9 |
| Mister Kippy | Atlantic City | Damage-Support | 40,500 | 4,000 | 25,000 | 9,500 | 9,500 | 20,000 | 700 | 50 | 9 |
| Mister Pao | Chinatown | Operative | 40,500 | 4,000 | 25,000 | 9,500 | 9,500 | 20,000 | 700 | 50 | 9 |
| Misses Neat | Little Italy | Shock | 60,000 | 5,000 | 25,000 | 9,500 | 9,500 | 20,000 | 700 | 54 [50] | 14 [9] |
| Missus Patch (page only) | Queens | Entrenching | 65,000 | 4,850 | ? | ? | ? | ? | 700 | 54 | 14 |

**Made Men and "Big Shots"** [R] — from individual pages and GF5FCalc only

| Unit | Class | Health | Attack | Load | Speed | Upkeep | RP | PP | Notes |
|---|---|---|---|---|---|---|---|---|---|
| The Bootlegger | Made Men / Health | 150,000 | 7,500 | 150 | 2,200 | 1,300 | 90 | 16 | GV West expansion. Needs 1 Smuggler + 1 Promotion, Blackmail 5, Bureaucracy 5, Loading Dock 7, Workshop 16, Garage 16 and 20,000 influence. +50% attack vs the Outlaws and "the Boss". "Made Men take damage last in battle" ([wiki: The Bootlegger](https://godfather5f.fandom.com/wiki/The_Bootlegger)) |
| The Gravedigger | Made Men / Damage | 123,070 | 12,365 | – | 2,200 | 1,300 | 90 | 16 | Brooklyn West. "Strong against The Outlaws"; takes damage last ([wiki: The Gravedigger](https://godfather5f.fandom.com/wiki/The_Gravedigger)) |
| "Lupara" (GF5FCalc id) | Made Men / Operative | ≈112,500 (derived) | ≈9,738 (derived) | – | – | – | 90 | 16 | Max 135,000 / 11,686 ([GF5FCalc sacchart](https://www.gf5fcalc.com/sacchart)) |
| "Addiopizzo" (GF5FCalc id) | Made Men / Defence | ? | ? | – | – | – | 90 | 16 | Max 152,100 HP / 11,356 atk |
| "Elite Guard" (GF5FCalc id) | Big Shots / Health | ≈175,000 (derived) | ≈8,000 (derived) | – | – | – | 100 | 22 | Max 210,000 / 9,600 |
| "Police Chief" (GF5FCalc id) | Big Shots / Balance | ≈120,000 (derived) | ≈10,000 (derived) | – | – | – | 95 | 20 | Max 138,000 / 11,800 |
| "Squad Leader" (GF5FCalc id) | Special / Full-Support | ≈100,000 (derived) | ≈7,500 (derived) | – | – | – | 90 | 18 | Max 120,000 / 9,000 |

"Derived" values come from the arena rule (max sacrifice = stat-point gains × troops per point). See the inferences.

**Non-trainable attack troops** (from bundles, events and boxes; [wiki: Troops](https://godfather5f.fandom.com/wiki/Troops))

All have load 150. They never go to jail unless the matching Bail Order is active ([wiki: Special Troops Bail Order](https://godfather5f.fandom.com/wiki/Special_Troops_Bail_Order)).

| Unit | Group | Class (GF5FCalc) | Health | Attack | Speed | Upkeep | RP | PP |
|---|---|---|---|---|---|---|---|---|
| Hit Squad | Special Attack | Balance | 30,000 | 2,950 | 1,400 | – | 35 | 5 |
| Death Squad | Special Attack | Balance | 42,075 | 4,207 | 1,400 | 650 | 50 | 10 |
| Delivery Bomber | Special Attack | Balance | 50,000 | 5,000 | 1,400 | 650 | 47 | 10 |
| Medical Courier | Special Attack | Health | 69,000 | 3,600 | 1,400 | 650 | 47 | 10 |
| The Frontman | Band | Damage | 80,000 | 8,500 | 1,800 | 1,000 | 75 | 14 |
| The Bassist | Band | Damage-Support | 90,000 | 9,000 | 1,800 | 1,000 | 75 | 14 |
| The Skinner | Band | Health | 110,000 | 5,750 | 1,800 (page 1,400) | 1,000 | 75 | 14 |
| The Jazz Man | Band | Shock | 90,000 | 7,500 | 1,800 | 1,000 (page "$10,000") | 75 | 14 |
| Romeo | Specialist | Operative | 90,000 | 9,250 | 2,000 | – | 80 | 14 |
| The Man-Eater | Specialist | Operative | 92,500 (page 90,000) | 8,000 | 1,950 | – | 80 | 14 |
| The Car Bomber | Specialist | Operative | 95,000 | 7,750 | 2,050 | 650 (page 1,000) | 80 | 14 |
| "Collasman" (GF5FCalc only) | Special | Operative | ? | ? | ? | – | 85 | 14 |
| Bonnie | Outlaws | Damage-Support | 53,525 | 11,285 | 2,100 | (page 1,200) | 85 | 15 |
| Clyde | Outlaws | Health-Support | 101,750 | 3,750 | 2,100 | – | 85 | 15 |
| Getaway Driver | Outlaws | Entrenching | 101,695 | 5,889 | 2,100 | – | 85 | 15 |

**Transport**

| Unit | Health | Attack | Load | Speed | Cash | Food | Steel | Cement | Influence | Upkeep | PP | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Courier | 100 | 1 | 2,000 | 325 | 500 | 188 | 188 | 375 | 10 | 20 | 0.05 | Hideout 1; used as scouts ([wiki: Courier](https://godfather5f.fandom.com/wiki/Courier)) |
| Delivery Truck | 800 | 2 | 50,000 | 625 | 3,800 | 1,425 (page: 2,850 food) | 1,425 | 2,850 | 15 | 100 | 0.05 | Hideout 5, Garage 2, Mechanics 6, Capacity 8 ([wiki: Delivery Truck](https://godfather5f.fandom.com/wiki/Delivery_Truck)) |
| Freight Train | 1,000 | 2 | 250,000 | 6,250 | non-trainable | – | – | – | – | 200 | 1 (RP 15) | "the last troop that takes damage"; won't "break over" a wall alone; used as scouts; store offer 100 trains for 50 diamonds ([wiki: Freight Train](https://godfather5f.fandom.com/wiki/Freight_Train)) |

- **Goon:** "exact same stats as level 0 Thugs". Only obtained under Olive Branch protection while holding fewer than 10 attack units ([wiki: Goon](https://godfather5f.fandom.com/wiki/Goon)).

#### 2.2 Defensive units
- Defensive units never attack and are never jailed. They pay no upkeep except the Mastermind ($1,000/h).
- Speeds are from the individual pages.

([wiki: Troops](https://godfather5f.fandom.com/wiki/Troops); individual pages)

| Unit | Health | Attack | Speed | Cash | Food | Steel | Cement | Influence | Respect (table / GF5FCalc) | Power (page / GF5FCalc) |
|---|---|---|---|---|---|---|---|---|---|---|
| Barbed Wire | 40 | 100 | 350 | 1,700 | 638 | 638 | 1,275 | 20 | 0 / 0 | 1 per 50 / 0.02 |
| Booby Traps | 65 | 160 | 450 | 2,700 | 1,013 | 1,013 | 2,025 | 20 | 0 / 0 | 1 per 50 / 0.02 |
| Guard Dog | 92 | 230 | 575 | 8,000 (page 3,800) | 6,000 (page 1,425) | 4,000 (page 1,425) | 1,000 (page 2,850) | 30 | 0.16 / 0.15 | 3 per 20 / 0.15 |
| Armed Guard | 139 | 350 | 650 | 10,000 (page 5,700) | 1,600 (page 2,138) | 4,000 (page 2,138) | 8,000 (page 4,275) | 30 | 0.25 / 0.25 | 1 per 4 / 0.25 |
| Bodyguard | 1,806 | 4,515 | 1,000 | 17,160 | 6,435 | 6,435 | 12,870 | 35 | 6 / 5.5 | 3 per 4 / 0.75 |
| John Doe (GF5FCalc "unnameddefender") | 3,674 (page 3,164) | 9,185 | 1,000 | 18,876 | 7,049 | 7,049 | 14,157 | 35 | 8 / 8 | 2 / 2 |
| The Moneyman | 6,000 | 1,000 | 1,200 | 23,000 + 1 Kickback | 15,000 | 15,000 | 15,000 | 0 (page 35) | 8 / 40 | 6 / 6 |
| Leather Head | 20,000 | 10,000 | 1,200 | non-trainable (crafted) | – | – | – | – | 14 / 12 | 10 / 10 |
| Mastermind | 85,000 | 8,500 | 1,900 | non-trainable | – | – | – | – | 80 / 80 | 14 / 14 |
| Don's Companion (orig. "The Brass Man") | 7,000 | 17,500 | 1,200 | non-trainable (crafted) | – | – | – | – | 10 / 10 | 8 / 8 |
| "Addiopizzo" (GF5FCalc only) | ? | ? | – | – | – | – | – | – | – / 90 | – / 16 |

- **Never jailed:** Bodyguard, John Doe, Leather Head, Mastermind and Don's Companion pages each say "Never goes to jail" ([wiki: Bodyguard](https://godfather5f.fandom.com/wiki/Bodyguard); [wiki: John Doe](https://godfather5f.fandom.com/wiki/John_Doe); [wiki: Leather Head](https://godfather5f.fandom.com/wiki/Leather_Head)).
- **John Doe's weaknesses:** Trigger Man, Hatchet Man, Highbinder, Mister Split and Mister Pao.

#### 2.3 Page-versus-table conflicts not already listed in the tables
- **Hitman** page 7,000 / 7,500 / 1,500 load: typo; see section 1(a).
- **Bruiser** page cost: $2,775 / 1,750 food / 750 steel / 500 cement vs table 2,700/2,025/1,013/1,013 ([wiki: Bruiser](https://godfather5f.fandom.com/wiki/Bruiser)).
- **Black Widow** health: page 26,001 vs table 26,000. GF5FCalc's sacrifice total implies 26,001.
- **Mister Haul** page cement 95,000: typo for 9,500.
- **Thug power:** table 0.06 vs page "1 per 20" = 0.05; GF5FCalc 0.05.
- **Bonnie and Clyde support text:**
  - The Bonnie page says she gives "+50% health to 1 Clyde" in its bonus list but an "attack bonus" in its prose.
  - The Clyde page says each Clyde "gives +50% health to 1 Bonnie".
  - The Getaway Driver page says he gets health from Clyde and damage from Bonnie ([wiki: Bonnie](https://godfather5f.fandom.com/wiki/Bonnie); [wiki: Clyde](https://godfather5f.fandom.com/wiki/Clyde); [wiki: Getaway Driver](https://godfather5f.fandom.com/wiki/Getaway_Driver)).
- **Missus Patch:** the page says she can get a "100% Damage bonus from Barricade research in Queens". Every other source says Barricade gives health ([wiki: Missus Patch](https://godfather5f.fandom.com/wiki/Missus_Patch); [wiki: Barricade](https://godfather5f.fandom.com/wiki/Barricade)).

#### 2.4 Counter and support matrix
All values are damage multipliers that apply when the named troop types meet ([individual troop pages](https://godfather5f.fandom.com/wiki/Troops)).

| Unit | +50% damage against | Support effect / special trait |
|---|---|---|
| Arsonist | Thug | – |
| Demolitionist | Thug, Arsonist | – |
| Bruiser | Arsonist, Demolitionist | – |
| Hitman | Bruiser, Demolitionist | – |
| Enforcer | Bruiser, Hitman | – |
| Tommy Gunner | Hitman, Enforcer | – |
| Professional | Tommy Gunner, Enforcer | – |
| Sniper | Tommy Gunner, Professional | – |
| Butcher | Sniper, Professional | – |
| Assassin, Black Widow | Sniper, Butcher | – |
| Smuggler, Undertaker, Bartender, Heavyweight, Foreman | Butcher, Assassin, Black Widow | Heavyweight: Shock. Foreman: Entrenching |
| Doctor | Butcher, Assassin, Black Widow | +50% **health** to Smuggler, Undertaker, Bartender |
| Loan Shark | Butcher, Assassin, Black Widow | +50% **attack** to Smuggler, Undertaker, Bartender |
| Hatchet Man | Assassin, Black Widow, Butcher, John Doe | Operative: "weakens the troops they specialize by 50%" |
| Trigger Man | Guard Dog, Armed Guard, Bodyguard, John Doe | Anti-defence attacker |
| Crooked Cop, DRC, Bookie, Captain | All Pulitori except Trigger Man and Foreman | Captain: Shock |
| P.I. Gumshoe | Same as above | +50% health to Bookie, DRC, Crooked Cop |
| G-Man | Same as above | +50% attack to Bookie, DRC, Crooked Cop |
| Highbinder | John Doe + Pulitori except Trigger Man and Foreman | Operative (−50%) |
| The Hardliner | none listed | Entrenching |
| Mister Snip, Mister Haul, Misses Neat | All Johnny Law except Hardliner | Neat: Shock |
| Mister Kippy | All Johnny Law except Hardliner | +50% damage to Fixit, Haul, Snip |
| Mister Fixit, Missus Patch | All Johnny Law | Patch: Entrenching |
| Mister Split | Johnny Law, John Doe, Armed Guard | +50% health to Fixit, Haul, Snip |
| Mister Pao | Johnny Law, Armed Guard, John Doe | Operative |
| Death Squad, Medical Courier | All Johnny Law except Bookie, Captain, Hardliner | – |
| Delivery Bomber | Highbinder, DRC, Gumshoe, G-Man, Crooked Cop | – |
| Frontman, Bassist, Skinner, Jazz Man | All Clean-Up Crew | Bassist: +50% attack to the other Band troops. Jazz Man: Shock, "will die last" |
| Romeo | **+200%** vs La Cugina; hits her first | Takes only 75% of La Cugina's attack ([wiki: Romeo](https://godfather5f.fandom.com/wiki/Romeo)) |
| The Man-Eater | **+200%** vs Il Cugino; hits first | Takes only 75% damage from Il Cugino ([wiki: The Man-Eater](https://godfather5f.fandom.com/wiki/The_Man-Eater)) |
| The Car Bomber | **+200%** vs The Albern; hits first | – |
| Bonnie / Clyde / Getaway Driver | – | Pairwise +50% (see 2.3). Getaway Driver: Entrenching, "will die last in fights". All three weak vs Made Men |
| Bootlegger, Gravedigger | The Outlaws; Bootlegger also "the Boss" | Made Men take damage last |
| Barbed Wire | Arsonist, Bruiser, Tommy Gunner, Butcher | Kills by Barbed Wire / Booby Traps earn no respect |
| Booby Traps | Demolitionist, Enforcer, Professional, Assassin | – |
| Guard Dog | Butcher, Tommy Gunner, Arsonist, Bruiser | – |
| Armed Guard | Demolitionist, Enforcer, Assassin, Professional, Black Widow | – |
| The Moneyman | All Pulitori except Foreman | +$8,000/h upkeep exemption per unit in the hood where it is stationed |
| Mastermind | Il Cugino, La Cugina, The Albern | – |
| Don's Companion | All Johnny Law except Bookie, Captain, Hardliner | – |
| Leather Head | – | "Dies before any other troops" (a defensive damage sponge) |

**Class rules**
- **Shock troops** (Heavyweight, Captain, Misses Neat, Jazz Man) have a chance to deal +100% damage.
  - The chance comes from the **Quick Draw** research: +0.5% per level, Little Italy only.
  - Assault-seat advisors add Quick Draw chance for all troops.
- **Entrenching troops** (Foreman, Hardliner, Missus Patch, Getaway Driver) have a chance of +100% health.
  - The chance comes from the **Barricade** research: +0.5% per level, Queens only.
  - Barricade-seat advisors extend it to other troops.

([wiki: Quick Draw](https://godfather5f.fandom.com/wiki/Quick_Draw); [wiki: Barricade](https://godfather5f.fandom.com/wiki/Barricade); [wiki: Research](https://godfather5f.fandom.com/wiki/Research))

#### 2.5 Unlock requirements, crafting recipes and sacrifice values

**Sources and conventions**
- Sources: individual troop pages; [wiki: Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport); [wiki: Boxing Arena](https://godfather5f.fandom.com/wiki/Boxing_Arena); [GF5FCalc sacchart](https://www.gf5fcalc.com/sacchart).
- "Hangar N" = Doria Airport Hangar level N; "Tower N" = Tower level N.
- "Sacrifice" = arena, arena level and troops sacrificed per +1 stat point.
- Research is per neighbourhood: e.g. Doctor needs "Level 12 Muscle and Level 12 Medicine at the Park Avenue".

**Original, Elite and Femme Fatale troops**

| Unit | Train requirements | Craft recipe | Sacrifice |
|---|---|---|---|
| Thug | Hideout 1 | – | Marnie Garden 1, 2,000 |
| Courier | Hideout 1 | – | – |
| Arsonist | Hideout 2 | – | St. Marco 1, 800 |
| Demolitionist | Proficiency 4, Garage 3, Hideout 3 | Hangar 1: 3 Thugs | Marnie 2, 500 |
| Bruiser | Corruption 6, Hideout 4, Workshop 3 | Hangar 2: 2 Thugs + 2 Arsonists | St. Marco 3, 165 |
| Delivery Truck | Hideout 5, Garage 2, Mechanics 6, Capacity 8 | – | – |
| Hitman | Proficiency 7, Corruption 7, Garage 5, Hideout 6, Workshop 5 | Hangar 3: 2 Thugs + 1 Demolitionist + 1 Bruiser | Duke Palace 1, 75 |
| Enforcer | Proficiency 8, Garage 6, Hideout 7 | Hangar 4: 3 Thugs + 3 Demolitionists + 1 Bruiser | Marnie 4, 40 |
| Tommy Gunner | Corruption 10, Workshop 6, Hideout 8 | Hangar 5: 3 Thugs + 3 Bruisers + 2 Hitmen | St. Marco 4, 10 |
| Professional | Proficiency 12, Garage 9, Hideout 9 | Hangar 6: 5 Thugs + 3 Demolitionists + 3 Enforcers | Marnie 6, 10 |
| Sniper | Corruption 14, Proficiency 14, Workshop 9, Garage 9, Hideout 9 | Hangar 7: 3 Thugs + 5 Hitmen + 2 Enforcers + 1 TG | Duke 4, 10 |
| Butcher | Cooking 17, Corruption 16, Hideout 9, Workshop 9 | Hangar 7: 3 Thugs + 4 Bruisers + 5 TG | St. Marco 6, 8 |
| Assassin | Proficiency 17, Garage 9, Hideout 9 | Hangar 8: 6 Thugs + 5 Demolitionists + 3 Enforcers + 3 Pros | Marnie 8, 7 |
| Black Widow | Corruption 17, Workshop 9, Hideout 9 | Hangar 8: 6 Thugs + 3 TG + 1 Butcher | St. Marco 8, 7 |

**Pulitori** (all need Muscle 12, Medicine 12, Hideout 9, 17,500 influence in the home hood, and 1 Favor)

| Unit | Craft recipe | Sacrifice |
|---|---|---|
| Smuggler | Hangar 9: 6 Thugs + 2 TG + 2 Butchers | St. Marco 10, 6 |
| Undertaker | Hangar 10: 6 Thugs + 4 Enforcers + 5 Pros | Marnie 10, 6 |
| Doctor | Hangar 11: 6 Thugs + 2 Bruisers + 2 TG + 2 Butchers | Duke 7, 6 |
| Loan Shark | Hangar 12: 6 Thugs + 3 Pros + 2 Snipers | Duke 9, 6 |
| Hatchet Man | Hangar 13: 6 Thugs + 4 Snipers | Rosales 7, 6 |
| Trigger Man | Hangar 9: 6 Thugs + 1 Pro + 1 Assassin | Marnie 9, 6 |
| Bartender | Hangar 13: 6 Thugs + 2 TG | St. Marco 9, 6 |
| Heavyweight | not craftable | Marnie 12 (wiki) / Marnie 14 (GF5FCalc), 6 |
| The Foreman | not craftable | St. Marco 10 (GF5FCalc), 6 (wiki chart: 4) |

**Johnny Law** (all need Muscle 16, Medicine 16, Garage/Hideout/Workshop 10, 17,500 influence and 1 Kickback)

| Unit | Craft recipe | Sacrifice |
|---|---|---|
| Crooked Cop | Hangar 14: 6 Thugs + 1 Black Widow + 1 Smuggler | St. Marco 11, 5 |
| DRC | Hangar 15: 6 Thugs + 1 Assassin + 1 Undertaker | Marnie 11, 5 |
| P.I. Gumshoe | Hangar 16: 6 Thugs + 1 Black Widow + 1 Doctor | Duke 10, 5 |
| G-Man | Hangar 17: 6 Thugs + 1 Assassin + 1 Loan Shark | Duke 11, 5 |
| Highbinder | Hangar 18: 6 Thugs + 1 Assassin + 1 Hatchet Man | Rosales 10, 5 |
| Bookie | Hangar 18: 6 Thugs + 1 Assassin + 1 Bartender | Marnie 12, 5 |
| Captain | – | St. Marco 13, 5 |
| The Hardliner | – | St. Marco 12, 5 (GF5FCalc) |
| The Moneyman (defensive) | Also needs Guard Post 10 | Bolser's 12, 5 |

**Clean-Up Crew** (all need Muscle 20, Medicine 20, Hideout 11, Garage 11, the hood's level-7 East-Expansion building, 20,000 influence and 1 Appointment; crafted at Hangar 19)

| Unit | Expansion building | Craft recipe | Sacrifice |
|---|---|---|---|
| Mister Snip | Garden Center | 8 Thugs + 1 Smuggler + 1 Crooked Cop | St. Marco 13, 4 |
| Mister Haul | Stipes Company Dump | 8 Thugs + 1 Undertaker + 1 DRC | Marnie 14, 4 |
| Mister Fixit | Aron Gas Station | 6 Thugs + 1 Bartender + 1 Bookie | Marnie 13, 4 |
| Mister Split | Park-o-Matic | 8 Thugs + 1 Doctor + 1 Gumshoe | Duke 14, 4 |
| Mister Kippy | Ferris Wheel | 8 Thugs + 1 Loan Shark + 1 G-Man | Duke 12, 4 |
| Mister Pao | Chow's Seafood | 8 Thugs + 1 Hatchet Man + 1 Highbinder | Rosales 13, 4 |
| Misses Neat | Angie's Maids Inc | – | Rosales 13, 4 |
| Missus Patch | – | – | St. Marco 13, 4 |

**Special crafts and Made Men**
- **Death Squad** (Hangar 19), **Delivery Bomber** (Hangar 20) and **Medical Courier** (Hangar 20): 8 Thugs + 1 each of Crooked Cop, DRC, Gumshoe, G-Man and Highbinder.
- **The Frontman** and **The Skinner** (Hangar 20): 12 Thugs + 1 each of Split, Kippy, Fixit and Pao, plus $40,000 / 16,000 food / 28,000 steel / 14,000 cement and 1 Appointment. They also need Workshop/Garage/Hideout 12, Medicine/Muscle 20 and 25,000 influence ([wiki: The Frontman](https://godfather5f.fandom.com/wiki/The_Frontman)).
- **Made Men sacrifice values:**
  - Bootlegger: St. Marco 14, 3 per point.
  - Gravedigger: Marnie 15, 4.
  - "Lupara": Marnie 16, 85.
  - "Elite Guard": Rosales 15, 50.
  - "Police Chief": St. Marco 15, 50.
  - "Squad Leader": Duke 15, 80.
  - "Addiopizzo": Bolser's 14, 65 ([GF5FCalc sacchart](https://www.gf5fcalc.com/sacchart)).

**Defensive units**

| Unit | Train requirements | Craft recipe | Sacrifice |
|---|---|---|---|
| Barbed Wire | Logistics 4, Guard Post 2, Wall 2 | – | Bolser's 1, 200 |
| Booby Traps | Logistics 8, Guard Post 4, Wall 4 | Tower 1: 1 Barbed Wire | Bolser's 4, 125 |
| Guard Dog | Logistics 12, Guard Post 6, Wall 6 | Tower 3: 1 Barbed Wire + 1 Booby Trap | Bolser's 6 (wiki) / 7 (GF5FCalc), 70 |
| Armed Guard | Logistics 14, Guard Post 7, Wall 7 | Tower 4: 2 Barbed Wire + 1 Guard Dog | Bolser's 9, 40 |
| Bodyguard | Logistics 16, Guard Post 8, Wall 8 | Tower 8: 10 Barbed Wire + 10 Booby Traps + 5 Guard Dogs + 5 Armed Guards | Bolser's 10, 40 |
| John Doe | Logistics 18, Guard Post 9, Wall 9 | Tower 11: 10 Barbed Wire + 5 Booby Traps + 2 Guard Dogs + 2 Armed Guards + 1 Bodyguard | Bolser's 11, 40 |
| Don's Companion | Logistics 20, Guard Post 10, Wall 10 | Tower 16: 15 Barbed Wire + 4 John Does | – |
| Leather Head | Logistics 22, Guard Post 11, Wall 11 | Tower 17: 15 Barbed Wire + 5 John Does | – |

**Hideout unlock list**
- [wiki: Hideout](https://godfather5f.fandom.com/wiki/Hideout) gives: L1 Courier and Thug; L2 Arsonist; L3 Bruiser; L4 Demolitionist; L5 Delivery Truck; L6 Hitman; L7 Enforcer; L8 Tommy Gunner; L9 Professional, Sniper, Assassin and Butcher; L10 Pulitori and Johnny Law; L11 Clean-Up Crew.
- Its L3 (Bruiser) and L4 (Demolitionist) **conflict** with the troop pages, which give Demolitionist at Hideout 3 and Bruiser at Hideout 4.

#### 2.6 Training buildings, queues, influence and upkeep

**Where troops are trained**
- **Hideouts** train offensive troops ("click on a Hideout in the Neighborhood or the 'Train' button") ([wiki: Quick Guide: Units](https://godfather5f.fandom.com/wiki/Quick_Guide%3A_Units)).
- **The Wall** trains defensive units ([wiki: Wall](https://godfather5f.fandom.com/wiki/Wall)).
- Crafting happens at the Doria Airport Hangar and at the Tower ([wiki: Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport)).

**Queues**
- One construction, one research and one training timer run at a time ([wiki: Getting Started](https://godfather5f.fandom.com/wiki/Getting_Started)) [R 2015].
- No multi-slot training queue was found.

**Batch size = influence**
- "If you have 36650 influence, you can train 3665 thugs at once" ([wiki: Influence](https://godfather5f.fandom.com/wiki/Influence)).
- Influence per Apartment level 1–14: 50, 150, 350, 650, 1,050, 1,550, 2,150, 2,850, 3,650, 4,550, 5,550, 6,650, 7,550, 8,850 ([wiki: Apartments](https://godfather5f.fandom.com/wiki/Apartments)).
- The 2015 Quick Guide shows an older key (L1 10 … L10 550) and says the "numbers have doubled".
- Advisors in the Law seat add flat influence: tier I +250, tier II +350 base, presumably scaled by the same n(n+1)/2 rule ([GF5FCalc advisors](https://www.gf5fcalc.com/advisors)).
- BlackMail research adds +1% more troops per training per level, max 10. It needs Muscle 21, Medicine 21 and Library 12 ([wiki: BlackMail](https://godfather5f.fandom.com/wiki/BlackMail)).

**Training-time reductions** (no base times are published anywhere)
- **Workshop:** −2.5% per level for Health and Operative units; −1.25% for Balance and Support ([wiki: Workshop](https://godfather5f.fandom.com/wiki/Workshop)).
- **Garage:** −2.5% per level for Damage and Shock units; −1.25% for Balanced and Support, including Couriers and Delivery Trucks. Example: "level 10 Garage and level 10 Workshop for Balanced Units … −12.5% + −12.5% = −25%" ([wiki: Garage](https://godfather5f.fandom.com/wiki/Garage)).
- **Corruption research:** −2.5% Health (and Operative), −1.25% Balanced.
- **Proficiency research:** −2.5% Damage (and Shock), −1.25% Balanced ([wiki: Corruption](https://godfather5f.fandom.com/wiki/Corruption); [wiki: Proficiency](https://godfather5f.fandom.com/wiki/Proficiency); [wiki: Library](https://godfather5f.fandom.com/wiki/Library)).
- **Guard Post:** −5% per level for defensive units (see 1(c)).
- **Hideout:** "Reduces training time by an additional amount. (1%?)" — the wiki itself is unsure ([wiki: Hideout](https://godfather5f.fandom.com/wiki/Hideout)).
  - A July 2014 fan guide supports roughly 1%: "Hideouts reduce the training time for troops. It works out around -1% train time per level per hideout. So 10 lvl 5 hideouts is better and quicker to build than 4 level 9s … You will eventually want 30+ hideouts" ([godfatherfivefamilies1 blog](http://godfatherfivefamilies1.blogspot.com/), 2 Jul 2014 [K]).
  - The 2012 blog agrees that "each hideout lowers the bulk time required", and that players built "14-18 hideouts and keep them all equally leveled" ([godfatherff blog](http://godfatherff.blogspot.com/)).
- **Pulitori, worked example.** The same 2014 guide lists the full build needed before Pulitori: Medicine and Muscle 12, Library 6, Guard Post 4, Garage 5, Workshop 5, Restaurant / Steel Mill / Cement Factory 6, one level-9 Hideout, 17,500 influence, and "1x level 9 and 5x level 8 apartments".
  - The apartment count checks out against the wiki's influence table: 3,650 + 5 × 2,850 = 17,900 ≥ 17,500.
  - The guide's time estimate: "If you are an active player this should only take 7-10 days".
- **Training Whistles** (store items): −30% (25 diamonds), −50% (60 diamonds), −99% (not sold; prizes) ([wiki: Training Whistle](https://godfather5f.fandom.com/wiki/Training_Whistle)).
- **Relative times on the troop pages** (no numbers given):
  - Short: Courier, Delivery Truck, Demolitionist, Bruiser, Hitman, Enforcer, Barbed Wire, Booby Traps, Guard Dog, Armed Guard.
  - Medium: Tommy Gunner, Professional, Sniper, Butcher.
  - Long: Assassin, Black Widow, every Pulitori and Johnny Law unit, Bodyguard, John Doe, Moneyman.
  - Pages such as [wiki: Sniper](https://godfather5f.fandom.com/wiki/Sniper).

**Upkeep**
- Upkeep is per unit per hour (tables above).
- Upkeep relief:
  - Moneyman: +$8,000 exemption per unit in its hood.
  - Warehouse L10/L11: 10% / 25% of cash shielded from upkeep.
  - Trade/War advisors with "Decreased Upkeep": V 0.175%, VI 0.2% base, × n(n+1)/2.
- Sources: [wiki: The Moneyman](https://godfather5f.fandom.com/wiki/The_Moneyman); [wiki: Warehouse](https://godfather5f.fandom.com/wiki/Warehouse); [GF5FCalc advisors](https://www.gf5fcalc.com/advisors).

**Power and respect from training**
- Power is earned only by training, is lost when troops die, and is not lost by sacrifice ([wiki: Power](https://godfather5f.fandom.com/wiki/Power)).
- Since 16 Nov 2011, training offensive troops earns respect, which is lost when those units die ([wiki: Respect](https://godfather5f.fandom.com/wiki/Respect)).

#### 2.7 Boxing Arena (permanent stat upgrades by sacrifice)

**The arenas**
- All five are in the First Neighborhood East Expansion (100 bonds). Each serves one class ([wiki: Boxing Arena](https://godfather5f.fandom.com/wiki/Boxing_Arena), 2017 [R]):
  - Marnie Garden: Damage.
  - St. Marco Arena: Health.
  - Duke Palace: Balance and Support.
  - Rosales Arena: Operative / debuff.
  - Bolser's Arena: Defence.

**How sacrifice works**
- Sacrificing N troops of a type adds +1 point to that type's stats.
- The wiki chart references a Kabam-forum "Sacrifice Chart v3.0" and godfathertalks.com.

**Sources for the table below**
- Max values are from [GF5FCalc sacchart](https://www.gf5fcalc.com/sacchart) [R]. The wiki chart agrees except where noted.
- "Max sac." = troops needed to reach the max. It always equals (max HP − base HP + max atk − base atk) × troops per point. This was checked for every row where a base is known.

**Offence, original to Femme Fatale**

| Unit | Arena & level | Troops / +1 | Base atk / HP | Max atk / HP | Max sac. |
|---|---|---|---|---|---|
| Thug | Marnie 1 | 2,000 | 22 / 111 | 163 / 821 | 1,702,000 (wiki 1,702,400) |
| Arsonist | St. Marco 1 | 800 | 11 / 224 | 81 / 1,658 | 1,203,200 |
| Demolitionist | Marnie 2 | 500 | 51 / 257 | 296 / 1,491 | 739,500 |
| Bruiser | St. Marco 3 | 165 | 28 / 562 | 162 / 3,260 | 467,280 |
| Hitman | Duke 1 | 75 | 75 / 700 | 435 / 4,060 | 279,000 |
| Enforcer | Marnie 4 | 40 | 235 / 1,177 | 987 / 4,943 | 180,720 (wiki 180,736) |
| Tommy Gunner | St. Marco 4 | 10 | 142 / 2,836 | 596 / 11,911 | 95,290 |
| Professional | Marnie 6 | 10 | 754 / 3,779 | 1,960 / 9,825 | 72,520 (wiki 72,528) |
| Sniper | Duke 4 | 10 | 700 / 6,750 | 1,820 / 17,550 | 119,200 |
| Butcher | St. Marco 6 | 8 | 650 / 12,550 | 1,690 / 32,630 | 168,960 |
| Black Widow | St. Marco 8 | 7 | 1,298 / 26,000 | 2,128 / 42,639 | 122,276 |
| Assassin | Marnie 8 | 7 | 2,600 / 12,980 | 4,264 (wiki 4,262) / 21,287 | 69,797 |

**Pulitori**

| Unit | Arena & level | Troops / +1 | Base atk / HP | Max atk / HP | Max sac. |
|---|---|---|---|---|---|
| Smuggler | St. Marco 10 | 6 | 1,755 / 35,100 | 2,878 / 57,561 | 141,474 |
| Undertaker | Marnie 10 | 6 | 3,510 / 17,550 | 5,756 / 28,781 | 80,850 |
| Doctor | Duke 7 | 6 | 2,430 / 25,350 | 3,985 / 41,573 | 106,656 |
| Loan Shark | Duke 9 | 6 | 2,430 / 25,350 | 3,985 / 41,573 | 106,662 |
| Hatchet Man | Rosales 7 | 6 | 2,430 / 25,350 | 3,985 / 41,574 | 106,674 |
| Trigger Man | Marnie 9 | 6 | 2,430 / 20,000 | 3,985 / 32,800 | 86,130 |
| Bartender | St. Marco 9 | 6 | 1,800 / 36,500 | 2,990 / 60,310 | 150,000 |
| Heavyweight | Marnie 14 | 6 | 2,795 / 23,000 | 4,528 / 35,190 | 83,538 |
| The Foreman | St. Marco 10 | 6 (wiki 4) | 2,369 / 27,750 | 3,838 / 42,457 | 97,056 |

**Johnny Law**

| Unit | Arena & level | Troops / +1 | Base atk / HP | Max atk / HP | Max sac. |
|---|---|---|---|---|---|
| Crooked Cop | St. Marco 11 | 5 | 2,482 / 49,640 | 3,872 / 77,435 | 145,900 |
| DRC | Marnie 11 | 5 | 4,964 / 24,820 | 7,743 / 38,718 | 83,375 |
| P.I. Gumshoe | Duke 10 | 5 | 3,510 / 35,102 | 5,476 / 54,758 | 108,100 |
| G-Man | Duke 11 | 5 | 3,510 / 35,102 | 5,476 / 54,759 | 108,110 |
| Highbinder | Rosales 10 | 5 | 3,510 / 35,102 | 5,476 / 54,760 | 108,120 |
| Bookie | Marnie 12 | 5 | 5,000 / 25,000 | 6,966 / 44,659 | 108,125 |
| Captain | St. Marco 13 | 5 | 2,850 / 57,000 (wiki chart 3,500 / 70,000 is wrong; see inferences) | 4,617 / 87,210 | 159,885 |
| The Hardliner | St. Marco 12 | 5 | 2,750 / 60,982 | 4,455 / 93,303 | 170,130 |

**Clean-Up Crew**

| Unit | Arena & level | Troops / +1 | Base atk / HP | Max atk / HP | Max sac. |
|---|---|---|---|---|---|
| Mister Snip | St. Marco 13 | 4 | 3,500 / 70,000 | 4,300 / 86,000 | 67,200 |
| Missus Patch | St. Marco 13 | 4 | 4,850 / 65,000 | 7,750 / 80,500 | 73,600 |
| Mister Haul | Marnie 14 | 4 | 6,500 / 65,000 | 8,500 / 80,500 | 70,000 |
| Mister Fixit | Marnie 13 | 4 | 5,000 / 32,500 | 7,955 / 62,045 | 130,000 |
| Misses Neat | Rosales 13 | 4 | 5,000 / 60,000 | 7,955 / 70,500 | 53,820 |
| Mister Split | Duke 14 | 4 | 5,500 / 60,000 (wiki chart 50,000 is wrong) | 8,500 / 90,000 | 132,000 |
| Mister Kippy | Duke 12 | 4 | 4,000 / 40,500 (wiki chart 45,000 is wrong) | 7,000 / 70,500 | 132,000 |
| Mister Pao | Rosales 13 | 4 | 4,000 / 40,500 | 7,000 / 70,500 | 132,000 |

**Made Men and Big Shots**

| Unit | Arena & level | Troops / +1 | Base atk / HP | Max atk / HP | Max sac. |
|---|---|---|---|---|---|
| The Bootlegger | St. Marco 14 | 3 | 7,500 / 150,000 | 9,500 / 175,000 | 81,000 |
| The Gravedigger | Marnie 15 | 4 | 12,365 / 123,070 | 14,500 / 145,000 | 96,260 |
| "Lupara" | Marnie 16 | 85 | ? | 11,686 / 135,000 | 2,078,080 |
| "Elite Guard" | Rosales 15 | 50 | ? | 9,600 / 210,000 | 1,830,000 |
| "Police Chief" | St. Marco 15 | 50 | ? | 11,800 / 138,000 | 990,000 |
| "Squad Leader" | Duke 15 | 80 | ? | 9,000 / 120,000 | 1,720,000 |

**Defence** (Bolser's Arena)

| Unit | Arena & level | Troops / +1 | Base atk / HP | Max atk / HP | Max sac. |
|---|---|---|---|---|---|
| Barbed Wire | Bolser's 1 | 200 | 100 / 40 | 1,540 / 616 | 403,200 |
| Booby Traps | Bolser's 4 | 125 | 160 / 65 | 2,464 / 1,001 | 405,000 |
| Guard Dog | Bolser's 7 (wiki 6) | 70 | 230 / 92 | 3,542 / 1,417 | 324,590 (wiki 324,576) |
| Armed Guard | Bolser's 9 | 40 | 350 / 139 | 5,390 / 2,141 | 281,680 (wiki 281,664) |
| Bodyguard | Bolser's 10 | 40 | 4,515 / 1,806 | 11,739 / 4,696 | 404,560 (wiki 404,544) |
| John Doe | Bolser's 11 | 40 | 9,185 / 3,674 | 15,063 / 6,026 | 329,200 |
| The Moneyman | Bolser's 12 | 5 | 1,000 / 6,000 | 2,567 / 20,658 | 81,125 |
| "Addiopizzo" | Bolser's 14 | 65 | ? | 11,356 / 152,100 | 2,377,765 |

**Respect from sacrifice** (GF5FCalc probe of [GF5FCalc saccalc](https://www.gf5fcalc.com/saccalc), RockYou formula)
- Sacrifice pays respect: base training respect × 0.5, plus an arena bonus of n(n−1)/2 % of base at arena level n.
  - Probe: 100 base respect sacrificed gives 50 at Marnie L1; 95 at L10 (+45%); 128 at L13; 141 at L14; 155 at L15.
- A Turf bonus multiplies the 0.5 part (20% turf → 60).
- Player account level has no effect.
- Power is **not** lost when troops are sacrificed ([wiki: Power](https://godfather5f.fandom.com/wiki/Power)).

**Troop "levels"** — troop pages refer to boxed troops by level (e.g. "Level 8 Bruiser"). Goons have "level 0 Thug" stats ([wiki: Goon](https://godfather5f.fandom.com/wiki/Goon)). Level 0 = unboxed base stats.

#### 2.8 Armory (army-wide gear)

**Slots and level cap**
- Four slots, one item per type: Melee, Ranged, Clothing, Vehicle.
- The highest equippable item level equals the Armory building level.
- The Armory unlocks at estate (Mansion) level 3.
- Items drop from gangs, cityscapes and rival players. The target's level affects the item's level, and bronze drops most often. Duplicates sell for cash.
  - **Era conflict.** In Jan 2012 a fan wrote "you won't get armor drops from cityscapes. Armor drops are from Gangs only … The level of gang you attack will randomly drop a piece of armor equal to the gang level" ([godfatherff blog](http://godfatherff.blogspot.com/)) [K].
  - **Set rule** (same author): "To get set bonus, the armor must be the same level of the same set … (all four slots)". He also advised "When not attacking other players: Have full silver set on. When attacking other players: Full gold set" for the respect bonus ([godfatherff blog: Advance Tips](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html)).
- Sources: [wiki: Armory](https://godfather5f.fandom.com/wiki/Armory); [wiki: FAQs](https://godfather5f.fandom.com/wiki/FAQs) Armory FAQ [K]; [wiki: Estates](https://godfather5f.fandom.com/wiki/Estates).

**Items by tier** (attack items / health items)
- Bronze: Nail Bat, Molotov / Scarf, Motorcycle.
- Silver: Magnum, Stilettos / Fedora, Speedster.
- Gold: Piano Wire, Tommy Gun / Italian Suit, Caddy.
- Don's Armory (same item names at 120%): needs Armory 11.
- Syndicate set (Trench Knife, Sawed Off, Overcoat, Hot Rod): 135%.
- The **Signature Coupe** gives +35% attack and health. It cannot count toward a set.
- Sources: [wiki: Armory](https://godfather5f.fandom.com/wiki/Armory); [wiki: Lootable Items](https://godfather5f.fandom.com/wiki/Lootable_Items).

**Item bonus per level** — each item boosts attack or health for **all** troops ([wiki: Tommy Gun](https://godfather5f.fandom.com/wiki/Tommy_Gun); [wiki: Lootable Items](https://godfather5f.fandom.com/wiki/Lootable_Items))

| Tier | Per item level | L10 | L11 / L11X / L12 / L13 | Sell value |
|---|---|---|---|---|
| Bronze | +5% (Lootable Items) | 50% (page list shows 60%; see 1(d)) | item pages: 67.5 / 75 / 82.5 / 90% | $100 × level |
| Silver | +6% | 60% (page list shows 67.5%) | item pages: 75 / 82.5 / 90 / 97.5% | $1,200 × level |
| Gold | +7.5% | 75% | 82.5 / 90 / 97.5 / 105% | $15,000 × level |
| Don's | – | – | 120% | $100,000,000 |
| Syndicate | – | – | 135% | – |

**Set bonuses** — all four items at the same level and tier
- Bronze → resource production. Silver → resource and cash production. Gold → respect from combat: 0.5% at L1 up to 30% at L13.
- Don's set: +30% respect, excluding cityscapes. Syndicate set: +40%.
- Generic rule [K 2013]: "5% bonus" at L1, "+5%" per level, "maximum of 50%".
- Gold-set respect ladder used by [GF5FCalc rpcalc](https://www.gf5fcalc.com/rpcalc): L1 0.5%, L2 1, L3 2, L4 3, L5 4, L6 6, L7 8, L8 10, L9 13, L10 16, L11 20, L12 25, L13/Don 30; then Kingpin 35, Syndicate 40, Cartel 45, Omer'ta 50.
- Sources: [wiki: Armory](https://godfather5f.fandom.com/wiki/Armory); [wiki: Lootable Items](https://godfather5f.fandom.com/wiki/Lootable_Items).

### Inferences
- **Fixed health-to-attack ratios by class.** The design rule behind the stats:
  - Damage troops run about 5:1: Thug 111/22, Demolitionist 257/51, Enforcer 1,177/235, Professional 3,779/754, Assassin 12,980/2,600, Undertaker 17,550/3,510, DRC 24,820/4,964.
  - Health troops run about 20:1: Arsonist 224/11, Bruiser 562/28, TG 2,836/142, Butcher 12,550/650 (19.3), Black Widow 26,000/1,298, Smuggler 35,100/1,755, Crooked Cop 49,640/2,482.
  - Balance troops run about 9–10:1: Hitman 700/75, Sniper 6,750/700.
  - Supports and operatives sit near 10:1.
  - Defensive units invert the ratio: attack ≈ 2.5 × health.
- **Arena caps by tier.** Max boxed stats ≈ base × 7.4 (basic), 5.8 (intermediate, Hitman), 4.2 (Enforcer, TG), 2.6 (Pro, Sniper, Butcher), about 1.64 (Femme and most Pulitori), about 1.5–1.8 (Johnny Law) and 1.17 (Made Men).
  - Basic defence units go to 15.4×.
  - Sacrifice cost per point falls from 2,000 Thugs to 3–4 troops for top units.
  - In effect, boxing turns surplus low-tier troops into permanent quality for the cheap types.
- **Derived bases for Big Shots.** Elite Guard, Police Chief, Squad Leader and Lupara all fit the arena rule exactly with max = 1.2 × base (e.g. Elite Guard 175,000/8,000 → 210,000/9,600: 36,600 points × 50 = 1,830,000). So their bases are probably about max ÷ 1.2. Police Chief fits 120,000/10,000 only if health and attack scale unevenly.
- **Captain's base.** GF5FCalc's Captain total (159,885 = 31,977 × 5) works only from the Troops-table base 57,000/2,850. The wiki Boxing chart's 70,000/3,500 is wrong.
- **Upkeep efficiency under the later stats.**
  - Professional: 0.33 upkeep per attack point. Enforcer: 0.60. Hitman: 1.33.
  - TG and Professional: about 0.066 upkeep per health point.
  - So the "best" upkeep units for attack and tanking were the Expert tier.

### Gaps
- Base stats of the three Super-Troops, and costs for Foreman, Captain, Hardliner, Fixit and Missus Patch, are not in any source.
- Lupara, Addiopizzo, Elite Guard, Police Chief, Squad Leader and Collasman have no wiki page. Their display names are uncertain; "lupara", "addiopizzo" and similar are GF5FCalc ids.
- No numeric training times exist in any reachable source.
- The Hideout training-time bonus is known only as a fan estimate of about −1% per level per Hideout (2014).
  - With 30+ Hideouts a plain additive cut would go past −100%. The real rule was probably a speed bonus (time ÷ (1 + Σ)) or capped. That is an inference.

---

## 3. How exactly is a battle resolved, and how are casualties, jail, loot and respect computed? (including leaders: Council Room, advisors, Super-Troops)

### Takeaway

**How a battle runs**
- You pick troops up to your march size and send them to a tile. The march takes time set by the slowest unit.
- The battle resolves automatically on arrival. A battle report arrives in your inbox, and survivors walk home carrying loot up to their total load.

**What is known about combat — no formula was ever published**
- The wiki's own "Current bugs" page (2014) [K] says there were "no sources from Kabam" on how combat works. Even GF5FCalc listed a "theoretical PvP calc" as unfinished.
- **Side totals.** Each side has attack and health totals after percentage stacks: research, gear, advisors, boosts, Wall and Guest House.
- **Matchup modifiers:**
  - counters: +50% vs named troops; +200% for Specialists;
  - Operatives: −50% to their targets;
  - Shock and Entrenching procs: +100% attack or health.
- **Kill-order layers:**
  - On defence, Leather Head dies first.
  - Combat units die before transports; Freight Train dies last.
  - Made Men, the Jazz Man, the Getaway Driver and ISB bosses die last.
  - Specialists strike their Super-Troop first.
  - The defender's Wall has a health pool that attackers must "break".

**Jail**
- A share of the dead trainable troops goes to jail:
  - ratio = 2% × Mansion level + 0.5% × (Law Firm level − 1) per hood + jail buffs − the enemy's jail debuff;
  - jail size = 2,000 + 250 × Bureaucracy + Safe-House and Hideout bonuses, × the council bonus.
- Bail is paid in cash or diamonds, priced by the units' respect value.
- When the jail is full, the lowest-level prisoners are replaced.

**Loot and respect**
- Loot is limited by load and the defender's Warehouse protection. Gangs have fixed loot tables (section 4).
- Respect comes from:
  - training, which is lost again when the troops die;
  - killing enemy troops in PvP;
  - PvE tiles;
  - sacrifice.
- Respect is multiplied by tournament, turf, gold-set, temporary and advisor bonuses.

**Leaders** are not heroes but:
- nine-plus Council seats of advisors, each with five bonus lines scaling as base × n(n+1)/2, upgraded with Don's Decrees;
- three Super-Troops with gear and cooldowns.

### Cited Findings

#### 3.1 Battle flow, stances and scouting

**Launching and resolving an attack**
- There are three kinds of target: Gangs, Cityscapes and players.
- You pick troops and a March Timer runs. Farther tiles take longer, and speed-ups cut march time.
- The result arrives as a Battle Report in your inbox ([wiki: Combat FAQ](https://godfather5f.fandom.com/wiki/Combat_FAQ), 2014 [K]; [wiki: Attack](https://godfather5f.fandom.com/wiki/Attack)).
- "March time is directly determined by the speed of units sent into battle. It is calculated based on the slowest unit sent during that attack" ([wiki: Speed](https://godfather5f.fandom.com/wiki/Speed)).

**Kabam's pre-launch design statements** ([Adweek, 25 Aug 2011](https://www.adweek.com/performance-marketing/kabam-announces-the-godfather-five-families-for-facebook-under-paramount-pictures/), re-fetched; an interview with Kabam GM Lawrence Koh)
- "Combat in the game is asynchronous". The defender does not need to be online, which fits march timers and inbox battle reports.
- "The combat will function with a rock-paper-scissors balancing dynamic where certain families have advantages over others, much as certain unit types have advantages over others." The unit-type half shipped as the +50% counter system (section 2). The family half did not: the live wiki says families have no specific bonuses.
- "To discourage bullying, Kabam has gone with the popular social game combat mechanic of diminishing returns for attacking lower-level players." **Not confirmed for the live game.** The full wiki and its talk pages never mention level-based respect or loot reductions.
- "There are no government or police factions within the game that restrict player activity."
- A rank system tracks which families and which crews lead. Kabam meant this to encourage attacks on the leader, "even if it's a group of players within your own family".
- Players "send these units out to do combat with other families' units occupying territory around the player's neighborhood". NYC landmarks are "a sort of scarce resource that the families war for control over".

**Defensive stance (hiding troops at home)**
- Go to Mansion → "Protection" tab → "defending". Your home units then fight and "are now exposed and able to be killed, so don't forget to hide your units after the attack is over" ([wiki: Combat FAQ](https://godfather5f.fandom.com/wiki/Combat_FAQ)).
- Choosing "hidden" instead "will protect your troops at home until they are large enough to defend" ([wiki: Terms N Tips](https://godfather5f.fandom.com/wiki/Terms_N_Tips)).
- Troops are recalled from the deploy tab.

**Early warning**
- The Front Gate unlocks at estate level 5. Its levels add warning detail in this order ([wiki: Front Gate](https://godfather5f.fandom.com/wiki/Front_Gate), 2014 [K]):
  - L1: spots approaching enemies.
  - L2: "can spot a phony".
  - L3: "know when it's about to go down".
  - L4: who the attackers work for.
  - L5: a sense of enemy numbers.
  - L6: enemy weapons.
  - L7: "who's packing what".
  - L8: exact counts.
  - L9: "what the attackers' boss is capable of".
  - L10 (needs a Don's Blessing): +25% to attacker march time.
  - L11 (needs a Don's Sanction; L11–13 each need one): +50% to attacker march time.

**Spying**
- The **Spying** research (Library) "gives progressively more info about enemy units, from the type of units attacking to the number of units deployed". Level costs rise ×1.5 per level, e.g. L1 $200 + 150 of each resource ([wiki: Spying](https://godfather5f.fandom.com/wiki/Spying), 2016).
- **La Cugina** sent alone returns a spy report. It shows whether the target is defending, the gate level, march size, stashed resources, and "all of the troops that are hiding behind the gate". A higher Suite level gives more detail ([wiki: La Cugina](https://godfather5f.fandom.com/wiki/La_Cugina)).
- An **Albern** stationed in a hood "can see any enemy spy reports for the hood". If a Cugina spies a hood it defends, "it will report the player" ([wiki: The Albern](https://godfather5f.fandom.com/wiki/The_Albern)).
- Players also probe with Couriers ("send a force of couriers as a scout force … to measure the numerical strength of their foe") and with fast Freight Trains ([wiki: Courier](https://godfather5f.fandom.com/wiki/Courier); [wiki: Freight Train](https://godfather5f.fandom.com/wiki/Freight_Train)).
- The Kabam-era review: "scope out an area using a courier" ([Gamezebo review, 21 Nov 2011](https://www.gamezebo.com/reviews/the-godfather-five-families-review/)).

#### 3.2 Battle report structure
- **Summary tab:**
  - you and the enemy;
  - each side's health and attack;
  - troop and power losses on both sides;
  - loot won (resources or objects);
  - respect earned;
  - the report number (needed for support tickets);
  - time and location.
- **Troops tab:** troop counts, including troop levels.
- **Boosts tab:** lists "all of the health and attack bonuses for each individual troop". "Bonuses are no longer spread over all troops as some advisers and the Cugino and Cugina may give bonuses to only certain troop types."
- **Super-Troop tab.**
- Source: [wiki: Battle Reports](https://godfather5f.fandom.com/wiki/Battle_Reports), 2015.

#### 3.3 Evidence on how damage and deaths resolve

**Kill-order and priority statements**

| Statement | Source |
|---|---|
| "First you lose combat units, then transport" | [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) |
| Couriers and Delivery Trucks "will not take hit before all offensive troops die" | [wiki: Courier](https://godfather5f.fandom.com/wiki/Courier); [wiki: Delivery Truck](https://godfather5f.fandom.com/wiki/Delivery_Truck) |
| Freight Train: "The last troop that takes damage when attacking" | [wiki: Freight Train](https://godfather5f.fandom.com/wiki/Freight_Train) |
| Made Men: "take damage last in battle" | [wiki: The Bootlegger](https://godfather5f.fandom.com/wiki/The_Bootlegger) |
| Jazz Man: "will die last"; Getaway Driver: "will die last in fights" | [wiki: Jazz Man](https://godfather5f.fandom.com/wiki/Jazz_Man); [wiki: Getaway Driver](https://godfather5f.fandom.com/wiki/Getaway_Driver) |
| ISB/MI bosses: "Albert and Jackie take damage last in battle, this is proven by Bootleggers and Gravediggers dying before them in the Bloody War Murder, Inc." | [wiki: Imperial States Building](https://godfather5f.fandom.com/wiki/Imperial_States_Building) |
| Leather Head (defence): "Dies before any other troops" | [wiki: Leather Head](https://godfather5f.fandom.com/wiki/Leather_Head) |
| Specialists hit their Super-Troop first and take 75% damage from it | [wiki: Romeo](https://godfather5f.fandom.com/wiki/Romeo); [wiki: The Man-Eater](https://godfather5f.fandom.com/wiki/The_Man-Eater) |
| "In the new combat system, use cheaper units to avoid losing more expensive units. However … the overall cost of losing the cheaper units may be higher than the cost of a few professionals." | [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) |
| Thugs and Arsonists "are often used as meat shields to attack a tough enemy" | [wiki: Thug](https://godfather5f.fandom.com/wiki/Thug); [wiki: Arsonist](https://godfather5f.fandom.com/wiki/Arsonist) |
| "Combat system bug": many reports that combat "is not working the way it is supposed to"; "no sources from Kabam" | [wiki: Current bugs](https://godfather5f.fandom.com/wiki/Current_bugs) (2014) |
| "Compare your total attack, health versus enemy attack and health. You can minimize your loss if you have enough attack to wipe out enemy City health in one round." This is the only fan statement found that implies more than one combat round | [Gamelytic Units Battle Calculator](https://gamelytic.com/gamelytics-godfather-five-family-units-battle-calculator/) (19 Jan 2012 [K], re-fetched) |
| Estate defence order: "First to die is your Defensive Units. Then Your Offensive Units step in to Defend your estate and then your last line of defense is your wall" | [godfatherff blog: Game Basic Tips](http://godfatherff.blogspot.com/) (1 Jan 2012 [K], re-fetched) |

**The Wall**
- The Wall is a health pool: L1 50,000; L2 100,000; L3 250,000; L4 500,000; L5 1,000,000; L6 1,500,000; L7 2,000,000; L8 3,000,000; L9 5,000,000; L10 10,000,000 ([wiki: Wall](https://godfather5f.fandom.com/wiki/Wall)).
- L10 also gives "+10% health for defending offensive troop".
- Freight Trains alone "will not break over your opponent's wall" ([wiki: Freight Train](https://godfather5f.fandom.com/wiki/Freight_Train)).

**Breaking a wall** ([godfatherff blog: Advance Tips](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html), 30 Dec 2011, re-fetched; one fan's Kabam-era account, not confirmed by the wiki)
- **Threshold rule.** "If the wall has 500k HP. Remember: you can only break the wall in the same attack. The wall gets full HP restore after each attack."
  - The blog's arithmetic: "1.5k attack x334 hitmen = 501k Attack". The force's summed attack must reach the wall's HP in a single attack. Damage does not carry over between attacks.
- **When a wall can be broken.** "Wall can only be broken if the person you are attacking is hiding their units or have zero defensive units."
- **What a broken wall gives.** "Should another player attack you and break your walls, that player will only be able to take any cash or resources your warehouse is not able to hold to protect" ([godfatherff blog: Game Basic Tips](http://godfatherff.blogspot.com/)).
- **Hidden defenders still lose resources.** Hiding troops saves them, but "a player can still break your wall and take any resources your Warehouse is not protecting".
- **Force sizes.** "Lv9 wall takes 2k Pros, 3k Hitmen and one Arso … Generally 3k Hitmen do it no problem."
  - Check: 3,000 × 1,500 = 4.5M, plus research and armour, against the wiki's L9 wall HP of 5,000,000. The wall HP table therefore looks the same in 2011 as later. Only the unit stats were rescaled.
- **No wall intelligence.** "There is currently no battle report in the game that will tell you what Lv of wall the person you're attacking has." Players estimated it from the target's level, respect and number of cityscapes.
- **Upkeep.** Fielding the wall-breaking force "will cost you a upkeep of 1-2mil per hour".

**Defensive matchups, Kabam era** (same blog post; fan observations, not formulas)
- Barbed Wire is a "one hit quitter". It trades 2:1 or 3:1 against Hitmen, Tommy Gunners, Professionals and Enforcers, and 1:1 against Thugs, Arsonists, Bruisers and Demolitionists.
- Booby Traps trade 1:1 against Couriers and Delivery Trucks.
- "300 guard dogs will eat up 1.5k Arsos."
- "Guard dogs are more effective on Hitmen & Enforcers while Armed Guard are more effective on Tommy Gunners and Professionals."
- "To take out 1k Guard Dogs will require 2-3k Hitmen. To take out 1k Armed Guard will take 2.5-3k Professionals."
- **Conflict:** the later wiki counter lists differ. Guard Dog is +50% vs Butcher, TG, Arsonist and Bruiser; Armed Guard vs Demolitionist, Enforcer, Assassin and others (section 2).

**Player tests** (talk pages, 2012, Kabam balance)
- "level 6 cs or gang 45 snipers no loss" ([Talk:Gangs & Cityscapes (talk page)](https://godfather5f.fandom.com/wiki/Talk%3AGangs_%26_Cityscapes/%40comment-82.42.74.129-20120312165201)).
- "with 100 assassins I can get lvl 6 no loss" ([talk page](https://godfather5f.fandom.com/wiki/Talk%3AGangs_%26_Cityscapes/%40comment-75.178.46.39-20120502162118/%40comment-108.52.39.140-20120509222644)).
- "You will always have a loss past 7. If you have 14/14 [Muscle/Medicine] and level 7 silver armory, you can attack 8 gang with 200 Assassins and 100 thugs" ([talk page](https://godfather5f.fandom.com/wiki/Talk%3AGangs_%26_Cityscapes/%40comment-50.102.230.210-20120523162404/%40comment-109.128.240.79-20120525023458)).

#### 3.4 Combat modifiers that stack

| Modifier | Effect | Source |
|---|---|---|
| Muscle / Medicine research | +5% attack / +5% health per level (max 40 by 2017; max 20, then 22, in 2012) | [wiki: Research](https://godfather5f.fandom.com/wiki/Research) |
| Armory items | Each attack item and each health item adds its % to all troops (gold L10 75%, Don's 120%, Syndicate 135%); Signature Coupe +35% to both | [wiki: Lootable Items](https://godfather5f.fandom.com/wiki/Lootable_Items) |
| Boxing | Permanently raises the unit type's base attack and health (section 2.7) | [wiki: Boxing Arena](https://godfather5f.fandom.com/wiki/Boxing_Arena) |
| Attack Boost / Health Boost (store) | +20% attack (24 h for 10 diamonds) / +20% health (24 h or 7 d) | [wiki: Attack Boost](https://godfather5f.fandom.com/wiki/Attack_Boost); [wiki: 24hr Attack Boost](https://godfather5f.fandom.com/wiki/24hr_Attack_Boost); [wiki: Health boost](https://godfather5f.fandom.com/wiki/Health_boost) |
| Don's Grudge | +100% attack and health "for all troops" for **one attack**; 49 diamonds | [wiki: Don's Grudge](https://godfather5f.fandom.com/wiki/Don%27s_Grudge) |
| Wall L10 | +10% health to defending offensive troops | [wiki: Wall](https://godfather5f.fandom.com/wiki/Wall) |
| Guest House L10 / L11 / L12 | +10% / +20% / +50% attack to defending offensive troops | [wiki: Guest House](https://godfather5f.fandom.com/wiki/Guest_House) |
| Advisors (War, Defense, Trade, Tactics, Barricade, Senator) | Attack/Health buffs, by class or line, × n(n+1)/2 (3.8) | [GF5FCalc advisors](https://www.gf5fcalc.com/advisors) |
| Sabotage advisors | Attack/health **debuffs** on the enemy; "debuffs apply versus players only" | [wiki: Council Room](https://godfather5f.fandom.com/wiki/Council_Room) |
| Assault seat / Quick Draw research | Chance of +100% attack ("crit") per battle | [wiki: Council Room](https://godfather5f.fandom.com/wiki/Council_Room); [wiki: Quick Draw](https://godfather5f.fandom.com/wiki/Quick_Draw) |
| Barricade seat / Barricade research | Chance of +100% health | [wiki: Barricade](https://godfather5f.fandom.com/wiki/Barricade) |
| Il Cugino / La Cugina / Albern | Large stat bodies; Cousins riding in an Albern (Albern L5+) add their stats and raise crit chance; Car Parts give crit bonuses | [wiki: Car Parts](https://godfather5f.fandom.com/wiki/Car_Parts); [wiki: The Albern](https://godfather5f.fandom.com/wiki/The_Albern) |
| Murder Inc garrisons | Built-in +50% (MI1) … +500% (MI4) attack and health; Bloody War garrisons also carry debuffs and jail debuffs | [wiki: Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc); [wiki: Bloody War](https://godfather5f.fandom.com/wiki/Bloody_War) |

**How the percentages combine** (the only fan statement found, Kabam era)
- Muscle adds "5% x Level", "based on from the unit own attack". Then "armor % is based on the unit Attack and research % combined as the unit total attack + Armor % = total attack" ([godfatherff blog: Advance Tips](http://godfatherff.blogspot.com/2011/12/how-to-play-advance-tips.html), 30 Dec 2011).
- Read literally, research and armour **compound**: attack = base × (1 + 5% × Muscle) × (1 + armour %).
- No source says how the later buffs (advisors, Boxing, boosts, Guest House) combine. They may add to these or multiply them.

#### 3.5 Casualties, jail and bail

**Kabam-era rules** (Bailout FAQ, quoted on [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes), [K])
- Jail is viewed in the Mansion's "Bail" tab. Bail is paid in cash or diamonds, and the cost depends on the unit's respect value.
- The jail holds 2,000 units. When it is full, "the lowest level Units that are currently imprisoned will be replaced with the newly incarcerated Units".
- The share jailed depends on Mansion level: a level-10 Mansion jails 20% of units lost. The FAQ also says "Like your maximum jail capacity, this depends on the level of your Mansion".
  - That implies capacity also scaled with the Mansion in the Kabam era.
  - The later GF5FCalc model has no Mansion term in jail size (**era conflict**).
- **Who goes to jail first:** "Higher level Units will be sent to jail before lower level Units. If you lose both Professionals and Thugs in battle, the Professionals will go to jail while the Thugs will die."
- **Overflow example:** with a 100-unit jail holding 50 Professionals and 50 Thugs, losing 50 more Professionals jails those Professionals and removes the Thugs.
- Goons, Couriers, Delivery Trucks and defensive units are never jailed.

**What can never be jailed**
- Non-trainable Special Attack, Band, Outlaw and Specialist troops "never go to jail" unless the matching Bail Order is active. In practice they are lost for good when they die.
- Defensive units, the Moneyman and the Freight Train are never jailed.
- Sources: [wiki: Hit Squad](https://godfather5f.fandom.com/wiki/Hit_Squad); [wiki: Clyde](https://godfather5f.fandom.com/wiki/Clyde); [wiki: Bodyguard](https://godfather5f.fandom.com/wiki/Bodyguard).

**Mansion and Hideout effects**
- Mansion: jailed share +2% per level (L13 = 26%).
- Mansion L14/15/16 reduce bail cost by 2% / 4% / 6%.
- Hideout L14–15 also reduce bail cost.
- Sources: [wiki: Mansion](https://godfather5f.fandom.com/wiki/Mansion); [wiki: Hideout](https://godfather5f.fandom.com/wiki/Hideout).

**RockYou-era jail model** (reconstructed from [GF5FCalc jailcalc](https://www.gf5fcalc.com/jailcalc), last updated Nov 2017, using its select-option values and calculator endpoint)
- **Jail size** = (2,000 + 250 × Bureaucracy level + Σ over all hoods 100 × (Safe House level − 1) + Hideout bonus) × (1 + council "Increased Jail Size" %).
  - Bureaucracy: the calculator offers levels 0–25; the wiki says the research maxes at 10 ([wiki: Bureaucracy](https://godfather5f.fandom.com/wiki/Bureaucracy)).
  - The Hideout bonus counts only hideouts in the attacking hood: each L10 hideout +25, L11 +100, L12 +250, L13 +500, L14 +750, L15 +1,000, L16 +1,250 … L20 +2,250, L25 +3,500, L33 +5,500. That is 250 × (level − 11) from L12 up.
  - Safe Houses are expansion buildings ([wiki: Safe House](https://godfather5f.fandom.com/wiki/Safe_House)).
- **Jail ratio** (% of lost units jailed) = 2% × Mansion level (L33 = 66%) + Σ over hoods 0.5% × (Law Firm level − 1) + your Jail Buff − the opponent's Jail Debuff.
  - Jail Buff and Jail Debuff are Law-seat advisor bonuses. Murder Inc garrisons carry jail debuffs (−25% to −90% in the Bloody War).
- **Bail wave:** the most "meat" troops worth adding = jail size × 100 / ratio − jail size.
  - Example: a 2,000-unit jail at a 20% ratio is filled by losing 10,000 units, so up to 8,000 cheap units can pad the wave.
  - The calculator "calculates your perfect bail wave, and can also calc meat troops for a custom wave".
- The calculator covers these hoods: First Neighborhood; GV, Brooklyn, Park Avenue and Atlantic City (East and West); Chinatown; Harlem; Little Italy; Queens. Buildings go up to level 33.

#### 3.6 Loot
- **What attacks can win** ([wiki: FAQs](https://godfather5f.fandom.com/wiki/FAQs); [wiki: Attack](https://godfather5f.fandom.com/wiki/Attack); [wiki: Gang Drops](https://godfather5f.fandom.com/wiki/Gang_Drops)):
  - Gangs: "a chance to receive Armory Items, Cash, Resources, and Bonds", plus advisors, favors or kickbacks.
  - Cityscapes: you "gain control of that tile and increase your Resource production".
  - Players: "can net you resources, often millions of times more than what gangs can give you".
- **Carrying capacity** = Σ unit load. Thugs, Arsonists, Demolitionists and Bruisers carry 300 each; most later troops 150; Courier 2,000; Delivery Truck 50,000; Freight Train 250,000.
  - Transport units do not die before the combat units, so they are "recommended … because when you attack eg. gang lvl 9 with 1000 PROs they aren't able to carry so much resources" ([wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes)).
- **Protection from looting** ([wiki: Warehouse](https://godfather5f.fandom.com/wiki/Warehouse); [wiki: Capacity](https://godfather5f.fandom.com/wiki/Capacity); [wiki: Cash](https://godfather5f.fandom.com/wiki/Cash)):
  - The Warehouse protects $200,000 cash and 100,000 of each resource per level up to L9 ($1.9M / 900k).
  - L10: $2M / 1M. L11: $2.2M / 1.1M.
  - Capacity research adds +5% protection per level.
  - A hood can store at most $2,147,000,000 (the 32-bit integer cap).
- **Turf War loot.** Surviving troops returning from The Tower and Wall Street "have a chance to bring home stolen and valuable Loot" ([wiki: The Tower](https://godfather5f.fandom.com/wiki/The_Tower)).

#### 3.7 Respect and power accounting
- **Training.** Each unit trained earns base respect (RP) and power (PP), listed in the section 2 tables.
  - Training respect is lost when the unit dies; this rule dates from 16 Nov 2011 ([wiki: Respect](https://godfather5f.fandom.com/wiki/Respect)).
  - Power is lost on death but not on sacrifice ([wiki: Power](https://godfather5f.fandom.com/wiki/Power)).
- **Killing.**
  - PvP kills give "pvp respect" ([wiki: Attack](https://godfather5f.fandom.com/wiki/Attack)).
  - Enemies killed only by Barbed Wire or Booby Traps give no respect ([wiki: Barbed Wire](https://godfather5f.fandom.com/wiki/Barbed_Wire)).
  - Respect for killing Super-Troops "is dependent on the combat stats of the troop, so troops with higher level attire will grant more respect". Kabam said the change was meant to "decrease the effectiveness of the 'boosting' strategy" ([wiki: Super-Troops](https://godfather5f.fandom.com/wiki/Super-Troops)).
- **PvE.**
  - Gang respect: L4 +1 … L10 +136 (section 4).
  - In the Bloody War, Murder Inc respect was MI1 10 / MI2 50 / MI3 500 / MI4 10,000 / MI5 500,000.
  - Cityscapes pay respect every 6 hours while held. The Mansion adds +3% cityscape respect per level from L2.
- **Sacrifice:** 50% of base RP plus an arena-level bonus (section 2.7).
- **Respect multipliers** used by [GF5FCalc rpcalc](https://www.gf5fcalc.com/rpcalc) [R]:
  - tournament multiplier ×1–×4 (×5 in the Albern calculator);
  - Turf bonus 0 / 2.5 / 5 / 10 / 20%;
  - gold-set armory bonus 0.5–50% (ladder in 2.8);
  - temporary items Don's Regard +8%, Don's Esteem +15%, Don's Honor +25%;
  - council training bonus;
  - per-class and per-line % bonuses from advisors.
  - The training endpoint returns base RP × multipliers (100 base → 100 with no bonuses; GF5FCalc probe).

#### 3.8 Leaders: Council Room, advisors and Don's Decrees

**Seats and how advisors are obtained**
- There are nine seats: War, Defense, Trade, Sabotage, Respect, Assault, Tactics, Barricade, Law. Seats "used to cost 25 diamonds" each, except War ([wiki: Council Room](https://godfather5f.fandom.com/wiki/Council_Room), Sep 2017 [R]).
- Attacking a level 6+ gang or any Murder Inc can award a random advisor, excluding Tactics. MI4 can award Tactics.
- Advisors "can be 'promoted' to give five bonuses and upgraded to increase the percentage of the bonuses".

**Seat roles** (from the wiki)
- War: attack and health.
- Defense: health, or Il Cugino cooldown.
- Trade: "march speed, march size, jail size, health and attack".
- Sabotage: enemy debuffs, versus players only.
- Respect: respect bonuses.
- Assault: crit chance (+100% attack for that battle).
- Tactics: buffs to specific troop types.
- Barricade: a chance for non-entrenching troops to get +100% health.
- Law: no description on the wiki. GF5FCalc shows jail buff, jail size, influence, march size and jail debuff.

**Upgrading with Don's Decrees**
- Decrees upgrade advisors from level 1 to 18.
- "Using a decree gives the Advisor a 100% chance of upgrading to the next level. Be careful, your Advisor could be jailed which will prevent it from upgrading. The decree will not be used, however, you will either have to wait out the time or use diamonds to free the Advisor."
- A "+N" decree works for any level up to N.
- Decrees come mainly from mystery boxes and limited store sales ([wiki: Don's Decree](https://godfather5f.fandom.com/wiki/Don%27s_Decree), 2016).

**Scaling** ([GF5FCalc advisors](https://www.gf5fcalc.com/advisors), "improved 20/11/2017"; [GF5FCalc bonuscalc](https://www.gf5fcalc.com/bonuscalc))
- An advisor bonus at level n = tier base × n(n+1)/2. The level selector runs 1–40.
- Example: Attack Buff (All) tier V, base 1%: L10 = 55%, L17 = 153%, L18 = 171%.
- Tier bases:
  - Attack/Health Buff (All): I 0.2, II 0.35, III 0.5, IV 0.75, V 1, VI 1.25, VII 1.5.
  - March Size: I 0.1, II 0.125, III 0.15, IV 0.175, V 0.2, VI 0.25. March Speed V: 0.175.
  - Jail Size: IV 0.15, V 0.175.
  - Jail Buff: I 0.01, II 0.012. Jail Debuff (All): II 0.115, III 0.13.
  - Decreased Upkeep: V 0.175, VI 0.2.
  - Resource Production V: 3.
  - Influence (flat, not %): I 250, II 350.

**Full advisor list** (base values, ×n(n+1)/2; [GF5FCalc advisors](https://www.gf5fcalc.com/advisors) [R]; wiki advisor pages agree where they exist)

| Seat | Advisor | Five bonus lines (tier = base %) |
|---|---|---|
| War | Helene Rockfeller | Health All I 0.2, II 0.35, III 0.5, IV 0.75; Attack All V 1 (17 daily tokens) |
| War | Luther Lonergan | Jail Size V 0.175; Health All III 0.5, IV 0.75; Attack All IV 0.75, V 1 |
| War | Arseny "The Arsenal" Mirksov | March Size V 0.2; Health All V 1 ×2; Attack All V 1 ×2 |
| War | Trish "Cavalry" Lin | Attack Super Troops V 0.145; Health All VI 1.25, V 1; Attack All V 1.25, VI 1 |
| War | Bronson "The Hood" Pham | Made Men Attack V 1.65, Health V 1.65; Health All V 1; Attack All VI 1.25, V 1 |
| War | Gerald "The Action" Radanko | Attack Debuff All V 1; Health Debuff All V 1; Health All VI 1.25; Attack All VI 1.25; March Size VI 0.25 |
| War | Laura "Leftie" Testa | Attack All VII 1.5, VI 1.25, V 1; Health All VII 1.5, VI 1.25 |
| Defense | Vincent De Palma | Attack All I 0.2, II 0.35, III 0.5, IV 0.75; Health All V 1 |
| Defense | Aradia "The Siren" Roselli | March Size IV 0.175; Attack All III 0.5, IV 0.75; Health All IV 0.75, V 1 (21 daily tokens) |
| Defense | Alex "The Director" Rosesello | Jail Size V 0.175; Health All V 1 ×2; Attack All V 1 ×2 |
| Defense | Jackie "Last Chance" Fong | Jail Size V 0.175; Health All V 1 ×2; March Size V 0.2; Attack All V 1 |
| Defense | Aniello Caifano | Imperial Raid Health IV 0.2 ×2; Health All VI 1.25, V 1; Attack All V 1 |
| Trade | Eileen Hu | March Size I 0.1, II 0.125, III 0.15, IV 0.175; March Speed V 0.175 (wiki: all five March Size; 17 daily tokens) |
| Trade | Sean "Bambino" Lorenzetti | March Size II 0.125, III 0.15, V 0.2; March Speed V 0.175; Resource Production V 3 |
| Trade | Greg "Books" Eichner | March Size V 0.2 ×2; Health All V 1; Attack All V 1; March Speed V 0.175 |
| Trade | Joel "Babyface" Meier | March Size V 0.2 ×2; Jail Size V 0.175 ×2; Decreased Upkeep V 0.175 |
| Trade | Molli "Golden" Kraus | March Size IV 0.175, V 0.2, VI 0.25; Health All V 1; Attack All V 1 |
| Trade | Salvatore "Fat Sally" Accordo | March Size VI 0.25, V 0.2, VI 0.25; Decreased Upkeep VI 0.2; Attack All VI 1.25 |
| Sabotage | Jamie Radzinni | Attack Debuff Albern II 0.08, Il Cugino II 0.055, All III 0.5; Health Debuff All III 0.5; Super-Troops V |
| Sabotage | Mark "Master Plan" Chan | Attack Debuff Albern IV 0.14, Il Cugino IV 0.105, All IV 0.75; Health Debuff All IV 0.75; Health Debuff Super Troops IV 0.115 |
| Sabotage | Michael "Soft Hands" Brozagna | Attack Debuff Albern V 0.17, Il Cugino V 0.13, All V 1; Health Debuff All V 1; Attack Debuff Super Troops V 0.145 |
| Sabotage | Danny "The Vandal" Chevalier | Attack Debuff Damage V 1.3, Shock V 1.65, All V 1; Health Debuff All V 1; Health Debuff Super Troops V 0.145 |
| Respect | Sloane Dietrich | Training respect: Damage II 0.28, Health II 0.28, Damage-Support III 0.41, Health-Support III 0.41, Operative IV 0.54 |
| Respect | Giada Valenti | PvE II 0.15; Exchange III 0.8; Albern Equipment II 0.65; Cousin Attire II 0.65; Council Room IV 0.85 |
| Respect | Roger "Six String" Ciasco | PvE III 0.2; PvP IV 0.15; Training III 0.125, IV 0.15, V 0.2 |
| Respect | Gio "The Nuisance" Fastidio | PvE IV 0.3; Council Room IV 0.85; Training III 0.125, IV 0.15, V 0.2 |
| Respect | Chris "Big Tuna" Riccardo | PvE IV 0.3, V 0.4; Training IV 0.15 ×2, V 0.2 |
| Respect | Evelyn "Velvet Glove" Rosario | PvE IV 0.3; PvP IV 0.15; Training IV 0.15, V 0.2 ×2 |
| Assault | Bryan "Think Tank" Ho | Quick Draw chance: All II 0.05, Shock II 0.09, Operative III 0.09, Health III 0.09, Balance III 0.09 |
| Assault | J.T. "Hangman" Raimondo | Quick Draw: All IV 0.1, Shock IV 0.19, Damage V 0.15, Health V 0.15, Defence V 0.15 |
| Assault | Johnny "Hammer" Guerrero | Quick Draw: All V 0.125, Shock V 0.24, Entrenching V 0.15, Damage V 0.15, Health V 0.15 |
| Assault | Russel "The Merciless" Barker | Quick Draw: All VI 0.15, Specialists V 0.2, Defence VI 0.18, Damage VI 0.18, Operative V 0.15 |
| Assault | Theresa Garafola | Imperial Raid Health IV 0.2; Imperial Raid Attack III 0.15; Quick Draw All V 0.125, Damage IV 0.12, Defence V 0.15 |
| Tactics | Lisa "Conductor" Aquino | Band Health V 1.65, Band Attack V 1.65; Damage Attack V 1.3, Damage Health V 1.3; La Cugina Attack VI 0.28 |
| Tactics | Ignazio "The Fox" Morello | Made Men Health II 0.75, Attack II 0.75; Made Men Health Debuff I 0.45, Attack Debuff I 0.45; Specialists Attack II 0.75 |
| Tactics | Rudolph "Rudy" Santora | Attack Il Cugino VI 0.155, La Cugina VI 0.28, Albern VI 0.2, Albern V 0.17; Health Il Cugino V 0.13 |
| Barricade | Sergio "Road Block" Alonzo | Barricade chance: All III 0.075, Entrenching III 0.14, Damage III 0.09, Health IV 0.12, Defence IV 0.12 |
| Barricade | Stavros "Stabby" Vardalos | Barricade chance: All IV 0.1, Entrenching IV 0.19, Health III 0.09, Damage IV 0.12, Defence IV 0.12 |
| Barricade | Howard "Big" Hughes | Barricade chance All V 0.125; Health All III 0.5; Defence Health IV 1.05; Health Debuff All III 0.5; Attack Debuff All III 0.5 |
| Law | Arlyne "Laconic" Hills | Jail Buff I 0.01; Jail Size IV 0.15; Influence I +250 (flat); March Size III 0.15; Jail Debuff All II 0.115 |
| Law | Carmine "Chuckie" LaRossa | Jail Buff II 0.012; Jail Size V 0.175; Influence II +350; March Size IV 0.175; Jail Debuff All III 0.13 |
| Senator (GF5FCalc only) | Joe "Mad Dog" Guaracci | Big Shots Attack I 0.25, Health I 0.25; Special Armory Attack I 0.01432, Health I 0.01432; Gold Armory Attack II 0.01733 |
| Senator (GF5FCalc only) | Dominic Cullota | Imperial Raid Attack V 0.3, Health V 0.3, Attack IV 0.2; Big Shots Health III 0.8, Attack III 0.8 |

#### 3.9 Super-Troops (the hero-like units)

**The three Super-Troops**
- **Il Cugino**: unlocked with Doria Airport. Described as the most powerful; cannot defend; gear is managed in the Sky Lounge.
- **La Cugina**: unlocked with the First Neighborhood West Expansion. She spies when sent alone and can poison targets' health.
- **The Albern**: a car. It needs Keys to the Albern (5 daily tokens) and Garage 10. It can defend and reveals spies.
- Sources: [wiki: Super-Troops](https://godfather5f.fandom.com/wiki/Super-Troops), 2015; [wiki: Il Cugino](https://godfather5f.fandom.com/wiki/Il_Cugino); [wiki: La Cugina](https://godfather5f.fandom.com/wiki/La_Cugina); [wiki: The Albern](https://godfather5f.fandom.com/wiki/The_Albern).

**Cooldowns**
- Each has a cooldown after battle. It is shorter if the troop survives.
- "If the Albern survives Defending a location then it still has a Cooldown Time of 0". If it is killed, it gets the increased cooldown.
- Cousins riding in a killed Albern count as dead.
- La Cugina's Suite **Bench** cuts her cooldown 1% per level ([wiki: First Neighborhood West Expansion](https://godfather5f.fandom.com/wiki/First_Neighborhood_West_Expansion)).

**Attire** (Cousins; [wiki: Attire](https://godfather5f.fandom.com/wiki/Attire); [wiki: Sky Lounge](https://godfather5f.fandom.com/wiki/Sky_Lounge))
- Il Cugino's slots: Hat, Pants, Ring, Shirt, Shoes, Watch, Weapon. La Cugina's: Brooch, Dress, Earrings, Gloves, Hat, Shoes, Watch.
- Attire raises health and attack and lowers cooldown.
- Upgrade costs:
  - levels 1–10: time only;
  - levels 11–15: a lesser medallion;
  - levels 16–20: a greater medallion.
- The maximum attire level is the Sky Lounge or Suite level. Level 11 unlocks an extra bonus.
- Slick Stitch tailoring adds +5–50%.
- Attire drops from level 6+ gangs and Murder Inc, but only if the Cousin is present and survives. MI1 drops tiers 1–3; MI2 and MI3 drop tiers 3–5.

**Car Parts** (Albern; [wiki: Car Parts](https://godfather5f.fandom.com/wiki/Car_Parts))
- Parts and what they boost: Grill (attack), Body (health), Tires (cooldown), Hood Ornament (march size), Driver (attack), Roof (critical hit).
- Upgrade costs:
  - levels 1–5: time;
  - levels 6–10: a Bronze toolbox;
  - levels 10–15: Silver;
  - levels 15–20: Gold.
- A full set adds a crit bonus.
- The Albern levels up through XP or Cole's Motor Oil. From Albern level 5 the Cousins can ride inside: their stats are added and crit chance rises.

**Counters and respect**
- Hard counters: Romeo (vs La Cugina), Man-Eater (vs Il Cugino), Car Bomber (vs Albern) at +200%; Mastermind (defence) at +50% vs all three; Sabotage advisors' Super-Troop debuffs.
- GF5FCalc's Albern calculator computes respect from Car Part levels 2–20 with the same multipliers as other respect ([GF5FCalc alberncalc](https://www.gf5fcalc.com/alberncalc)).

### Inferences

**A reconstructed battle model.** No source gives the battle formula, so this is a best guess for design use, not a fact. The evidence fits a priority-layered model that resolves in exchanges ("rounds"). Gamelytic's 2012 advice implies a second round happens when your total attack cannot wipe out the enemy's total health in the first, and you take more losses in it. The number of rounds is unknown. The model:
1. Compute each side's effective attack and health per troop type. Apply research, gear, advisor and boost percentages, then the counter (+50% / +200%), support (+50%), operative (−50%) and proc (+100%) modifiers for the troop types present.
2. Each side's damage goes first into the defender's Wall health pool if it has one, then into the enemy troops in priority order:
   - Specialists' targets first;
   - on defence, Leather Head first;
   - then ordinary combat units, apparently cheaper or lower-tier first given the "use cheaper units" advice;
   - then transports;
   - Made Men, the Jazz Man, the Getaway Driver and bosses last;
   - the Freight Train very last.
3. Dead units are removed. A share given by the jail ratio is moved to jail if it is a jailable type; the rest is lost.
4. The winner's survivors carry loot up to their load, minus the defender's protected stock.

The random element is small. Players still took occasional losses on "safe" gang attacks, and "always a loss past 7".

**Why the "bail wave" works.** The jail ratio applies to all lost units, and the jail fills before high-value units are lost. A player can therefore pad an attack with exactly (size × 100 / ratio − size) cheap troops, so that every expensive loss is still recoverable. This is the central optimisation of late-game PvP. For a new game, a capped, percentage-based "arrested, not dead" pool with paid bail is a proven sink. So is a stance toggle (defending vs hidden) that decides whether a home army fights.

**Advisor growth.** n(n+1)/2 scaling makes advisors grow quadratically. A tier-V "+1%" line reaches +171% at level 18, the limit of Don's Decrees. That is a strong late-game power curve, which suggests the late game was balanced around stacked percentages far larger than unit base stats.

### Gaps
- No exact damage formula, round count, random range or target-selection rule was found in the wiki, talk pages or fan tools.
- Bail price per respect point is not given anywhere.
- The share of a defender's unprotected resources that one attack can take, other than the load limit, was not found.
- Super-Troop base stats and cooldown durations were not found.
- Advisor promotion costs and the advisor-jail timer were not found.

---

## 4. What PvE content existed, and what did each tier contain and reward?

### Takeaway

PvE meant fixed NPC tiles on the shared map, plus a raid tower and events:

| Content | What it is | What it gives |
|---|---|---|
| **Gangs, levels 1–10** | NPC garrisons from 5 Thugs (L1) to 440 Enforcer / Tommy Gunner / Professional troops (L10) | Fixed resource loot ($8.4k → $2.27M total), respect from L4 (+1 → +136), Armory items, neighbourhood bonds and, from L6, advisors |
| **Cityscapes, levels 1–10** | Same garrisons as gangs; can be **occupied** (as many as your Mansion level) | +5% production per CS level; respect every 6 hours |
| **Murder Inc, levels 1–4** (L5 only during events) | Fortified tiles: MI1 11,000 troops at +50% → MI4 42,000 at +500% | Bearer Bonds, high-tier armory, advisors, Favors, Kickbacks, Appointments, Decrees and Super-Troop attire |
| **Imperial States Building** | A 10-floor raid. One attack per 10 hours; floors buffed +120% → +155% or more; bosses on floors 5, 8 and 10 | Floor 10 guarantees the Penthouse Mystery Box |
| **Turf War** (The Tower, Wall Street) | King-of-the-hill landmarks held by player armies, reset at random times | – |
| **Tournaments and events** | E.g. the Bloody War (Jan 2017), with Murder Inc 5 at 875,000 troops and +1,250% | Respect multiplied ×2–×5 |

### Cited Findings

#### 4.1 Gang and Cityscape garrisons (identical by level)
Source: [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes), 2014 [K]. "Cityscapes = same troops as gang same level".

| Level | Thug | Arsonist | Demolitionist | Bruiser | Hitman | Enforcer | Tommy Gunner | Professional | Total |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | – | – | – | – | – | – | – | 5 |
| 2 | 10 | 5 | – | – | – | – | – | – | 15 |
| 3 | 15 | 10 | 5 | – | – | – | – | – | 30 |
| 4 | 50 | 20 | 10 | 5 | – | – | – | – | 85 |
| 5 | 100 | 75 | 30 | 10 | 5 | – | – | – | 220 |
| 6 | – | – | – | 75 | 25 | 5 | 5 | 10 | 120 |
| 7 | – | – | – | – | – | 10 | 10 | 35 | 55 |
| 8 | – | – | – | – | – | 20 | 20 | 70 | 110 |
| 9 | – | – | – | – | – | 40 | 40 | 140 | 220 |
| 10 | – | – | – | – | – | 80 | 80 | 280 | 440 |

#### 4.2 Loot and respect per gang or cityscape win
Source: [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes). [wiki: Cash](https://godfather5f.fandom.com/wiki/Cash) agrees, apart from $3,374 vs $3,375 at L1.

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

**Murder Inc cash rewards** ([wiki: Cash](https://godfather5f.fandom.com/wiki/Cash)): MI1 $5,000,000; MI2 $10,000,000; MI3 $15,000,000.

#### 4.3 Drops from gangs

**Item, bond and token drops**
- Every gang level drops weapons (Armory items).
- L6–7 drop East bonds (GV and Brooklyn); L9–10 drop Don's Blessing ([wiki: Gang Drops](https://godfather5f.fandom.com/wiki/Gang_Drops), 2017).
- Level 6+ gangs also have "a chance of a Greenwich Village bond" ([wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes)).
- Bonds come from "level 6-10 gangs and more commonly from all Murder Inc." ([wiki: Bonds](https://godfather5f.fandom.com/wiki/Bonds)).
- After a won gang attack the loot "may include armory items, bonds, advisers, favors, or kickbacks" ([wiki: FAQs](https://godfather5f.fandom.com/wiki/FAQs)).
- Advisors drop from level 6+ gangs and any Murder Inc ([wiki: Council Room](https://godfather5f.fandom.com/wiki/Council_Room)).
- Super-Troop attire drops from L6+ gangs only if the Cousin went along and survived ([wiki: Attire](https://godfather5f.fandom.com/wiki/Attire)).

**Farming advice from the same page** [K]
- "Farming 1 is a waste"; "keep farming Lvl2 until you have Tommy Guns then move to Lvl 3-5 until you have professionals".
- "From level 6 and beyond bail-out option should be used for minimum losses."

#### 4.4 Loss-free attack recipes
Source: [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes), 2014 [K]. Cells are "returned / sent".

| Gang level | Troops sent (returned / sent) | Medicine / Muscle research | Armory set |
|---|---|---|---|
| 1 | 5/5 Arsonists | 11 / 11 | Gold 2 |
| 2 | 5/5 Demolitionists + 5/5 Bruisers | 11 / 11 | Gold 2 |
| 3 | 10/10 Hitmen + 10/10 Enforcers + 10/10 Tommy Gunners | 11 / 11 | Gold 3 |
| 3 | 20/20 Arsonists + 5/5 Hitmen | 9 / 9 | Gold 2 |
| 3 | 10/10 Enforcers + 20/20 Tommy Gunners | 11 / 11 | Gold 3 |
| 4 | 9/10 Hitmen + 10/10 Enforcers + 20/20 Tommy Gunners | 11 / 11 | Gold 3 |
| 5 | 27/30 Enforcers + 30/30 Tommy Gunners | 11 / 11 | Gold 3 |
| 5 | 155/155 Tommy Gunners | 11 / 12 | Gold 3 |
| 6 | 69/70 Professionals | 14 / 14 | Gold 5 |
| 7 | 103/103 Butchers | 14 / 14 | Gold 6 |
| 8–10 | no loss-free recipe recorded | – | – |

**Player reports** (talk pages, 2012) [K]
- 45 Snipers or 100 Assassins clear L6 without loss.
- "always a loss past 7".
- Links are in section 3.3.

#### 4.5 Cityscapes (holdable PvE tiles)
- Cityscapes are "objects found all throughout the city screen that as a player, you can occupy to give you bonuses". Output depends on CS level and on how long you hold it: "usually 5% per level of the cityscape".
- After holding one "for more than 6 hours, you can collect Respect from each cityscape you have". Higher levels give more.
- Kabam changed cityscapes "in an attempt to increase the pvp action" ([wiki: Cityscapes](https://godfather5f.fandom.com/wiki/Cityscapes), 2014 [K]).
- Number held = Mansion level. Cityscape respect +3% per Mansion level from L2. A further −3% per level applies to a cityscape timer, probably the 6-hour collection timer ([wiki: Mansion](https://godfather5f.fandom.com/wiki/Mansion)).
- Other players can attack your cityscapes. Holding a tile is how "troops contribute to the cash flow" ([Talk:Gangs & Cityscapes (talk page, Jan 2012)](https://godfather5f.fandom.com/wiki/Talk%3AGangs_%26_Cityscapes/%40comment-90.215.191.84-20111224165156/%40comment-96.228.0.40-20120122120236)).

#### 4.6 Murder Inc
Source: [wiki: Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc), 2018 [R], unless noted.

| Tier | Garrison (default) | Built-in bonus | Notable drops | Locations |
|---|---|---|---|---|
| MI1 | 11,000: 1,000 Smugglers, 1,000 Bartenders, 3,000 Butchers, 3,000 Assassins, 3,000 Black Widows | +50% attack and health | Attire tiers 1–3; bonds; advisors; $5M | Many (e.g. 595/131, 554/47). A 2013 talk-page list has ~200 MI1 sites |
| MI2 | 13,410: 3,000 Crooked Cops, 3,100 DRC, 3,560 Gumshoes, 2,000 G-Men, 1,750 Highbinders | +100% | Attire tiers 3–5; Brooklyn bonds; Appointments (100); $10M | e.g. 36/158, 85/21; ~99 sites (2013 list) |
| MI3 | 22,000: 2,500 each Bookie, DRC, Split, Snip, Patch; 3,000 Misses Neat; 3,500 Haul; 3,000 Delivery Bombers | +250% | Bearer Bonds, level-13 armory, advisors (War, Defense, Debuff, Trade), Favors, Kickbacks (500/1,000), Appointments (250–500), Tributes, Don's Decrees; $15M | e.g. 91/744 |
| MI4 | 42,000: 3,500 Bootleggers, 3,500 Gravediggers, and 5,000 each of Mastermind, Romeo, Man-Eater, Snip, Haul, Patch, Neat | +500% | "Item drop only every 4 hours". Bearer Bonds, Don's Permit, Grudges, Sanctions, 1-hour Bail Orders (Special Attack, Band), Kickbacks, Appointments, advisors (including Respect and Tactics), Park Avenue East permits, Little Italy deed and East Expansion | Exactly 8 per server, the same on every server: 2/513, 73/55, 191/27, 285/359, 501/549, 604/29, 656/285, 683/673 (confirmed by the [GF5FCalc pvelocator](https://www.gf5fcalc.com/pvelocator) probe) |
| MI5 | Only during the Bloody War (see 4.7) | – | – | 8 per server. Wiki: 6/50, 37/451, 310/178, 359/633, 381/47, 683/407, 688/341, 715/602. GF5FCalc: 383/407 and 6/40 instead of 683/407 and 6/50 (**conflict**) |

**Kabam-era Murder Inc garrisons** (talk pages, Aug 2012) [K]
- MI1 was "Butchers: 70, Snipers: 270, Professional: 835" ([Talk:Murder Inc (talk page)](https://godfather5f.fandom.com/wiki/Talk%3AMurder_Inc/%40comment-1708737-20120818233154)).
- MI2 was "Smugglers: 315, Doctor: 315, Black Widow: 1250, Undertaker: 315, Assassin: 1250" ([talk page](https://godfather5f.fandom.com/wiki/Talk%3AMurder_Inc/%40comment-189.203.203.189-20120821175116)).
- Garrisons were raised by 2018.
- A 2013 talk list gives MI coordinates up to 739/741 ([Talk:Murder Inc (talk page, Oct 2013)](https://godfather5f.fandom.com/wiki/Talk%3AMurder_Inc/%40comment-217.28.15.25-20131020223336)).

#### 4.7 Bloody War event (4–11 Jan 2017) [R]
Source: [wiki: Bloody War](https://godfather5f.fandom.com/wiki/Bloody_War).
- A 7-day **PvE-only** tournament. It added Murder Inc level 5 and "also brought Law into the game".
- Respect per kill tier: MI1 10, MI2 50, MI3 500, MI4 10,000, MI5 500,000.
- During the event every MI tier was "heavily reinforced" with extra health, attack, debuff and Law (jail-debuff) boosts:

| Tier | Troops | Buff | Debuff on attacker | Jail debuff |
|---|---|---|---|---|
| MI1 | 35,500 | +250% | −150% | −25% |
| MI2 | 80,000 | +350% | −300% | −35% |
| MI3 | 155,000 | +650% | −410% | −50% |
| MI4 | 620,000 | +900% | −750% | −75% |
| MI5 | 875,000: 250,000 Crooked Cops; 100,000 Captains; 100,000 Masterminds; 75,000 each Bonnie, Clyde, Getaway Driver; 50,000 each Gravedigger, Bootlegger, Jackie, Albert | +1,250% | −1,250% | −90% |

#### 4.8 Imperial States Building (raid tower)
Sources: [wiki: Imperial States Building](https://godfather5f.fandom.com/wiki/Imperial_States_Building), 2018; [wiki: Imperial States Building Troops](https://godfather5f.fandom.com/wiki/Imperial_States_Building_Troops), 2017.

**Rules**
- Each player "can attack once every 10 hours for a chance of winning a prize".
- There are up to 10 floors, "from 60 Black Widows on level 1 to 1,000 each Pulitori on level 10". Bosses fight on floors 5, 8 and 10.

**Floors**

| Floor | Buff (Troops page) | Garrison (Troops page) | Garrison (ISB page, where different) |
|---|---|---|---|
| 1 | +120% attack and health | 32 Assassins, 35 Black Widows | 32 + 33 |
| 2 | +125% | 64 Assassins, 65 Black Widows | 63 + 69 |
| 3 | +130% | 143 Assassins, 135 Black Widows | 125 + 144 |
| 4 | +135% | 294 Assassins, 250 Black Widows | 293 + 289 |
| 5 | +140% | 355 Assassins, 361 Black Widows + boss Harry "Pittsburgh Phil" Strauss | 337 + 372 + Strauss |
| 6 | +145% | 550 Assassins, 570 Black Widows, 263 Smugglers, 281 Undertakers | 585 / 556 / 287 / 281 |
| 7 | (not listed) | – | 356 Doctors, 364 Loan Sharks, 411 Smugglers, 402 Undertakers |
| 8 | +155% | 682 Doctors, 713 Loan Sharks, 632 Smugglers, 628 Undertakers + boss Jackie "Legs" Diamond (429,885 HP / 85,977 atk) | – |
| 9 | not listed | – | – |
| 10 | not listed | ~1,000 of each Pulitori + boss Albert "The Mad Hatter" Anastasia (526,500 HP / 105,300 atk) | – |

**Rewards**
- "If you beat the 10th Floor … you are guaranteed to win the Penthouse Mystery Box".
- It gives "a chance to win Don's Blessing, Don's Sanctions, Don's Grudges, bundles of Kickbacks or Appointments, bundles of Pulitori, Johnny Law or Clean Up Crew Troops, Don's Armory Items, Speed Ups, War, Trade or Defense Advisors or even the Jackie 'Legs' Diamond Avatar".
- Bosses "take damage last".
- Boss pages: [wiki: Jackie "Legs" Diamond](https://godfather5f.fandom.com/wiki/Jackie_%22Legs%22_Diamond); [wiki: Albert "The Mad Hatter" Anastasia](https://godfather5f.fandom.com/wiki/Albert_%22The_Mad_Hatter%22_Anastasia).
- Several advisors carry "Imperial Raid" attack or health buffs that apply only here ([GF5FCalc advisors](https://www.gf5fcalc.com/advisors)).

#### 4.9 Turf War landmarks: The Tower and Wall Street
- **The Tower** sits at 563/19 and is "one of the buildings associated with Turf Wars" ([wiki: The Tower](https://godfather5f.fandom.com/wiki/The_Tower)). It works "like King of the Hill":
  - When a family takes control of The Tower it receives "a Respect bonus and the opportunity to reinforce it with their troops". Longer control means a higher bonus.
  - The building resets "at random times of the day". On reset, "every participating players surviving troops are returned … [and] have a chance to bring home stolen and valuable Loot".
  - One family cannot hold both The Tower and Wall Street. Each level of the building is a separate player's army ([wiki: Wall Street](https://godfather5f.fandom.com/wiki/Wall_Street)).
- The Attack page lists the landmarks as the Tower and Wall Street (respect and a mystery box) and the ISB (Penthouse box) ([wiki: Attack](https://godfather5f.fandom.com/wiki/Attack)).

#### 4.10 Tournaments
- Tournaments arrived in late 2012. They ran 2–4 days, used respect categories, had ×2 to ×5 multipliers and 2–7 prize tiers ([wiki: Tournaments](https://godfather5f.fandom.com/wiki/Tournaments), 2014 [K]).
- GF5FCalc's respect calculators take a tournament multiplier of ×1–×4, or ×1–×5 for the Albern ([GF5FCalc rpcalc](https://www.gf5fcalc.com/rpcalc)).

### Inferences
- **Three overlapping PvE ladders:**
  - Gangs: resources plus first drops.
  - Murder Inc: the tokens later troop lines need. MI3 drops Favors, Kickbacks and Appointments; MI2 also gives Appointments; MI4 gives Kickbacks, Appointments and Bail Orders. So the PvE tier partly gates the troop tier. The source of the Made Men "Promotion" token was not found.
  - ISB and Turf War: prestige and boxes.
- **Garrisons always use the previous troop line**, so the counter matrix decides which of your lines can farm which tier:
  - MI1's Femme Fatale and Pulitori are countered by Johnny Law;
  - MI2's Johnny Law by the Clean-Up Crew;
  - MI3's Clean-Up Crew by the Band.
- **Loot per gang level roughly doubles from L7 upward.** For a new game this is a clean template: fixed garrison tables, fixed loot tables, and a percentage-buffed "fortress" tier that gates new unit lines through token drops.

### Gaps
- Cityscape respect amounts per level, and the cityscape timer the Mansion's −3% per level applies to, were not found.
- ISB floors 7, 9 and 10 garrisons and buffs are incomplete. Repeat-attack diamond prices (first-round claim: 5, 10, 15 …) are not in the wiki.
- Murder Inc respect outside the Bloody War, and its respawn timer, were not found.
- Drop rates for any item were not found.

---

## 5. How did the map, marching and protection work in exact terms?

### Takeaway

**The map**
- Each server had one shared square grid of **750 × 750 tiles**, with coordinates written "x/y" and running 0–749.
- A late fan tool measured distance as straight-line (Euclidean) distance that **wraps around the map edges**.
- Gangs, Cityscapes and Murder Inc sat at the same coordinates on every server. Slums, the empty plots that hoods stand on, varied by server and had levels 1–10.

**Neighbourhoods**
- A player owned several neighbourhoods ("hoods") at separate coordinates.
- New hoods were placed on Slums with a deed: 100 bonds = 1 deed. Existing hoods were moved with relocation items.
- Doria Airport could neither attack nor be attacked. Slums could not be attacked.

**Marching**
- March size limits how many units go on one attack. It grows with Logistics research, Apartments, advisors and the Albern's Hood Ornament.
- March time follows the slowest unit's speed, modified by:
  - Carjacking (+10% speed per level);
  - Maneuver (+10% per level toward friendly tiles);
  - East-Expansion buildings (−0.5% march time per level);
  - advisors;
  - the defender's Front Gate (+25% / +50% to the attacker's march time).
- No exact distance-to-time formula was found.

**Protection**
- New players got "a few days" of immunity (2011 review); the exact length was not found.
- After that, protection came from:
  - **Olive Branches**: 12 or 24 h of full immunity that also blocks your own attacks;
  - the **"hidden"** stance for home troops;
  - **Warehouse** floors on lootable resources;
  - the Wall's health pool, defensive units and crew troops in the Guest House;
  - early warning from the Front Gate, Spying research and the Albern.
- No source shows a hood being captured or destroyed.

### Cited Findings

#### 5.0 The three map layers [K]
- A 2012 review: "There are three main maps":
  - the **neighbourhood**, with "factories for resources, hideouts to hire thugs and restaurants to keep your soldiers fighting on";
  - the **estate**, with "the armoury, the workshop, the garage" and research;
  - the **city map**, "from here you can attack rival players for respect and reward".
  - Source: [DevilsMMO review](https://www.devilsmmo.com/review/godfather-five-families-review), 26 Mar 2012, re-fetched.
- **Kabam's pre-launch description** ([Adweek, 25 Aug 2011](https://www.adweek.com/performance-marketing/kabam-announces-the-godfather-five-families-for-facebook-under-paramount-pictures/)):
  - "much larger city blocks that house individual neighborhoods (including the player's)";
  - occupied territory "display[s] the crest of the family that holds it";
  - landmarks are "consistent with 1935-era New York".

#### 5.1 Map size, coordinates and distance
- **Size.** A probe of [GF5FCalc pvelocator](https://www.gf5fcalc.com/pvelocator), which uses map data from early 2019 [R], returned tiles at x and y from 0 to 749 inclusive (e.g. level-10 gangs at 749/746, 0/741 and 734/0; level-10 cityscapes at 0/1 and 747/749).
  - The Oct 2013 talk-page Murder Inc list also runs to 739/741 ([Talk:Murder Inc (talk page)](https://godfather5f.fandom.com/wiki/Talk%3AMurder_Inc/%40comment-217.28.15.25-20131020223336)) [K].
- **Distance.** The locator's distances are Euclidean, rounded, and **wrap across the edges**: from 749/749 the gang at 0/741 is distance 8 (dX 1, dY 8), and from 0/0 the gang at 749/746 is distance 4. Examples: dX 2, dY 12 → 12; dX 126, dY 174 → 215 (probe).
- **Fixed vs per-server tiles.**
  - The locator needs no server for Gangs, Cityscapes and Murder Inc. That fits the wiki's note that "There are 8 MI4s on each server and all are located at the same coordinates on each server" ([wiki: Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc)).
  - **Slums** need a server and carry levels 1–10. Example around 375/375 on the "Capone" server: slums at 367/374 (L9), 378/382 (L5), 372/365 (L10).
- **Servers.**
  - The wiki listed 28 servers in Sept 2014 ([wiki: Servers](https://godfather5f.fandom.com/wiki/Servers)).
  - By the end GF5FCalc tracked seven English servers: Capone, Corozzo, Anastasia, Fiato, Masseria, Simone, Daidone. Its last data update was 17 Feb 2019 ([GF5FCalc coordfinder](https://www.gf5fcalc.com/coordfinder)).
  - Server merges gave every player a free Super Move Bundle ([wiki: Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle)).

#### 5.2 Tile types

| Tile | Rules | Source |
|---|---|---|
| Player hoods | Each player hood has its own coordinates. GF5FCalc's coordinate finder lists "all hoods and cityscapes" per player | [GF5FCalc coordfinder](https://www.gf5fcalc.com/coordfinder) |
| Gangs, L1–10 | NPC; attack for loot | [wiki: Gangs & Cityscapes](https://godfather5f.fandom.com/wiki/Gangs_%26_Cityscapes) |
| Cityscapes, L1–10 | NPC garrison; once taken, held (up to Mansion level) for production and respect; others can attack them | [wiki: Cityscapes](https://godfather5f.fandom.com/wiki/Cityscapes) |
| Murder Inc, L1–5 | Fortified NPC tiles | [wiki: Murder Inc](https://godfather5f.fandom.com/wiki/Murder_Inc) |
| Landmarks | The Tower (563/19), Wall Street, Imperial States Building | [wiki: The Tower](https://godfather5f.fandom.com/wiki/The_Tower) |
| Slums | "can not be attacked, nor reinforced with units, similar to parks". A hood "rests on a slum"; slums are where hoods are placed or moved | [wiki: Slum](https://godfather5f.fandom.com/wiki/Slum) |

#### 5.3 Neighbourhoods: founding, moving and special hoods
- **The hoods and their exclusive troops.** Each hood has expansions and its own exclusive troops. Exclusive troops from the troop pages:

| Hood | Exclusive troops | Other notes |
|---|---|---|
| First Neighborhood (FN) | Trigger Man, Moneyman, La Cugina, Albern | Only FN has the Vault, Exchange, the five Boxing Arenas (East Expansion) and La Cugina's Suite (West Expansion) |
| Greenwich Village | Smuggler, Crooked Cop, Mister Snip; Bootlegger (West) | – |
| Brooklyn | Undertaker, DRC, Mister Haul; Gravedigger (West) | – |
| Park Avenue | Doctor, P.I. Gumshoe, Mister Split | – |
| Atlantic City | Loan Shark, G-Man, Mister Kippy | – |
| Chinatown | Hatchet Man, Highbinder, Mister Pao | – |
| Harlem | Bartender, Bookie, Mister Fixit | – |
| Little Italy | Heavyweight, Captain, Misses Neat | Quick Draw research |
| Queens | Foreman, Hardliner, Missus Patch | Barricade research |
| Doria Airport | Il Cugino | Hangar crafting, Sky Lounge |

- **Bonds and deeds.** "Once you accumulate 100 Greenwich bonds you will receive the Greenwich Deed". The same holds for Brooklyn, Park Avenue, Atlantic City, Chinatown and Doria Airport bonds. Bonds come from level 6–10 gangs and Murder Inc. 100 Bearer Bonds give a Bearer Box ([wiki: Bonds](https://godfather5f.fandom.com/wiki/Bonds)).
- **Placing a hood.** "Locate a Slum on the city map … Scroll over to the neighborhood you wish to move or place … select 'Build Here'". An existing hood can be moved to a slum "only if you have the required items" ([wiki: Slum](https://godfather5f.fandom.com/wiki/Slum)).
- **Relocation items.** The Super Move Bundle, given free after a server merge, contains 8 Chosen Relocation, 1 Witness Protection Bundle, 4 8-hour Speedups, a 7-day Attack Boost, a 7-day Health Boost and a 7-day Cash Boost ([wiki: Super Move Bundle](https://godfather5f.fandom.com/wiki/Super_Move_Bundle)).
- **Doria Airport.**
  - It "cannot be attacked nor attack an enemy" and "does not need any resources to start any activity".
  - "The March Size in Doria Airport cannot go beyond 10 thousands at any conditions."
  - It holds the Hangar (troop crafting, levels 1–20) and the Sky Lounge (Il Cugino's attire).
  - Moneymen stationed there do nothing.
  - Sources: [wiki: Doria Airport](https://godfather5f.fandom.com/wiki/Doria_Airport); [wiki: The Moneyman](https://godfather5f.fandom.com/wiki/The_Moneyman).
- **Research is per hood.** Each hood keeps its own research levels: e.g. Doctor needs Muscle and Medicine 12 "at the Park Avenue" ([wiki: Doctor](https://godfather5f.fandom.com/wiki/Doctor)).
- **Library research.** Maneuver is researched in the FN Library ([wiki: Maneuver](https://godfather5f.fandom.com/wiki/Maneuver)).

#### 5.4 March size (units per attack)

**Logistics research**
- Logistics: "Each upgrade allows the neighborhood to send out 1000 more units when attacking". The 2017 Research page gives max level 40 ([wiki: Logistics](https://godfather5f.fandom.com/wiki/Logistics); [wiki: Research](https://godfather5f.fandom.com/wiki/Research)).
- **CONFLICT:** the 2015 Quick Guide says "500 per level of Logistics research … max 11,000 units since Logistics only goes to level 22" ([wiki: Quick Guide: Units](https://godfather5f.fandom.com/wiki/Quick_Guide%3A_Units)). This probably reflects a lower Kabam-era cap.

**Other sources of march size**
- Apartments: +100 (L9), +200 (L10), +500 (L11), +1,000 (L12), +1,500 (L13), +2,000 (L14) ([wiki: Apartments](https://godfather5f.fandom.com/wiki/Apartments)).
- Advisors: March Size tiers I–VI (0.1–0.25% base × n(n+1)/2). Examples: Eileen Hu, Sean Lorenzetti, Molli Kraus, Salvatore Accordo, Arseny Mirksov, Aradia Roselli, Jackie Fong, and the Law seat ([GF5FCalc advisors](https://www.gf5fcalc.com/advisors)).
- Albern Hood Ornament ([wiki: Car Parts](https://godfather5f.fandom.com/wiki/Car_Parts)).

**Cap:** 10,000 at Doria Airport.

#### 5.5 Speed and march time

**Rules**
- "March time is directly determined by the speed of units sent into battle. It is calculated based on the slowest unit sent during that attack" ([wiki: Speed](https://godfather5f.fandom.com/wiki/Speed)).
- Farther tiles take longer, and speed-ups cut march time ([wiki: Combat FAQ](https://godfather5f.fandom.com/wiki/Combat_FAQ)).

**Speed modifiers**

| Modifier | Effect | Source |
|---|---|---|
| Carjacking research | "Each upgrade increases combat units speed by 10%", max level 25 | [wiki: Carjacking](https://godfather5f.fandom.com/wiki/Carjacking) |
| Maneuver research | +10% combat-unit speed per level "to a friendly tile" (reinforcing your own or crew tiles) | [wiki: Maneuver](https://godfather5f.fandom.com/wiki/Maneuver) |
| East-Expansion buildings | Aron Gas Station (Harlem), Chow's Seafood (Chinatown), Ferris Wheel (Atlantic City), Park-o-Matic (Park Avenue), Stipes Company Dump (Brooklyn): −0.5% march time per level | [wiki: Speed](https://godfather5f.fandom.com/wiki/Speed) |
| Advisors | "Increased March Speed" tier V, base 0.175% × n(n+1)/2 (Eileen Hu, Sean Lorenzetti, Greg Eichner) | [GF5FCalc advisors](https://www.gf5fcalc.com/advisors) |
| Defender's Front Gate | L10 +25% and L11 +50% to the **attacker's** march time | [wiki: Front Gate](https://godfather5f.fandom.com/wiki/Front_Gate) |

**Unit speeds, slowest to fastest** ([wiki: Troops](https://godfather5f.fandom.com/wiki/Troops) and pages)

| Speed | Units |
|---|---|
| 300 | Thug, Goon |
| 325 | Courier |
| 350 | Arsonist, Barbed Wire |
| 450 | Demolitionist, Booby Traps |
| 575 | Bruiser, Guard Dog |
| 625 | Delivery Truck |
| 650 | Hitman, Armed Guard |
| 825 | Enforcer |
| 950 | Professional |
| 1,000 | Tommy Gunner, Sniper, Butcher, Assassin, Black Widow, all Pulitori, all Johnny Law, Bodyguard, John Doe |
| 1,200 | Clean-Up Crew, Moneyman, Leather Head, Don's Companion |
| 1,400 | Hit Squad, Death Squad, Delivery Bomber, Medical Courier |
| 1,800 | Band |
| 1,900 | Mastermind |
| 1,950 | Man-Eater |
| 2,000 | Romeo |
| 2,050 | Car Bomber |
| 2,100 | Outlaws |
| 2,200 | Made Men |
| 6,250 | Freight Train |

- **Super-Troops as scouts.** Super-Troops were once sent "alone as a scout because of their low march time". The survival-based cooldown change made that "no longer … the best option" ([wiki: Super-Troops](https://godfather5f.fandom.com/wiki/Super-Troops)).

#### 5.6 Protection and safety rules

**Beginner protection** [K]
- "During the few days the game prevents you from being attacked by opponent players", until "you're set free from protection and let completely loose onto the streets" ([Gamezebo review, Tony Capri, 21 Nov 2011](https://www.gamezebo.com/reviews/the-godfather-five-families-review/), re-fetched).
- Neither the full wiki nor the 1,416 talk and discussion pages give an exact duration or end condition.

**Anti-bullying rule (announced, not confirmed)**
- Before launch Kabam announced "diminishing returns for attacking lower-level players" ([Adweek, 25 Aug 2011](https://www.adweek.com/performance-marketing/kabam-announces-the-godfather-five-families-for-facebook-under-paramount-pictures/)).
- No wiki page, talk page or fan calculator describes such a reduction. GF5FCalc's respect calculator covers training and bundles, not kills, and has no player-level input, so it can neither confirm nor rule this out. Whether the rule shipped is unverifiable.

**Olive Branch**
- A store item that puts "all of your neighborhoods under protection. This means that no player can attack you, but you also cannot attack others".
- "Branches are often used strategically after an attack to prevent a counter-attack by the enemy."
- Cost: 12 h for 25 diamonds or 24 h for 40 diamonds ([wiki: Olive Branch](https://godfather5f.fandom.com/wiki/Olive_Branch), 2014).

**Goon**
- Goons are granted only while under Olive Branch protection and holding fewer than 10 attack units ([wiki: Goon](https://godfather5f.fandom.com/wiki/Goon)).

**Hidden vs defending stance**
- Mansion → Protection tab. "Hidden" protects troops at home; "defending" makes them fight and die ([wiki: Terms N Tips](https://godfather5f.fandom.com/wiki/Terms_N_Tips); [wiki: Combat FAQ](https://godfather5f.fandom.com/wiki/Combat_FAQ)).
- La Cugina's spy report reveals "all of the troops that are hiding behind the gate", so hidden troops were still visible to spies ([wiki: La Cugina](https://godfather5f.fandom.com/wiki/La_Cugina)).

**Resource floor**
- The Warehouse protects $200k cash and 100k of each resource per level. L10 protects $2M / 1M and shields 10% of cash from upkeep; L11 protects $2.2M / 1.1M and shields 25%.
- Capacity research adds +5% per level ([wiki: Warehouse](https://godfather5f.fandom.com/wiki/Warehouse)).

**Static defence**
- The Wall's health pool: 50k at L1 up to 10M at L10.
- Defensive units, which pay no upkeep and are never jailed.
- The Guest House, where level N holds N crew members' troops. They defend only, and L10–12 add +10/20/50% attack to defending offensive troops ([wiki: Guest House](https://godfather5f.fandom.com/wiki/Guest_House)).
- Crews hold 1–50 members ([wiki: Crew FAQ](https://godfather5f.fandom.com/wiki/Crew_FAQ)).

**Warning and detection**
- Front Gate levels 1–11, Spying research, and the Albern's spy detection (section 3.1).

**Untouchable tiles**
- Slums and Doria Airport cannot be attacked (5.2–5.3).
- Estate buildings "cannot be demolished" ([wiki: Estates](https://godfather5f.fandom.com/wiki/Estates)).

### Inferences
- **Likely travel-time model.** GF5FCalc measured wrap-around Euclidean distance on a 750 × 750 grid. The game most likely computed march time as distance ÷ (slowest unit speed × (1 + speed bonuses)), then applied percentage reductions such as the −0.5% per building level and the Front Gate's +25/+50% on the attacker.
  - This is an inference, not a sourced formula.
  - Kabam's Kingdoms of Camelot is often described as having a similar 750 × 750 map. That is unsourced background knowledge, not GF5F evidence.
- **Protection by layers.** There was no hood capture and no building destruction. A defeat cost troops (partly recoverable via jail), unprotected resources and respect. For a crews-and-neighbourhoods game, the main transferable mechanics are:
  - territory as holdable NPC tiles (cityscapes, capped by Mansion level);
  - home hoods that cannot be taken;
  - immunity that can be bought but costs you your own offence.
- **Fixed PvE positions on every server** let fan tools (TerraMap, GF5FCalc PvE Locator) publish universal coordinate lists. A new game that wants exploration should randomise them per server.

### Gaps
- Exact beginner-protection length and what ends it are still unknown. The first-round claim that it "ends when attacking a player" rests on a blog that was not re-fetched.
- No march-time formula or base speed constant was found. Also missing: the meaning of Slum levels and the exact effects of the "Chosen Relocation" and "Witness Protection" items.
- Total counts of gangs, cityscapes and Murder Inc tiles per server were not collected. The locator returns only the nearest results.
- Whether the in-game map wrapped at the edges, or only the fan tool's distance did, is unconfirmed.
