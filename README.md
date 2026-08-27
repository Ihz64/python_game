# Shadows of Aetheria

Ein erstklassiger 2D-Action-Platformer / Metroidvania in Python mit **Pygame**.

![Zyklus 3 Gameplay](docs/screenshots/cycle2_gameplay.png)

---

## 1. Genre-Wahl & Design-Entscheidungen
Wir haben ein **2D Action-Platformer / Metroidvania** Genre gewählt, weil es das volle Potenzial von Pygame ausschöpft:
- **Flüssige Präzisions-Physik**: Renne, Springe, Doppelsprung, Wand-Gleiten & Wandsprung, Dash mit Unverwundbarkeits-Frames (I-Frames).
- **Abwechslungsreicher Kampf**: 3-Treffer Schwert-Combos, Aether-Projektil-Fernkampf, Gegner-KI (Patrouillen, fliegende Drohnen, Geschütztürme).
- **Multi-Phasen Bosskampf**: Der *Aether Guardian* mit 3 Angriffs- und Verhaltensphasen.
- **Progression & Speichersystem**: Aether-Scherben sammeln, Upgrades in Schreinen kaufen, automatisches Speichern in JSON.

---

## 2. Story
In den schwebenden Welten von **Aetheria** droht der Untergang: Die Aether-Mutterkristall-Matrix zerfällt, nachdem eine uralte Wächter-Entität (*Aether Guardian*) von dunkler Energie korrumpiert wurde.

Du schlüpfst in die Rolle von **Astra**, einer jungen Klingenmeisterin. Deine Mission:
1. **Sektor 1: Aether Outpost** – Lerne die Bewegungsgrundlagen und besiege erste Patrouillen.
2. **Sektor 2: Crystal Caverns** – Navigiere durch vertikale Kristallhöhlen und meide tödliche Stachelfallen.
3. **Sektor 3: Molten Core** – Überwinde brodelnde Säurebecken und schwere Artillerie.
4. **Sektor 4: Core Citadel** – Stelle dich dem korrumpierten Aether Guardian in einem epischen Multi-Phasen-Showdown!

---

## 3. Architektur & Modulare Struktur
Das Projekt folgt einer sauberen, modular getrennten Architektur:
```
.
├── assets/
│   ├── audio/          # Synthetisierte WAV Soundeffekte & BGM Tracks
│   └── sprites/        # Spritesheets für Spieler, Gegner, Boss, Tiles & UI
├── docs/
│   ├── screenshots/    # Cycle 1, 2 und 3 Screenshots
│   ├── videos/         # Animated Gameplay Demo GIF
│   └── CHANGELOG.md    # Vollständiges Änderungsprotokoll aller 3 Zyklen
├── src/
│   ├── entities/       # Player, Enemy (Crawler, Drone, Sentry), Boss, Projectile
│   ├── levels/         # Tilemap, LevelManager, Level Blueprints
│   ├── states/         # StateMachine, MenuState, GameState, PauseState, CutsceneState, etc.
│   ├── systems/        # Camera, Combat, ParticleSystem, SaveSystem, AudioManager
│   └── ui/             # HUD, DialogueBox
├── tests/              # 21 Automatisierte Pytest Unit- & Integrationstests
├── config.py           # Zentrale Konfiguration & Tastenbelegungen
├── main.py             # Haupteinstiegspunkt
├── requirements.txt    # Abhängigkeiten
└── README.md           # Projektdokumentation
```

---

## 4. Steuerung
- **A / D** oder **Pfeiltasten Links/Rechts**: Nach links / rechts bewegen
- **LEERTASTE**: Springen / Doppelsprung / Wandsprung
- **L-SHIFT**: Sprint-Dash (Schnelle Ausweichbewegung mit I-Frames)
- **J**: Schwert-Nahkampf-Angriff (Combo)
- **K**: Aether-Energieschuss (Fernkampf, verbraucht Energie)
- **E**: Interagieren (Upgrade-Schreine freischalten)
- **ESC**: Spiel pausieren / Hauptmenü

---

## 5. Installation & Start
1. Abhängigkeiten installieren:
   ```bash
   pip install -r requirements.txt
   ```
2. Spiel starten:
   ```bash
   python main.py
   ```
3. Testsuite ausführen:
   ```bash
   python -m pytest
   ```

---

## 6. Qualiätskriterien Checklist (Abschnitt 8)
- [x] Alle 4 geplanten Level spielbar, ausbalanciert und fehlerfrei.
- [x] Story vollständig von Intro bis Sieg/Abspann integriert.
- [x] Vollständige Animationen und visueller Feedback für Spieler, Gegner & Boss.
- [x] Keine Abstürze oder Softlocks.
- [x] Stabile 60 FPS Ziel-Framerate.
- [x] Alle 21 automatisierten Unit-Tests grün.
- [x] Soundeffekte & Hintergrundmusik vollständig integriert.
- [x] UI vollständig (HUD, Pause, Einstellungen, Speichersystem).
- [x] README & CHANGELOG vollständig dokumentiert.
- [x] 3 vollständige Entwicklungszyklen absolviert und dokumentiert.
