# trex_env.py
import pygame
import numpy as np
import random

from game import TRex, Obstacle, WIDTH, HEIGHT, GROUND_Y, GAME_SPEED, FPS  # import your constants and classes

class TRexEnv:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()

        self.action_space = 5  # 0=none, 1=jump, 2=duck, 3=left, 4=right
        self.reset()

    def reset(self):
        self.trex = TRex()
        self.obstacles = []
        self.spawn_timer = 0
        self.score = 0
        self.done = False

        return self._get_state()

    def step(self, action):
        reward = 0
        self.clock.tick(FPS)
        self.screen.fill((255, 255, 255))

        # Handle action
        if action == 1:
            self.trex.jump()
        elif action == 2:
            self.trex.duck(True)
        elif action == 3 or action == 4:
            for obstacle in self.obstacles:
                if obstacle.kind == "gap":
                    if action == 3 and obstacle.is_right_platform:
                        obstacle.movePlatformRightOrLeft()
                    elif action == 4 and not obstacle.is_right_platform:
                        obstacle.movePlatformRightOrLeft()

        self.trex.update()

        self.spawn_timer += 1
        if self.spawn_timer > 90:
            self.spawn_timer = 0
            obstacle_choice = random.choices(["cactus", "pterodactyl", "gap"], weights=[0.4, 0.3, 0.3])[0]
            self.obstacles.append(Obstacle(obstacle_choice, self.score))

        # Check collisions and update obstacles.
        # Copy the list so removing a passed obstacle does not skip the next one.
        self.trex.falling = False
        for obstacle in list(self.obstacles):
            obstacle.update()

            if obstacle.kind == "gap" and self.trex.on_ground and self.trex.get_rect().colliderect(obstacle.get_rect()):
                if not obstacle.platform_moved:
                    self.trex.falling = True
                    self.done = True
                    reward = -100
                    break
            if self.trex.get_rect().colliderect(obstacle.get_rect()) and obstacle.kind != "gap":
                self.done = True
                reward = -100
                break

            if obstacle.x < -max(obstacle.width, 50):
                self.obstacles.remove(obstacle)
                reward += 10 if obstacle.kind == "gap" else 5
                self.score += reward

        if self.trex.falling:
            self.done = True
            reward = -100

        # Always update duck state
        self.trex.duck(False)

        obs = self._get_state()
        return obs, reward, self.done, {}

    def _get_state(self):
        obstacle = self.obstacles[0] if self.obstacles else None

        if obstacle:
            obstacle_x = obstacle.x
            obstacle_type = {"cactus": 0, "pterodactyl": 1, "gap": 2}[obstacle.kind]
            obstacle_y = getattr(obstacle, "y", GROUND_Y)
            platform_disp = getattr(obstacle, "MAX_PLATFORM_DISPLACEMENT", 0)
        else:
            obstacle_x = WIDTH
            obstacle_type = -1
            obstacle_y = GROUND_Y
            platform_disp = 0

        state = np.array([
            self.trex.y / HEIGHT,
            self.trex.vel_y / 20,
            obstacle_x / WIDTH,
            obstacle_type,
            obstacle_y / HEIGHT,
            platform_disp / 200,
            int(self.trex.on_ground)
        ], dtype=np.float32)

        return state

    def render(self):
        pygame.display.flip()

    def close(self):
        pygame.quit()
