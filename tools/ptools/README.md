# PTools

One download for **Asheron's Call** players: a stats HUD and an **Auto Tinker** (as a Decal plugin), a **suit builder**
and a **weapon search**. The HUD looks like the panels VTank players know, but everything here is written from scratch
and shares no code with VTank or any other plugin.

PTools used to be called **Pools** (and **CTank** before that). Installing PTools replaces them and keeps your settings.

## What it does

- **On-screen HUD:** a dark panel with green text over the game, showing XP/hour and luminance/hour (last 10 minutes),
  XP and luminance this session, time to your next level at this rate, and how long the session has run.
  - **Drag it** anywhere with the left mouse button.
  - **Pin it** with the small box in its top right corner (filled = pinned, hollow = movable). When pinned it stays put
    and clicks on it go through to the game.
  - Its **Reset** button starts the meters over.
- **Decal window** with the same numbers and buttons: **Post stats**, **To /a** (pick the channel), **Auto**
  (auto-post every 15, 30 or 60 minutes), **HUD** on/off, **Pin**, **Reset**, **Suit builder** and **Weapon search**.
- **Post your stats** to allegiance chat, or fellowship or patron chat.
- **Auto Tinker** (its own dark window, opened with the **Auto Tinker** button or `/ptools tinker`): tinkers an armor
  piece or a weapon with one salvage material, tink by tink.
  See [Auto Tinker](#auto-tinker) below.
- **Mule** (its own window, opened with the **Mule** button or `/ptools mule`): hands every unequipped item of the kinds
  you tick to your mule, as fast as the server takes them. See [Mule](#mule) below.
- **Icons on the Virindi bar:** if you run Virindi View Service (it comes with Virindi Tank), each tool gets its own icon on
  the same bar as Virindi Tank and UtilityBelt: Stats (shows or hides the HUD), Suit builder, Weapon search, Auto Tinker
  and Mule. `/ptools bar off` removes them.
- **Blue or green:** the small colored box in every window's title bar switches all of PTools between blue (the default) and
  green. `/ptools theme blue` and `/ptools theme green` do the same.
- **Suit builder** and **Weapon search:** open the [suit search](SUIT-SEARCH.md) and the [weapon search](WEAPON-SEARCH.md)
  (both built into PTools) in your browser, and tell you where your Virindi Global Inventory file is. The suit builder
  shows item names as the game does and gives a copyable search string per character, to find the pieces on your mules.
  Both pages also work on their own, without the plugin: download `suit-search.html` or `weapon-search.html` from the release.

Luminance per hour works on TheMatrix, which reports the luminance you bank. On other servers it shows `-`.
XP per hour counts unassigned XP, so it keeps working at the level cap.

## Auto Tinker

Open it with the **Auto Tinker** button in the PTools window, or `/ptools tinker`. Drag it by its title bar; the box in
its corner closes it.

1. Put the item (armor or weapon) and the salvage bags in your pack. Select the item and click **Add selected item**.
2. Check the **Salvage** material (change it with the arrows). It starts on the usual one for the item: Steel on armor,
   Iron on melee weapons, Mahogany on bows and crossbows, Green Garnet (or Brass) on casters. It only offers
   salvage you carry that works on that kind of item, with how many full (100) bags: the server won't tinker with a partial
   bag, not even one at 99. If the usual salvage is missing, it says so. Tick **Salvage is right** beside it to confirm: Start only works once it's
   ticked, and changing the item or the salvage clears it.
3. Set the **Minimum %** (default 99.5) and **Stop at** (the tink count to stop at, up to the server's cap of 12) with the arrows.
4. Click **Start**. Before every tink it picks the bag to use: the lowest-workmanship bag that still reaches your
   minimum, so the better bags are kept for the harder tinks (foolproof bags only when nothing else reaches it).
   Each tink is added to the list as it runs: yellow while in progress, blue (or green, in the green theme) when done. **Stop**, or `/ptools tinker stop`, stops it at once.

The success chance is the server's own formula, worked out again before every tink from your current buffed skill, so
an expiring buff can't catch it out. After each tink it waits for the server's result, the item's new tink count and the
used bag leaving your pack before it starts the next one. It stops, and says why in chat and on the tab, when:
- the item reaches the tink count you picked, or the 12-tink cap
- no bag left reaches your minimum %
- a tink fails (the item is destroyed, as in the base game)
- **a buff drops:** it watches the tinkering skill the salvage uses, so losing anything that feeds it (the skill buff, Focus,
  Brilliance and so on) stops the run and tells you how far the skill fell. It also stops with 5 seconds of Brilliance left
- the server refuses a tink, or sends no result within 20 seconds and the item's tink count hasn't gone up

If your crafting "chance of success" confirmation box is on, PTools switches it off for the run (with TheMatrix's
`/tinkconfirm` command) and back on when it stops, so you don't have to click **Yes** on every tink. On a server without
that command it leaves the box alone and asks you to click **Yes** on each tink. Imbue salvage (Sunstone, Black Opal and so on) isn't
listed: imbues are one at a time anyway.

## Mule

Open it with the **Mule** button in the PTools window, or `/ptools mule`.

1. Stand next to your mule, click it, then click **Use selected**. Only a player character can be picked.
2. Check the name and tick **... is my mule**. Picking another character, or logging in again, clears the tick.
3. Tick what to give: armor and shields, clothing and cloaks, jewelry and trinkets, melee weapons, missile weapons and ammo,
   wands, salvage, gems and aetheria, pyreals and notes, keys and lockpicks, spell components, scrolls and books, food and
   healing kits, mana stones, crafting items, or everything else. Each box shows how many you carry, and your ticks are remembered.
4. Click **Go** and stand still. **Stop**, or `/ptools mule stop`, stops it at once.

**Never give list:** click **Never give**, select an item in your packs or one you're wearing, and click **Add selected**. It
stays on the list until you click **Remove**. The list is saved, and all your characters on that server share it. A stackable
item (components, for example) is protected by name, so every stack of it stays; anything else is that one item only.

It gives everything of those kinds in your main pack and side packs. Worn or wielded items are never given, and neither are
the packs themselves or foci. **Tinkered or imbued weapons stay with you too:** each weapon is appraised after you click Go, and
one that can't be appraised is also kept. The next item goes out as soon as the server confirms the last one. Attuned items can't be
given, so they are skipped and counted. It stops, and says why, when the mule is full, leaves, or isn't accepting gifts
(on the mule, turn on the character option **Let other players give you items**).

## Install

1. Download **`PToolsSetup.exe`** from the [latest PTools release](https://github.com/JonathonPunc/TheMatrix-AC/releases/latest).
2. Close every Asheron's Call window.
3. Run `PToolsSetup.exe` and click **Install**. It needs administrator rights, because Decal keeps its plugin list in
   the system registry. It copies `PTools.dll` to the folder you pick (default `C:\Games\PTools`, or where Pools or CTank was) and registers it with Decal.
   If you had Pools or CTank, it is replaced.
4. Start the game through Decal. The PTools window is in the Decal bar; type `/ptools help` in chat.

Windows may say the exe is from an unknown publisher, because it isn't code-signed: click **More info**, then **Run anyway**.
Run the setup again to update, or click **Uninstall** to remove PTools. Settings are kept in `%APPDATA%\PTools`.

Needs Decal 3.0 (and the .NET Framework 4.8 that comes with Windows 10 and 11).

## Commands

The old `/pools` and `/ct` commands still work.

| Command | What it does |
| --- | --- |
| `/ptools stats` | XP and luminance rates in chat (only you see it) |
| `/ptools post [a\|f\|p]` | say your stats in allegiance (default), fellowship or patron chat |
| `/ptools channel a\|f\|p` | where Post and auto-post go |
| `/ptools autopost <minutes>\|off` | post automatically every 5 to 600 minutes |
| `/ptools hud [on\|off]` | show or hide the on-screen panel |
| `/ptools hud pin`, `/ptools hud unpin` | lock the panel in place, or let it be dragged |
| `/ptools hud pos <x> <y>` | move the panel to an exact spot (pixels from the top left of the game window) |
| `/ptools suits` | open the suit builder |
| `/ptools weapons` | open the weapon search |
| `/ptools reset` | start the meters over |
| `/ptools menu` | open or close the PTools window |
| `/ptools theme blue`, `/ptools theme green` | color of the PTools windows and HUD |
| `/ptools tinker` | open or close the Auto Tinker window |
| `/ptools tinker stop` | stop the Auto Tinker |
| `/ptools mule` | open or close the Mule window |
| `/ptools mule stop` | stop giving items to the mule |
| `/ptools bar on`, `/ptools bar off` | show or remove the icons on the Virindi bar |
| `/ptools help`, `/ptools version` | help and version |
