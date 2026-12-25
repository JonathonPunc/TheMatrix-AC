# Suit Search for Virindi Global Inventory

A one-file suit builder for Asheron's Call. It reads the item database that the
**Virindi Global Inventory** plugin keeps, and finds the best armor suits it can
build from everything your characters hold. That includes mules on other
accounts, as long as Global Inventory has seen them.

It works on any server: TheMatrix, retail-style ACE servers, and so on.

## How to use it

1. Download `suit-search.html` and open it in a browser (Chrome, Edge or Firefox).
2. Click **Open your inventory file**, or drop the file on the page. The file is
   in your Virindi plugins folder, named after your server, for example:
   `C:\Games\VirindiPlugins\VirindiGlobalInventory\_ServerName.db`
3. Pick who will wear the suit, the cantrips and sets you want, and click
   **Find suits**.

Log each character in with Global Inventory running first, so their items are in
the file. Re-open the file after a play session to pick up new loot.

**Privacy:** the file is read inside your browser. Nothing is uploaded or sent
anywhere, and the page loads nothing from the internet.

## What it does

- **Mixes items from all your characters.** Every piece shows who holds it, and
  whether someone is wearing it right now.
- **Names as the game shows them**, material first ("Gold Ring", "Silk Bandana").
- **A search string per character** for each suit: the pieces that character holds,
  joined with `|`, with a Copy button. Paste it into a search box that takes regular
  expressions to find those pieces on your mule.
- **Skips items above the wearer's level** (can be turned off).
- **Skip any slot** you want to keep your own item in, like a rare helm or a
  favourite ring. Untick the slot under **Slots to fill**; no piece that covers
  it is used, so sleeves or a coat that reach a skipped slot are left out too.
- **Cut armor down to one slot.** Loot armor that covers several slots can be
  cut with the reduction tools, and the search does this for you: a coat becomes
  a breastplate, sleeves become pauldrons or vambraces, and leggings become a
  girth, tassets or greaves. When a suit uses a cut piece, its row says
  **Cut down to ... only** and names the tool (Armor Main, Lower or Middle
  Reduction Tool). Untick **Allow cutting armor down to one slot** to keep every
  piece whole.
- **Up to three armor sets at once**, each with its own piece count, for
  example 5/4, 5/2/2 or 3/3/3 splits.
- **Cantrips:** pick any you want from a filterable list. Each shows how many of
  your items carry it. The seven protection cantrips (Acid, Bludgeoning, Flame,
  Frost, Piercing, Slashing and Storm Ward) are selected by default. A suit
  scores the best tier it reaches for each cantrip, so a duplicate adds nothing.
- **Better ratings win ties:** when a cantrip is already covered by another piece, or several pieces have it, it takes the
  ones with the higher ratings. Every suit gets a last check of all your other pieces in every slot.
- **Ratings:** damage, damage resist, crit damage, crit damage resist, heal
  boost and vitality, each with its own weight (Off, Low, Normal or High). At
  Normal, 5 rating points are worth one cantrip tier, for example Epic to
  Legendary.
- **Armor level** as a tie-breaker, with a slider for how much it matters.
- **Results:** the top suits slot by slot, covering armor, underclothes,
  jewelry, trinket and cloak. Each shows every wanted cantrip as Legendary,
  Epic or missing, plus set counts, total AL and rating totals.
- **Exclude** any piece to see what replaces it.

## Item finder

Below **Find suits** is the **Item finder**. Pick a rating (Damage, Crit damage, Vitality and so on) and a minimum, for example Damage at least 5, then click **Find items**. It lists every item that has at least that much of the rating, from the characters ticked under **Take items from**. Each row shows the slot, who holds the item, its wield level and its other ratings and cantrips. Search strings for each character are listed underneath.

## Limits

- The search is fast but not exhaustive, so it can occasionally miss a slightly
  better suit.
- Only the level requirement is checked. Arcane lore and skill activation
  requirements aren't.
- AL is a plain total across the pieces.

## About

Made for the TheMatrix ACE server. This is an independent tool, not made by or
affiliated with Virindi. It reads the data file that Global Inventory writes and
uses none of Virindi's code.
