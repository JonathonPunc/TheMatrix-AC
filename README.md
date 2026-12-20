# TheMatrix

An Asheron's Call (ACEmulator) server. **High-XP PvE, in beta: new content is added daily.**

**Connect:** `thematrixac.duckdns.org`, port `9000` (it's in ThwargLauncher's server list as *TheMatrix*).
You need your own Asheron's Call client and game files.

## Features

- **Virindi Tank users:** stamina kits and Prismatic Pea splitting only work with our updated **`gameinfodb.ugd`**. Get it from the TheMatrix Discord (https://discord.gg/xhgpY4Bfs) and replace the one in your `VirindiPlugins\VirindiTank` folder, with the game closed.

### Rates and rules
| Setting | TheMatrix | Retail / ACE default |
|---|---|---|
| Experience (`xp_modifier`) | 5× | 1× |
| Quest experience (`quest_xp_modifier`) | 2× on top of the 5× (10× in all; was 3×, 15× in all, until 2026-12-18) | 1× |
| Luminance (`luminance_modifier`) | 5× | 1× |
| Aetheria drops (`aetheria_drop_rate`) | 3× | 1× |
| Trophy drops (`trophy_drop_rate`) | 2× | 1× |
| Legendary cantrip drops (`legendary_cantrip_drop_rate`) | 2.5× | 1× |
| Rare drop chance (`rare_drop_rate_percent`) | 1 in 1,500 (0.0667%; was 1 in 500 until 2026-12-15) | 0.04% (1 in 2,500) |
| Tier 2 / tier 3 rare (`rare_tier2_odds`, `rare_tier3_odds`) | 1 in 10,000 / 1 in 125,000 | 1 in 25,000 / 1 in 250,000 |
| Rare Token (`rare_token_odds`) | 1 in 5,000, rolled separately (was 1 in 20,000 from 2026-12-15 to 2026-12-19) | none |
| Monster respawn time | Half as long (2× faster) | retail timers |
| Fellowship size | Up to 30 | 9 |
| Fellowship even XP share | From level 1 | level 50 |
| House rent | Off | On |
| House purchase requirements | Off | On |
| Characters per account | 20 | 11 |
| Character delete wait | 1 hour | longer |
| PK | PK Lite server | normal |
| Stipends (Monroe, Society Masters) | Every 2 days, no monthly cap | weekly; Monroe 4 per month |

### New player start
- The **Training Academy** works as in retail. On exit, players reach **level 75** (level 50 until 2026-12-20).
- The **Pathwarden Chest** has extra starter gear, including:
  - 75 MMDs (250,000-pyreal trade notes);
  - 500 Prismatic Tapers;
  - **4 Matrix Packs** (102 slots each), one of each colour: Green, Teal, Olive and Brown;
  - a **Portal Hub Gem** and a **Town Network Portal Gem** (neither is used up);
  - all 5 magic foci (Enchantment, Artifice, Verdancy, Strife and Shadow for Void), so every school can be learned;
  - no-requirement **Aerfalle's Mana-infused Pallium** and **Quick Strike Gauntlets**;
  - **Punc's Gift**, a no-requirement bracelet with Epic Invulnerability, Epic Magic Resistance, Epic Strength, Moderate Coordination, Epic Health Gain and Epic Stamina Gain (health and stamina regeneration). Its mana never runs out. It's bonded and attuned, so it never drops on death and can't be traded.
  - **The Oracle's Gift**, a no-requirement ring with legendary cantrips for every offensive skill: Heavy, Light, Finesse, Two Handed, Missile, Dual Wield, Sneak Attack, Dirty Fighting, Recklessness, War Magic and Void Magic. Its mana never runs out; bonded and attuned.
- **Pathwarden Chests on mules are fine**, but please don't abuse the free MMDs: **one chest per character you actually use**. There are no automatic warnings or bans for extra chests.
- **Where to level after the Academy:**
  1. **Egg Orchard** and **Creepy Canyons** (portals in the Marketplace courtyard, no level requirement) have been buffed and are probably the best place to start, if you can handle them.
  2. After that, the **Matrix Hive** (Portal Hub) is the recommended all-round auto-loot zone.
  3. **Drudge Depths** (Portal Hub) is the recommended **tier 9 farm zone**, but the drudges are hard: come prepared.

### Marketplace
- **`/marketplace` and `/mp` are instant.** There's no 14-second recall animation, and moving doesn't cancel it. The PK-timer and busy checks still apply.
- **The Oracle** sells:
  - all archmage items;
  - all **war ring spell scrolls**, levels 7 and 8, at 5,000 pyreals each;
  - **Diamond Scarabs**, 140 pyreals each (no player-reachable vendor sells these in retail);
  - **Prismatic Peas**, about 3,850 pyreals each (no retail vendor sells these). Splitting one with a Splitting Tool gives **1,000 Prismatic Tapers** (retail: 50).
- **The Oracle buys almost anything**, like the Arcanum Broker: weapons, armor, clothing, jewelry, food, misc, packs, gems, comps, scrolls, keys, casters, trade notes, mana stones, tinkering tools and salvage, plus level 8 spell components (glyphs, inks, quills) and other crafting items. She pays 90% of value and takes items or stacks worth up to 100,000,000.
- **Rare Exchanger** at the south end of the main hall: hand him an MMD note, then a rare gem, and he gives you a random rare gem.
- **Vendors pay big sales in MMD notes.** Any sale worth 250,000 or more is paid mostly in 250,000-pyreal trade notes, with the rest in pyreals.
- **Legendary chest room** in the Marketplace, the room south of the portal room: 24 retail chests in four rows of six. **Legendary Weapon, Armor and Magic Chests** open with a Legendary Key; **Legendary Chests** open with an aged Legendary Key. Each chest refills on its own timer.
  - **Tier 8 and tier 9 mix** (since the 2026-12-18 05:04 restart): every item from these chests has a **25% chance to roll as tier 9** (ratings up to +5, +3 melee damage, +3 missile elemental, +3% caster damage); the rest are normal tier 8. Each chest gives 4–5 magic items: Weapon Chest all weapons, Armor Chest all armor, Magic Chest clothing 30% / pet devices 30% / jewelry 20% / cloaks 20%, Legendary Chest weapons 35% / armor 35% / clothing 10% / jewelry 10% / cloaks 5% / pet devices 5%.
- **Matrix Packs** (102 slots, same as the main pack), sold by the Oracle for **1 million pyreals** each (999,999), in four colours: **Green**, **Teal**, **Olive** and **Brown**. The retail Backpack holds 24 (the biggest retail pack, a rare, holds 48). You can still carry 7 side packs (8 with Shadow of the Seventh Mule). *Being tested; not announced yet.*
- **Monroe and Marid** (the stipend NPCs from Arwic) stand side by side on the south wall of the main Marketplace hall, east of the Rare Exchanger: Monroe gives a **Stipend** every two days and Marid sells for Stipends. They're the same NPCs as Arwic's, so the two-day timer is shared.
- **Crystal of Brilliance**, in the centre of the main Marketplace hall: use it and it casts on you **Brilliance** (the Focusing Stone's Focus buff), **Legendary Strength, Endurance and Focus**, **Legendary Armor, Weapon, Item and Magic Item Tinkering**, and then the level 8 buffs **Strength, Endurance, Coordination, Focus, Magic Item Tinkering, Weapon Tinkering, Item Tinkering and Armor Tinkering**. Everything it casts lasts **5 minutes**. Its buffs don't stack with the same cantrips on your gear (the stronger one applies).
- **Tank**, the weapons vendor next to the Oracle, sells **no-wield-requirement starter weapons**:
  - a **Fire Rending** (Flaming) and a **Pierce Rending** version of every weapon type, plus arrows, bolts and atlatl darts (the two-handed **Nodachi** and **Greataxe** come as **Slashing** with **Slash Rending** instead of Piercing, since their full-power swing slashes);
  - the types: every melee type and style, bows, crossbows, atlatls, and casters (wands, orbs, sceptres, batons and staves);
  - mods: +10% melee defense on everything, +10% attack on melee weapons, and +10% mana conversion on casters.
  - also **healing kits** (Handy up to Plentiful), **Lesser and Greater Stamina Kits**, and everything a fletcher sells: special arrows and quarrels, arrowheads, shafts, spiketails and their wrapped bundles, including prismatic arrowheads.
- **Cypher**, the armor vendor next to Tank, sells **190 no-requirement armor pieces** for 500 pyreals each (spells removed, armor level capped at 200):
  - full sets of Chainmail, Scalemail, Platemail, Studded Leather, Yoroi, Celdon, Amuli, Koujia, Chiran, Lorica, Nariyid, Diforsa, Alduressa, Tenassa, Haebrean, Knorr Academy and Sedgemail Leather;
  - cool looks for tailoring: the Olthoi Celdon, Amuli, Koujia and Alduressa sets, Covenant, Prismatic Shadow, Prismatic Celdon and Amuli, and the Shadow Celdon, Amuli and Koujia pieces;
  - Cypher himself wears the Olthoi Celdon set.
- **Morpheus**, next to the Oracle, trades **Rare Tokens** for rares: every rare weapon (61) costs **5 tokens** and every rare armor piece or shield (32) costs **3 tokens**. He also sells a **Crate of Boxed Augmentation Gems** for **1 token**; using it gives **5 Boxed Augmentation Gems**. A **Box Of 500 Promissory Notes** is also **1 token**. He doesn't buy items. He also sells a **Shimmering Skeleton Key** for **3 tokens**: it opens any locked chest once, for example the society chests below.
- **Neo**, next to Morpheus, is the tailor. He sells:
  - **tailoring tools:** armor and weapon tailoring kits, the top and bottom layering tools, and the main, middle and lower reduction tools;
  - **Green, Red and Blue Shadow Dye;**
  - **Matrix-style looks** with no requirements: the Trench Coat, the White Rabbit Mask, seven "Agent" masks (Virindi, Obsidian Director's, Shadow and Inviso), both Shou-jen ninja outfits (the Master Liao quest set and the Reinforced set), and 19 katanas, tachis and nodachis. They have no spells or imbues, armor is capped at 200 and weapon damage at 53, and the Purified Mouryou weapons have their Crushing Blow, Shadow slayer and armor-ignore removed, so they're for style and tailoring, not upgrades.
- **The Architect**, across the hall from Neo (next to Dozer), sells every skill gem for **250,000 pyreals** (1 MMD) each: a **Gem of Enlightenment** (specializes a trained skill, if you have the credits and stay within the 70-credit specialization cap) and a **Gem of Forgetfulness** (lowers a skill one step, specialized to trained or trained to untrained, refunding the credits and XP) for every current skill. Retired skills (Mace, Spear, Staff, Crossbow, Thrown Weapon, Unarmed Combat) aren't sold, and Salvaging only has the Forgetfulness gem, as in retail. The price is 250,000 pyreals (1 MMD's worth), so like any pyreal vendor he takes carried pyreals first and the rest from your `/bank` (MMD notes you've deposited count). The gems can't be sold to vendors. He doesn't buy items.
- **Society Gauntlets chests**, on the south wall of the main hall between the Garbage Barrel and the Rare Exchanger: **Celestial Hand**, **Eldrytch Web** and **Radiant Blood**. Each holds a randomly enchanted pair of that society's gauntlets and refills 3 minutes after it's opened. Open one with a Shimmering Skeleton Key from Morpheus (or that society's Gauntlets key).
- **Garbage Barrel** at the end of the vendor row: give it any item to throw it away (attuned items are refused).
- **The 5 Professors** (spell teachers):
  - all price dialogue matches the real prices;
  - Item Magic levels 3–5 cost 1 MMD each;
  - level 7 costs 7 MMD and level 6 costs 5 MMD;
  - **level 8 is new**, at **25 MMD** per school (was 100). Say `level 8` near a Professor and click Yes.
- **Portal courtyard** with no level requirements:
  - Ravaged Cathedral, Vile Sanctuary and Banished Assembly (the Withered dungeons);
  - Creepy Canyons;
  - Egg Orchard.

- **Matrix Hive**, a new Olthoi dungeon through its own portal at the **Portal Hub** (40 m east of the centre, off to the side): **346 Matrix Swarm Legionaries** (2–3 per tunnel room) (level 200: 1,500 health, 350 armour, ~100 damage bites; 300,000 XP and 150 luminance per kill before the 5× multipliers; only this dungeon's copy is changed) that respawn every 60 seconds and **leave no corpse**. Instead each kill has a chance to put a bonus straight into your pack: **1% an MMD**, **0.2% (1 in 500) a random Foolproof salvage**, **0.5% a Salvage Token**, **1% a Legendary Key** (if your pack is full, it lands on the ground). You arrive in the Academy tunnels' old boss room; at the far end, 76 rooms in, is the **Matrix Queen** (level 200, 2,000,000 XP, 500 luminance, respawns every 10 minutes), who always drops the **Head of the Matrix Queen**.
- **Drudge Depths**, a new drudge dungeon through its own portal at the **Portal Hub** (40 m south of the centre): **376 drudges** spread through a huge 1,701-room maze, **Drudge Pilferers** (level 200, 1,100,000 XP and 200 luminance before the 5× multipliers) in the first half and **Drudge Wilters** (level 240, 1,500,000 XP and 300 luminance; immune to non-projectile magic) deeper in. They respawn every **3 minutes** and drop **tier 9 loot**. **The Merovingian**, beside the portal, gives a daily quest: kill **5,000** Pilferers or Wilters (both count) for **1,333,333,333 XP** and **5,000,000 luminance** (after the multipliers); 20-hour wait between turn-ins. **Live since the 2026-12-17 06:37 restart.**
- **Three more Matrix dungeons**, each with its own portal and a daily kill-task NPC in a row along the south edge of the **Portal Hub**, either side of the Drudge Depths portal. Monsters respawn every **3 minutes**; deeper rooms hold the tougher ones.
  - **The Construct** (portal on the far left): golems, levels 115–160 (Plasma, Iron, Voltaic and Molten Golems), with their usual loot. **The Keymaker**: kill 1,000 golems for 66,666,667 XP.
  - **Mobil Avenue**: shadows, levels 160–200 (Twisted, Degenerate and Depraved Shadows), with their usual loot. **The Trainman**: kill 2,000 shadows for 333,333,333 XP and 1,000,000 luminance.
  - **Machine City** (right of the Drudge Depths): Virindi Guardians and Sentinels, level 265, **tier 9 loot**, 1,500 and 2,000 luminance per kill. **Deus Ex Machina**: kill 3,000 for 2,000,000,000 XP and 7,500,000 luminance.
  - Each task can be done once every 20 hours. XP and luminance figures include the server multipliers.
- **The Dojo** (new, portal at the right end of the **Portal Hub** row): a **melee-only tier 9 dungeon**. Golem Sekkou from the Burning Sands, level 265, that fight with swords, spears and clubs and **cast no spells at all**. They respawn every **3 minutes**.
  - **The outer wing:** Clay Golem Sekkou (fire-hardened nodachi) and, deeper in, Bronze Golem Sekkou (yari).
  - **The Inner Dojo:** a portal in the outer wing's far courtyard leads to the inner wing: Bronze and, deeper in, **Iron Golem Sekkou** (tetsubo, hit harder).
  - **The Golem Sensei** waits in the deepest room of the inner wing: a giant Iron Golem with 40,000 health that drops **4–6 tier 9 magic items**. It respawns every 10 minutes.
  - 1,500 / 1,750 / 2,000 luminance per Clay / Bronze / Iron kill, 25,000 for the Sensei.
  - **Seraph**, beside the portal: kill 3,000 golems (the Sensei counts) for 2,000,000,000 XP and 7,500,000 luminance, once every 20 hours.
- **Tier 9 loot** (Drudge Depths, Machine City and The Dojo; **working since the 2026-12-18 05:04 restart**: before that a bug made these dungeons drop plain tier 8): rolls like tier 8, plus **gear ratings up to +5** (tier 8: armor +2, clothing/jewelry +3; from the 2026-12-19 08:07 restart about **3 in 10** tier 9 armor, clothing and jewelry pieces roll **+3 to +5**, up from about 1 in 10), **+5 damage on melee weapons**, **+5 elemental damage on elemental bows, crossbows and atlatls** (+0.15 damage modifier on non-elemental ones), and **+6% elemental damage on casters** (raised at the 2026-12-19 08:07 restart from +3, +3, +0.10 and +3%; weapons that already dropped keep their old bonus). Wilters roll 2–4 magic items with better quality, Pilferers 2–3.
- **Trinity** stands beside the Matrix Hive portal with a **daily quest: kill 5,000 Legionaries**. The reward is **666,666,667 XP** and **2,500,000 luminance** (after the multipliers). You can repeat it every 20 hours.
- **The Power Plant** (new, **untested**; portal on the Portal Hub's south-east diagonal): a golem version of the Matrix Hive, in the same tunnel layout with the same **346 spawns** respawning every **60 seconds**. **Harvester Golems** (level 200, melee) fill the first half and **Sentry Golems** (level 210, melee) the second; about one spawn in eight is an **Arc Golem** (level 210, fire and acid caster). **The Core**, a giant melee golem (12,000 health), waits in the deepest room and respawns every 10 minutes; it leaves a corpse with 4–6 tier 9 magic items. Like the Hive, golems leave **no corpse**: each kill rolls the Hive's bonus drops straight into your pack (MMD, Legendary Key, Salvage Token, Foolproof salvage). XP per kill before the 5× multiplier: 300,000 / 350,000 / 400,000 (Harvester / Sentry / Arc), luminance 150 / 175 / 200.
  - **Niobe**, beside the portal: kill **5,000** golems (any kind, the Core counts) for **666,666,667 XP** and **2,500,000 luminance** (after the multipliers), once every 20 hours.
- **The Chateau** and **Club Hel** (new, **untested**): two more Hive-style dungeons with no corpses (the Hive's bonus drops go straight into your pack), **389 spawns** each respawning every **60 seconds**, in long winding maps. Portals at the two ends of the Portal Hub's south row, each with its kill-task NPC beside it.
  - **The Chateau** (west end): undead "old programs" from the Merovingian's cellars. **Exiled Revenants** (level 200, melee) in the first half, **Exiled Skeleton Lords** (level 210, melee) in the second, about one in eight an **Exiled Lich** (level 210, caster). **The Exile King** (12,000 health) guards the deepest room.
  - **Club Hel** (east end): Lugian bouncers. **Club Hel Bouncers** (level 200, melee), **Club Hel Enforcers** (level 210, melee), about one in eight a **Club Hel Hurler** (level 210, throws rocks). **The Doorman** (13,000 health) guards the deepest room.
  - Bosses respawn every 10 minutes and leave a corpse with 4–6 tier 9 magic items. XP per kill before the 5× multiplier: 300,000 / 350,000 / 400,000, luminance 150 / 175 / 200.
  - **Persephone** (The Chateau) and **Switch** (Club Hel): kill **5,000** of that dungeon's monsters for **666,666,667 XP** and **2,500,000 luminance** (after the multipliers), once every 20 hours.
- **Siege of Zion** (new, **untested**; portal on the Portal Hub's new front row): a **wave dungeon** for a fellowship. Monsters come in **5 waves**, and each wave only arrives once every monster of the last one is dead:
  1. **Sentinel Swarm**: 60 small, fast wasps (no corpse).
  2. **Sentinel Drones and Soldiers**: 40 bigger wasps.
  3. **Siege Harvesters**: 30 golems.
  4. **Agents**: 22 Agents in trench coats and masks, a few of them casters.
  5. **The Sentinel Queen** (25,000 health) with 6 Soldiers. She leaves a corpse with 4–6 tier 9 magic items and a 25% chance of a Rare Token.
  - Waves 2–4 leave corpses with tier 8 loot. After the Queen dies the siege rests for **10 minutes**, then starts again. If everyone leaves for 5 minutes it resets to wave 1; a wave still alive after 15 minutes (a monster stuck somewhere) is cleared and the next one comes.
  - **Commander Lock**, beside the portal: break the siege **3 times** (kill the Queen 3 times) for **666,666,667 XP** and **2,500,000 luminance** (after the multipliers), once every 20 hours.
- **The Burly Brawl** (new, **untested**): hundreds of **Agent Smiths** in the Matrix Hive's tunnel layout, **346 spawns** respawning every 60 seconds, with no corpses (the Hive's bonus drops go straight into your pack). Most Smiths fight with their fists, about one in eight casts. **Agent Smith Prime** (12,000 health, 10-minute respawn) waits in the deepest room and leaves a tier 9 corpse. **The Kid**: kill **5,000 Agent Smiths** for **666,666,667 XP** and **2,500,000 luminance**, once every 20 hours.
- **The Rabbit Hole** (new, **untested**): a descent through a deep multi-floor dungeon, **131 spawns** respawning every 3 minutes, with corpses. Every few floors down is a tougher family: **Drudges**, **Shadows**, **Annihilators** (tier 8 loot), then **Revenants**, **Lugians** and **Golems** (tier 9 loot). **The White Rabbit** (30,000 health, 10-minute respawn) waits at the very bottom with tier 9 loot and a 25% Rare Token chance. **Dujour**: **3,000 kills** in the Rabbit Hole for **666,666,667 XP** and **2,500,000 luminance**, once every 20 hours.
- **The Paradox Fields** (new, **untested**; portal at the east end of the Portal Hub's front row): a huge **open-air** olthoi hunting ground, a flat stretch of sand about 770 m across far to the north-east, and the only outdoor custom zone. **Paradox-touched Olthoi** rebalanced for tier 9 (Eviscerators, Warriors, Slashers, Rippers, Lancers and Nobles, levels 215–230) roam it in packs of 7 scattered all over the field, about **440 at a time**, respawning every 2 minutes, with a **Paradox-touched Olthoi Sentinel** (level 250, 8,000 health) in each part of it. **The Paradox Queen** (40,000 health, bites and casts) sits in the middle of the field and respawns every 10 minutes. Everything leaves a corpse with **tier 9 loot**; the Queen drops 4–6 tier 9 magic items and has a 25% Rare Token chance. You arrive in a quiet corner; the olthoi start a little way off.
  - **Ghost**, beside the portal: kill **5,000** Paradox-touched Olthoi (any kind) for **666,666,667 XP** and **2,500,000 luminance** (after the multipliers), once every 20 hours.
- **The Training Program** (new, **untested**; portal at the west end of the Portal Hub's front row, **level 150 and under**): an **augmentation gem farm for newer players**, written by Mouse. **Training Drudges, Olthoi and Tuskers** (levels 70–90, easy hitters) fill a three-level dungeon, **183 spawns** respawning every 2 minutes. Everything leaves a corpse with **tier 8 loot**, and every kill also has a **1% chance to drop a Blank Augmentation Gem straight into your pack**. **The Training Agent** (6,000 health, 10-minute respawn) waits in the deepest room, always gives a gem and drops tier 8 loot.
  - **Mouse**, beside the portal: kill **3,000** training constructs for **5 Blank Augmentation Gems** and **666,666,667 XP** (no luminance), once every 20 hours.
- **Deja Vu** (new, **untested**; portal next to the Training Program's): a glitch in the Matrix. You walk **the same set of halls three times**, through a portal at the end of each, and every pass is tougher: **Glitched Shadows and Tuskers** (levels 160–165), then **Lugians and Annihilators** (175–180), then **Revenants and Golems** (185–190). Each room is a random family of its wing, **281 spawns** in all respawning every 3 minutes, corpses with **tier 8 loot**. About one spawn in 25 is a **Black Cat** (level 200, 3,500 health) with **4–6 tier 9 magic items** and a 10% Rare Token chance. **The Glitch** (20,000 health, casts) waits at the end of the third pass, with 4–6 tier 9 magic items and a 25% Rare Token chance (10-minute respawn).
  - **Sati**, beside the portal: kill **3,000** glitches (any kind) for **333,333,340 XP** and **1,250,000 luminance** (after the multipliers), once every 20 hours.
- **Dozer**, in the Marketplace across the room from Neo, trades **1 Salvage Token for a Salvage Bag Voucher**; use the voucher to get a full bag of salvage (100 units, workmanship 10) of any of 71 materials.
  - **Salvage Tokens can be given and traded** (no longer bonded or attuned). Tokens already in packs were unbound at the 2026-12-18 05:04 restart.
  - **Fix (2026-12-18):** salvage bought from Dozer couldn't be used for tinkering ("cannot be used on"). It now works exactly like the same salvage from loot, e.g. Green Garnet adds +1% damage vs monsters to a war or void caster.

### Portal Hub
- **Portal Hub Gem:** sold by the Oracle for **1 pyreal**. It never gets used up, and using it **teleports you instantly** to the Portal Hub, two rings of portals plus Asheron's Castle (26 in all), plus an **Ayan Baqur** portal on the west side and an **Augmentation Realm** portal on the north-west diagonal (it lands next to Sir Bellas), with **all 43 augmentation trainers** (every NPC that takes a Blank Augmentation Gem) standing in rows just past it, so every gem can be turned in at one spot, and a **Bandit Castle** portal on the north-east diagonal on the empty sand flats at the far north-east edge of the world. You can't use it while your PK timer is active, or inside the Training Academy.
- **The portals**, all with no level requirements. Inner ring:
  - Graveyard, Hoshino Fortress, Rynthid Encampment, Paradox-touched Valley Tent, Neftet and Gear Knight Invasion Area (the end-game set);
  - The Colosseum, Aerlinthe Island, Black Spawn Den and Hills Citadel (Lugian Citadel);
  - Facility Hub, Town Network, and a portal back to the Marketplace.
- **Outer ring**, sorted by the original level, lowest due north then clockwise: Halls of Metos, Golem Sanctum, Tusker Holding, Empyrean Facility Upper Level, Throne of the Tusker King, Tusker Lacuna, Matron Hive East, Vissidal Island, Path of the Blind, Prismatic Ziggurat, Mhoire Armory, Catacombs of Torment.
- **Asheron's Castle** has a spot of its own, due north beyond the outer ring.
- **Ithaenc Cathedral Sanctuary** (added 2026-12-19): south-west of the centre, on the diagonal. It drops you straight into the Sanctuary at the top of Ithaenc Cathedral, next to Shade of Lady Adja (the same spot as Recall the Sanctuary). No level requirement.

### Gameplay
- **Melee works in crowds.** When monsters pack around you, swings at a target within about 4 m no longer fail because another monster is standing in the line to it (walls still block).
- **Unarmed weapons splash.** Every strike with an Unarmed Combat weapon (cestus, knuckles, claws) also hits the nearest other monster within about 2 m for **75% damage**.
- **No more dead swings.** If an attack gets stuck (the power bar fills and nothing happens), your next click clears it and attacks.
- **Everyone has the luminance flag** (since the 2026-12-19 08:07 restart): no need for Asheron's quest. The four Seers (Shade of Lady Adja, Liam of Gelid, Lord Tyragar, Ka'hiri) sell Seer auras to every character of level 200+, and Nalicana's luminance augmentations are open to all. The flag is added when you log in.
- **Rare Tokens** drop from monsters that can drop rares, at 1 in 5,000 per kill, rolled separately from normal rares. They have the gold rare background, so rare loot rules pick them up. Spend them at Morpheus. The no-corpse (auto-loot) dungeons roll the same 1 in 5,000 on every kill and put the token straight into your pack (since the 2026-12-19 08:07 restart; before that they couldn't drop tokens at all).
- **The Graveyard is always in night mode.** Its night spawns (undead, wisps, ghosts, pyre champions, exhumed bones) run around the clock, along with night-only NPCs like Hurnmel the Smith and Lady Tairla Mhoire. Its daytime rat and pyre skeleton camps are switched off. The sky still follows the normal day/night cycle.
- **You never drop pyreals when you die.** Retail drops half your pyreals above level 5. Trade notes never dropped anyway, because they're bonded. Other death items work as in retail.
- **The Town Network Portal Gem teleports you instantly and is never used up**, like the Portal Hub Gem, instead of summoning a portal. This applies to new gems; ones bought before the change keep the old behaviour.
- **Level 7 and 8 buffs last 5 hours.** This covers every helpful enchantment of level 7 or higher, including Incantations. Debuffs, damage-over-time spells and Vitae are unchanged.
- **Egg Orchard monsters** have half their usual melee and magic defense, and give **2× XP**.
- **Creepy Canyons monsters** (Stompers, Darling) give normal XP (the 2× boost was removed on 2026-12-14) and respawn every 2 minutes instead of 4.
- The same monster types elsewhere get the same boost: Stompers in the Hidden Laboratory, and the Olthoi Slashers and Slayers from the Asheron Invasion spawner in Matron Hive East.
- **No allegiance XP pass-up:** patrons and monarchs no longer get a share of their vassals' XP. Vassals keep all their own XP, as before. (Luminance never passed up.) Live since the 2026-12-18 05:04 restart.
- **Enlightenment with `/enl`** at level 275, **up to 100 times**, with no reset:
  - **Costs:** 50 billion unassigned experience and 10 million luminance for the first one (luminance on your character first, then your bank). Each one after costs 3.34% more: the 10th costs about 67.2 billion XP and 13.4 million luminance, the 25th about 110 billion and 22 million, the 50th about 250 billion and 50 million (5× the first), the 100th (the last) about 1.29 trillion and 259 million.
  - **At level 275 your experience keeps going to unassigned experience**, so you can save it up for enlightenment.
  - **You lose nothing** apart from the cost: no level, skill, item or buff reset.
  - **You gain:** +2 to all six attributes, +1 to all trained skills and +2 health per enlightenment, the retail titles for the first five, and a server-wide announcement.
  - The retail Font of Enlightenment still works with its own rules.
- **Attribute respec is free, once a day:** Chafulumisa in Asheron's Castle resets your attributes for free every time, with a 1-day cooldown (retail: first one free, then 10–100 MMDs + 100k–1M luminance, 30-day cooldown). The Wardens' 30-minute window to make attribute gems is unchanged.
- **Tinkering:**
  - Items can be tinkered **12 times** instead of 10, both weapons and armor. Tinks 11 and 12 are harder (difficulty ×5 and ×5.5, after ×4.5 for the 10th).
  - **Melee weapons can hold two imbues:** one rending imbue (Acid, Bludgeon, Cold, Lightning, Fire, Pierce or Slash) plus either Critical Strike or Armor Rending, in either order.
  - **Casters can hold two imbues** (since the 2026-12-18 05:30 restart): one rending imbue plus either Critical Strike (Black Opal) or Crippling Blow (Fire Opal), in either order. Sunstone (Armor Rending) isn't allowed as a caster's second imbue because it does nothing for spells. Armor and missile weapons still take only one imbue.
  - A successful **foolproof imbue** on a melee weapon or caster has a **1% chance** to also add **Crippling Blow**. That bonus doesn't count against the two-imbue limit.
- The original Withered, Creepy Canyons and Egg Orchard portals elsewhere in the world also have **no level requirements**.

### New chat commands
| Command | What it does |
|---|---|
| `/mp` | Instant recall to the Marketplace (same as `/marketplace`) |
| `/fcreate [name]` | Create a fellowship with XP sharing. The name is optional. |
| `/invite <player>` | Recruit an online player by name, from anywhere. Creates a fellowship first if needed. |
| `/fquit` | Leave your fellowship |
| `/fdisband` | Disband your fellowship (leader only) |
| `/fship landblock` | Invite everyone in your dungeon who isn't already in a fellowship (creates one if you don't have one). Leader only, unless the fellowship is open. Doesn't work outdoors or in the Marketplace. Players who ignore fellowship requests are skipped; the rest get the normal invite (or join at once if they auto-accept). |
| whisper `xp` | Whisper **xp** to anyone in a fellowship (`/tell Name, xp`) and you join that fellowship straight away, no popup. Doesn't work if you're already in a fellowship, or the fellowship is full or quest-locked. |
| `/bank` | Show your bank. The bank is shared by every character on your account. |
| `/b` | Short for `/bank`: `/b d` deposits, `/b w py 5m` withdraws, and so on. `d` and `w` also work after `/bank`. |
| `/bank deposit` | Deposit all pyreals, trade notes, **Pyreal Peas (50,000 each) and Gold Peas (25,000 each)** and legendary keys you carry (`/bank deposit pyreals` or `/bank deposit keys` for just one) |
| `/bank deposit lum <amount\|all>` | Deposit luminance already on a character. **All luminance you earn goes straight to the bank**, never onto the character (a running total is shown at most every 5 minutes). **Luminance is spent straight from the bank**: luminance NPCs use what's on the character first, then the bank, so there's nothing to withdraw and no character cap. |
| (vendors) | **Vendors use your bank:** when buying, whatever your carried pyreals don't cover comes out of your bank automatically. |
| `/bank withdraw pyreals <amount\|all>` | Paid out as trade notes plus pyreals. Amounts like `5m` or `250k` work. |
| `/bank withdraw keys <uses>` / `agedkeys <uses>` | Keys are banked as uses (a 3-use key = 3) and paid out as 5/4/3/2/1-use keys. Withdrawn keys get a fresh 24-hour timer. Spell components can't be banked. |
| `/bank transfer <keys\|agedkeys\|pyreals> <amount> [to] <player>` | Moves keys or pyreals from your bank straight into another player's bank, online or not (`/b t k 10 to Ragon`, `/b t ak 5 Ragon`, `/b t py 5m to Ragon`). Short names: `k` keys, `ak` aged keys, `py` pyreals. **Live since the 2026-12-17 06:37 restart.** |
| `/enl` | **Enlighten** at level 275 for experience and luminance (same as `/enlighten`; `/enl info` shows your next cost). Asks for a Yes first. |

The game client keeps `/fellow`, `/fellowship`, `/f`, `/g` and `/group` for fellowship chat, so server commands can't use those names.

---

## Change log (newest first)

| Date | Change |
|---|---|
| 2026-12-20 | Unarmed splash: every strike of a weapon that uses Unarmed Combat also hits the nearest other monster within 2 m (any direction) for 75% damage. The splash hit rolls its own evade, armor and resistances and can crit; it never hits players or pets. Bare fists don't splash. Live after the 2026-12-20 08:25 restart |
| 2026-12-20 | Melee watchdog: when a melee attack got stuck (a walk to a target blocked by a crowd waits up to 15 s, a charge that never completes waits until the target dies, or a swing that never finished), every new click was silently ignored: the power bar filled and no attack happened. Now a click while the attack has made no progress for 2 s (10 s mid-swing) clears the stuck attack and starts a new one (logged as "melee watchdog"). An old, replaced walk-to no longer cancels the newer attack. Live after the 2026-12-20 08:25 restart |
| 2026-12-20 | Pathwarden Chest: its 4 retail Packs (24 slots) replaced by the 4 Matrix Packs (102 slots), one of each colour (Green, Teal, Olive, Brown). Live after the 2026-12-20 08:25 restart |
| 2026-12-20 | Academy exit now gives level 75 (was 50). Fix: the exit reward is quest XP, sized for the old 3× quest-XP multiplier, so since quest XP went to 2× on 2026-12-18 it only reached level 45. Now 36,408,803 × 5 × 2 = 364,088,030 XP = level 75. Live after the 2026-12-20 08:25 restart |
| 2026-12-20 | Melee in crowds: a swing at a target 0.6–4 m away needed a clear sight line to it; in packed rooms (Matrix Hive olthoi) the line hit a neighbouring monster first, so the player was sent to walk to the target, the crowd blocked the walk and the swing (and auto-repeat) was dropped. Now a line that ends on another live monster also counts as in reach; walls still block. Live after the 2026-12-20 08:09 restart |
| 2026-12-20 | Pathwarden Chests may be opened on mules too (honor system: one per character you actually play). The automatic global-chat warning and IP ban for claims over 1 per account / 3 per IP now only run when the new server property `pathwarden_auto_ban` is on (default off); claims are still recorded and logged for /pwclaims. No IPs were banned. Live after the 2026-12-20 08:09 restart |
| 2026-12-20 | Morpheus sells a Shimmering Skeleton Key (copy of retail 30258: OpensAnyLock, 1 use) for 3 Rare Tokens; the three retail Society Gauntlets reward chests (Celestial Hand 38493, Eldrytch Web 38494, Radiant Blood 38495; 3 min reset) placed on the Marketplace main hall's south wall (48.8 / 50.6 / 52.4, -44.3). Live after the 2026-12-20 08:09 restart |
| 2026-12-20 | Login message also points new players to the Training Program (level 150 and under, tier 8 loot, 1% Blank Augmentation Gem per kill, Mouse's 5 daily gems). Applied right after the 2026-12-20 07:30 restart |
| 2026-12-20 | Two new dungeons, **live after the 2026-12-20 07:30 restart, untested**. **The Training Program** (landblock 0x576B, unused map, 3 floors): Training Drudge/Olthoi/Tusker (levels 70/80/90, 280–420 health, ~18–24 damage, XP 25k–40k before x5), 183 spawns by depth thirds, 2 min respawn, corpses with treasure 2000 (tier 8); The Training Agent boss (level 120, 6,000 health, Agent coat/mask, treasure 9100, 10 min). Every kill 1% Blank Augmentation Gem (29295) into the killer's pack (the boss always), in code. Portal MaxLevel 150. Mouse: 3,000 kills daily for 5 Blank Augmentation Gems (emote Give) + 666,666,670 XP, no luminance. **Deja Vu** (landblock 0x00E8, unused map of three identical unconnected wings, entrances 0x0100/0x010C/0x0118): the hub portal lands in wing A; a Deja Vu portal in each wing's deepest room leads to the next wing's entrance (100976, 100977). Glitched Shadow/Tusker (wing A, 160/165), Lugian/Annihilator (B, 175/180), Revenant/Golem (C, 185/190); each room one random family of its wing; 281 spawns, 3 min, treasure 2000; Black Cat every 25th spawn (small Shadow, level 200, 3,500 health, treasure 9120, 10% Rare Token); The Glitch boss in wing C (Virindi Adjudicator clone x1.8, level 220, 20,000 health, its spells, treasure 9120, 25% Rare Token, 10 min). Sati: 3,000 kills daily for 333,333,340 XP and 1,250,000 luminance. Hub front row west end: Training Program portal 27,68, Mouse 32,68, Deja Vu 38,68, Sati 43,68 |
| 2026-12-20 | The Architect, skill gem vendor in the Marketplace (53.5, -30, beside Dozer): sells the 37 Gems of Enlightenment and 38 Gems of Forgetfulness for every current skill (retired weapon skills left out) at 250,000 pyreals (1 MMD) each: pyreal vendor, so banked pyreals cover the shortfall (stock copies Value/StackUnitValue 250,000, IsSellable false so they can't be resold; some vendors buy at 2x). Buys nothing. Live after the 2026-12-20 07:30 restart |
| 2026-12-19 | Foolproof salvage no longer needs tinkering skill: foolproof imbue (and other foolproof) bags always succeed even when the matching tinkering skill is untrained; before, the "not trained" check ran before the foolproof 100% override. Regular salvage still needs the skill trained. Live after the 2026-12-20 07:30 restart |
| 2026-12-19 | Tier 9 weapons buffed: melee +5 damage (was +3), elemental bows/crossbows/atlatls +5 elemental damage (was +3), non-elemental ones +0.15 damage modifier (was +0.10), casters +6% elemental damage (was +3%). New drops only; weapons already looted keep their bonus. **Live since the 2026-12-19 08:07 restart** |
| 2026-12-19 | Tier 9 gear ratings raised: half of tier 9 armor, clothing and jewelry pieces now roll a rating (was 25%), and of those +1/+2/+3/+4/+5 roll 15/25/30/18/12% (was 30/30/20/13/7%), so +3 to +5 goes from about 1 piece in 10 to about 3 in 10. Applies to all tier 9 loot (Drudge Depths, Machine City, The Dojo, the Rabbit Hole's lower floors, the Paradox Fields, the bosses' tier 9 corpses). **Live since the 2026-12-19 08:07 restart** |
| 2026-12-19 | Rare Tokens in the auto-loot dungeons (Matrix Hive, Power Plant, Chateau, Club Hel, Burly Brawl): their kills make no corpse, so the token roll (done at corpse creation) never ran. Each auto-loot kill now rolls it at the same odds (`rare_token_odds`, 1 in 5,000) and puts the token into the killer's pack, logged as `[LOOT][RARE TOKEN] ... (auto-loot kill)`. Normal rares still aren't rolled there. **Live since the 2026-12-19 08:07 restart** |
| 2026-12-19 | The Paradox Fields, **live since the 2026-12-19 08:07 restart, untested**: open outdoor olthoi zone in 16 empty, flat sand landblocks 0xF0E7–0xF3EA (no retail objects or encounters; north-west of the hub's island). Tier 9 clones of the Paradox-touched Olthoi (Eviscerator, Warrior, Slasher, Ripper, Lancer, Noble; 215–230, 1,600–2,100 health, retail spell books, emotes and token drops removed) from 63 scatter generators (4 per landblock, radius 38 m, 7 olthoi each, 2 min respawn; none in the arrival corner) = 441, a Sentinel per landblock (15, 5 min), The Paradox Queen (clone of the retail queen, 40,000 health, casts, 10 min) at the field's centre. Treasure 9110 (tier 9), Queen 9120 + 25% Rare Token. Ghost: 5,000 kills for 666,666,667 XP and 2,500,000 luminance daily. Portal (arrives 0xF0E7 24,24) and Ghost at hub 116,68 / 121,68 |
| 2026-12-19 | Three more dungeons, **live since the 2026-12-19 08:07 restart, untested**. **Siege of Zion** (landblock 0x8402, Training Academy copy, outer hall wing): progressive waves driven by a new controller in code (`SiegeOfZion.Tick` from `Landblock.TickSingleThreadedWork`): Sentinel Swarm x60 (no corpse) → Drones x25 + Soldiers x15 → Siege Harvesters x30 → Agents x16 + Agent Operatives x6 (casters) → The Sentinel Queen (25,000 health, treasure 9120, 25% Rare Token) + 6 Soldiers; next wave when the last is dead, 10 min rest after the Queen, reset when empty for 5 min, 15 min stall timeout; 76 spawn points. Commander Lock: 3 Queen kills daily. **The Burly Brawl** (0x8403): Agent Smiths on the Hive's 346 spawn points, every 8th a caster, Hive auto-loot, Agent Smith Prime boss (10 min, treasure 9120); The Kid: 5,000 kills. **The Rabbit Hole** (0x008D): portal lands on the top floor (room 01A9), 131 spawns over 6 bands by walking distance (Drudge, Shadow, Annihilator, Revenant, Lugian, Golem), 3 min respawn, corpses; The White Rabbit (Hulking Bunny, 30,000 health) in room 0100 at the bottom; Dujour: 3,000 kills. All daily rewards 666,666,667 XP / 2,500,000 luminance. Agents wear bonded (destroyed) trench coats and Agent masks. Portals and NPCs on a new hub row at y=68 (x 50/55, 72/77, 94/99) |
| 2026-12-19 | The Chateau (undead, landblock 0x00BE) and Club Hel (Lugians, 0x00BD): Hive-style dungeons in unused copies of The Construct's map, 389 spawns each (1 per room, 2 in 36 m2+ rooms, 3 in 100 m2 halls), 60 s respawn, no corpses with the Hive's bonus drops into the pack; melee monsters with every 8th a caster (Exiled Lich) or rock thrower (Club Hel Hurler); bosses The Exile King and The Doorman (10 min, corpse with tier 9 loot, treasure 9120). Persephone and Switch: 5,000 kills for 666,666,667 XP and 2,500,000 luminance daily. Portals at the ends of the hub's south row (26,80 and 122,80). The Power Plant's Core now also leaves a tier 9 corpse. **Live since the 2026-12-19 08:07 restart, untested** |
| 2026-12-19 | The Power Plant: golem version of the Matrix Hive in landblock 0x8304 (another spare Training Academy copy), the Hive's 346 spawn points copied across: Harvester Golems (melee, 200), Sentry Golems (melee, 210), every 8th an Arc Golem (caster, 210), The Core boss (melee, 240, 12,000 health, 10 min). No corpses, Hive bonus drops into the pack, 60 s respawn. Portal on the hub's south-east diagonal; Niobe's daily task 5,000 golems for 666,666,667 XP and 2,500,000 luminance. **Live since the 2026-12-19 08:07 restart, untested** |
| 2026-12-19 | Portal Hub: Ithaenc Cathedral Sanctuary portal on the south-west diagonal, landing next to Shade of Lady Adja (Recall the Sanctuary's spot), no level requirement. **Live since the 2026-12-19 08:07 restart** |
| 2026-12-19 | Rare Tokens drop at 1 in 5,000 per eligible kill (was 1 in 20,000; before 2026-12-15 it was 1 in 1,000). Live since 01:05, no restart |
| 2026-12-18 | Drudge Depths: drudges are bigger so war ring spells hit them point blank (Pilferer 1.3× size, was 1.0; Wilter 1.75×, was 1.5; first tried 1.6×/2.0×, which was too big). Rings start their projectiles about 1 m out, so a small drudge closer than that was missed. Live since 2026-12-19 (after `/clearcache`, no restart) |
| 2026-12-18 | Luminance flag for everyone: each character gets the retail quest flag `OracleLuminanceRewardsAccess_1110` (normally from Asheron's quest) at login, so the Seers and Nalicana serve everyone. The Seers' own level 200 check is unchanged. **Live since the 2026-12-19 08:07 restart** |
| 2026-12-18 | Quest XP multiplier lowered from 3× to 2× (on top of the 5× XP rate: 10× retail in all, was 15×). Every kill-task XP reward drops by a third (e.g. Deus Ex Machina and Seraph 3 billion → 2 billion); luminance rewards are unchanged. Live since 2026-12-19 01:05 (no restart) |
| 2026-12-18 | `/enl` no longer resets the character: it costs 50 billion unassigned XP + 10 million luminance (character, then bank), rising 3.34% per enlightenment (the 50th costs 5× the first; first set at 1.45%, changed the same day before going live), capped at 100 enlightenments, and gives +2 to all attributes (starting values), +1 to trained skills and +2 health each. At level 275, earned XP keeps going to unassigned XP instead of being dropped. Live after the 2026-12-18 05:04 restart |
| 2026-12-18 | Tier 9 loot fix: the code treated only treasure types 9000–9099 as tier 9, but the Drudge Depths (9100/9110) and Machine City (9110) profiles are above that, so they have dropped plain tier 8 since launch. Range widened to 9000–9999 (only 9100, 9110 and the new 9120 exist there). Live after the 2026-12-18 05:04 restart |
| 2026-12-18 | The Dojo: melee-only tier 9 dungeon in the unused landblock 8303 (spare Training Academy copy; its two hall wings, joined by a portal). Golem Sekkou clones (no spell books, emotes or magic): Clay 100796 / Bronze 100797 / Iron 100798, melee defence 520/530/540 (retail 700/750), wielding cloned weapons with max damage 180/180/230 (retail 500; never drop); Golem Sensei boss 100799 (40,000 HP, 1.4× size, 10× XP, 5,000 lum, treasure 9120 = 9110 with 4–6 magic items, 10-min generator). 200 spawns (115 outer, 85 inner) on one 3-min generator; Seraph kill task (3,000 kills, same reward as Machine City); Hub portal at (108, 80). Live after the 2026-12-18 05:04 restart |
| 2026-12-18 | Salvage Tokens are no longer bonded or attuned, so they can be given, traded and dropped. World change applied now (new tokens after `/clearcache`); the 13 tokens already in packs are unbound by a one-off shard script run during the 2026-12-18 05:04 restart (12 tokens unbound) |
| 2026-12-18 | Allegiance XP pass-up removed: `UpdateXpAllegiance` returns before passing anything up, so patrons and monarchs get nothing from vassals (vassals' own XP is unchanged; it never came out of their share). Luminance has no pass-up in ACE, so nothing to remove there. No patron had cached pass-up XP waiting. Live after the 2026-12-18 05:04 restart |
| 2026-12-18 | Marketplace legendary chests roll a tier 8/9 mix: the 24 chests are now copies (100809–100812) of the retail ones (48741–48744, unchanged in ~35 retail dungeons) using treasure 9201–9204 (copies of 2001–2004). New code: treasure types 9200–9299 are "mixed": each item rolls tier 9 with chance `chest_tier9_chance` (new server property, default 0.25, change live with `/modifydouble`), otherwise from the tier 8 profile 7,200 lower. Same lock codes, so the same keys work. Live after the 2026-12-18 05:04 restart |
| 2026-12-18 | Fix: Dozer's salvage bags (100620–100690, clones of retail bags) couldn't be used for tinkering, because recipes are found by the source's wcid (hard-coded retail wcids in `GetNewRecipe` and `cook_book` rows), and the clones matched neither. Recipe lookups now use the retail wcid taken from the clone's class name `dozer-salvage-<wcid>`: 48 materials through `GetNewRecipe`, the rest through `cook_book`, same as retail. Live after the 2026-12-18 05:04 restart |
| 2026-12-18 | Casters can take a second imbue: a rend plus Critical Strike or Crippling Blow (melee keeps rend + Critical Strike or Armor Rending). On casters Crippling Blow always counts as an imbue (on melee, next to another imbue, it's still treated as the foolproof bonus), so rend + Fire Opal is a full pair. Also logged: refused crafts with the reason (`[CRAFT] … refused`) and salvage with no recipe on a target. Live after the 2026-12-18 05:30 restart |
| 2026-12-17 | Three new custom dungeons with Portal Hub portals and daily kill tasks: The Construct (golems 115–160, 291 spawns, The Keymaker 1,000 kills), Mobil Avenue (shadows 160–200, 153 spawns, The Trainman 2,000 kills), Machine City (Virindi Guardians/Sentinels 265 with HP cut to 4,000/6,000 and melee defence to 520/540, tier 9 loot, 300/400 luminance, 203 spawns, Deus Ex Machina 3,000 kills). 3-minute respawn. Live after the 2026-12-17 16:59 restart |
| 2026-12-17 | Drudge Depths: drudges respawn 3 minutes after dying (was 5). Live after the 2026-12-17 16:59 restart |
| 2026-12-17 | Drudge Depths: Drudge Wilter melee defense lowered from 597 to 520 (a 531 attack skill now hits about 58% of the time, was about 12%), staying a step above the Pilferer's 500. Live for new spawns after /clearcache |
| 2026-12-17 | Drudge Depths: Drudge Pilferer melee defense lowered from 723 to 500 (a 531 attack skill now hits about 72% of the time, was under 1%). Live for new spawns after /clearcache |
| 2026-12-17 | Morpheus's promissory note box now gives 500 Promissory Notes for 1 Rare Token (was 10), renamed Box Of 500 Promissory Notes. Live now for new boxes after /clearcache |
| 2026-12-17 | Rare Tokens are no longer bonded or attuned: they can be traded, given and dropped. New tokens are unbound now; tokens already in packs were unbound at the 2026-12-17 16:59 restart. The Matrix Hive salvage token, copied from the Rare Token, stays bonded and attuned |
| 2026-12-17 | Monroe moved next to Marid on the Marketplace south wall (60.5, -44), out of the west tunnel entrance he was blocking. Live after the 2026-12-17 16:59 restart |
| 2026-12-17 | Drudge Depths drudges give luminance: Pilferer 200, Wilter 300 per kill (x5 = 1,000 / 1,500), shared in fellowships. Live for new spawns after /clearcache (no restart) |
| 2026-12-17 | Portal Hub: Bandit Castle portal (copy of retail 1102, no level requirement), 40 m north-east of the centre, across from the Augmentation Realm portal. Live after the 2026-12-17 08:28 restart |
| 2026-12-17 | Portal Hub: all 43 augmentation trainers (every NPC with an emote for the Blank Augmentation Gem 29295: the XP augmentations plus Donatello Linante's Lesser Benediction and Nalicana) placed in a 7-wide grid in the north-west corner (x 10–37, y 159–186), facing south; same weenies as the originals, so the augmentation quest flags are shared. Live after the 2026-12-17 08:28 restart |
| 2026-12-17 | Monroe (46424, stipends) and Marid (46425, stipend vendor) placed in the Marketplace main hall, south wall either side of the Rare Exchanger; same weenies as Arwic so stipend timers are shared. Live after the 2026-12-17 08:28 restart |
| 2026-12-17 | Portal Hub: Augmentation Realm portal (copy of the Upper Level entrance 30061, level 125 requirement removed, renamed, destination moved to beside Sir Bellas on the Main Level, 0x00560124), 40 m north-west of the centre. Live after the 2026-12-17 08:28 restart |
| 2026-12-17 | The Merovingian: Drudge Depths daily kill task beside its Portal Hub portal: 5,000 Pilferer/Wilter kills (KillQuest DrudgeDepthsKills) for 133,333,333 quest XP (x5 x3 = 2,000,000,000) and 1,000,000 luminance (x5 = 5,000,000), 20-hour lockout (DrudgeDepthsDailyWait); same emote script as Trinity. Live after the 2026-12-17 06:37 restart |
| 2026-12-17 | Drudge Depths: custom dungeon in the empty landblock 00AE (1,701 rooms, entrance 0x00AE0100): 376 spawns at the floor centre of every room with a 16 m2+ floor (not near the entrance), Pilferers (clone of 73227, holiday death script removed) in the shallower half by walking distance, Wilters (clone of 88154) deeper; both get a corpse (retail had NoCorpse) and tier 9 loot; 5-minute respawn on one linked generator; Portal Hub portal 40 m south. Live after the 2026-12-17 06:37 restart |
| 2026-12-17 | Tier 9 loot: a treasure_death row with tier 8 and a treasure type 9000–9099 rolls as tier 8 then gets gear ratings up to +5 (1 30%, 2 30%, 3 20%, 4 13%, 5 7%, same 25% chance to have one), melee +3 damage, missile +3 elemental bonus (or +0.10 DamageMod if non-elemental), caster +0.03 ElementalDamageMod. Live after the 2026-12-17 06:37 restart |
| 2026-12-17 | 4 accounts per IP, but only 3 outside the Marketplace: the 4th character logs in at the Marketplace (if 3 others from the same IP are already out) and any teleport out of the Marketplace (portals, recalls, gems, ties) is refused while 3 others are out. It can leave once one of them logs out or comes to the Marketplace. A character mid-teleport counts where it's going. Admins/sentinels and AllowUnlimitedSessionsFromIPAddresses IPs are exempt. Live after the 2026-12-17 06:37 restart |
| 2026-12-17 | Level 8 spells on the 5 Professors cost 25 MMD per school (was 100); the yes/no popup and "I'll need" line say 25. Live after the 2026-12-17 06:37 restart |
| 2026-12-17 | `/bank transfer` (`/b t`): send legendary keys, aged keys or pyreals from your bank to another player's bank by character name, online or offline; both balances change in one database transaction; the recipient is told if online; logged as [BANK] … transferred. Live after the 2026-12-17 06:37 restart |
| 2026-12-16 | Fellowship invites reach busy players (setting `fellow_busy_no_recruit` = false; was true, retail). Players who are mid-action, e.g. macroing, no longer answer "is busy". Live without a restart |
| 2026-12-16 | Legendary chest room: 6 each of Legendary Weapon (48744), Armor (48741), Magic (48742) and Legendary Chest (48743) in the empty room south of the portal room (x 85-105, y -65..-45; cells 016C021C/021D/0238/0239), GUIDs 7016CE20-7016CE37. Live after the 2026-12-16 22:06 restart |
| 2026-12-16 | Matrix Hive Foolproof salvage drop lowered from 0.5% (1 in 200) to 0.2% (1 in 500) per Legionary kill. Live after the 2026-12-16 22:06 restart |
| 2026-12-16 | Fellowship luminance reaches every fellow in range, flagged or not: ACE skipped fellows without MaximumLuminance (the retail luminance flag), and since nobody here has it, fellowship kills gave nobody luminance. Solo kills were never affected. Live after the 2026-12-16 13:31 restart |
| 2026-12-16 | Luminance spent straight from the bank: `SpendLuminance` uses the character's luminance first and takes the rest from the account bank; emote luminance checks (InqInt64Stat AvailableLuminance, 290 checks on 24 NPCs, all of which also spend) count the bank too. `/bank withdraw lum` removed (it was capped by the character's maximum luminance); `/bank deposit lum` still works. Live after the 2026-12-16 13:31 restart |
| 2026-12-16 | Restart warning: a restart is now started with a delay, so players get ACE's in-game countdown broadcasts plus a message that it's a restart and the server will be back online shortly. Live after the 2026-12-16 22:06 restart (the countdown itself already works) |
| 2026-12-16 | Legendary Keys (the Matrix Hive drop) also open the plain Legendary Chest (Arwic, Marketplace chest room), which in retail took only an Aged or Durable Legendary Key; Aged keys still work. Key use text updated to match. Live after the 2026-12-16 22:06 restart |
| 2026-12-16 | Fellowship luminance pays like even-share XP: each fellow in range gets 75% (2 in range), 60% (3), 55% (4), 50% (5), 45% (6), 40% (7), 35% (8) or 30% (9+) of the kill's luminance, instead of the kill split by the whole fellowship with out-of-range shares lost. Quest luminance still isn't shared. Live after the 2026-12-16 22:06 restart |
| 2026-12-16 | Login message: a chat line on every login with the Discord invite and the patch notes link. Live without a restart |
| 2026-12-16 | Portal Hub: Ayan Baqur portal, 40 m west of the centre (opposite the Matrix Hive portal). Live after the 2026-12-16 22:06 restart |
| 2026-12-16 | Vendor overcharge fix: the Crate of Boxed Augmentation Gems cost 3 Rare Tokens (shown as 1), the Box Of Ten Promissory Notes 4, Dozer's vouchers 200 Salvage Tokens and the Portal Hub Gem 1,500 pyreals. Gem-type items are priced from their per-unit value, which was still the retail one; it now matches the listed price. Live after the 2026-12-16 22:06 restart |
| 2026-12-16 | The Oracle sells Diamond Scarabs (7299, 140 pyreals); no player-reachable vendor had them |
| 2026-12-15 | `/bank deposit` (and `/b d`) also turns Pyreal Peas (8330) into 50,000 pyreals and Gold Peas (8327) into 25,000 each, their item value (vendors pay 60-100% of that; the cheapest shop sells them at exactly that value, so there is no profit loop). One-way: withdrawals still pay coins and notes. Live after the 2026-12-16 13:31 restart |
| 2026-12-15 | Crystal of Brilliance: Item Spellcraft 700 (it had none, so the resist roll used 0 and players could resist its buffs) and moved to the centre of the main Marketplace hall (cell 016C01BD, 54.9, -35.1). Live after the 2026-12-16 13:31 restart |
| 2026-12-15 | Vendors using bank pyreals, part 2: the client refused to click Buy when carried pyreals were short, so opening or refreshing a pyreal vendor now tells the client carried + banked pyreals (CoinValue update, display only; the server still counts carried pyreals and takes the rest from the bank). Live after the 19:54 restart |
| 2026-12-15 | Vendors use banked pyreals: if the pyreals you carry don't cover a purchase, the rest is taken from your account bank (including trade notes you deposited, which the bank holds as pyreals), with a chat message showing the amount and new balance. Vendors with their own currency (Rare Tokens etc.) are unchanged |
| 2026-12-15 | Crystal of Brilliance also casts level 8 Strength, Endurance, Coordination, Focus, Magic Item, Weapon, Item and Armor Tinkering (Incantation "Other" spells 4324, 4298, 4296, 4304, 4591, 4639, 4565, 4511) after the legendary cantrips; 5 minutes like the rest |
| 2026-12-15 | Test-only 150-slot Matrix Pack (wcid 100150, green), not sold anywhere; spawn with `/create 100150` to see how the client handles packs over 102 |
| 2026-12-15 | Matrix Packs raised from 96 to 102 slots, the same as the main pack (ItemsCapacity int 6 = 102, description updated) |
| 2026-12-15 | Matrix Packs: 96-slot packs on the Oracle for 999,999 pyreals (Value 714,285 × 1.4 markup; was 25 MMDs before testing), clones of the retail Backpack (136) with unused icon colours 0x06001BB2 green, 0x06001BB8 teal, 0x06001BB1 olive, and the normal 0x06001BAF brown; the colour itself comes from PaletteTemplate (int 3) on the pack's ClothingBase 0x1000019B: 8 Green, 77 BlueGreen (teal), 17 Yellow (olive), 21 Gold (brown). Being tested before announcing |
| 2026-12-15 | Rares lowered: any rare 1 in 1,500 (was 1 in 500), tier 2 1 in 10,000, tier 3 1 in 125,000 (both now set as overall odds), Rare Token 1 in 20,000 (was 1 in 1,000, now its own setting). Tiers 4–6 keep their retail ratio to the base rate. The base rate is live at once; the tier and token odds need the restart |
| 2026-12-15 | Asheron's Castle attribute respec (Chafulumisa 44950) always free with a 1-day cooldown: quest AttributeReset30Day min_Delta 2592000→86400; after the cooldown she offers the free yes/no instead of the MMD + luminance one |
| 2026-12-15 | `/fship landblock` (or `/fship lb`): invite every player on your dungeon landblock who isn't in a fellowship; dungeons only, not the Marketplace; leader or open fellowship; skips players ignoring fellowship requests |
| 2026-12-15 | Whispering "xp" (also "xp?" / "xp!") to anyone in a fellowship joins it with no popup; skipped if the sender is already in a fellowship or the fellowship is full or locked. The whisper is still delivered |
| 2026-12-15 | `/enl` (and `/enlighten`) enlightenment at level 275, no cap: lose level, skills and skill XP, buffs, fellowship; keep unspent XP, attributes, lum auras, augs, society, quests; +1 all trained skills and +2 vitality each. Modelled on the ACECustom fork's /enlighten (AGPL) without its token/luminance costs |
| 2026-12-15 | Morpheus sells a Box Of Ten Promissory Notes for 1 Rare Token |
| 2026-12-15 | Morpheus sells a Crate of Boxed Augmentation Gems for 1 Rare Token; using it gives 5 Boxed Augmentation Gems |
| 2026-12-15 | Pathwarden watch limits changed to 1 chest per account and 3 per IP. The first claim over either limit warns in global chat; the second bans the IP (was: 5th claim from one IP warns, 6th bans) |
| 2026-12-15 | Neo's five Purified Mouryou weapons lose their rends (Crushing Blow, Shadow slayer, armor-ignore), so they're only good for tailoring. Copies bought earlier keep them |
| 2026-12-15 | Crystal of Brilliance next to the Oracle: casts Brilliance (2348), Legendary Strength/Endurance/Focus (6107, 6104, 6105) and Legendary Armor/Weapon/Item/Magic Item Tinkering (6042, 6039, 6057, 6062) on whoever uses it; everything it casts lasts 5 minutes |
| 2026-12-15 | Tinkering: 12 tinks instead of 10; melee weapons can take a second imbue (rend + Critical Strike or Armor Rending); 1% chance for a foolproof imbue on a melee weapon or caster to also add Crippling Blow |
| 2026-12-14 | All earned luminance (kills, quests, fellowship shares) goes to the account bank instead of the character's luminance pool, whether or not the character has unlocked luminance or is at its cap |
| 2026-12-14 | Matrix Hive Legionaries raised from level 100 to 200 (attributes, 1,500 health/stamina, defence and attack skills, armour ×7/3 keeping element ratios, bite damage 45→100) with XP 80k→300k and luminance 50→150 per kill; retail Swarm Legionaries elsewhere unchanged |
| 2026-12-14 | Matrix Hive Legionaries renamed "Matrix Swarm Legionary" (quest tracker text updated to match) |
| 2026-12-14 | Dozer's shop window was empty (the game client won't show salvage in a shop), so he now sells a Salvage Bag Voucher per material that turns into the bag when used |
| 2026-12-14 | Dozer's shop lists Steel, Granite, Iron, Mahogany and Green Garnet vouchers first, then the rest alphabetically |
| 2026-12-14 | Generated loot's Arcane Lore requirement capped at 375 (applies to newly generated items; tinkering can still raise it afterwards) |
| 2026-12-14 | `/b` added as a short name for `/bank` (so `/b d` = `/bank deposit`, `/b w lum all` = `/bank withdraw lum all`) |
| 2026-12-14 | Selling trade notes to a vendor pays pyreals again (any sale that includes a trade note is paid fully in pyreals; other sales of 250,000+ still pay mostly in MMD notes) |
| 2026-12-14 | Pathwarden Chest also gives a Portal Hub Gem and a Town Network Portal Gem (the ones the Oracle sells) |
| 2026-12-14 | Rare Exchanger added to the Marketplace main hall (south end): give him an MMD, then a rare gem, for a random rare gem |
| 2026-12-14 | Stipends every 2 days instead of weekly: Monroe's Town Network stipend (and his 4-per-month cap removed) and the Society Masters' stipend; their dialogue says "two days" |
| 2026-12-14 | All 48 of Tank's melee weapons get +10% attack (none had an attack mod). Copies bought earlier keep their old stats |
| 2026-12-14 | Tank also sells healing kits (Handy to Plentiful), Lesser and Greater Stamina Kits, and a fletcher's stock (special arrows/quarrels, heads, shafts, spiketails and wrapped bundles, prismatic arrowheads) |
| 2026-12-14 | Tank's two-handed Piercing Nodachi and Piercing Greataxe are now Slashing Nodachi and Slashing Greataxe (slash damage, Slash Rending) |
| 2026-12-14 | Pathwarden Chest also gives the Foci of Shadow (Void Magic), alongside the other four foci |
| 2026-12-14 | Trinity has black hair and a fixed hairstyle (no random hair roll on spawn) |
| 2026-12-14 | Matrix Hive: custom Olthoi dungeon in the unused landblock 8302 (a spare copy of the Training Academy; only its Olthoi tunnels are used): 346 no-corpse Legionaries on a 60 s respawn (placed at each room's floor centre; room reference points can lie outside the room and fail to spawn) with bonus drops into the killer's pack, the Matrix Queen boss with a head drop, a Portal Hub portal, Trinity's daily 5,000-kill quest, Salvage Tokens and Dozer the salvage vendor |
| 2026-12-14 | Creepy Canyons XP boost removed (Darling, Stompers back to normal XP; Egg Orchard keeps 2×) |
| 2026-12-14 | Rare drop chance lowered from 0.8% to 0.2% (rares 1 in 500, Rare Tokens about 1 in 1,000, since tokens follow the rare rate) |
| 2026-12-14 | `/bank`: account-wide bank for pyreals/trade notes, luminance and legendary keys |
| 2026-12-14 | The Oracle buys most item types (the Arcanum Broker's list, 38460, plus crafting types so level 8 quills sell) and stacks worth up to 100,000,000 |
| 2026-12-14 | All vendors pay sales of 250,000+ mostly in MMD trade notes (250,000 each) instead of pyreal stacks, so big sales fit in your pack |
| 2026-12-13 | Neo, the tailor vendor (tailoring tools, shadow dyes, Matrix-style looks) |
| 2026-12-13 | Rare Tokens (drop at half the gem rare chance) and Morpheus, the rare vendor |
| 2026-12-13 | Respawn 2× now also covers dungeon monsters on shared "Linkable Monster Generator" spawners (about 75,000 placed monsters, most dungeons) |
| 2026-12-13 | Creepy Canyons respawn 4 min → 2 min |
| 2026-12-13 | The Oracle's Gift ring in the Pathwarden Chest |
| 2026-12-13 | Punc's Gift bracelet in the Pathwarden Chest |
| 2026-12-13 | Graveyard: night spawns 24/7, day spawns off |
| 2026-12-13 | No pyreal loss on death |
| 2026-12-13 | Town Network Portal Gem: instant teleport instead of portal summon |
| 2026-12-13 | Garbage Barrel in the Marketplace (retail barrel 34726) |
| 2026-12-13 | Portal Hub: Asheron's Castle portal |
| 2026-12-13 | Town Network Portal Gem made unlimited-use |
| 2026-12-13 | Portal Hub outer ring: 12 more portals (Halls of Metos … Catacombs of Torment) |
| 2026-12-13 | Cypher armor vendor: 190 no-requirement armor pieces, including tailoring looks |
| 2026-12-13 | Portal Hub: 13-portal ring at the north-east world edge, plus the instant, reusable Portal Hub Gem (1p at the Oracle) |
| 2026-12-13 | Egg Orchard and Creepy Canyons monsters give 2× XP (before the server-wide 5×) |
| 2026-12-13 | Fellowship chat commands `/fcreate`, `/invite`, `/fquit`, `/fdisband` |
| 2026-12-13 | Level 7+ beneficial buffs last 5 hours |
| 2026-12-13 | Prismatic Pea added to the Oracle |
| 2026-12-13 | `/marketplace` instant; new `/mp` |
| 2026-12-13 | Level 8 spells on the 5 Professors (100 MMD each) |
| 2026-12-13 | War ring scrolls on the Oracle at 5,000p |
| 2026-12-13 | Egg Orchard melee and magic defense halved |
| 2026-12-13 | Monster respawn twice as fast |
| 2026-12-13 | Level requirements removed from Withered, Creepy Canyons and Egg Orchard portals (copies and originals) |
| 2026-12-13 | Marketplace portal courtyard: 3 Withered, Creepy Canyons, Egg Orchard |
| 2026-12-13 | Tank weapons vendor (Fire and Pierce Rending weapons, wands, +10% melee defense) |
| 2026-12-13 | Professor price dialogue fixed; Item Magic levels 3–5 at 1 MMD |
| 2026-12-13 | Server renamed to TheMatrix |
| 2026-12-12 | The Oracle (archmage items); Professors level 6 at 5 MMD, level 7 at 7 MMD |
| 2026-12-12 | Pathwarden Chest extra gear, 75 MMDs; level 50 on Academy exit |
| 2026-12-12 | Rates: XP 5×, quest XP 3×, luminance 5×, drop boosts, no house rent, PK Lite and more |
| 2026-12-12 | Fellowship size 9 → 30 |
| 2026-12-12 | World database switched to ACE-World-16PY-Patches v0.9.296 |
