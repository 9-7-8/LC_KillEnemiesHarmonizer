**Pre-release. Nobody has played with it by hand yet, and it hasn't been tested with more than one player.** Our own automated
single-player game checks passed (see Testing in the README). It isn't on Thunderstore.

For modpacks: makes mods that change what happens when an enemy dies work together. It does nothing on its own.

- Items from MobDrops, EnemyLoot and Huntdown's mission reward land where the enemy died, not under the map with Enhanced Monsters.
- Body Remover, EverythingCanDieAlternative and EverythingCanDie wait for SellBodies' body before removing the enemy.
- DeathAnimations' animations play to the end before the enemy is removed or hidden.
- When several mods pay for one kill, the host can choose what a kill gives and whether kills without a player pay (default: every
  mod as it is).

Install: unzip into a mod manager profile (Import local mod), or copy `BepInEx/plugins/KillEnemiesHarmonizer` into your game's
BepInEx folder. Needs BepInEx 5. LethalConfig is optional.
