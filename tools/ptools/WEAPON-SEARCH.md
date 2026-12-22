# Weapon Search for Virindi Global Inventory

A one-file weapon finder for Asheron's Call. It reads the same item database as the
[Suit Search](SUIT-SEARCH.md): the one the **Virindi Global Inventory** plugin keeps.
It lists the best weapons across everything your characters hold, mules included.

It works on any server.

## How to use it

1. Download `weapon-search.html` and open it in a browser (Chrome, Edge or Firefox).
2. Click **Open your inventory file**, or drop the file on the page. The file is
   in your Virindi plugins folder, named after your server, for example:
   `C:\Games\VirindiPlugins\VirindiGlobalInventory\_ServerName.db`
3. Pick a weapon type and click **Find weapons**.

Log each character in with Global Inventory running first, so their weapons are in
the file. Re-open the file after a play session to pick up new loot.

**Privacy:** the file is read inside your browser. Nothing is uploaded or sent
anywhere, and the page loads nothing from the internet.

It's also built into [CTank](../ctank): the **Weapon search** button opens it.

## Filters

- **Who is wielding it:** skip weapons above the character's level, and set the
  highest skill requirement you can wield.
- **Which characters' weapons** to include.
- **Type:** Heavy, Light, Finesse, Two Handed, Unarmed (cestus, knuckles, handwraps,
  claws, katars), Missile, War Magic or Void Magic casters.
- **Damage type** and **imbue:** Armor Rending, Critical Strike, Crippling Blow,
  any element rending, any imbue, or none.
- **Has spell:** for example `blood`, `legendary` or `spirit`.
- **Sort by** damage, attack bonus, melee defense or lowest requirement.

## What it shows

- **Damage**, compared within each kind: average hit for melee (max damage and
  variance), damage bonus and elemental bonus for missile, and damage vs monsters
  for casters. Pick one type for a fair ranking.
- Attack bonus; melee, missile and magic defense; imbues and tinks; wield
  requirement; spells in short form ("Blood Drinker VIII"), with cantrips in gold;
  and who holds it.
