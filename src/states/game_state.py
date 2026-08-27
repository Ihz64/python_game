"""
Main Gameplay State
"""
import pygame
import config
from src.states.state import State
from src.entities.player import Player
from src.levels.level_manager import LevelManager
from src.systems.combat import resolve_combat
from src.systems.camera import Camera
from src.systems.particle_system import ParticleSystem
from src.systems.audio_manager import AudioManager
from src.ui.hud import HUD

class GameState(State):
    def __init__(self, state_machine):
        super().__init__(state_machine)
        self.level_idx = 0
        self.level_manager = LevelManager()
        self.player = Player(100, 300)
        self.camera = None
        self.particles = ParticleSystem()
        self.hud = HUD()
        self.audio = AudioManager()
        self.score = 0

    def enter(self, params=None):
        if params and "level" in params:
            self.level_idx = params["level"]
        elif params and "new_game" in params and not params["new_game"]:
            from src.systems.save_system import SaveSystem
            save_sys = SaveSystem()
            data = save_sys.load_game(self.player)
            if data:
                self.level_idx = data.get("level_idx", 0)
                self.score = data.get("score", 0)

        spawn_pos = self.level_manager.load_level(self.level_idx)
        self.player.rect.x, self.player.rect.y = spawn_pos
        self.camera = Camera(self.level_manager.tilemap.width, self.level_manager.tilemap.height)

        if self.level_idx == 3:
            self.audio.play_bgm("bgm_boss.wav")
        else:
            self.audio.play_bgm("bgm_level1.wav")

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == config.KEY_PAUSE:
                    from src.states.pause_state import PauseState
                    self.state_machine.push(PauseState(self.state_machine))
                elif event.key == config.KEY_JUMP:
                    if self.player.jump():
                        self.particles.spawn_dust(self.player.rect.centerx, self.player.rect.bottom)
                elif event.key == config.KEY_DASH:
                    if self.player.dash():
                        self.particles.spawn_sparks(self.player.rect.centerx, self.player.rect.centery)
                elif event.key == config.KEY_ATTACK:
                    if self.player.attack():
                        self.particles.spawn_sparks(self.player.rect.centerx, self.player.rect.centery, color=(230, 240, 255))
                elif event.key == config.KEY_SHOOT:
                    self.player.shoot()
                elif event.key in (config.KEY_INTERACT, pygame.K_e):
                    if self.level_manager.is_shrine_reached(self.player.rect):
                        if self.player.shards >= 30:
                            self.player.shards -= 30
                            self.player.max_hp += 25
                            self.player.hp = self.player.max_hp
                            self.player.attack_power += 10
                            self.particles.spawn_sparks(self.player.rect.centerx, self.player.rect.centery, color=(0, 255, 200), count=25)
                            self.audio.play_sfx("shard")

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.player.update(keys, self.level_manager.tilemap)
        self.level_manager.update(self.player)

        boss = getattr(self.level_manager, "boss", None)
        shards = resolve_combat(self.player, self.level_manager.enemies, boss, self.particles)
        if shards > 0:
            self.score += shards * 10
            self.camera.trigger_shake(4.0, 10)
            self.audio.play_sfx("shard")

        self.particles.update()
        self.camera.update(self.player.rect)

        if self.level_manager.tilemap.check_hazard_collision(self.player.rect):
            if self.player.take_damage(20):
                self.camera.trigger_shake(8.0, 15)
                self.particles.spawn_explosion(self.player.rect.centerx, self.player.rect.centery, 10)

        if self.level_manager.is_exit_reached(self.player.rect):
            if self.level_idx < 3:
                self.level_idx += 1
                spawn_pos = self.level_manager.load_level(self.level_idx)
                self.player.rect.x, self.player.rect.y = spawn_pos
                self.camera = Camera(self.level_manager.tilemap.width, self.level_manager.tilemap.height)
                if self.level_idx == 3:
                    self.audio.play_bgm("bgm_boss.wav")
                from src.systems.save_system import SaveSystem
                SaveSystem().save_game(self.player, self.level_idx, score=self.score)
            else:
                from src.states.victory_state import VictoryState
                self.state_machine.change(VictoryState(self.state_machine))

        if self.player.hp <= 0:
            from src.states.game_over_state import GameOverState
            self.state_machine.change(GameOverState(self.state_machine))

    def render(self, screen):
        cam_x, cam_y = self.camera.get_render_offset()
        theme = self.level_manager.current_data["theme"] if self.level_manager.current_data else "outpost"

        self.camera.render_parallax_background(screen, theme)
        self.level_manager.render(screen, cam_x, cam_y)
        self.player.render(screen, cam_x, cam_y)
        self.particles.render(screen, cam_x, cam_y)
        self.hud.render(screen, self.player, self.level_idx + 1)
