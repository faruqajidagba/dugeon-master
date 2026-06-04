# Shadow Dungeon 🗡️

A text-based dungeon adventure game written in Python. Navigate through 8 rooms of enemies, traps, merchants, and treasure — find the key, defeat the boss, and escape alive.

Built by [Faruq Ajidagba](https://github.com/faruqajidagba)

---

## Gameplay

```
  ╔══════════════════════════════════════════╗
  ║         S H A D O W  D U N G E O N      ║
  ║         A Text-Based Adventure           ║
  ╚══════════════════════════════════════════╝

  You wake up in a cold, dark dungeon.
  The heavy iron door behind you is locked.
  Somewhere deeper in the dungeon lies the exit key...
```

### Your goal
Find the **dungeon key**, defeat the **boss**, and **escape** through the exit door.

### Room types
| Room | What happens |
|------|-------------|
| 👹 Enemy | Turn-based combat — fight or flee |
| 💰 Treasure | Loot a chest (gold, potions, or traps!) |
| 🛒 Merchant | Buy health potions or attack upgrades |
| 🗝 Key room | Pick up the dungeon exit key |
| 💧 Shrine | Heal at a magic pool |
| 🌫 Empty | Nothing here — catch your breath |
| 💀 Boss | Defeat the Shadow Dragon to reach the exit |

### Combat
Each fight is turn-based:
- **Attack** — deal random damage based on your attack stat
- **Use item** — drink a health potion mid-fight
- **Flee** — 50% chance to escape (boss room forces you back)

---

## How to run

No dependencies needed — just Python 3.6+.

```bash
git clone https://github.com/faruqajidagba/shadow-dungeon
cd shadow-dungeon
python game.py
```

---

## Project structure

```
shadow-dungeon/
├── game.py      # Full game — all logic in one file
└── README.md    # This file
```

---

## What I learned / practiced

- **Object-oriented programming** — `Player` and `Enemy` classes with attributes and methods
- **Game loop design** — managing state across multiple rooms and turns
- **Randomization** — varied enemy stats, loot drops, and room events make every run different
- **User input handling** — validating choices and handling unexpected inputs gracefully
- **Control flow** — nested conditions, early returns, and loop management for game logic

---

## Future improvements

- [ ] Save/load system so you can continue a run later
- [ ] More room types (puzzle rooms, NPC quests)
- [ ] Multiple character classes (Warrior, Mage, Rogue)
- [ ] ASCII art for rooms and enemies
- [ ] Pygame version with graphics

---

## Tech stack

| Tool | Purpose |
|------|---------|
| Python 3.6+ | Core language |
| `random` | Enemy stats, loot, and room randomization |
| `time` | Dramatic slow-print effect |
| `os` | Cross-platform terminal clearing |

---

## License

MIT License — free to use, modify, and share.
