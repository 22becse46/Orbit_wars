import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Planet Wars")

# 🪐 planets data
planets = {
    1: {"x": 100, "y": 300, "owner": 1, "ships": 50},
    2: {"x": 700, "y": 300, "owner": 2, "ships": 50},
    3: {"x": 400, "y": 150, "owner": 0, "ships": 30}
}

WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
RED = (255, 50, 50)
GRAY = (200, 200, 200)
BLACK = (0, 0, 0)

selected_planet = None
second_planet = None

fleets = []

font = pygame.font.SysFont(None, 28)
big_font = pygame.font.SysFont(None, 50)

game_over = False
winner_text = ""

last_update = pygame.time.get_ticks()
last_ai_move = pygame.time.get_ticks()

while True:
    screen.fill(BLACK)

    current_time = pygame.time.get_ticks()

    # 🔥 Ship production
    if current_time - last_update > 1000:
        for p in planets.values():
            if p["owner"] != 0:
                p["ships"] += 1
        last_update = current_time

    # 🤖 AI attack
    if current_time - last_ai_move > 2000:
        enemy_planets = [p for p in planets.values() if p["owner"] == 2]

        if enemy_planets:
            src = max(enemy_planets, key=lambda p: p["ships"])
            targets = [p for p in planets.values() if p["owner"] != 2]

            if targets:
                dest = min(targets, key=lambda p: p["ships"])
                ships_to_send = src["ships"] // 2

                if ships_to_send > 0:
                    src["ships"] -= ships_to_send

                    fleets.append({
                        "x": src["x"],
                        "y": src["y"],
                        "dx": dest["x"],
                        "dy": dest["y"],
                        "owner": 2,
                        "ships": ships_to_send,
                        "start_x": src["x"],
                        "start_y": src["y"]
                    })

        last_ai_move = current_time

    # 🎮 Player input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            x, y = pygame.mouse.get_pos()
            button = event.button

            clicked = None

            for pid, p in planets.items():
                if (x - p["x"])**2 + (y - p["y"])**2 < 30**2:
                    clicked = pid

            if clicked is not None:
                if selected_planet is None:
                    selected_planet = clicked
                else:
                    second_planet = clicked

                    src = planets[selected_planet]
                    dest = planets[second_planet]

                    if button == 1:
                        ships_to_send = src["ships"] // 2
                    elif button == 3:
                        ships_to_send = src["ships"]
                    else:
                        ships_to_send = 0

                    if ships_to_send > 0:
                        src["ships"] -= ships_to_send

                        fleets.append({
                            "x": src["x"],
                            "y": src["y"],
                            "dx": dest["x"],
                            "dy": dest["y"],
                            "owner": src["owner"],
                            "ships": ships_to_send,
                            "start_x": src["x"],
                            "start_y": src["y"]
                        })

                    selected_planet = None
                    second_planet = None

    # 🚀 Movement + battle
    for f in fleets[:]:
        dir_x = f["dx"] - f["x"]
        dir_y = f["dy"] - f["y"]

        dist = (dir_x**2 + dir_y**2) ** 0.5

        if dist != 0:
            f["x"] += dir_x / dist * 2
            f["y"] += dir_y / dist * 2

        if dist < 5:
            for p in planets.values():
                if p["x"] == f["dx"] and p["y"] == f["dy"]:
                    if p["owner"] == f["owner"]:
                        p["ships"] += f["ships"]
                    else:
                        if f["ships"] > p["ships"]:
                            p["owner"] = f["owner"]
                            p["ships"] = f["ships"] - p["ships"]
                        else:
                            p["ships"] -= f["ships"]

            fleets.remove(f)

    # 🪐 Draw planets
    for p in planets.values():
        color = BLACK
        if p["owner"] == 1:
            color = BLUE
        elif p["owner"] == 2:
            color = RED

        pygame.draw.circle(screen, color, (p["x"], p["y"]), 30)

        text = font.render(str(p["ships"]), True, WHITE)
        screen.blit(text, (p["x"] - 10, p["y"] - 10))

    # Highlight
    if selected_planet:
        p = planets[selected_planet]
        pygame.draw.circle(screen, WHITE, (p["x"], p["y"]), 35, 2)

    # 🚀 Fleets + attack lines
    for f in fleets:
        color = BLUE if f["owner"] == 1 else RED

        pygame.draw.line(
            screen,
            color,
            (f["start_x"], f["start_y"]),
            (f["x"], f["y"]),
            2
        )

        pygame.draw.circle(screen, WHITE, (int(f["x"]), int(f["y"])), 5)

    # 🏆 Win check
    if not game_over:
        owners = [p["owner"] for p in planets.values()]

        if all(o == 1 for o in owners):
            winner_text = "PLAYER WINS!"
            game_over = True

        elif all(o == 2 for o in owners):
            winner_text = "ENEMY WINS!"
            game_over = True

    if game_over:
        text = big_font.render(winner_text, True, WHITE)
        screen.blit(text, (250, 250))

    pygame.display.update()