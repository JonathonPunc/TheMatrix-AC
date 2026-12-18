"""Builds the public player page (README.md) from SERVER-CHANGES.md.
Keeps the "What players will notice" section and a player-facing change log (date + what changed,
without file references); drops admin rows and the admin/rebuild/client sections.
Run:  python -I C:/ACClaude/public-site/build.py"""
import re
src = open('C:/ACClaude/SERVER-CHANGES.md', encoding='utf-8').read()
players = src[src.index('## What players will notice'):src.index('## Change log (newest first)')].rstrip()
log = src[src.index('## Change log (newest first)'):src.index('## For the admin')]
# admin-only / private change-log rows
SKIP = re.compile(r'duckdns|IP address|127\.0\.0\.1|192\.168|Clean restarts|saves the character immediately|Config\.js|VTank|Virindi Tank|memory|loot profile|shutdown\.request', re.I)
rows = []
for line in log.splitlines():
    m = re.match(r'\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$', line)
    if not m or SKIP.search(m.group(2)):
        continue
    rows.append(f'| {m.group(1)} | {m.group(2)} |')
rows.sort(key=lambda r: r[2:12], reverse=True)   # newest first; same-day rows keep their order
out = f"""# TheMatrix

An Asheron's Call (ACEmulator) server. **High-XP PvE, in beta: new content is added daily.**

**Connect:** `thematrixac.duckdns.org`, port `9000` (it's in ThwargLauncher's server list as *TheMatrix*).
You need your own Asheron's Call client and game files.

{players.replace('## What players will notice', '## Features')}

## Change log (newest first)

| Date | Change |
|---|---|
""" + '\n'.join(rows) + '\n'
open('C:/ACClaude/public-site/README.md', 'w', encoding='utf-8', newline='\n').write(out)
print(len(rows), 'change-log rows')
