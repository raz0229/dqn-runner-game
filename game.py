import pygame
import random
import score_manager

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("T-Rex Runner")

# Load parallax layers
sky_layer1 = pygame.image.load("assets/sky_layer1.png").convert_alpha()
sky_layer2 = pygame.image.load("assets/sky_layer2.png").convert_alpha()
sky_layer3 = pygame.image.load("assets/sky_layer3.png").convert_alpha()

# Scale to fit screen height if needed
sky_layer1 = pygame.transform.scale(sky_layer1, (WIDTH, HEIGHT))
sky_layer2 = pygame.transform.scale(sky_layer2, (WIDTH, HEIGHT))
sky_layer3 = pygame.transform.scale(sky_layer3, (WIDTH, HEIGHT))

# Set initial x positions for looping
sky1_x = 0
sky2_x = 0
sky3_x = 0

# Clock
clock = pygame.time.Clock()
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)

# Game variables
GRAVITY = 1
JUMP_STRENGTH = 15
GROUND_Y = 250
GAME_SPEED = 6  # Will be updated dynamically

# Image loading and scaling
cactus_img = pygame.image.load("assets/spike.png").convert_alpha()
cactus_img = pygame.transform.scale(cactus_img, (30, 60))

platform_img = pygame.image.load("assets/platform.png").convert_alpha()
platform_img = pygame.transform.scale(platform_img, (200, 20))

ground_img = pygame.image.load("assets/ground.png").convert_alpha()
ground_img = pygame.transform.scale(ground_img, (WIDTH, HEIGHT - GROUND_Y))

#sky_img = pygame.image.load("assets/sky.png").convert_alpha()

# Fonts
font = pygame.font.SysFont(None, 40)

def load_sprite_sheet(filename, frame_width, frame_height, scale_to=None):
    sheet = pygame.image.load(filename).convert_alpha()
    sheet_rect = sheet.get_rect()
    frames = []
    for i in range(sheet_rect.width // frame_width):
        frame = sheet.subsurface(pygame.Rect(i * frame_width, 0, frame_width, frame_height))
        if scale_to:
            frame = pygame.transform.scale(frame, scale_to)
        frames.append(frame)
    return frames

def load_parallex():
    global sky1_x, sky2_x, sky3_x

    # Update parallax background positions
    sky1_x -= GAME_SPEED * 0.05  # farthest
    sky2_x -= GAME_SPEED * 0.1
    sky3_x -= GAME_SPEED * 0.6  # closest

    # Loop the background layers
    if sky1_x <= -WIDTH:
        sky1_x = 0
    if sky2_x <= -WIDTH:
        sky2_x = 0
    if sky3_x <= -WIDTH:
        sky3_x = 0

    # Draw parallax layers
    screen.blit(sky_layer1, (sky1_x, 0))
    screen.blit(sky_layer1, (sky1_x + WIDTH, 0))

    screen.blit(sky_layer2, (sky2_x, 0))
    screen.blit(sky_layer2, (sky2_x + WIDTH, 0))

    screen.blit(sky_layer3, (sky3_x, 0))
    screen.blit(sky_layer3, (sky3_x + WIDTH, 0))

# Runner
class TRex:
    def __init__(self):
        self.run_frames = load_sprite_sheet("assets/runner_spritesheet.png", 120, 42, (100, 50))
        self.duck_frames = load_sprite_sheet("assets/runner_duck_spritesheet.png", 120, 42, (100, 50))
        self.current_frame = 0
        self.animation_timer = 0

        self.x = 50
        self.y = GROUND_Y - 50
        self.vel_y = 0
        self.jumping = False
        self.ducking = False
        self.falling = False
        self.on_ground = True

    def update(self):
        if self.jumping:
            self.vel_y += GRAVITY
            self.y += self.vel_y
            self.on_ground = False
            if self.y >= GROUND_Y - 50:
                self.y = GROUND_Y - 50
                self.jumping = False
                self.vel_y = 0
                self.on_ground = True
        elif not self.on_ground:
            self.vel_y += GRAVITY
            self.y += self.vel_y
            if self.y >= GROUND_Y - 50:
                self.y = GROUND_Y - 50
                self.vel_y = 0
                self.on_ground = True

        self.animation_timer += 2
        if self.animation_timer >= 5:
            self.animation_timer = 0
            if self.ducking:
                self.current_frame = (self.current_frame + 1) % len(self.duck_frames)
            else:
                self.current_frame = (self.current_frame + 1) % len(self.run_frames)

    def jump(self):
        if self.on_ground:
            self.jumping = True
            self.vel_y = -JUMP_STRENGTH
            self.on_ground = False

    def duck(self, is_down):
        self.ducking = is_down

    def draw(self):
        if self.ducking:
            screen.blit(self.duck_frames[self.current_frame], (self.x, self.y))
        else:
            screen.blit(self.run_frames[self.current_frame], (self.x, self.y))

    def get_rect(self):
        if self.ducking:
            return pygame.Rect(self.x, self.y + 20, 70, 30)
        return pygame.Rect(self.x, self.y, 50, 50)

    def start_fall(self):
        self.on_ground = False
        self.jumping = True
        self.vel_y = 0

    def fall(self):
        self.vel_y += GRAVITY * 2
        self.y += self.vel_y
        if self.y > HEIGHT:
            return True
        return False

# Obstacles
class Obstacle:
    def __init__(self, kind, score=0):
        self.kind = kind
        self.x = WIDTH
        self.passed = False
        self.MAX_PLATFORM_DISPLACEMENT = 200
        self.is_right_platform = True
        self.platform_moved = False
        self.animation_timer = 0
        self.current_frame = 0

        self.speed = GAME_SPEED

        if kind == "cactus":
            self.width = 30
            self.height = 60
        elif kind == "pterodactyl":
            self.ptero_frames = load_sprite_sheet("assets/pterodactyl_spritesheet.png", 191, 130, (120, 50))
            self.width = 60
            self.height = 50
            self.y = GROUND_Y - 80
        elif kind == "gap":
            self.is_right_platform = random.choice([True, False])
            self.width = 200
            self.height = HEIGHT - GROUND_Y

    def update(self):
        self.speed = GAME_SPEED  # Sync with global speed
        if self.kind == "pterodactyl":
            self.x -= (self.speed * 2)
            self.animation_timer += 1
            if self.animation_timer >= 6:
                self.animation_timer = 0
                self.current_frame = (self.current_frame + 1) % len(self.ptero_frames)
        else:
            self.x -= self.speed

        if self.platform_moved:
            self.movePlatformRightOrLeft()

    def movePlatformRightOrLeft(self):
        if self.MAX_PLATFORM_DISPLACEMENT >= 8:
            self.MAX_PLATFORM_DISPLACEMENT -= 8
            self.platform_moved = True

    def draw(self):
        if self.kind == "cactus":
            screen.blit(cactus_img, (self.x, GROUND_Y - self.height))
        elif self.kind == "pterodactyl":
            screen.blit(self.ptero_frames[self.current_frame], (self.x, self.y))
        elif self.kind == "gap":
            pygame.draw.rect(screen, (85,55,47), (self.x, GROUND_Y, self.width, self.height))
            pygame.draw.rect(screen, (85,55,47), (self.x, GROUND_Y + self.height, self.width, HEIGHT - (GROUND_Y + self.height)))
            screen.blit(platform_img, (self.x + self.MAX_PLATFORM_DISPLACEMENT if self.is_right_platform else self.x - self.MAX_PLATFORM_DISPLACEMENT, GROUND_Y))

    def get_rect(self):
        if self.kind == "cactus":
            return pygame.Rect(self.x, GROUND_Y - self.height, self.width, self.height)
        elif self.kind == "pterodactyl":
            return pygame.Rect(self.x, self.y, self.width, self.height)
        elif self.kind == "gap":
            return pygame.Rect(self.x + 30, GROUND_Y - self.height, self.width, 1)

# Game speed update logic
def update_game_speed(score):
    global GAME_SPEED
    GAME_SPEED = 6 + score // 100

# Main game loop
def main():
    global GAME_SPEED

    running = True
    game_state = "running"

    trex = TRex()
    obstacles = []
    spawn_timer = 0
    score = 0

    while running:
        try:
            clock.tick(FPS)
            load_parallex()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            keys = pygame.key.get_pressed()
            if game_state == "running":
                if keys[pygame.K_w]:
                    trex.jump()

                trex.update()
                spawn_timer += 1
                if spawn_timer > 90:
                    spawn_timer = 0
                    obstacle_choice = random.choices(["cactus", "pterodactyl", "gap"], weights=[0.4, 0.3, 0.3], k=1)[0]
                    obstacles.append(Obstacle(obstacle_choice, score))

                trex.falling = False
                for obstacle in obstacles:
                    obstacle.update()
                    if obstacle.kind == "gap" and trex.on_ground:
                        if keys[pygame.K_d] and not obstacle.is_right_platform:
                            obstacle.movePlatformRightOrLeft()
                        elif keys[pygame.K_a] and obstacle.is_right_platform:
                            obstacle.movePlatformRightOrLeft()
                        
                        if trex.ducking and not obstacle.platform_moved and obstacle.get_rect()[0] <= 20:
                            trex.falling = True
                            break
                    if obstacle.kind == "gap" and trex.on_ground and trex.get_rect().colliderect(obstacle.get_rect()):
                        if not obstacle.platform_moved:
                            trex.falling = True
                            break
                    if obstacle.x < -max(obstacle.width, 50):
                        obstacles.remove(obstacle)
                        score += 10 if obstacle.kind == "gap" else 5
                        update_game_speed(score)  # update speed as score increases
                    elif trex.get_rect().colliderect(obstacle.get_rect()) and obstacle.kind != "gap":
                        game_state = "game_over"

                if trex.falling:
                    trex.start_fall()
                    game_state = "falling"

                try:
                    trex.duck(keys[pygame.K_s])
                except IndexError:
                    trex.duck(keys[pygame.K_s])

                screen.blit(ground_img, (0, GROUND_Y))
                trex.draw()
                for obstacle in obstacles:
                    obstacle.draw()

                score_text = font.render(f"Score: {score}", True, BLACK)
                screen.blit(score_text, (WIDTH - 200, 20))

            elif game_state == "falling":
                load_parallex()
                screen.blit(ground_img, (0, GROUND_Y))
                for obstacle in obstacles:
                    obstacle.draw()
                score_text = font.render(f"Score: {score}", True, BLACK)
                screen.blit(score_text, (WIDTH - 200, 20))
                trex.draw()
                if trex.fall():
                    game_state = "game_over"

            elif game_state == "game_over":
                high_score = score_manager.load_score()
                
                if score > high_score:
                    score_manager.save_score(score)

                game_over_text = font.render("GAME OVER", True, (200, 0, 0))
                retry_text = font.render("(Press R to Restart)", True, BLACK)
                score_text = font.render(f"Final Score: {score}", True, BLACK)

                highscore_text = font.render(f"High Score: {high_score}", True, (10,30,255)) if score < high_score else font.render(f"NEW High Score: {score}", True, (10,30,255))

                screen.blit(game_over_text, (WIDTH // 2 - 80, HEIGHT // 2 - 60))
                screen.blit(score_text, (WIDTH // 2 - 100, HEIGHT // 2 - 20))
                screen.blit(highscore_text, (WIDTH // 2 - 100, HEIGHT // 2 + 20))
                screen.blit(retry_text, (WIDTH // 2 - 140, HEIGHT // 2 + 60))
                screen.blit(ground_img, (0, GROUND_Y))

                if keys[pygame.K_r]:
                    trex = TRex()
                    obstacles = []
                    spawn_timer = 0
                    score = 0
                    GAME_SPEED = 6
                    game_state = "running"

            pygame.display.flip()

        except Exception as e:
            print(e)

    pygame.quit()

if __name__ == "__main__":
    main()
