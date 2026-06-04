"""
game.py — Shadow Dungeon: A Text-Based Adventure Game
Author: Faruq Ajidagba
GitHub: https://github.com/faruqajidagba

How to play:
  - Type the number or letter of your choice and press Enter
  - Your goal: find the exit key and escape the dungeon alive
  - Manage your health and inventory wisely
"""

import random
import time
import os

# ─────────────────────────────────────────────
#  UTILITIES
# ─────────────────────────────────────────────

def clear():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def slow_print(text, delay=0.03):
    """Print text one character at a time for dramatic effect."""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def divider():
    print("\n" + "─" * 50 + "\n")

def pause():
    input("\n  [ Press Enter to continue... ]\n")


# ─────────────────────────────────────────────
#  PLAYER CLASS
# ─────────────────────────────────────────────

class Player:
    """Represents the player character."""

    def __init__(self, name):
        self.name = name
        self.health = 100
        self.max_health = 100
        self.attack = 15
        self.inventory = []
        self.gold = 0
        self.has_key = False
        self.rooms_visited = 0

    def is_alive(self):
        return self.health > 0

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)

    def heal(self, amount):
        self.health = min(self.max_health, self.health + amount)

    def pick_up(self, item):
        self.inventory.append(item)
        print(f"  + Added '{item}' to your inventory.")

    def use_item(self, item_name):
        """Use an item from inventory. Returns True if used successfully."""
        item_name = item_name.lower()
        for item in self.inventory:
            if item_name in item.lower():
                if "potion" in item.lower():
                    heal_amount = 30
                    self.heal(heal_amount)
                    self.inventory.remove(item)
                    print(f"  You drink the {item} and recover {heal_amount} HP.")
                    print(f"  Health: {self.health}/{self.max_health}")
                    return True
        print("  You don't have that item.")
        return False

    def show_status(self):
        """Display player stats."""
        print(f"\n  ❤  Health : {self.health}/{self.max_health}")
        print(f"  ⚔  Attack : {self.attack}")
        print(f"  💰 Gold   : {self.gold}")
        inv = ', '.join(self.inventory) if self.inventory else 'Empty'
        print(f"  🎒 Items  : {inv}")
        key_status = "✅ YES" if self.has_key else "❌ NO"
        print(f"  🗝  Key    : {key_status}")


# ─────────────────────────────────────────────
#  ENEMY CLASS
# ─────────────────────────────────────────────

class Enemy:
    """Represents a dungeon enemy."""

    def __init__(self, name, health, attack, gold_drop):
        self.name = name
        self.health = health
        self.max_health = health
        self.attack = attack
        self.gold_drop = gold_drop

    def is_alive(self):
        return self.health > 0

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)


# Enemy templates
ENEMIES = [
    {"name": "Giant Rat",    "health": 30,  "attack": 8,  "gold_drop": 5},
    {"name": "Skeleton",     "health": 45,  "attack": 12, "gold_drop": 10},
    {"name": "Dark Goblin",  "health": 55,  "attack": 14, "gold_drop": 15},
    {"name": "Cave Troll",   "health": 80,  "attack": 20, "gold_drop": 25},
]

BOSS = {"name": "Shadow Dragon", "health": 120, "attack": 28, "gold_drop": 50}


def spawn_enemy(is_boss=False):
    """Create a new enemy instance."""
    data = BOSS if is_boss else random.choice(ENEMIES)
    return Enemy(data["name"], data["health"], data["attack"], data["gold_drop"])


# ─────────────────────────────────────────────
#  COMBAT SYSTEM
# ─────────────────────────────────────────────

def combat(player, enemy):
    """
    Turn-based combat loop.
    Returns True if player wins, False if player dies.
    """
    divider()
    slow_print(f"  ⚠  A {enemy.name} appears! Prepare to fight!\n")

    while player.is_alive() and enemy.is_alive():

        # Show combat status
        print(f"  You:           ❤ {player.health}/{player.max_health} HP")
        print(f"  {enemy.name}: ❤ {enemy.health}/{enemy.max_health} HP")
        print()
        print("  What will you do?")
        print("  [1] Attack")
        print("  [2] Use item")
        print("  [3] Try to flee (50% chance)")

        choice = input("\n  > ").strip()

        if choice == "1":
            # Player attacks with slight randomness
            dmg = random.randint(player.attack - 3, player.attack + 5)
            enemy.take_damage(dmg)
            print(f"\n  You strike the {enemy.name} for {dmg} damage!")

        elif choice == "2":
            if player.inventory:
                print("  Inventory:", ', '.join(player.inventory))
                item = input("  Use which item? ").strip()
                player.use_item(item)
            else:
                print("  Your inventory is empty!")

        elif choice == "3":
            if random.random() < 0.5:
                slow_print("  You manage to escape!")
                return None  # Fled — no win/lose
            else:
                slow_print("  You couldn't escape!")

        else:
            print("  Invalid choice. You hesitate...")

        # Enemy attacks back if still alive
        if enemy.is_alive():
            dmg = random.randint(enemy.attack - 3, enemy.attack + 4)
            player.take_damage(dmg)
            print(f"  The {enemy.name} hits you for {dmg} damage!")

        print()

    # Resolve combat outcome
    if player.is_alive():
        print(f"\n  ✅ You defeated the {enemy.name}!")
        player.gold += enemy.gold_drop
        print(f"  You found {enemy.gold_drop} gold!")
        pause()
        return True
    else:
        return False


# ─────────────────────────────────────────────
#  ROOM EVENTS
# ─────────────────────────────────────────────

def room_empty(player):
    slow_print("  The room is eerily quiet. Dust floats in the dim torchlight.")
    slow_print("  Nothing here. You move on.")

def room_treasure(player):
    slow_print("  You spot a glimmering chest in the corner!")
    choice = input("  Open it? [y/n]: ").strip().lower()
    if choice == 'y':
        roll = random.random()
        if roll < 0.5:
            gold = random.randint(10, 30)
            player.gold += gold
            print(f"  You found {gold} gold coins!")
        elif roll < 0.8:
            player.pick_up("Health Potion")
        else:
            # Trap!
            dmg = random.randint(10, 20)
            player.take_damage(dmg)
            print(f"  TRAP! A dart shoots out! You lose {dmg} HP!")
    else:
        slow_print("  You leave it alone. Could've been a trap anyway.")

def room_merchant(player):
    slow_print("  A hooded merchant sits by a flickering lantern.")
    slow_print("  'Psst... need supplies, traveler?'\n")
    print(f"  Your gold: {player.gold}")
    print("  [1] Buy Health Potion (20 gold)")
    print("  [2] Buy Attack Upgrade (35 gold)")
    print("  [3] Leave")
    choice = input("\n  > ").strip()
    if choice == "1":
        if player.gold >= 20:
            player.gold -= 20
            player.pick_up("Health Potion")
        else:
            print("  Not enough gold!")
    elif choice == "2":
        if player.gold >= 35:
            player.gold -= 35
            player.attack += 5
            print(f"  Attack boosted! Now {player.attack}.")
        else:
            print("  Not enough gold!")
    else:
        slow_print("  'Come back if you change your mind.'")

def room_key(player):
    slow_print("  A faint golden glow catches your eye.")
    slow_print("  You find the DUNGEON KEY on a stone pedestal!")
    player.has_key = True
    print("  🗝  Key added to your inventory!")

def room_heal(player):
    slow_print("  You discover a small shrine with a glowing pool.")
    heal = random.randint(20, 40)
    player.heal(heal)
    print(f"  The water heals you for {heal} HP!")
    print(f"  Health: {player.health}/{player.max_health}")

def room_enemy(player):
    enemy = spawn_enemy()
    result = combat(player, enemy)
    return result  # True = won, False = dead, None = fled


# ─────────────────────────────────────────────
#  DUNGEON MAP (rooms in order)
# ─────────────────────────────────────────────

def get_room_event(room_number, total_rooms):
    """Return what event type happens in this room."""
    if room_number == total_rooms - 1:
        return "boss"        # Second-to-last room: boss fight
    if room_number == total_rooms:
        return "exit"        # Last room: exit
    # Random distribution for other rooms
    roll = random.random()
    if roll < 0.30:
        return "enemy"
    elif roll < 0.50:
        return "treasure"
    elif roll < 0.65:
        return "merchant"
    elif roll < 0.75:
        return "key"
    elif roll < 0.85:
        return "heal"
    else:
        return "empty"


# ─────────────────────────────────────────────
#  MAIN GAME
# ─────────────────────────────────────────────

def print_banner():
    clear()
    print("""
  ╔══════════════════════════════════════════╗
  ║         S H A D O W  D U N G E O N      ║
  ║         A Text-Based Adventure           ║
  ║         By Faruq Ajidagba                ║
  ╚══════════════════════════════════════════╝
    """)

def game_over(player):
    divider()
    slow_print("  💀 You have fallen in the dungeon...")
    slow_print(f"  {player.name} explored {player.rooms_visited} rooms")
    slow_print(f"  and collected {player.gold} gold before meeting their end.")
    slow_print("\n  GAME OVER")

def victory(player):
    divider()
    slow_print("  🏆 YOU ESCAPED THE DUNGEON!")
    slow_print(f"\n  Well played, {player.name}!")
    slow_print(f"  Rooms explored : {player.rooms_visited}")
    slow_print(f"  Gold collected : {player.gold}")
    slow_print(f"  Health remaining: {player.health}/{player.max_health}")
    slow_print("\n  Thanks for playing Shadow Dungeon!")

def main():
    print_banner()
    slow_print("  You wake up in a cold, dark dungeon.")
    slow_print("  The heavy iron door behind you is locked.")
    slow_print("  Somewhere deeper in the dungeon lies the exit key...")
    slow_print("  ...and the monsters that guard it.\n")

    name = input("  Enter your name, adventurer: ").strip() or "Adventurer"
    player = Player(name)

    slow_print(f"\n  Welcome, {player.name}. Your quest begins now.\n")
    pause()

    total_rooms = 8  # Number of rooms before the exit
    key_guaranteed_room = 4  # The key WILL appear in this room if not found earlier
    key_found = False

    for room_num in range(1, total_rooms + 1):
        clear()
        divider()
        print(f"  📍 ROOM {room_num} of {total_rooms}")
        player.rooms_visited += 1
        player.show_status()
        divider()

        # Determine event
        event = get_room_event(room_num, total_rooms)

        # Force key to appear if not found by room 4
        if room_num == key_guaranteed_room and not key_found:
            event = "key"

        slow_print(f"  You enter the next chamber...\n")
        time.sleep(0.5)

        if event == "empty":
            room_empty(player)

        elif event == "treasure":
            room_treasure(player)

        elif event == "merchant":
            room_merchant(player)

        elif event == "key":
            if not player.has_key:
                room_key(player)
                key_found = True
            else:
                slow_print("  You already have the dungeon key. The room is empty.")

        elif event == "heal":
            room_heal(player)

        elif event == "enemy":
            result = room_enemy(player)
            if result is False:
                game_over(player)
                return

        elif event == "boss":
            divider()
            slow_print("  The ground trembles. A deafening roar fills the chamber.")
            slow_print("  THE BOSS AWAITS...\n")
            pause()
            boss = spawn_enemy(is_boss=True)
            result = combat(player, boss)
            if result is False:
                game_over(player)
                return
            elif result is None:
                slow_print("  You fled from the boss... but the exit is blocked.")
                slow_print("  You must face the boss to escape!")
                # Force the player back to fight
                result = combat(player, boss)
                if not result:
                    game_over(player)
                    return

        elif event == "exit":
            divider()
            slow_print("  You see a massive iron door ahead — the dungeon exit!")
            if player.has_key:
                slow_print("  You insert the golden key... it fits!")
                slow_print("  The door creaks open, revealing daylight beyond...")
                victory(player)
            else:
                slow_print("  The door is locked. You need the dungeon key!")
                slow_print("  You must find it before you can escape.")
                # Give them a chance to go back
                room_enemy(player)
                if not player.is_alive():
                    game_over(player)
                    return
            return

        pause()

    # Fallback if loop ends without finding exit
    victory(player)


if __name__ == "__main__":
    while True:
        main()
        again = input("\n  Play again? [y/n]: ").strip().lower()
        if again != 'y':
            print("\n  Thanks for playing. Goodbye!\n")
            break
