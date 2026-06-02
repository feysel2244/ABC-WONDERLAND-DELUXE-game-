"""
╔══════════════════════════════════════════════════════════════╗
║       🌟 ABC WONDERLAND DELUXE — REMASTERED EDITION 🌟       ║
║  Albukhary International University · CCC1243 AI Course      ║
║  Complete Premium Rewrite — Single-File, Fully Executable    ║
╚══════════════════════════════════════════════════════════════╝

Architecture highlights:
  • Dynamic web-sourced image engine (urllib + PIL) with elegant fallback
  • Three game modes: Easy (Spelling Bee), Medium (Word Detective), Hard (Time Attack)
  • Sticker Album reward system
  • Canvas-based streak flame animation (grows at 3 / 5 / 10 streak)
  • Safe floating animation using canvas image anchors (no place_configure bug)
  • Audio hooks via # TODO comments throughout
  • Deep Midnight Creative theme — dark navy + mint + amber accent
"""

import tkinter as tk
from tkinter import messagebox
import random
import math
import threading
import io
import os

# ── PIL ──────────────────────────────────────────────────────────────────────
try:
    from PIL import Image, ImageTk, ImageFilter, ImageDraw
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("[WARN] Pillow not installed. Vector fallback engine active. Run: pip install Pillow")

# ── urllib ────────────────────────────────────────────────────────────────────
try:
    import urllib.request
    URLLIB_AVAILABLE = True
except ImportError:
    URLLIB_AVAILABLE = False


# ═══════════════════════════════════════════════════════════════════════════════
#  THEME  ·  Deep Midnight Creative
# ═══════════════════════════════════════════════════════════════════════════════
T = {
    "bg_deep":    "#0D1117",
    "bg_card":    "#161B22",
    "bg_panel":   "#1C2128",
    "bg_input":   "#21262D",
    "mint":       "#3FFFA2",
    "mint_dim":   "#1A8C58",
    "amber":      "#FFB830",
    "coral":      "#FF6B6B",
    "lavender":   "#B69EFF",
    "sky":        "#58A6FF",
    "text_white": "#F0F6FC",
    "text_mid":   "#8B949E",
    "text_dark":  "#484F58",
    "flame_low":  "#FFB830",
    "flame_med":  "#FF6B35",
    "flame_high": "#FF3860",
}

FONT_TITLE = ("Helvetica", 28, "bold")
FONT_HEADER = ("Helvetica", 18, "bold")
FONT_BODY = ("Helvetica", 14)
FONT_BODY_B = ("Helvetica", 14, "bold")
FONT_SMALL = ("Helvetica", 11)
FONT_MONO = ("Courier", 16, "bold")


# ═══════════════════════════════════════════════════════════════════════════════
#  WORD DATABASE
# ═══════════════════════════════════════════════════════════════════════════════
WORDS = [
    {
        "word": "CAT",
        "emoji": "🐱",
        "hint_easy":   "A furry pet that says meow!",
        "hint_medium": "I purr, have whiskers, and love to nap in the sun.",
        "hint_hard":   "Four paws, nine lives.",
        "image": "cat.jpg",
    },
    {
        "word": "DOG",
        "emoji": "🐕",
        "hint_easy":   "Man's best friend! Woof woof!",
        "hint_medium": "I fetch sticks and wag my tail when happy.",
        "hint_hard":   "Loyal. Tail-wagger. Bone lover.",
        "image": "dog.jpg",
    },
    {
        "word": "SUN",
        "emoji": "☀️",
        "hint_easy":   "It shines bright in the daytime sky!",
        "hint_medium": "Without me, plants could not grow and Earth would freeze.",
        "hint_hard":   "The star closest to Earth.",
        "image": "sun.jpg",
    },
    {
        "word": "FISH",
        "emoji": "🐠",
        "hint_easy":   "It lives in water and has fins!",
        "hint_medium": "I breathe through gills and swim in schools.",
        "hint_hard":   "Silent swimmer of the deep.",
        "image": "fish.jpg",
    },
    {
        "word": "APPLE",
        "emoji": "🍎",
        "hint_easy":   "A round, crunchy, yummy red fruit!",
        "hint_medium": "One a day keeps the doctor away — I grow on trees.",
        "hint_hard":   "Newton's inspiration.",
        "image": "apple.jpg",
    },
    {
        "word": "MOON",
        "emoji": "🌙",
        "hint_easy":   "Glows at night and has craters!",
        "hint_medium": "I control ocean tides and change shape every month.",
        "hint_hard":   "Earth's only natural satellite.",
        "image": "moon.jpg",
    },
    {
        "word": "TREE",
        "emoji": "🌳",
        "hint_easy":   "It has roots, a trunk, and green leaves!",
        "hint_medium": "I give you shade, clean air, and fruits to eat.",
        "hint_hard":   "Oxygen factory of the forest.",
        "image": "tree.jpg",
    },
    {
        "word": "STAR",
        "emoji": "⭐",
        "hint_easy":   "Twinkles in the night sky!",
        "hint_medium": "Astronomers count billions of me across the universe.",
        "hint_hard":   "A massive ball of burning plasma.",
        "image": "star.jpg",
    },
    {
        "word": "BUTTERFLY",
        "emoji": "🦋",
        "hint_easy":   "A beautiful insect with colorful wings!",
        "hint_medium": "I started life as a caterpillar inside a cocoon.",
        "hint_hard":   "Metamorphosis in four stages.",
        "image": "butterfly.jpg",
    },
    {
        "word": "RAINBOW",
        "emoji": "🌈",
        "hint_easy":   "Seven colors appear after it rains!",
        "hint_medium": "Sunlight splits into ROYGBIV through tiny water drops.",
        "hint_hard":   "Optical phenomenon: refraction plus dispersion.",
        "image": "rainbow.jpg",
    },
    {
        "word": "ELEPHANT",
        "emoji": "🐘",
        "hint_easy":   "The largest land animal with a long trunk!",
        "hint_medium": "I never forget, live in herds, and weigh up to 6 tons.",
        "hint_hard":   "Proboscidea. Social matriarchal herds.",
        "image": "elephant.jpg",
    },
    {
        "word": "FLOWER",
        "emoji": "🌸",
        "hint_easy":   "Beautiful petals that attract bees and butterflies!",
        "hint_medium": "I bloom in spring and help plants reproduce.",
        "hint_hard":   "Reproductive structure of angiosperms.",
        "image": "flower.jpg",
    },
    {
        "word": "OCEAN",
        "emoji": "🌊",
        "hint_easy":   "A huge body of salty water with waves!",
        "hint_medium": "I cover 70% of Earth and hide creatures in my depths.",
        "hint_hard":   "Hydrosphere dominant — abyssal zones unexplored.",
        "image": "ocean.jpg",
    },
    {
        "word": "BIRD",
        "emoji": "🐦",
        "hint_easy":   "It has feathers and can fly through clouds!",
        "hint_medium": "I build nests, lay eggs, and migrate thousands of miles.",
        "hint_hard":   "Avian descendant of theropod dinosaurs.",
        "image": "bird.jpg",
    },
]


# ═══════════════════════════════════════════════════════════════════════════════
#  IMAGE ENGINE
# ═══════════════════════════════════════════════════════════════════════════════
class ImageEngine:
    CACHE = {}        # word -> raw bytes
    SIZE = (320, 260)

    @classmethod
    def fetch(cls, word_data, callback, mode="easy"):
        word = word_data["word"]
        image_path = word_data["image"]

        def _worker():
            if word in cls.CACHE:
                raw = cls.CACHE[word]
            else:
                if not (PIL_AVAILABLE and URLLIB_AVAILABLE):
                    callback(None, "PIL/urllib unavailable")
                    return
                try:
                    # Added reliable headers to bypass Unsplash scraping checks
                    with open(image_path, "rb") as f:
                        raw = f.read()

                    cls.CACHE[word] = raw
                except Exception as e:
                    callback(None, str(e))
                    return

            try:
                img = Image.open(io.BytesIO(raw)).convert("RGBA")
                if mode == "hard":
                    w, h = img.size
                    cx, cy = w // 2, h // 2
                    box = (cx - 60, cy - 60, cx + 60, cy + 60)
                    img = img.crop(box).resize(cls.SIZE, Image.LANCZOS)
                    img = img.filter(ImageFilter.GaussianBlur(radius=3))
                else:
                    img = img.resize(cls.SIZE, Image.LANCZOS)
                    mask = Image.new("L", cls.SIZE, 0)
                    draw = ImageDraw.Draw(mask)
                    # Fixed potential Pillow syntax issues with bounded float lists
                    draw.rounded_rectangle([0.0, 0.0, float(cls.SIZE[0]), float(cls.SIZE[1])],
                                           radius=18, fill=255)
                    img.putalpha(mask)
                callback(img, None)
            except Exception as e:
                callback(None, str(e))

        threading.Thread(target=_worker, daemon=True).start()


# ═══════════════════════════════════════════════════════════════════════════════
#  FLAME WIDGET
# ═══════════════════════════════════════════════════════════════════════════════
class FlameWidget(tk.Canvas):
    LEVELS = {
        0:  {"color": "#484F58",  "size": 0.3, "label": ""},
        3:  {"color": "#FFB830",  "size": 0.5, "label": "x2"},
        5:  {"color": "#FF6B35",  "size": 0.75, "label": "x3"},
        10: {"color": "#FF3860",  "size": 1.0, "label": "x5"},
    }

    def __init__(self, parent, **kw):
        super().__init__(parent, width=60, height=72,
                         bg=T["bg_card"], highlightthickness=0, **kw)
        self._streak = 0
        self._phase = 0.0
        self._animate()

    def set_streak(self, s):
        self._streak = s

    def _level(self):
        lvl = 0
        for t in sorted(self.LEVELS):
            if self._streak >= t:
                lvl = t
        return self.LEVELS[lvl]

    def _draw(self):
        self.delete("all")
        lv = self._level()
        color = lv["color"]
        size = lv["size"]
        phase = self._phase

        if size < 0.35:
            self.create_text(30, 36, text="🔥",
                             font=("Arial", 20),
                             fill=T["text_dark"], anchor="center")
            return

        cx, base = 30, 66
        h = int(50 * size)
        wobble = int(math.sin(phase * 2) * 4 * size)

        self.create_oval(cx - int(14*size) + wobble, base - h,
                         cx + int(14*size) + wobble, base,
                         fill=color, outline="")
        inner = "#FFFFFF" if size >= 1.0 else T["amber"]
        self.create_oval(cx - int(7*size), base - int(h * 0.6),
                         cx + int(7*size), base,
                         fill=inner, outline="")
        label = lv["label"]
        if label:
            self.create_text(30, base - h - 10, text=label,
                             font=("Helvetica", 9, "bold"),
                             fill=color, anchor="center")

    def _animate(self):
        self._phase += 0.12
        self._draw()
        self.after(80, self._animate)


# ═══════════════════════════════════════════════════════════════════════════════
#  COUNTDOWN TIMER
# ═══════════════════════════════════════════════════════════════════════════════
class CountdownTimer(tk.Canvas):
    TOTAL = 15

    def __init__(self, parent, timeout_cb, **kw):
        super().__init__(parent, width=70, height=70,
                         bg=T["bg_card"], highlightthickness=0, **kw)
        self._timeout_cb = timeout_cb
        self._remaining = self.TOTAL
        self._job = None
        self._active = False
        self._draw()

    def start(self):
        self._remaining = self.TOTAL
        self._active = True
        self._tick()

    def stop(self):
        self._active = False
        if self._job:
            try:
                self.after_cancel(self._job)
            except Exception:
                pass
            self._job = None

    def _draw(self):
        self.delete("all")
        r = self._remaining / self.TOTAL
        self.create_oval(5, 5, 65, 65,
                         fill=T["bg_panel"], outline=T["text_dark"], width=2)
        extent = r * 360
        color = T["mint"] if r > 0.4 else (
            T["amber"] if r > 0.2 else T["coral"])
        if extent > 0:
            self.create_arc(5, 5, 65, 65, start=90, extent=-extent,
                            fill=color, outline="", style="pieslice")
        self.create_text(35, 35, text=str(self._remaining),
                         font=("Helvetica", 18, "bold"),
                         fill=T["text_white"], anchor="center")

    def _tick(self):
        if not self._active:
            return
        self._draw()
        if self._remaining <= 0:
            self._active = False
            self._timeout_cb()
            return
        self._remaining -= 1
        self._job = self.after(1000, self._tick)


# ═══════════════════════════════════════════════════════════════════════════════
#  STICKER ALBUM
# ═══════════════════════════════════════════════════════════════════════════════
class StickerAlbum(tk.Toplevel):
    def __init__(self, parent, unlocked):
        super().__init__(parent)
        self.title("My Sticker Album")
        self.configure(bg=T["bg_deep"])
        self.geometry("760x520")
        self.transient(parent)
        self.grab_set()
        self._photos = []

        tk.Label(self, text="📸  My Sticker Album",
                 font=FONT_HEADER, bg=T["bg_deep"],
                 fg=T["amber"]).pack(pady=(18, 2))
        tk.Label(self, text="Words you've guessed correctly appear here!",
                 font=FONT_SMALL, bg=T["bg_deep"],
                 fg=T["text_mid"]).pack(pady=(0, 12))

        outer = tk.Frame(self, bg=T["bg_deep"])
        outer.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        sb = tk.Scrollbar(outer, orient="vertical")
        sb.pack(side="right", fill="y")

        cv = tk.Canvas(outer, bg=T["bg_deep"],
                       highlightthickness=0,
                       yscrollcommand=sb.set)
        cv.pack(side="left", fill="both", expand=True)
        sb.config(command=cv.yview)

        inner = tk.Frame(cv, bg=T["bg_deep"])
        cv.create_window((0, 0), window=inner, anchor="nw")

        if not unlocked:
            tk.Label(inner, text="No stickers yet!\nAnswer questions correctly to earn them. 🌟",
                     font=FONT_BODY, bg=T["bg_deep"],
                     fg=T["text_mid"], justify="center").pack(pady=60, padx=80)
        else:
            cols = 4
            items = list(unlocked.items())
            for idx, (word, raw_bytes) in enumerate(items):
                r = idx // cols
                c = idx % cols
                card = tk.Frame(inner, bg=T["bg_card"], padx=8, pady=8)
                card.grid(row=r, column=c, padx=8, pady=8)
                if raw_bytes and PIL_AVAILABLE:
                    try:
                        img = Image.open(io.BytesIO(raw_bytes)).resize(
                            (130, 100), Image.LANCZOS)
                        ph = ImageTk.PhotoImage(img)
                        self._photos.append(ph)
                        tk.Label(card, image=ph, bg=T["bg_card"]).pack()
                    except Exception:
                        tk.Label(card, text="🖼️", font=("Arial", 32),
                                 bg=T["bg_card"], fg=T["text_mid"]).pack()
                else:
                    tk.Label(card, text="🖼️", font=("Arial", 32),
                             bg=T["bg_card"], fg=T["text_mid"]).pack()
                tk.Label(card, text=word,
                         font=FONT_BODY_B, bg=T["bg_card"],
                         fg=T["mint"]).pack()

        inner.update_idletasks()
        cv.configure(scrollregion=cv.bbox("all"))

        tk.Button(self, text="  Close  ", font=FONT_SMALL,
                  bg=T["coral"], fg=T["text_white"],
                  activebackground=T["flame_high"],
                  relief="flat", bd=0, padx=14, pady=6,
                  command=self.destroy,
                  cursor="hand2").pack(pady=(0, 14))


# ═══════════════════════════════════════════════════════════════════════════════
#  MAIN GAME
# ═══════════════════════════════════════════════════════════════════════════════
class ABCWonderlandDeluxe:
    TOTAL_QUESTIONS = 10

    MODES = {
        "Easy":   {"hint_key": "hint_easy",   "scramble": False, "timer": False, "label": "Spelling Bee"},
        "Medium": {"hint_key": "hint_medium",  "scramble": True,  "timer": False, "label": "Word Detective"},
        "Hard":   {"hint_key": "hint_hard",    "scramble": False, "timer": True,  "label": "Time Attack"},
    }

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ABC Wonderland Deluxe — Remastered")
        self.root.configure(bg=T["bg_deep"])
        self.root.resizable(True, True)

        self.mode = "Easy"
        self.score = 0
        self.streak = 0
        self.q_answered = 0
        self.correct = 0
        self.unlocked = {}
        self._raw_cache = {}
        self._current_photo = None
        self._current_word = None
        self._used_words = []
        self._feedback_job = None
        self._float_active = False
        self._float_img_id = None
        self.timer_widget = None

        self._build_menu_screen()
        self._center_window(900, 720)

    # ══════════════════════════════════════════════════════════════════════════
    #  MENU SCREEN
    # ════
    # ══════════════════════════════════════════════════════════════════════

    def _build_menu_screen(self):
        self._clear_root()
        self.root.geometry("900x720")

        bg_canvas = tk.Canvas(self.root, bg=T["bg_deep"], highlightthickness=0)
        bg_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)
        self._draw_stars(bg_canvas, 900, 720)

        frame = tk.Frame(self.root, bg=T["bg_deep"])
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="ABC WONDERLAND DELUXE",
                 font=("Helvetica", 30, "bold"),
                 bg=T["bg_deep"], fg=T["mint"]).pack(pady=(0, 2))
        tk.Label(frame, text="REMASTERED  EDITION",
                 font=("Helvetica", 12, "bold"),
                 bg=T["bg_deep"], fg=T["lavender"]).pack()
        tk.Label(frame, text="The Ultimate Vocabulary Adventure",
                 font=FONT_BODY, bg=T["bg_deep"],
                 fg=T["text_mid"]).pack(pady=(4, 28))

        # mode selector card
        mode_card = tk.Frame(frame, bg=T["bg_card"], padx=28, pady=20)
        mode_card.pack(pady=6)

        tk.Label(mode_card, text="SELECT  GAME  MODE",
                 font=("Helvetica", 10, "bold"),
                 bg=T["bg_card"], fg=T["text_mid"]).pack(pady=(0, 10))

        self._mode_var = tk.StringVar(value="Easy")

        mode_icons = {"Easy": "🐣", "Medium": "🔍", "Hard": "⚡"}
        for mode_name in ("Easy", "Medium", "Hard"):
            rb = tk.Radiobutton(
                mode_card,
                text=f"{mode_icons[mode_name]}   {self.MODES[mode_name]['label']}",
                variable=self._mode_var, value=mode_name,
                font=FONT_BODY_B,
                bg=T["bg_card"], fg=T["text_white"],
                selectcolor=T["bg_panel"],
                activebackground=T["bg_card"],
                activeforeground=T["mint"],
                cursor="hand2",
                anchor="w",
            )
            rb.pack(fill="x", pady=4)

        descs = {
            "Easy":   "See the picture + full hint + letter-count slots",
            "Medium": "Riddle hint + letters scrambled for you to sort out",
            "Hard":   "Zoomed/blurred image + cryptic hint + 15-second timer",
        }
        desc_var = tk.StringVar(value=descs["Easy"])
        desc_lbl = tk.Label(mode_card, textvariable=desc_var,
                            font=FONT_SMALL, bg=T["bg_card"],
                            fg=T["sky"], wraplength=340, justify="center")
        desc_lbl.pack(pady=(10, 0))

        def _upd(*_):
            desc_var.set(descs[self._mode_var.get()])
        self._mode_var.trace_add("write", _upd)

        # buttons
        btn_row = tk.Frame(frame, bg=T["bg_deep"])
        btn_row.pack(pady=24)

        self._make_button(btn_row, "   Play Game   ", T["mint"], T["bg_deep"],
                          self._start_game).pack(side="left", padx=10)
        self._make_button(btn_row, "   Sticker Album   ", T["lavender"], T["bg_deep"],
                          self._open_sticker_album).pack(side="left", padx=10)

        tk.Label(frame,
                 text="Albukhary International University  ·  CCC1243 Artificial Intelligence",
                 font=("Helvetica", 8), bg=T["bg_deep"],
                 fg=T["text_dark"]).pack(pady=(18, 0))

    # ══════════════════════════════════════════════════════════════════════════
    #  GAME SCREEN
    # ══════════════════════════════════════════════════════════════════════════
    def _start_game(self):
        self.mode = self._mode_var.get()
        self.score = 0
        self.streak = 0
        self.q_answered = 0
        self.correct = 0
        self._used_words = []
        self._build_game_screen()

    def _build_game_screen(self):
        self._clear_root()
        self.root.geometry("960x700")

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(2, weight=1)

        # ── TOP BAR ────────────────────────────────────────────────────────
        topbar = tk.Frame(self.root, bg=T["bg_panel"], pady=8)
        topbar.grid(row=0, column=0, sticky="ew")
        topbar.columnconfigure(1, weight=1)

        self._make_button(topbar, "← Menu", T["bg_input"], T["text_mid"],
                          self._confirm_back, font=FONT_SMALL,
                          padx=12, pady=5).grid(row=0, column=0, padx=12, sticky="w")

        mode_cfg = self.MODES[self.mode]
        tk.Label(topbar,
                 text=f"{mode_cfg['label']} Mode",
                 font=FONT_BODY_B, bg=T["bg_panel"],
                 fg=T["lavender"]).grid(row=0, column=1)

        self._make_button(topbar, "Sticker Album", T["bg_input"], T["text_mid"],
                          self._open_sticker_album, font=FONT_SMALL,
                          padx=12, pady=5).grid(row=0, column=2, padx=12, sticky="e")

        # ── STATS ROW ──────────────────────────────────────────────────────
        stats = tk.Frame(self.root, bg=T["bg_card"], pady=6)
        stats.grid(row=1, column=0, sticky="ew", padx=18, pady=(10, 0))
        for col in range(5):
            stats.columnconfigure(col, weight=1)

        self._score_var = tk.StringVar(value="0")
        self._streak_var = tk.StringVar(value="0")
        self._prog_var = tk.StringVar(value=f"0 / {self.TOTAL_QUESTIONS}")

        self._stat_cell(stats, "SCORE",    self._score_var,  T["amber"],   0)
        self._stat_cell(stats, "STREAK",   self._streak_var, T["coral"],   1)

        self.flame = FlameWidget(stats)
        self.flame.grid(row=0, column=2, rowspan=2, padx=6, pady=4)

        self._stat_cell(stats, "PROGRESS", self._prog_var,   T["sky"],     3)
        self._stat_cell(stats, "MODE",
                        tk.StringVar(value=self.mode),        T["lavender"], 4)

        # ── MAIN PLAY AREA ──────────────────────────────────────────────────
        play = tk.Frame(self.root, bg=T["bg_deep"])
        play.grid(row=2, column=0, sticky="nsew", padx=18, pady=10)
        play.columnconfigure(0, weight=2)
        play.columnconfigure(1, weight=3)
        play.rowconfigure(0, weight=1)

        # left — image panel
        img_panel = tk.Frame(play, bg=T["bg_card"], padx=6, pady=6)
        img_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        self.img_canvas = tk.Canvas(img_panel, width=340, height=280,
                                    bg=T["bg_card"], highlightthickness=0)
        self.img_canvas.pack(expand=True, fill="both")

        if self.mode == "Hard":
            timer_row = tk.Frame(img_panel, bg=T["bg_card"])
            timer_row.pack(pady=(6, 0))
            tk.Label(timer_row, text="Time Remaining:",
                     font=FONT_SMALL, bg=T["bg_card"],
                     fg=T["text_mid"]).pack(side="left", padx=(0, 8))
            self.timer_widget = CountdownTimer(timer_row, self._on_timeout)
            self.timer_widget.pack(side="left")
        else:
            self.timer_widget = None

        # right — input panel
        inp = tk.Frame(play, bg=T["bg_card"], padx=20, pady=16)
        inp.grid(row=0, column=1, sticky="nsew")
        inp.columnconfigure(0, weight=1)

        tk.Label(inp, text="HINT",
                 font=("Helvetica", 9, "bold"),
                 bg=T["bg_card"], fg=T["text_mid"],
                 anchor="w").grid(row=0, column=0, sticky="w")

        self.hint_lbl = tk.Label(inp, text="",
                                 font=FONT_BODY, bg=T["bg_card"],
                                 fg=T["text_white"],
                                 wraplength=320, justify="left", anchor="w")
        self.hint_lbl.grid(row=1, column=0, sticky="w", pady=(2, 10))

        self.scramble_lbl = tk.Label(inp, text="",
                                     font=FONT_MONO,
                                     bg=T["bg_card"], fg=T["amber"],
                                     anchor="w")
        self.scramble_lbl.grid(row=2, column=0, sticky="w", pady=(0, 6))

        self.slots_canvas = tk.Canvas(inp, height=44,
                                      bg=T["bg_card"], highlightthickness=0)
        self.slots_canvas.grid(row=3, column=0, sticky="ew", pady=(0, 10))

        tk.Label(inp, text="YOUR ANSWER",
                 font=("Helvetica", 9, "bold"),
                 bg=T["bg_card"], fg=T["text_mid"],
                 anchor="w").grid(row=4, column=0, sticky="w")

        self.entry_var = tk.StringVar()
        self.entry = tk.Entry(inp, textvariable=self.entry_var,
                              font=("Helvetica", 22, "bold"),
                              bg=T["bg_input"], fg=T["mint"],
                              insertbackground=T["mint"],
                              relief="flat", justify="center",
                              bd=0)
        self.entry.grid(row=5, column=0, sticky="ew", ipady=10, pady=(4, 14))
        self.entry.bind("<Return>", lambda e: self._submit_answer())
        self.entry.focus()

        self._make_button(inp, "   Submit Answer   ", T["mint"], T["bg_deep"],
                          self._submit_answer,
                          font=FONT_BODY_B,
                          padx=0, pady=10).grid(row=6, column=0,
                                                sticky="ew", pady=(0, 8))

        self.feedback_var = tk.StringVar()
        self.feedback_lbl = tk.Label(inp, textvariable=self.feedback_var,
                                     font=FONT_BODY_B, bg=T["bg_card"],
                                     fg=T["mint"], wraplength=320,
                                     justify="center")
        self.feedback_lbl.grid(row=7, column=0, pady=(4, 0))

        # ── BOTTOM BAR ─────────────────────────────────────────────────────
        bot = tk.Frame(self.root, bg=T["bg_panel"], pady=8)
        bot.grid(row=3, column=0, sticky="ew")
        bot.columnconfigure(0, weight=1)

        self._make_button(bot, "Skip Word", T["bg_input"], T["text_mid"],
                          self._skip_word, font=FONT_SMALL,
                          padx=14, pady=5).grid(row=0, column=1, padx=8)
        self._make_button(bot, "End Game", T["coral"], T["text_white"],
                          self._end_game_early, font=FONT_SMALL,
                          padx=14, pady=5).grid(row=0, column=2, padx=8)

        # kick off
        self._float_phase = 0.0
        self._float_img_id = None
        self._float_cx = 170
        self._float_cy = 140
        self._next_question()

    # ══════════════════════════════════════════════════════════════════════════
    #  QUESTION LOGIC
    # ══════════════════════════════════════════════════════════════════════════
    def _next_question(self):
        if self.q_answered >= self.TOTAL_QUESTIONS:
            self._show_results()
            return

        remaining = [w for w in WORDS if w["word"] not in self._used_words]
        if not remaining:
            self._used_words = []
            remaining = WORDS[:]

        self._current_word = random.choice(remaining)
        self._used_words.append(self._current_word["word"])

        self.entry_var.set("")
        self.feedback_var.set("")
        self.entry.focus()

        hint_key = self.MODES[self.mode]["hint_key"]
        self.hint_lbl.config(text=self._current_word[hint_key])

        if self.mode == "Medium":
            scrambled = self._scramble(self._current_word["word"])
            self.scramble_lbl.config(text=f"Scrambled:   {scrambled}")
            self.slots_canvas.config(width=1, height=1)
        elif self.mode == "Easy":
            self.scramble_lbl.config(text="")
            self._draw_slots(self._current_word["word"])
        else:
            self.scramble_lbl.config(text="")
            self.slots_canvas.config(width=1, height=1)

        if self.timer_widget:
            self.timer_widget.start()

        self._show_placeholder("Loading network resource...")
        ImageEngine.fetch(self._current_word, self._on_image_ready,
                          mode=self.mode.lower())
        # TODO: Play sound effect — question_start.wav

    def _on_image_ready(self, pil_img, error):
        def _apply():
            if pil_img is None:
                emoji = self._current_word["emoji"] if self._current_word else "?"
                self._show_placeholder(f"{emoji}\n(Offline Fallback Active)")
            else:
                word = self._current_word["word"] if self._current_word else ""
                if word and word not in self._raw_cache:
                    try:
                        buf = io.BytesIO()
                        pil_img.save(buf, format="PNG")
                        self._raw_cache[word] = buf.getvalue()
                    except Exception:
                        pass

                ph = ImageTk.PhotoImage(pil_img)
                self._current_photo = ph
                self._draw_image_on_canvas(ph)
                self._start_float_animation()
        self.root.after(0, _apply)

    def _draw_image_on_canvas(self, ph):
        self.img_canvas.delete("all")
        self.img_canvas.update_idletasks()
        cw = self.img_canvas.winfo_width()
        ch = self.img_canvas.winfo_height()
        cx = cw // 2 if cw > 10 else 170
        cy = ch // 2 if ch > 10 else 140
        self._float_cx = cx
        self._float_cy = cy
        self._float_img_id = self.img_canvas.create_image(
            cx, cy, anchor="center", image=ph)

    def _show_placeholder(self, text):
        self.img_canvas.delete("all")
        self._stop_float_animation()
        self.img_canvas.update_idletasks()
        w = self.img_canvas.winfo_width() or 340
        h = self.img_canvas.winfo_height() or 280

        # Background geometric panel card
        self.img_canvas.create_rectangle(
            10, 10, w - 10, h - 10,
            fill=T["bg_panel"], outline=T["text_dark"], width=2)

        # Draw elegant stylized vector art based on the word if image stream dropped out
        emoji_map = self._current_word["emoji"] if self._current_word else "🌟"
        self.img_canvas.create_text(
            w // 2, h // 2 - 30, text=emoji_map,
            font=("Arial", 64), justify="center"
        )
        self.img_canvas.create_text(
            w // 2, h // 2 + 40, text=text,
            font=FONT_SMALL, fill=T["text_mid"],
            justify="center", width=260)

    # ── SAFE FLOATING ANIMATION ───────────────────────────────────────────
    def _start_float_animation(self):
        self._float_active = True
        self._float_phase = 0.0
        self._animate_float()

    def _stop_float_animation(self):
        self._float_active = False

    def _animate_float(self):
        if not self._float_active or not self._float_img_id:
            return
        self._float_phase += 0.05
        dy = int(math.sin(self._float_phase) * 6)
        dx = int(math.cos(self._float_phase * 0.5) * 3)

        self.img_canvas.coords(
            self._float_img_id, self._float_cx + dx, self._float_cy + dy)
        self.root.after(50, self._animate_float)

    # ── GAMEPLAY OPERATIONS ───────────────────────────────────────────────
    def _submit_answer(self):
        if not self._current_word:
            return

        user_ans = self.entry_var.get().strip().upper()
        correct_ans = self._current_word["word"].upper()

        if not user_ans:
            return

        if self.timer_widget:
            self.timer_widget.stop()

        self.q_answered += 1

        if user_ans == correct_ans:
            self.correct += 1
            self.streak += 1

            points = 10
            if self.streak >= 10:
                points *= 5
            elif self.streak >= 5:
                points *= 3
            elif self.streak >= 3:
                points *= 2

            self.score += points

            word_name = self._current_word["word"]
            if word_name in self._raw_cache:
                self.unlocked[word_name] = self._raw_cache[word_name]
            else:
                self.unlocked[word_name] = None

            self.feedback_var.set(f"🎉 Correct! +{points} Points!")
            self.feedback_lbl.config(fg=T["mint"])
            # TODO: Play sound effect — correct_answer.wav
        else:
            self.streak = 0
            self.feedback_var.set(f"❌ Incorrect! It was: {correct_ans}")
            self.feedback_lbl.config(fg=T["coral"])
            # TODO: Play sound effect — wrong_answer.wav

        self._update_stats_display()

        self.entry.config(state="disabled")
        if self._feedback_job:
            self.root.after_cancel(self._feedback_job)

        self._feedback_job = self.root.after(2000, self._clean_and_advance)

    def _on_timeout(self):
        if not self._current_word:
            return
        self.q_answered += 1
        self.streak = 0
        correct_ans = self._current_word["word"].upper()

        self.feedback_var.set(f"⏰ Time Out! It was: {correct_ans}")
        self.feedback_lbl.config(fg=T["amber"])
        # TODO: Play sound effect — timeout.wav

        self._update_stats_display()
        self.entry.config(state="disabled")
        self._feedback_job = self.root.after(2200, self._clean_and_advance)

    def _clean_and_advance(self):
        self.entry.config(state="normal")
        self._next_question()

    def _skip_word(self):
        if self.timer_widget:
            self.timer_widget.stop()
        self.streak = 0
        self.q_answered += 1
        self._update_stats_display()
        self._next_question()

    def _update_stats_display(self):
        self._score_var.set(str(self.score))
        self._streak_var.set(str(self.streak))
        self._prog_var.set(f"{self.q_answered} / {self.TOTAL_QUESTIONS}")
        self.flame.set_streak(self.streak)

    # ── SCREEN DECORATIONS & UTILITIES ───────────────────────────────────
    def _draw_slots(self, word):
        self.slots_canvas.delete("all")
        状况 = len(word)
        slot_w, slot_h = 32, 36
        gap = 6
        total_w = (状况 * slot_w) + ((状况 - 1) * gap)

        self.slots_canvas.config(width=total_w, height=slot_h + 4)

        for i in range(状况):
            x1 = i * (slot_w + gap)
            y1 = 2
            x2 = x1 + slot_w
            y2 = y1 + slot_h
            self.slots_canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=T["bg_panel"], outline=T["text_mid"], width=1.5
            )

    def _scramble(self, word):
        letters = list(word)
        attempts = 0
        while attempts < 10:
            random.shuffle(letters)
            scrambled = "".join(letters)
            if scrambled != word:
                return "  ".join(letters)
            attempts += 1
        return "  ".join(letters)

    def _draw_stars(self, canvas, w, h):
        for _ in range(45):
            x = random.randint(0, w)
            y = random.randint(0, h)
            size = random.choice([1, 2])
            alpha_color = random.choice(
                [T["text_dark"], T["text_mid"], T["lavender"]])
            canvas.create_oval(x, y, x + size, y + size,
                               fill=alpha_color, outline="")

    def _stat_cell(self, parent, title, text_var, accent, col):
        frame = tk.Frame(parent, bg=T["bg_card"])
        frame.grid(row=0, column=col, sticky="nsew", pady=4)
        tk.Label(frame, text=title, font=("Helvetica", 9, "bold"),
                 bg=T["bg_card"], fg=T["text_mid"]).pack()
        tk.Label(frame, textvariable=text_var, font=("Helvetica", 16, "bold"),
                 bg=T["bg_card"], fg=accent).pack()

    def _make_button(self, parent, text, bg, fg, command, font=FONT_BODY_B, padx=20, pady=8):
        return tk.Button(
            parent, text=text, font=font, bg=bg, fg=fg,
            activebackground=T["mint"] if bg != T["mint"] else T["mint_dim"],
            activeforeground=T["bg_deep"], relief="flat", bd=0,
            padx=padx, pady=pady, cursor="hand2", command=command
        )

    def _clear_root(self):
        if self.timer_widget:
            self.timer_widget.stop()
        self._stop_float_animation()
        for w in self.root.winfo_children():
            w.destroy()

    def _center_window(self, width, height):
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - width) // 2
        y = (sh - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def _open_sticker_album(self):
        StickerAlbum(self.root, self.unlocked)

    def _confirm_back(self):
        if messagebox.askyesno("Exit Game", "Are you sure you want to go back to the main menu? Progress will be lost."):
            self._build_menu_screen()

    def _end_game_early(self):
        if messagebox.askyesno("End Run", "Do you want to end this game run early and view scores?"):
            self._show_results()

    # ── ENDGAME METRICS SCREEN ───────────────────────────────────────────
    def _show_results(self):
        self._clear_root()
        self.root.geometry("800x580")

        frame = tk.Frame(self.root, bg=T["bg_deep"])
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="🏁  ADVENTURE COMPLETE  🏁", font=FONT_TITLE,
                 bg=T["bg_deep"], fg=T["amber"]).pack(pady=10)

        card = tk.Frame(frame, bg=T["bg_card"], padx=40, pady=30)
        card.pack(pady=15)

        tk.Label(card, text=f"Final Score: {self.score}", font=("Helvetica", 24, "bold"),
                 bg=T["bg_card"], fg=T["mint"]).pack(pady=6)
        tk.Label(card, text=f"Accuracy: {self.correct} / {self.q_answered} Correct", font=FONT_BODY,
                 bg=T["bg_card"], fg=T["text_white"]).pack(pady=4)

        stickers_count = len(
            [k for k, v in self.unlocked.items() if v is not None])
        tk.Label(card, text=f"Stickers Unlocked This Run: 📸 {stickers_count}", font=FONT_BODY,
                 bg=T["bg_card"], fg=T["lavender"]).pack(pady=4)

        btn_row = tk.Frame(frame, bg=T["bg_deep"])
        btn_row.pack(pady=20)

        self._make_button(btn_row, " Main Menu ", T["sky"], T["text_white"], self._build_menu_screen).pack(
            side="left", padx=10)
        self._make_button(btn_row, " View Album ", T["lavender"], T["bg_deep"], self._open_sticker_album).pack(
            side="left", padx=10)


# ═══════════════════════════════════════════════════════════════════════════════
#  APPLICATION ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = ABCWonderlandDeluxe()
    app.root.mainloop()
