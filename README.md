# ABC Wonderland Deluxe — Remastered Edition

An interactive educational word game designed for Albukhary International University's CCC1243 Artificial Intelligence course. This premium, single-file Python application combines visual learning, gamification, and adaptive difficulty to create an engaging vocabulary-building experience.

---

## 🎮 Game Modes

| Mode | Difficulty | Features |
|------|------------|----------|
| **Easy (Spelling Bee)** | 🐣 Beginner | Picture + full hint + letter-count slots |
| **Medium (Word Detective)** | 🔍 Intermediate | Riddle-style hints + scrambled letters |
| **Hard (Time Attack)** | ⚡ Advanced | Zoomed/blurred images + cryptic hints + 15-second timer |

---

## ✨ Key Features

- **Dynamic Image Engine** — Fetches and displays themed images for each word (with graceful fallback)
- **Streak System** — Consecutive correct answers multiply your score:
  - 3-streak → 2× multiplier + flame animation
  - 5-streak → 3× multiplier + medium flame
  - 10-streak → 5× multiplier + high-intensity flame
- **Sticker Album** — Collect visual stickers for every word you correctly guess
- **Canvas Animations** — Floating images, flame effects, and starfield backgrounds
- **Three Hint Types** — Tailored to each difficulty mode
- **Progress Tracking** — Score, streak, and question counter

---

## 🖼️ Word Database

The game includes 14 carefully curated words with emojis, tiered hints, and image references:

| Word | Emoji | Easy Hint | Hard Hint |
|------|-------|-----------|-----------|
| CAT | 🐱 | A furry pet that says meow! | Four paws, nine lives. |
| DOG | 🐕 | Man's best friend! Woof woof! | Loyal. Tail-wagger. Bone lover. |
| SUN | ☀️ | Shines bright in the daytime sky! | The star closest to Earth. |
| ELEPHANT | 🐘 | Largest land animal with a long trunk! | Proboscidea. Social matriarchal herds. |
| RAINBOW | 🌈 | Seven colors appear after rain! | Optical phenomenon: refraction + dispersion |

*Full list available in the source code (`WORDS` array)*

---

## 📋 Requirements

### Python Dependencies
```bash
pip install Pillow
```

### Optional (for image fetching)
- `urllib` (included in Python standard library)
- Internet connection for web-sourced images

### System Requirements
- Python 3.7+
- Tkinter (included with most Python installations)
- 1024×768 minimum resolution recommended

---

## 🚀 Installation & Running

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/abc-wonderland-deluxe.git
cd abc-wonderland-deluxe
```

2. **Install dependencies**
```bash
pip install Pillow
```

3. **Run the game**
```bash
python abc_wonderland.py
```

> ⚠️ **Note:** The game expects image files (`cat.jpg`, `dog.jpg`, etc.) in the same directory. If missing, the application falls back to emoji placeholders.

---

## 🎯 How to Play

1. **Select a Game Mode** from the main menu
2. **Study the hint** and examine the image
3. **Type your answer** in the input field
4. **Press Enter** or click **Submit Answer**
5. **Build your streak** for bonus points!
6. **View your Sticker Album** to see collected words

### Scoring System
- Base points per correct answer: **10**
- Multipliers apply at streak thresholds (3, 5, 10)
- No penalty for incorrect answers (but streak resets)

---

## 🛠️ Architecture Highlights

```
ABC Wonderland Deluxe
├── ImageEngine (async web fetching + PIL processing)
├── FlameWidget (streak-based animated canvas)
├── CountdownTimer (hard mode time pressure)
├── StickerAlbum (collection viewer)
└── ABCWonderlandDeluxe (main game controller)
```

### Design Patterns Used
- **MVC-inspired structure** — Separation of UI, game logic, and data
- **Callback-based async loading** — Non-blocking image fetching
- **Theme constants** — Centralized color/font management (`T` dictionary)

---

## 🎨 Theme: Deep Midnight Creative

| Element | Color Code |
|---------|------------|
| Background | `#0D1117` |
| Card Background | `#161B22` |
| Mint Accent | `#3FFFA2` |
| Amber Accent | `#FFB830` |
| Coral Accent | `#FF6B6B` |
| Lavender Accent | `#B69EFF` |

---

## 🔊 Audio Hooks

The code includes `# TODO` comments for audio integration points:
- `question_start.wav` — When a new word loads
- `correct_answer.wav` — When answer is correct
- `wrong_answer.wav` — When answer is incorrect
- `timeout.wav` — When timer expires in Hard mode

**Implementation note:** Uncomment and add your preferred sound library (e.g., `playsound`, `pygame.mixer`).

---

## 📁 File Structure

```
abc-wonderland-deluxe/
├── abc_wonderland.py      # Main game file (single-file distribution)
├── cat.jpg                # Word images (recommended)
├── dog.jpg
├── sun.jpg
├── ... (all word images)
└── README.md
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-mode`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-mode`)
5. Open a Pull Request

### Suggested Improvements
- Add sound effects using `pygame` or `playsound`
- Expand word database via JSON import
- Implement high-score persistence with SQLite
- Add multiplayer or daily challenge modes

---

## 📝 License

This project is created for educational purposes as part of Albukhary International University's CCC1243 Artificial Intelligence course.

---

## 👨‍💻 Author

**Albukhary International University**  
*Faculty of Computer Science & Information Technology*  
Course: CCC1243 Artificial Intelligence

---

## 🙏 Acknowledgments

- Pillow (PIL) library for image processing
- Tkinter community for GUI framework
- Unsplash (via placeholder references) for image concepts

---

## 🐛 Known Issues & Workarounds

| Issue | Solution |
|-------|----------|
| Images not loading | Install Pillow and ensure JPG files exist in working directory |
| Tkinter not found | Reinstall Python with Tk support |
| Canvas rendering glitches | Resize window slightly to trigger redraw |
| Sticker album scrolling | Use mouse wheel or scrollbar |



---

**Enjoy your journey through ABC Wonderland Deluxe! 🌟**
