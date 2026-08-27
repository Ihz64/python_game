# Changelog - Shadows of Aetheria

All notable changes to this project will be documented in this file.

## [Zyklus 1] - Initial Release & Core Foundations
### Added
- Project layout & central configuration module (`config.py`).
- Procedural asset generation engine for sprite sheets and audio files.
- Application state machine with state transitions.
- Player controller with physics, jump, double jump, wall slide, wall jump, dash, melee combo, and shoot mechanics.
- HUD displaying HP, Energy, Aether Shards, and abilities.

## [Zyklus 2] - Multi-Level Worlds, Enemy AI, Upgrades & Visual Polish
### Added
- 3 Enemy AI types: Crawler (patrols), Drone (flying shooter), Sentry (turret).
- 4 World blueprints with tilemaps, hazards (spikes, acid pools), and exit portals.
- Aether Shard collectibles & Shrine upgrade purchasing system.
- JSON Save/Load persistence (`savegame.json`).
- Dynamic camera with screen shake and multi-layered parallax scrolling backgrounds.
- Particle effects system (jump dust, hit sparks, dash trails, explosions).

## [Zyklus 3] - Narrative Cutscenes, Multi-Phase Boss, Audio & Media Integration
### Added
- Multi-phase Boss battle: Aether Guardian with 3 distinct combat phases (Melee/Slam, Laser Beam & Summoning, Enraged Bullet Hell).
- Story Cutscenes & Typewriter Dialogue system.
- Synthesized Retro SFX and Loop Chiptune Background Music tracks for Menu, Levels, and Boss Fight.
- Floating damage numbers & critical hit popups in combat.
- Gameplay demo video animation in `/docs/videos/gameplay_demo.gif` and screenshots in `/docs/screenshots/`.
- Comprehensive UI polish (Settings menu, Volume sliders, Keybindings overlay, Pause menu, Victory & Game Over screens).
- 100% automated test suite coverage with 21 passing unit tests.
