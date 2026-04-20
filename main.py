import math
import random
random.seed()
# 🔥 Distance function
def calculate_distance(p1, p2):
    return int(math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2) / 10)

# 🪐 Planet class
class Planet:
    def __init__(self, id, owner, ships, growth_rate, x, y):
        self.id = id
        self.owner = owner
        self.ships = ships
        self.growth_rate = growth_rate
        self.x = x
        self.y = y

    def grow(self):
        if self.owner != 0:
            self.ships += self.growth_rate

# 🚀 Fleet class
class Fleet:
    def __init__(self, owner, ships, source, destination, turns_remaining):
        self.owner = owner
        self.ships = ships
        self.source = source
        self.destination = destination
        self.turns_remaining = turns_remaining

    def move(self):
        self.turns_remaining -= 1

# 🤖 Enemy AI
def enemy_ai(planets, fleets):

    enemy_planets = [p for p in planets if p.owner == 2]
    target_planets = [p for p in planets if p.owner != 2]

    # 🛡️ DEFENSE SYSTEM
    for f in fleets:
        if f.owner == 1:  # player fleet

            target_planet = next((p for p in planets if p.id == f.destination), None)

            if target_planet and target_planet.owner == 2:

                # nearby enemy planet find karo
                helpers = [p for p in enemy_planets if p.id != target_planet.id]

                for helper in helpers:
                    if helper.ships > 15:
                        send = helper.ships // 3

                        distance = calculate_distance(helper, target_planet)

                        fleets.append(Fleet(2, send, helper.id, target_planet.id, distance))
                        helper.ships -= send

    # ⚔️ ATTACK SYSTEM
    for ep in enemy_planets:

        if ep.ships < 25:
            continue

        best_target = None
        best_score = -999

        for target in target_planets:

            distance = calculate_distance(ep, target)

            score = (50 - target.ships) - distance

            if target.owner == 0:
                score += 10

            # 🎯 player planet pe extra focus
            if target.owner == 1:
                score += 5

            if score > best_score:
                best_score = score
                best_target = target

        if best_target and best_score > 0:
            ships_to_send = ep.ships // 2

            distance = calculate_distance(ep, best_target)

            fleets.append(Fleet(2, ships_to_send, ep.id, best_target.id, distance))
            ep.ships -= ships_to_send

# 💥 Explosion storage
explosions = []

# 🌍 Planets
planets = [
    Planet(1, 1, 50, 5, 0, 0),
    Planet(2, 2, 50, 5, 100, 0),
    Planet(3, 0, 30, 2, 50, 50),
]

import random

def generate_map(num_planets=6):
    planets = []

    for i in range(1, num_planets + 1):
        x = random.randint(0, 100)
        y = random.randint(0, 100)

        # owner logic
        if i == 1:
            owner = 1  # player start
        elif i == 2:
            owner = 2  # enemy start
        else:
            owner = 0  # neutral

        ships = random.randint(20, 60)
        growth = random.randint(1, 5)

        planets.append(Planet(i, owner, ships, growth, x, y))

    return planets

# 🪐 generate planets
planets = generate_map(6)


# 🚀 Fleets
fleets = []

# 🔁 Game loop
for turn in range(20):
    print(f"\n===== Turn {turn+1} =====")

    # 🌱 Growth
    for p in planets:
        p.grow()

    # 🎮 Player input
    print("\nYour Turn:")
    source = int(input("From Planet ID: "))
    destination = int(input("To Planet ID: "))
    ships = int(input("Number of ships: "))

    # 🔍 Find planets
    source_planet = next((p for p in planets if p.id == source), None)
    dest_planet = next((p for p in planets if p.id == destination), None)

    if source_planet and dest_planet:
        if source_planet.owner == 1 and source_planet.ships >= ships:
            distance = calculate_distance(source_planet, dest_planet)

            fleets.append(Fleet(1, ships, source, destination, distance))
            source_planet.ships -= ships
        else:
            print("❌ Invalid move!")
    else:
        print("❌ Planet not found!")

    # 🤖 AI turn
    enemy_ai(planets, fleets)

    # 🚀 Fleet movement
    for f in fleets:
        f.move()

    # ⚔️ Battle
    for f in fleets[:]:
        if f.turns_remaining <= 0:
            for p in planets:
                if p.id == f.destination:

                    # 💥 Explosion trigger
                    explosions.append((p.x, p.y))

                    if p.owner == f.owner:
                        p.ships += f.ships
                    else:
                        if f.ships > p.ships:
                            p.owner = f.owner
                            p.ships = f.ships - p.ships
                        else:
                            p.ships -= f.ships

            fleets.remove(f)

    # 📊 Print fleets
    print("\nFleets:")
    for f in fleets:
        print(f"Owner {f.owner} | Ships {f.ships} | To {f.destination} | Turns left {f.turns_remaining}")

    # 🪐 Print planets
    print("\nPlanets:")
    for p in planets:
        print(f"Planet {p.id} | Owner: {p.owner} | Ships: {p.ships} | X: {p.x} | Y: {p.y}")

    # 💥 Explosion display (text based)
    if explosions:
        print("\n💥 Explosions at:")
        for e in explosions:
            print(f"Location: {e}")
        explosions.clear()