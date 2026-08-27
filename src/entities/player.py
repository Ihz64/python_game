"""
Player Entity Character Controller
"""
import pygame
import config
from src.entities.projectile import Projectile
from src.systems.audio_manager import AudioManager

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 20, 28)
        self.vx = 0.0
        self.vy = 0.0
        self.facing_right = True

        # Stats & Progression
        self.max_hp = 100
        self.hp = 100
        self.max_energy = 100
        self.energy = 100
        self.shards = 0
        self.attack_power = 25

        # Ability Unlocks
        self.can_double_jump = True
        self.has_double_jumped = False
        self.dash_unlocked = True
        self.shoot_unlocked = True

        # State Flags
        self.on_ground = False
        self.is_wall_sliding = False
        self.wall_dir = 0

        # Dash Mechanics
        self.is_dashing = False
        self.dash_timer = 0
        self.dash_cooldown_timer = 0

        # Attack Mechanics
        self.is_attacking = False
        self.attack_timer = 0
        self.attack_hitbox = None
        self.attack_combo = 0
        self.hit_targets = set()  # Track targets already hit in current attack swing

        # Invincibility Frame
        self.invincible_timer = 0
        self.projectiles = []
        self.audio = AudioManager()

    def _is_key_pressed(self, keys, key):
        if not keys:
            return False
        if isinstance(keys, dict):
            return keys.get(key, False)
        try:
            return bool(keys[key])
        except (IndexError, KeyError):
            return False

    def update(self, keys, tilemap=None):
        if self.invincible_timer > 0:
            self.invincible_timer -= 1
        if self.dash_cooldown_timer > 0:
            self.dash_cooldown_timer -= 1

        if self.energy < self.max_energy:
            self.energy = min(self.max_energy, self.energy + 0.15)

        if self.is_dashing:
            self.dash_timer -= 1
            self.vy = 0
            if self.facing_right:
                self.vx = config.PLAYER_DASH_SPEED
            else:
                self.vx = -config.PLAYER_DASH_SPEED

            if self.dash_timer <= 0:
                self.is_dashing = False
                self.vx = 0.0
        else:
            horizontal_input = 0
            is_left = self._is_key_pressed(keys, config.KEY_LEFT) or self._is_key_pressed(keys, pygame.K_LEFT)
            is_right = self._is_key_pressed(keys, config.KEY_RIGHT) or self._is_key_pressed(keys, pygame.K_RIGHT)

            if is_left:
                horizontal_input -= 1
                self.facing_right = False
            if is_right:
                horizontal_input += 1
                self.facing_right = True

            self.vx = horizontal_input * config.PLAYER_SPEED

            self.is_wall_sliding = False
            if not self.on_ground and self.wall_dir != 0 and self.vy > 0 and horizontal_input == self.wall_dir:
                self.is_wall_sliding = True
                self.vy = min(self.vy + config.GRAVITY * 0.3, 3.0)
            else:
                self.vy = min(self.vy + config.GRAVITY, config.TERMINAL_VELOCITY)

        if self.is_attacking:
            self.attack_timer -= 1
            if self.attack_timer <= 0:
                self.is_attacking = False
                self.attack_hitbox = None
                self.hit_targets.clear()

        if tilemap:
            self.apply_movement(tilemap)
        else:
            self.rect.x += int(self.vx)
            self.rect.y += int(self.vy)

        for proj in self.projectiles:
            proj.update(tilemap)
        self.projectiles = [p for p in self.projectiles if p.alive]

    def apply_movement(self, tilemap):
        self.rect.x += int(self.vx)
        solids = tilemap.get_solid_rects_around(self.rect)
        self.wall_dir = 0
        for block in solids:
            if self.rect.colliderect(block):
                if self.vx > 0:
                    self.rect.right = block.left
                    self.wall_dir = 1
                elif self.vx < 0:
                    self.rect.left = block.right
                    self.wall_dir = -1

        self.rect.y += int(self.vy)
        solids = tilemap.get_solid_rects_around(self.rect)
        self.on_ground = False
        for block in solids:
            if self.rect.colliderect(block):
                if self.vy > 0:
                    self.rect.bottom = block.top
                    self.vy = 0
                    self.on_ground = True
                    self.has_double_jumped = False
                elif self.vy < 0:
                    self.rect.top = block.bottom
                    self.vy = 0

    def jump(self):
        if self.on_ground:
            self.vy = config.PLAYER_JUMP_FORCE
            self.on_ground = False
            self.audio.play_sfx("jump")
            return True
        elif self.is_wall_sliding:
            self.vy = config.PLAYER_JUMP_FORCE
            self.vx = -self.wall_dir * (config.PLAYER_SPEED * 1.5)
            self.is_wall_sliding = False
            self.audio.play_sfx("jump")
            return True
        elif self.can_double_jump and not self.has_double_jumped:
            self.vy = config.PLAYER_JUMP_FORCE * 0.9
            self.has_double_jumped = True
            self.audio.play_sfx("jump")
            return True
        return False

    def dash(self):
        if self.dash_unlocked and not self.is_dashing and self.dash_cooldown_timer <= 0:
            self.is_dashing = True
            self.dash_timer = config.PLAYER_DASH_DURATION
            self.dash_cooldown_timer = config.PLAYER_DASH_COOLDOWN
            self.invincible_timer = config.PLAYER_DASH_DURATION + 4
            self.audio.play_sfx("dash")
            return True
        return False

    def attack(self):
        if not self.is_attacking:
            self.is_attacking = True
            self.attack_timer = 15
            self.attack_combo = (self.attack_combo + 1) % 3
            self.hit_targets.clear()
            offset_x = 20 if self.facing_right else -28
            self.attack_hitbox = pygame.Rect(self.rect.x + offset_x, self.rect.y - 4, 28, 36)
            self.audio.play_sfx("attack")
            return True
        return False

    def shoot(self):
        if self.shoot_unlocked and self.energy >= 20:
            self.energy -= 20
            p_vx = 12 if self.facing_right else -12
            p_x = self.rect.right if self.facing_right else self.rect.left - 12
            proj = Projectile(p_x, self.rect.centery - 6, p_vx, 0, is_player=True, damage=20)
            self.projectiles.append(proj)
            self.audio.play_sfx("shoot")
            return True
        return False

    def take_damage(self, amount):
        if self.invincible_timer <= 0:
            self.hp = max(0, self.hp - amount)
            self.invincible_timer = 45
            self.vy = -4.0
            self.audio.play_sfx("hit")
            return True
        return False

    def render(self, screen, camera_x=0, camera_y=0):
        if self.invincible_timer > 0 and (self.invincible_timer // 4) % 2 == 0:
            pass
        else:
            draw_x = self.rect.x - camera_x
            draw_y = self.rect.y - camera_y

            color = (0, 210, 255) if not self.is_dashing else (150, 240, 255)
            pygame.draw.rect(screen, color, (draw_x, draw_y, self.rect.width, self.rect.height))

            eye_x = draw_x + 14 if self.facing_right else draw_x + 2
            pygame.draw.rect(screen, (255, 255, 255), (eye_x, draw_y + 4, 4, 4))

            if self.is_attacking and self.attack_hitbox:
                h_draw_x = self.attack_hitbox.x - camera_x
                h_draw_y = self.attack_hitbox.y - camera_y
                pygame.draw.ellipse(screen, (230, 240, 255), (h_draw_x, h_draw_y, self.attack_hitbox.width, self.attack_hitbox.height), 3)

        for proj in self.projectiles:
            proj.render(screen, camera_x, camera_y)
