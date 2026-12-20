# CTank

A stats HUD for **Asheron's Call**, as a Decal plugin. It looks like the panels VTank players know, but it is written
from scratch and shares no code with VTank. It automates nothing; keep using VTank for that.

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
- **Suit builder** and **Weapon search:** open the [suit search](../suit-search) and the [weapon search](../weapon-search)
  (both built into CTank) in your browser, and tell you where your Virindi Global Inventory file is.

Luminance per hour works on TheMatrix, which reports the luminance you bank. On other servers it shows `-`.
XP per hour counts unassigned XP, so it keeps working at the level cap.

## Install

1. Download **`CTankSetup.exe`** from the [latest CTank release](https://github.com/JonathonPunc/TheMatrix-AC/releases).
2. Close every Asheron's Call window.
3. Run `CTankSetup.exe` and click **Install**. It needs administrator rights, because Decal keeps its plugin list in
   the system registry. It copies `CTank.dll` to the folder you pick (default `C:\Games\CTank`) and registers it with Decal.
4. Start the game through Decal. The CTank window is in the Decal bar; type `/ct help` in chat.

Windows may say the exe is from an unknown publisher, because it isn't code-signed: click **More info**, then **Run anyway**.
Run the setup again to update, or click **Uninstall** to remove CTank. Settings are kept in `%APPDATA%\CTank`.

Needs Decal 3.0 (and the .NET Framework 4.8 that comes with Windows 10 and 11).

## Commands

| Command | What it does |
| --- | --- |
| `/ct stats` | XP and luminance rates in chat (only you see it) |
| `/ct post [a\|f\|p]` | say your stats in allegiance (default), fellowship or patron chat |
| `/ct channel a\|f\|p` | where Post and auto-post go |
| `/ct autopost <minutes>\|off` | post automatically every 5 to 600 minutes |
| `/ct hud [on\|off]` | show or hide the on-screen panel |
| `/ct hud pin`, `/ct hud unpin` | lock the panel in place, or let it be dragged |
| `/ct hud pos <x> <y>` | move the panel to an exact spot (pixels from the top left of the game window) |
| `/ct suits` | open the suit builder |
| `/ct weapons` | open the weapon search |
| `/ct reset` | start the meters over |
| `/ct help`, `/ct version` | help and version |
