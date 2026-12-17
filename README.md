# TheMatrix

An Asheron's Call (ACEmulator) server. **High-XP PvE, in beta: new content is added daily.**

**Connect:** `thematrixac.duckdns.org`, port `9000` (it's in ThwargLauncher's server list as *TheMatrix*).
You need your own Asheron's Call client and game files.

## Features

### Rates and rules
| Setting | TheMatrix | Retail / ACE default |
|---|---|---|
| Experience (`xp_modifier`) | 5× | 1× |
| Quest experience (`quest_xp_modifier`) | 3× on top of the 5× | 1× |
| Luminance (`luminance_modifier`) | 5× | 1× |
| Aetheria drops (`aetheria_drop_rate`) | 3× | 1× |
| Trophy drops (`trophy_drop_rate`) | 2× | 1× |
| Legendary cantrip drops (`legendary_cantrip_drop_rate`) | 2.5× | 1× |
| Rare drop chance (`rare_drop_rate_percent`) | 1 in 1,500 (0.0667%; was 1 in 500 until 2026-12-15) | 0.04% (1 in 2,500) |
| Tier 2 / tier 3 rare (`rare_tier2_odds`, `rare_tier3_odds`) | 1 in 10,000 / 1 in 125,000 | 1 in 25,000 / 1 in 250,000 |
| Rare Token (`rare_token_odds`) | 1 in 20,000, rolled separately | none |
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
- The **Training Academy** works as in retail. On exit, players reach **level 50**.
- The **Pathwarden Chest** has extra starter gear, including:
  - 75 MMDs (250,000-pyreal trade notes);
  - 500 Prismatic Tapers;
  - a **Portal Hub Gem** and a **Town Network Portal Gem** (neither is used up);
  - all 5 magic foci (Enchantment, Artifice, Verdancy, Strife and Shadow for Void), so every school can be learned;
  - no-requirement **Aerfalle's Mana-infused Pallium** and **Quick Strike Gauntlets**;
  - **Punc's Gift**, a no-requirement bracelet with Epic Invulnerability, Epic Magic Resistance, Epic Strength, Moderate Coordination, Epic Health Gain and Epic Stamina Gain (health and stamina regeneration). Its mana never runs out. It's bonded and attuned, so it never drops on death and can't be traded.
  - **The Oracle's Gift**, a no-requirement ring with legendary cantrips for every offensive skill: Heavy, Light, Finesse, Two Handed, Missile, Dual Wield, Sneak Attack, Dirty Fighting, Recklessness, War Magic and Void Magic. Its mana never runs out; bonded and attuned.
- **One set of starter chests per account, please.** Each account gets 1 Pathwarden Chest, and each internet connection up to 3 (one per account, matching the 3-account limit). The first chest over either limit gets a warning in global chat; the next one gets that connection banned.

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
- **Matrix Packs** (102 slots, same as the main pack), sold by the Oracle for **1 million pyreals** each (999,999), in four colours: **Green**, **Teal**, **Olive** and **Brown**. The retail Backpack holds 24 (the biggest retail pack, a rare, holds 48). You can still carry 7 side packs (8 with Shadow of the Seventh Mule). *Being tested; not announced yet.*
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
- **Morpheus**, next to the Oracle, trades **Rare Tokens** for rares: every rare weapon (61) costs **5 tokens** and every rare armor piece or shield (32) costs **3 tokens**. He also sells a **Crate of Boxed Augmentation Gems** for **1 token**; using it gives **5 Boxed Augmentation Gems**. A **Box Of Ten Promissory Notes** is also **1 token**. He doesn't buy items.
- **Neo**, next to Morpheus, is the tailor. He sells:
  - **tailoring tools:** armor and weapon tailoring kits, the top and bottom layering tools, and the main, middle and lower reduction tools;
  - **Green, Red and Blue Shadow Dye;**
  - **Matrix-style looks** with no requirements: the Trench Coat, the White Rabbit Mask, seven "Agent" masks (Virindi, Obsidian Director's, Shadow and Inviso), both Shou-jen ninja outfits (the Master Liao quest set and the Reinforced set), and 19 katanas, tachis and nodachis. They have no spells or imbues, armor is capped at 200 and weapon damage at 53, and the Purified Mouryou weapons have their Crushing Blow, Shadow slayer and armor-ignore removed, so they're for style and tailoring, not upgrades.
- **Garbage Barrel** at the end of the vendor row: give it any item to throw it away (attuned items are refused).
- **The 5 Professors** (spell teachers):
  - all price dialogue matches the real prices;
  - Item Magic levels 3–5 cost 1 MMD each;
  - level 7 costs 7 MMD and level 6 costs 5 MMD;
  - **level 8 is new**, at 100 MMD per school. Say `level 8` near a Professor and click Yes.
- **Portal courtyard** with no level requirements:
  - Ravaged Cathedral, Vile Sanctuary and Banished Assembly (the Withered dungeons);
  - Creepy Canyons;
  - Egg Orchard.

- **Matrix Hive**, a new Olthoi dungeon through its own portal at the **Portal Hub** (40 m east of the centre, off to the side): **346 Matrix Swarm Legionaries** (2–3 per tunnel room) (level 200: 1,500 health, 350 armour, ~100 damage bites; 300,000 XP and 150 luminance per kill before the 5× multipliers; only this dungeon's copy is changed) that respawn every 60 seconds and **leave no corpse**. Instead each kill has a chance to put a bonus straight into your pack: **1% an MMD**, **0.2% (1 in 500) a random Foolproof salvage**, **0.5% a Salvage Token**, **1% a Legendary Key** (if your pack is full, it lands on the ground). You arrive in the Academy tunnels' old boss room; at the far end, 76 rooms in, is the **Matrix Queen** (level 200, 2,000,000 XP, 500 luminance, respawns every 10 minutes), who always drops the **Head of the Matrix Queen**.
- **Trinity** stands beside the Matrix Hive portal with a **daily quest: kill 5,000 Legionaries**. The reward is **1,000,000,000 XP** and **2,500,000 luminance** (after the multipliers). You can repeat it every 20 hours.
- **Dozer**, in the Marketplace across the room from Neo, trades **1 Salvage Token for a Salvage Bag Voucher**; use the voucher to get a full bag of salvage (100 units, workmanship 10) of any of 71 materials.

### Portal Hub
- **Portal Hub Gem:** sold by the Oracle for **1 pyreal**. It never gets used up, and using it **teleports you instantly** to the Portal Hub, two rings of portals plus Asheron's Castle (26 in all), plus an **Ayan Baqur** portal on the west side on the empty sand flats at the far north-east edge of the world. You can't use it while your PK timer is active, or inside the Training Academy.
- **The portals**, all with no level requirements. Inner ring:
  - Graveyard, Hoshino Fortress, Rynthid Encampment, Paradox-touched Valley Tent, Neftet and Gear Knight Invasion Area (the end-game set);
  - The Colosseum, Aerlinthe Island, Black Spawn Den and Hills Citadel (Lugian Citadel);
  - Facility Hub, Town Network, and a portal back to the Marketplace.
- **Outer ring**, sorted by the original level, lowest due north then clockwise: Halls of Metos, Golem Sanctum, Tusker Holding, Empyrean Facility Upper Level, Throne of the Tusker King, Tusker Lacuna, Matron Hive East, Vissidal Island, Path of the Blind, Prismatic Ziggurat, Mhoire Armory, Catacombs of Torment.
- **Asheron's Castle** has a spot of its own, due north beyond the outer ring.

### Gameplay
- **Rare Tokens** drop from monsters that can drop rares, at 1 in 20,000 per kill, rolled separately from normal rares. They have the gold rare background, so rare loot rules pick them up. Spend them at Morpheus.
- **The Graveyard is always in night mode.** Its night spawns (undead, wisps, ghosts, pyre champions, exhumed bones) run around the clock, along with night-only NPCs like Hurnmel the Smith and Lady Tairla Mhoire. Its daytime rat and pyre skeleton camps are switched off. The sky still follows the normal day/night cycle.
- **You never drop pyreals when you die.** Retail drops half your pyreals above level 5. Trade notes never dropped anyway, because they're bonded. Other death items work as in retail.
- **The Town Network Portal Gem teleports you instantly and is never used up**, like the Portal Hub Gem, instead of summoning a portal. This applies to new gems; ones bought before the change keep the old behaviour.
- **Level 7 and 8 buffs last 5 hours.** This covers every helpful enchantment of level 7 or higher, including Incantations. Debuffs, damage-over-time spells and Vitae are unchanged.
- **Egg Orchard monsters** have half their usual melee and magic defense, and give **2× XP**.
- **Creepy Canyons monsters** (Stompers, Darling) give normal XP (the 2× boost was removed on 2026-12-14) and respawn every 2 minutes instead of 4.
- The same monster types elsewhere get the same boost: Stompers in the Hidden Laboratory, and the Olthoi Slashers and Slayers from the Asheron Invasion spawner in Matron Hive East.
- **Enlightenment with `/enl`** at level 275, as many times as you like:
  - **Needs:** level 275, no vitae, out of combat, not in a dungeon (the Marketplace is fine), and enough free main-pack slots to take off everything you wear.
  - **You lose:** your level (back to 1), all skills and the experience spent on them, active spells, and your fellowship.
  - **You keep:** unspent experience, attributes, luminance auras, augmentations, society, quests and items.
  - **You gain:** +1 to all trained skills and +2 vitality per enlightenment, the retail titles for the first five, and a server-wide announcement.
  - The retail Font of Enlightenment still works with its own rules.
- **Attribute respec is free, once a day:** Chafulumisa in Asheron's Castle resets your attributes for free every time, with a 1-day cooldown (retail: first one free, then 10–100 MMDs + 100k–1M luminance, 30-day cooldown). The Wardens' 30-minute window to make attribute gems is unchanged.
- **Tinkering:**
  - Items can be tinkered **12 times** instead of 10, both weapons and armor. Tinks 11 and 12 are harder (difficulty ×5 and ×5.5, after ×4.5 for the 10th).
  - **Melee weapons can hold two imbues:** one rending imbue (Acid, Bludgeon, Cold, Lightning, Fire, Pierce or Slash) plus either Critical Strike or Armor Rending, in either order. Armor, missile weapons and casters still take only one imbue.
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
| `/enl` | **Enlighten** at level 275 (same as `/enlighten`; `/enl info` explains it). Asks for a Yes first, then a short ritual: stay put. |

The game client keeps `/fellow`, `/fellowship`, `/f`, `/g` and `/group` for fellowship chat, so server commands can't use those names.

---

## Change log (newest first)

| Date | Change |
|---|---|
| 2026-12-16 | Fellowship invites reach busy players (setting `fellow_busy_no_recruit` = false; was true, retail). Players who are mid-action, e.g. macroing, no longer answer "is busy". Live without a restart |
| 2026-12-16 | Legendary chest room: 6 each of Legendary Weapon (48744), Armor (48741), Magic (48742) and Legendary Chest (48743) in the empty room south of the portal room (x 85-105, y -65..-45; cells 016C021C/021D/0238/0239), GUIDs 7016CE20-7016CE37. Live after the next restart |
| 2026-12-16 | Matrix Hive Foolproof salvage drop lowered from 0.5% (1 in 200) to 0.2% (1 in 500) per Legionary kill. Live after the next restart |
| 2026-12-16 | Fellowship luminance reaches every fellow in range, flagged or not: ACE skipped fellows without MaximumLuminance (the retail luminance flag), and since nobody here has it, fellowship kills gave nobody luminance. Solo kills were never affected. Live after the 2026-12-16 13:31 restart |
| 2026-12-16 | Luminance spent straight from the bank: `SpendLuminance` uses the character's luminance first and takes the rest from the account bank; emote luminance checks (InqInt64Stat AvailableLuminance, 290 checks on 24 NPCs, all of which also spend) count the bank too. `/bank withdraw lum` removed (it was capped by the character's maximum luminance); `/bank deposit lum` still works. Live after the 2026-12-16 13:31 restart |
| 2026-12-16 | Login message: a chat line on every login with the Discord invite and the patch notes link. Live without a restart |
| 2026-12-16 | Portal Hub: Ayan Baqur portal, 40 m west of the centre (opposite the Matrix Hive portal). Live after the next restart |
| 2026-12-16 | Vendor overcharge fix: the Crate of Boxed Augmentation Gems cost 3 Rare Tokens (shown as 1), the Box Of Ten Promissory Notes 4, Dozer's vouchers 200 Salvage Tokens and the Portal Hub Gem 1,500 pyreals. Gem-type items are priced from their per-unit value, which was still the retail one; it now matches the listed price. Live after the next restart |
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
