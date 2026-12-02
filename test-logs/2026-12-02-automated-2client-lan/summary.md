# Kill Enemies Harmonizer 0.1.0: automated two-client LAN check, 2026-12-02

**This is an automated check, not human play.** Two copies of Lethal Company ran on one PC, connected over LAN
(127.0.0.1), each driven by the Modpack Builder smoke-test plugin (`tools/smoketest` in LC_ModpackBuilder; test profiles only,
never part of a release). It catches basic multiplayer errors before a real two-player session; it doesn't replace one.

## Setup
- Game: Lethal Company v81 (the game's internal version number: 81), BepInEx 5.4.23.5, LAN mode, no Steam
- Two profile copies (host and client), so each has its own config and log. Mods in the profile:
- AinaVT-LethalConfig 1.4.6
- Entity378-SellBodiesFixed 1.14.1
- Evaisa-FixPluginTypesSerialization 1.1.4
- Evaisa-HookGenPatcher 0.0.5
- Evaisa-LethalLib 1.2.0
- Fandovec03-NaturalSelectionLib 0.8.2
- Fandovec03-Natural_selection 0.4.19
- Fandovec03-SpiderPositionFix 1.6.5
- JacobG5-LostEnemyFix 1.1.1
- Kill_Enemies_Harmonizer 0.1.0
- Lordfirespeed-OdinSerializer 2024.2.2700
- MamboDancer-MobDrops 1.3.0
- MonoDetour-MonoDetour 0.7.1900
- MonoDetour-MonoDetour_BepInEx_5 0.7.1900
- N4ghtwolf-EnemyLoot 0.3.4
- Plotection-MoneyForKills 1.4.4
- Rune580-LethalCompany_InputUtils 0.7.14
- Sigurd-CSync 5.0.1
- TheFluff-FairAI 1.6.1
- TheFluff-GetLootForKills 1.2.5
- WhiteSpike-Interactive_Terminal_API 1.3.3
- Zaggy1024-PathfindingLagFix 2.4.2
- Zaggy1024-PathfindingLib 2.4.2
- malco-Lategame_Upgrades 3.14.3
- xilophor-LethalNetworkAPI 3.4.2
- Plus `ModpackBuilderSmokeTest` (the driver, test profiles only).

## What was checked
- Host: hosts a LAN lobby, waits for the client, lands, moves to the nearest scrap item, picks it up, carries it to the ship, drops it, pulls the lever.
- Client: joins 127.0.0.1:7777, follows along, dies on the moon (spectates), is alive again in orbit, leaves.
- Both record the same facts at the same moments (moon, map seed, players, scrap count and value on the moon, scrap in the ship,
  items, enemies, credits, mod objects where counted) and every error and exception their game logged.

## Result: PASS
- Host: DONE, 0 exceptions, 0 errors
- Client: DONE, 0 exceptions, 0 errors
- Host and client facts that differ: 0

### Host steps
```
14.3 s  OK   reached the main menu (LAN mode)
   14.3 s  OK   Steam is off (LAN mode)
   34.3 s  OK   hosting a LAN lobby on 127.0.0.1, in the ship
   62.5 s  OK   the client joined (players connected: 2)
  108.6 s  OK   landed on 41 Experimentation (interior built: True)
  148.6 s  OK   found a scrap item to collect: Metal sheet
  153.6 s  OK   picked up Metal sheet
  160.6 s  OK   dropped Metal sheet in the ship (in ship: True)
  220.4 s  OK   pulled the lever: ship took off, back in orbit
  235.4 s  OK   both players alive in orbit (host's view)
  238.4 s  OK   the client left
```

### Client steps
```
16.4 s  OK   reached the main menu (LAN mode)
   16.4 s  OK   Steam is off (LAN mode)
   35.8 s  OK   joined the host at 127.0.0.1:7777 (attempts: 1)
   35.8 s  OK   in the ship as player #1
   84.2 s  OK   saw the ship land on 41 Experimentation
  142.2 s  OK   client died on the moon
  147.2 s  OK   host still alive while the client spectates
  195.6 s  OK   ship took off, back in orbit
  210.7 s  OK   client alive again in orbit
```

### Host vs client
```
info      before_leaving.credits: host 60 | client 60
info      before_leaving.enemies: host 4 | client 4
SAME      before_leaving.item_names: host Apparatus x1, Big bolt x1, Body x1, Bottles x1, clipboard x1, Gift x1, Key x5, Large axle x1, Metal sheet x3, Plastic fish x1, Sticky note x1 | client Apparatus x1, Big bolt x1, Body x1, Bottles x1, clipboard x1, Gift x1, Key x5, Large axle x1, Metal sheet x3, Plastic fish x1, Sticky note x1
SAME      before_leaving.items_total: host 17 | client 17
SAME      before_leaving.moon: host 41 Experimentation | client 41 Experimentation
SAME      before_leaving.players: host 2 | client 2
SAME      before_leaving.scrap_in_ship: host 1 | client 1
SAME      before_leaving.scrap_on_moon: host 9 | client 9
SAME      before_leaving.scrap_on_moon_value: host 280 | client 280
SAME      before_leaving.seed: host 70254685 | client 70254685
info      client_dead.spectating: host - | client host
info      collect.held_by_host: host True | client -
info      collect.in_ship: host True | client -
info      collect.item: host Metal sheet | client -
info      collect.scrap_in_ship_seen_by_client: host - | client Metal sheet
info      collect.value: host 14 | client -
info      game_version: host 81 | client 81
info      landed.credits: host 60 | client 60
info      landed.enemies: host 0 | client 0
SAME      landed.item_names: host Apparatus x1, Big bolt x1, Bottles x1, clipboard x1, Gift x1, Key x5, Large axle x1, Metal sheet x3, Plastic fish x1, Sticky note x1 | client Apparatus x1, Big bolt x1, Bottles x1, clipboard x1, Gift x1, Key x5, Large axle x1, Metal sheet x3, Plastic fish x1, Sticky note x1
SAME      landed.items_total: host 16 | client 16
SAME      landed.moon: host 41 Experimentation | client 41 Experimentation
SAME      landed.players: host 2 | client 2
SAME      landed.scrap_in_ship: host 0 | client 0
SAME      landed.scrap_on_moon: host 9 | client 9
SAME      landed.scrap_on_moon_value: host 289 | client 289
SAME      landed.seed: host 70254685 | client 70254685
info      orbit_end.credits: host 60 | client 60
info      orbit_end.enemies: host 0 | client 0
SAME      orbit_end.item_names: host clipboard x1, Metal sheet x1, Sticky note x1 | client clipboard x1, Metal sheet x1, Sticky note x1
SAME      orbit_end.items_total: host 3 | client 3
SAME      orbit_end.moon: host 41 Experimentation | client 41 Experimentation
SAME      orbit_end.players: host 2 | client 2
SAME      orbit_end.scrap_in_ship: host 1 | client 1
SAME      orbit_end.scrap_on_moon: host 0 | client 0
SAME      orbit_end.scrap_on_moon_value: host 0 | client 0
SAME      orbit_end.seed: host 70254685 | client 70254685
info      orbit_start.credits: host 60 | client 60
info      orbit_start.enemies: host 0 | client 0
SAME      orbit_start.item_names: host clipboard x1, Sticky note x1 | client clipboard x1, Sticky note x1
SAME      orbit_start.items_total: host 2 | client 2
SAME      orbit_start.moon: host 41 Experimentation | client 41 Experimentation
SAME      orbit_start.players: host 2 | client 2
SAME      orbit_start.scrap_in_ship: host 0 | client 0
SAME      orbit_start.scrap_on_moon: host 0 | client 0
SAME      orbit_start.scrap_on_moon_value: host 0 | client 0
SAME      orbit_start.seed: host 84066258 | client 84066258
```

## Exceptions and errors
Host:
- none

Client:
- none

## Files
- `host-LogOutput.log`, `client-LogOutput.log`: BepInEx logs. `host-mb-smoke.txt`, `client-mb-smoke.txt`: the driver's steps, facts and errors.
- Logs are scrubbed: the user folder is `%USERPROFILE%`, players are "Host" and "Client".

