# Kill Enemies Harmonizer

> [!WARNING]
> **Deprecated (2026-12-03).** Kill Enemies Harmonizer is no longer updated. It has been merged, with the other two harmonizers, into
> **[Modpack Harmonizer](https://github.com/9-7-8/LC_ModpackHarmonizer)**, which does everything this mod did. Use that instead,
> and don't install both: Modpack Harmonizer turns its own part off when it finds this one. This repository is archived (read-only).

For modpacks: makes mods that change what happens when an enemy dies work together. **It does nothing on its own.** With none of the
mods below installed, it doesn't patch anything or even write a settings file. It adds no items, rewards or rules of its own: it only
fixes clashes between those mods, and lets the host choose when several of them pay for the same kill.

**This hasn't been tested with more than one player.** Nobody has played with it by hand yet. Each fix was checked by our own
automated single-player game runs, or only by reading the code, as the table says. Guests get the host's choices, but nobody has
checked that in a real lobby yet.

## What it fixes
- **Drops lost under the map.** Enhanced Monsters hides a dead enemy far below the map the moment it dies, so it can be picked up as
  scrap. MobDrops, EnemyLoot and Huntdown's mission reward then spawn their items where the enemy *is*, and they end up down there too.
  They now land where the enemy died.
- **Bodies that never come.** SellBodies spawns its body a few seconds after a kill (4 s by default), from the dead enemy itself.
  Body Remover (after 3 s) and EverythingCanDie (Blobs, after 0.1 s) remove the enemy first, so the body never comes.
  EverythingCanDieAlternative waits a fixed 4.5 s when SellBodies is installed, so it only works while SellBodies' delay is shorter.
  They now wait until the body has spawned, then carry on as usual.
- **Death animations cut short.** DeathAnimations' animations for the Jester, Old Bird, Barber, Ghost Girl, Hygrodere, Coil-head and
  Spore Lizard need the dead enemy to stay. The same three mods remove or hide it within a second or so. They now wait until the
  animation has ended. You no longer need to turn off despawning in EverythingCanDieAlternative by hand.

## Choices for the host
Some mods pay for the same kill, and some let enemies die without a player. When at least two of your mods do this, the host gets a
menu, **What happens on a kill**, in this mod's settings (LethalConfig shows it in game; changes count straight away, even in a lobby).
Each line only shows choices your installed mods can give, and the first choice of each line always keeps every mod as it is.

| Line | Shown when | Choices |
|---|---|---|
| **What a kill gives** | two or more kinds of item drop from one kill | Everything each mod gives, all together (default) · Only the enemy's body, to sell · Only a Hunter sample · Only a drop from the enemy's loot list · Only a random piece of scrap · Only the enemy's special item |
| **Which kills pay** | a mod pays for kills, and a mod lets enemies die without a player | Every kill, as now (default) · Only kills by players |

- Credits for a kill (MoneyForKills) aren't items, so "What a kill gives" never stops them. "Which kills pay" does.
- A player counts as the killer if they hit the enemy in the 5 seconds before it died. Traps, turrets, other enemies and the clean-up of
  stuck enemies (LostEnemyFix) don't.
- A choice marked **(not ready)** hasn't passed our game checks with that mod yet. It can't be picked: the line stays on the default.
- Huntdown's reward is for a mission, not a kill, so neither line changes it.

## Supported mods
How each was checked: **Our game check** = an automated single-player game run of ours with this version, which spawned and killed enemies and checked where everything ended up; **Code only** = we read its code (decompiled), but haven't run it with this mod yet. None of them has been tested by hand (two players over LAN) yet.

| Mod | Version | Checked | What we do with it |
|---|---|---|---|
| [SellBodiesFixed](https://thunderstore.io/c/lethal-company/p/Entity378/SellBodiesFixed/) | 1.14.1 | **Our game check** | Removers wait for its body. Its body (and its mask and corpse-hiding for that kill) can be stopped by the menu. |
| [Enhanced Monsters](https://thunderstore.io/c/lethal-company/p/VELD/Enhanced_Monsters/) | 1.4.0 | **Our game check** | Items other mods spawn at its hidden corpses land where the enemy died. Its sellable corpse can be stopped by the menu. |
| [Lategame Upgrades (Hunter)](https://thunderstore.io/c/lethal-company/p/malco/Lategame_Upgrades/) | 3.14.3 | **Our game check** | Its Hunter sample can be stopped by the menu. (Our check bought no Hunter upgrade, so no sample was due: it showed that LGU's code for the sample was skipped.) |
| [GetLootForKills](https://thunderstore.io/c/lethal-company/p/TheFluff/GetLootForKills/) | 1.2.5 | **Our game check** | Its loot drop can be stopped by the menu. |
| [MobDrops](https://thunderstore.io/c/lethal-company/p/MamboDancer/MobDrops/) | 1.3.0 | **Our game check** | Its drops land where the enemy died, not under the map. Its drop can be stopped by the menu. |
| [EnemyLoot](https://thunderstore.io/c/lethal-company/p/N4ghtwolf/EnemyLoot/) | 0.3.4 | **Our game check** | Its items land where the enemy died, not under the map. Its item can be stopped by the menu. |
| [MoneyForKills](https://thunderstore.io/c/lethal-company/p/Plotection/MoneyForKills/) | 1.4.4 | **Our game check** | Its credits can be stopped for kills without a player. |
| [Huntdown](https://thunderstore.io/c/lethal-company/p/doggosuki/Huntdown/) | 1.6.5 | **Our game check** | Its mission reward lands where the last target died, not under the map. Not changed by the menu. |
| [Body Remover](https://thunderstore.io/c/lethal-company/p/Pandemonius/BodyRemover/) | 1.0.1 | **Our game check** | Waits for SellBodies' bodies and DeathAnimations' animations, then removes as usual. |
| [EverythingCanDieAlternative](https://thunderstore.io/c/lethal-company/p/Lutschlon/EverythingCanDieAlternative/) | 1.1.83 | **Our game check** | Waits for SellBodies' bodies (any Body Spawn Delay) and DeathAnimations' animations, then removes as usual. Its kills without a player count as such. |
| [EverythingCanDie](https://thunderstore.io/c/lethal-company/p/TheFluff/EverythingCanDie/) | 1.3.1 | **Our game check** | Waits for DeathAnimations' animations before hiding the corpse, and for SellBodies' Hygrodere body before removing a Blob. |
| [DeathAnimations](https://thunderstore.io/c/lethal-company/p/chillosopher/DeathAnimations/) | 0.1.5 | **Our game check** | Its animations play to the end before a corpse is removed or hidden. |
| [FairAI](https://thunderstore.io/c/lethal-company/p/TheFluff/FairAI/) | 1.6.1 | **Code only** | Its trap kills count as kills without a player. |
| [Natural Selection](https://thunderstore.io/c/lethal-company/p/Fandovec03/Natural_selection/) | 0.4.19 | **Code only** | Enemies killing enemies count as kills without a player. |
| [LostEnemyFix](https://thunderstore.io/c/lethal-company/p/JacobG5/LostEnemyFix/) | 1.1.1 | **Code only** | Its clean-up of stuck enemies counts as a kill without a player. |

## Not fixed
- **Enhanced Monsters and SellBodies can't be used together.** Enhanced Monsters tells BepInEx it's incompatible with SellBodies, so it isn't loaded. Pick one.
- EnemyLoot's "Drop Mask" setting works the wrong way round (its mask drops only when it's off). That's inside EnemyLoot, and it's left as it is.
- KillableEnemies kills enemies without the game's usual kill, so no other mod pays for those kills. That's how it works, and it's left as it is.
- Body Remover 1.0.1 logs an error each time it removes an enemy ("Collection was modified"): it changes its list while going through it. That's inside Body Remover; enemies are still removed, a frame apart.
- Mods we don't support that change enemy deaths get a warning for the host. Their patches and settings are never changed.

## Planned
For 0.2.0, needing a test with two players first:
- GetLootForKills: when a guest's game owns the enemy, its drop only appears for that guest.
- MobDrops: every guest gets an extra copy of each drop that only they can see.
- MoneyForKills: each player's game adds the credits by itself, with its own settings, so players can end up with different amounts.

## Settings
`BepInEx/config/nine78.killenemiesharmonizer.cfg` (only made when at least one supported mod is installed):
- **General / Enabled** (on): turn everything off, straight away. Every mod then works as if this one wasn't installed.
- **What happens on a kill**: the lines above, if your mods need them.

[LethalConfig](https://thunderstore.io/c/lethal-company/p/AinaVT/LethalConfig/) is optional; with it, these are in its in-game menu with their descriptions.


## Testing
**Help test it with two players:** [how to test](https://9-7-8.github.io/LC_KillEnemiesHarmonizer/test-logs/HOW-TO-TEST.html) gives the mods to install, who does what, and where to send the logs.

**Test logs:** [automated two-client LAN checks](https://github.com/9-7-8/LC_KillEnemiesHarmonizer/tree/master/test-logs): two copies of the game on one PC over LAN, driven by a test plugin. They catch basic multiplayer errors; they are our own automated checks, not human play.

**Nobody has played with it by hand yet, and it hasn't been tested with more than one player.** Everything below is **our own automated
checks**, not proof that it works in a real game with friends. They all ran on Lethal Company **v81**, on one Windows PC, with **one
player** (the host), on 2026-12-02, with version 0.1.0. The last three runs in TESTING.md used the exact DLL in the release; the
earlier ones used builds from before the last fix, which changed when EverythingCanDie's and EverythingCanDieAlternative's waits are checked and stopped a HarmonyX warning.

### Not tested
- **Playing by hand, and more than one player**, including guests getting the host's choices.
- The LethalConfig menu itself, opened and changed by hand, and how "(not ready)" choices look.
- FairAI's traps, Natural Selection's fights and LostEnemyFix's clean-up themselves: the checks only killed enemies the same way they do.
- A real Hunter sample (no Hunter upgrade was bought), DeathAnimations with Body Remover, and enemies other than the ones named above.
- Moons other than Experimentation, other versions of these mods, and full modpacks.

How each check works, what it showed, and every run: [TESTING.md](TESTING.md).

## Licence
GPL-3.0. The supported mods belong to their creators; nothing of theirs is included.
