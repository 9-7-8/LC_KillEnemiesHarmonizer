# Testing: Kill Enemies Harmonizer

These are **our own automated game checks** on one Windows PC with **one player** (the host). They aren't human play, and it hasn't been tested with more than one player yet. See the README's Testing section for what isn't tested.

## How a check works
1. `sh tools/keh_test.sh <profile> tools/tests/<steps>.txt` puts the build into one of our `KEH-` test profiles (made in a mod manager,
   with only the mods named below and their libraries) and starts the game through Steam. It won't start while the game is open.
2. A separate test driver (the Modpack Builder smoke test's `--mb-kill` mode; it's not part of this mod, and the release DLL has no test
   code) starts a new save, lands on 41 Experimentation and, for each step in the steps file, spawns an enemy inside and kills it:
   "by player" = hit by the player, "by none" = hit with no player (like a trap or another enemy), "by destroy" = removed the way
   stuck-enemy clean-up does it. It can also turn this mod's settings off and on, or pick menu choices, between kills.
3. For each kill it reports what happened to the enemy (hidden at -10000, removed, or still there), the ship's credits before and after,
   and every item that appeared, with **where it ended up** and how far from where the enemy died.
4. Then it lets the player die, waits for the ship to leave and checks the player is alive again in orbit, and quits.
5. Its report and `LogOutput.log` are read after every run. Each profile was also run with this mod turned off first, to see the clash.

Without the game, `tools/health_test` checks that every class, method and field name this mod uses in the other mods' DLLs exists, with
the right shape, in the exact versions in the table above.

## What the checks showed
- **Nothing installed** (KEH-Alone): it logs that it does nothing, makes no settings file, and kills are as in the plain game.
- **Drops under the map** (KEH-Void: Enhanced Monsters, MobDrops, EnemyLoot, Huntdown): turned off, MobDrops' and EnemyLoot's items
  ended up at -10000. Turned on, they and Huntdown's mission reward were within 0.3 m of where the enemy died.
- **Bodies** (KEH-Bodyremover: SellBodies, Body Remover): turned off, the Hoarding Bug was removed after 2.7 s and no body came.
  Turned on, the body came at 3.8 s and the enemy was removed at 4.3 s.
- **Bodies** (KEH-Ecda: SellBodies with a 6 s delay, EverythingCanDieAlternative, DeathAnimations): turned off, no body for a
  Hygrodere, Jester or Spore Lizard. Turned on, each body came, then the enemy was removed.
- **Animations** (KEH-Fluff: SellBodies, EverythingCanDie, DeathAnimations): the dead Jester was kept until its animation ended
  (0.8 s) before EverythingCanDie hid it. The Hygrodere was kept until SellBodies' body had spawned (3.8 s), then removed; before the fix, and with this mod off, its body never came.
- **Choices** (KEH-Rewards: SellBodies, GetLootForKills, MobDrops, EnemyLoot, MoneyForKills, Lategame Upgrades, FairAI, Natural
  Selection, LostEnemyFix): every "What a kill gives" choice left only its own item (credits still paid). "Only kills by players"
  stopped every item and the credits for a kill with no player and for a clean-up, and paid as usual for a player's kill.

## Every test run

| Date | Profile | Mod version | Game | Players | Other mods | What was done | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-02 10:36 | KEH-Alone | 0.1.0 | v81 | 1 (host) | none | Hoarding Bug and Bunker Spider killed, by a player and by none | It did nothing, no settings file. All 7 steps passed |
| 2026-12-02 10:40 | KEH-Void | 0.1.0 | v81 | 1 (host) | Enhanced Monsters, MobDrops, EnemyLoot, Huntdown, LethalConfig | Kills with this mod off and on, two "What a kill gives" choices, a Huntdown target | Off: items at -10000. On: all items within 0.3 m of the death; choices stopped the right mods. All 7 steps passed |
| 2026-12-02 10:56 | KEH-Bodyremover | 0.1.0 | v81 | 1 (host) | SellBodies, Body Remover | Kills with this mod off and on | Off: no body. On: body at 3.8 s, removed at 4.3 s. Body Remover's own "Collection was modified" error (3 times) |
| 2026-12-02 11:35 | KEH-Ecda | 0.1.0 | v81 | 1 (host) | SellBodies (6 s delay), EverythingCanDieAlternative, DeathAnimations, LethalNetworkAPI | Hygrodere, Jester, Spore Lizard with this mod off and on | Off: no bodies. On: all 3 bodies, then removed. All 7 steps passed |
| 2026-12-02 11:39 | KEH-Fluff | 0.1.0 | v81 | 1 (host) | SellBodies, EverythingCanDie, DeathAnimations | Hygrodere and Jester with this mod off and on | Jester kept for its animation. **Failed:** the Hygrodere was still removed before its body. Fixed, run again below |
| 2026-12-02 11:43 | KEH-Rewards | 0.1.0 | v81 | 1 (host) | SellBodies, GetLootForKills, MobDrops, EnemyLoot, MoneyForKills, Lategame Upgrades, FairAI, Natural Selection, LostEnemyFix, LethalConfig | 9 kills: defaults, each "What a kill gives" choice, "Only kills by players" with a player, no player and a clean-up | Every choice did what it says. All 7 steps passed |
| 2026-12-02 11:57 | KEH-Fluff | 0.1.0 | v81 | 1 (host) | SellBodies, EverythingCanDie, DeathAnimations | Same as 11:39, with the fix (release build) | Off: no Hygrodere body. On: body at 3.8 s, then removed; Jester kept 0.7 s for its animation. All 7 steps passed |
| 2026-12-02 12:01 | KEH-Ecda | 0.1.0 | v81 | 1 (host) | SellBodies (6 s delay), EverythingCanDieAlternative, DeathAnimations, LethalNetworkAPI | Same as 11:35 (release build) | Off: no bodies. On: all 3 bodies, then removed. All 7 steps passed |
| 2026-12-02 12:05 | KEH-Void | 0.1.0 | v81 | 1 (host) | Enhanced Monsters, MobDrops, EnemyLoot, Huntdown, LethalConfig | Same as 10:40 (release build; the Huntdown target was a Masked, which Enhanced Monsters doesn't hide) | Off: items at -10000. On: all items within 0.3 m of the death. All 7 steps passed |
