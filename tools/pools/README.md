# Pools

One download for **Asheron's Call** players: a stats HUD (as a Decal plugin), a **suit builder** and a **weapon
search**. The HUD looks like the panels VTank players know, but it is written from scratch and shares no code with
VTank. It automates nothing; keep using VTank for that.

Pools used to be called **CTank**. Installing Pools replaces CTank and keeps your settings.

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
- **Suit builder** and **Weapon search:** open the [suit search](SUIT-SEARCH.md) and the [weapon search](WEAPON-SEARCH.md)
  (both built into Pools) in your browser, and tell you where your Virindi Global Inventory file is. The suit builder
  shows item names as the game does and gives a copyable search string per character, to find the pieces on your mules.
  Both pages also work on their own, without the plugin: download `suit-search.html` or `weapon-search.html` from the release.

Luminance per hour works on TheMatrix, which reports the luminance you bank. On other servers it shows `-`.
XP per hour counts unassigned XP, so it keeps working at the level cap.

## Install

1. Download **`PoolsSetup.exe`** from the [latest Pools release](https://github.com/JonathonPunc/TheMatrix-AC/releases/latest).
2. Close every Asheron's Call window.
3. Run `PoolsSetup.exe` and click **Install**. It needs administrator rights, because Decal keeps its plugin list in
   the system registry. It copies `Pools.dll` to the folder you pick (default `C:\Games\Pools`, or where CTank was) and registers it with Decal.
   If you had CTank, it is replaced.
4. Start the game through Decal. The Pools window is in the Decal bar; type `/pools help` in chat.

Windows may say the exe is from an unknown publisher, because it isn't code-signed: click **More info**, then **Run anyway**.
Run the setup again to update, or click **Uninstall** to remove Pools. Settings are kept in `%APPDATA%\Pools`.

Needs Decal 3.0 (and the .NET Framework 4.8 that comes with Windows 10 and 11).

## Commands

The old `/ct` commands still work.

| Command | What it does |
| --- | --- |
| `/pools stats` | XP and luminance rates in chat (only you see it) |
| `/pools post [a\|f\|p]` | say your stats in allegiance (default), fellowship or patron chat |
| `/pools channel a\|f\|p` | where Post and auto-post go |
| `/pools autopost <minutes>\|off` | post automatically every 5 to 600 minutes |
| `/pools hud [on\|off]` | show or hide the on-screen panel |
| `/pools hud pin`, `/pools hud unpin` | lock the panel in place, or let it be dragged |
| `/pools hud pos <x> <y>` | move the panel to an exact spot (pixels from the top left of the game window) |
| `/pools suits` | open the suit builder |
| `/pools weapons` | open the weapon search |
| `/pools reset` | start the meters over |
| `/pools help`, `/pools version` | help and version |
