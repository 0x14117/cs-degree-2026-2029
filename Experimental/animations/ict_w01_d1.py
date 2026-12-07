"""
Manim animations for ICT Week 1, Day 1 (What Is a Computer?).

Render one scene (720p, 30 fps):
    manim -qm --fps 30 -r 1280,720 animations/ict_w01_d1.py BagOfStones

make_lecture.py renders these for you when a slide says:  anim: BagOfStones
Every scene ends on a still frame; the script holds that frame until the voice ends.
"""
from manim import (
    Scene, VGroup, Text, RoundedRectangle, Rectangle, Circle, Ellipse, Dot, Arrow, Line,
    Polygon, FadeIn, FadeOut, Write, GrowArrow, Create, Transform,
    ReplacementTransform, LaggedStart, Indicate, Flash, MoveAlongPath, ArcBetweenPoints,
    UP, DOWN, LEFT, RIGHT, ORIGIN, PI, config, rate_functions, ValueTracker,
    always_redraw, Circumscribe, SurroundingRectangle,
)
import numpy as np

# Theme colours (same as theme/buner.css)
CREAM = "#fbf7ef"
NIGHT = "#20232b"
GREEN = "#2f6f4f"
RUST = "#b4532a"
BLUE = "#3b6fb6"
GOLD = "#e0a43a"
INK = "#1f2a37"
PURPLE = "#6b5b95"
GREY = "#9aa3ad"
FONT = "Liberation Sans"

config.background_color = CREAM


def label(text, size=36, color=INK, weight="NORMAL"):
    return Text(text, font=FONT, font_size=size, color=color, weight=weight)


def stone(color="#8d8478"):
    s = Ellipse(width=0.32, height=0.22, color=color, fill_color=color, fill_opacity=1, stroke_width=1)
    s.set_stroke("#5f574d", 1.5)
    return s


def sheep():
    body = VGroup(*[Circle(radius=0.17, fill_color=WHITE_WOOL, fill_opacity=1, stroke_color="#c9c2b4", stroke_width=1.5)
                    .shift(np.array([dx, dy, 0])) for dx, dy in
                    [(-0.18, 0), (0, 0.06), (0.18, 0), (-0.08, -0.08), (0.1, -0.08)]])
    head = Ellipse(width=0.2, height=0.26, fill_color="#2b2b2b", fill_opacity=1, stroke_width=0).next_to(body, RIGHT, buff=-0.05)
    legs = VGroup(*[Line([x, -0.15, 0], [x, -0.38, 0], color="#2b2b2b", stroke_width=4) for x in (-0.18, -0.05, 0.08, 0.2)])
    return VGroup(legs, body, head)


WHITE_WOOL = "#ffffff"


def bag():
    sack = Polygon([-0.9, 0.7, 0], [0.9, 0.7, 0], [1.25, -0.6, 0], [1.0, -0.95, 0], [-1.0, -0.95, 0], [-1.25, -0.6, 0],
                   fill_color="#a67c52", fill_opacity=1, stroke_color="#6e4f31", stroke_width=4)
    tie = Rectangle(width=1.9, height=0.18, fill_color="#6e4f31", fill_opacity=1, stroke_width=0).move_to([0, 0.72, 0])
    stitches = VGroup(*[Line([x, -0.8, 0], [x + 0.12, -0.8, 0], color="#6e4f31", stroke_width=3) for x in np.arange(-0.8, 0.8, 0.25)])
    string = VGroup(Line([0.6, 0.75, 0], [0.9, 1.15, 0], color="#6e4f31", stroke_width=4),
                    Line([0.6, 0.75, 0], [1.05, 0.95, 0], color="#6e4f31", stroke_width=4))
    return VGroup(sack, tie, stitches, string)


class Intro(Scene):
    """Title card: stones fall into Baba's bag, then the lesson title appears."""

    def construct(self):
        self.camera.background_color = GREEN
        b = bag().scale(1.2).shift(LEFT * 4.6 + DOWN * 0.3)
        self.play(FadeIn(b, shift=UP * 0.3), run_time=0.6)
        stones = [stone("#d9cfbf").move_to(b.get_top() + UP * 2.6 + RIGHT * (i - 1) * 0.3) for i in range(3)]
        for s in stones:
            self.add(s)
            self.play(s.animate.move_to(b.get_center() + UP * 0.2), rate_func=rate_functions.ease_in_quad, run_time=0.35)
            self.play(Indicate(b, color=GOLD, scale_factor=1.06), FadeOut(s), run_time=0.25)
        t1 = Text("What Is a Computer?", font=FONT, font_size=64, color="#fdf6e3", weight="BOLD").shift(RIGHT * 1.9 + UP * 0.5)
        t2 = Text("ICT  ·  Week 1  ·  Day 1", font=FONT, font_size=36, color="#f5c46b").next_to(t1, DOWN, buff=0.4)
        t3 = Text("Chapter 1: Zarak and the bag of stones", font=FONT, font_size=28, color="#e8efe9").next_to(t2, DOWN, buff=0.35)
        self.play(Write(t1), run_time=1.2)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(t3, shift=UP * 0.2), run_time=0.8)
        self.wait(0.5)


class BagOfStones(Scene):
    """Morning: each sheep out = one stone in. Evening: each sheep back = one stone out. One stone left."""

    def construct(self):
        title = label("Baba's bag of stones", 40, GREEN, "BOLD").to_edge(UP, buff=0.4)
        b = bag().move_to(ORIGIN + DOWN * 0.6)
        gate = Line([-1.8, -1.6, 0], [-1.8, 0.4, 0], color="#6e4f31", stroke_width=10)
        hills = label("the hills", 30, GREY).move_to(LEFT * 5.4 + UP * 2.4)
        home = label("home", 30, GREY).move_to(RIGHT * 5.4 + UP * 2.4)
        self.play(FadeIn(title), FadeIn(b), run_time=0.8)
        self.play(FadeIn(hills), FadeIn(home), run_time=0.4)

        morning = label("Morning: a sheep goes out  →  one stone IN", 32, BLUE, "BOLD").to_edge(DOWN, buff=0.5)
        self.play(FadeIn(morning), run_time=0.5)
        inside = VGroup()
        flock = [sheep().scale(1.6).move_to(RIGHT * 5.4 + DOWN * 0.2) for i in range(4)]
        for i, sh in enumerate(flock):
            self.add(sh)
            st = stone().move_to(b.get_top() + UP * 1.2)
            self.play(sh.animate.move_to(LEFT * 5.4 + UP * (1.5 - i * 0.85)),
                      FadeIn(st), run_time=0.6)
            spot = b.get_center() + np.array([-0.45 + i * 0.3, -0.35 + (i % 2) * 0.18, 0])
            self.play(st.animate.move_to(spot), run_time=0.3)
            inside.add(st)
        count = label("4 stones = 4 sheep out", 34, RUST, "BOLD").next_to(b, UP, buff=0.9)
        self.play(FadeIn(count), run_time=0.5)
        self.wait(0.6)

        evening = label("Evening: a sheep comes back  →  one stone OUT", 32, GREEN, "BOLD").to_edge(DOWN, buff=0.5)
        self.play(ReplacementTransform(morning, evening), FadeOut(count), run_time=0.6)
        for i in range(3):
            sh = flock[i]
            st = inside[i]
            self.play(sh.animate.move_to(RIGHT * 5.4 + UP * (1.5 - i * 0.85)), st.animate.shift(UP * 1.6 + RIGHT * 0.6), run_time=0.6)
            self.play(FadeOut(st), run_time=0.2)

        q = Circle(radius=0.45, color=RUST, stroke_width=6).move_to(inside[3])
        self.play(Create(q), run_time=0.5)
        lost = label("One stone is left  →  ONE SHEEP IS LOST!", 40, RUST, "BOLD").to_edge(DOWN, buff=0.5)
        self.play(FadeOut(evening), run_time=0.3)
        self.play(Write(lost), Indicate(flock[3], color=RUST), run_time=1.0)
        self.play(Flash(flock[3], color=RUST, line_length=0.3), run_time=0.6)
        self.wait(0.5)


def box(text, sub, color, w=3.0, h=1.5):
    r = RoundedRectangle(corner_radius=0.25, width=w, height=h, fill_color=color, fill_opacity=1, stroke_width=0)
    t = Text(text, font=FONT, font_size=34, color="#ffffff", weight="BOLD").move_to(r.get_center() + UP * 0.22)
    s = Text(sub, font=FONT, font_size=22, color="#ffffff").move_to(r.get_center() + DOWN * 0.32)
    return VGroup(r, t, s)


class IPO(Scene):
    """Input -> Process -> Output -> Storage, with the calculator: 7 + 5 = 12."""

    def construct(self):
        title = label("Input  →  Process  →  Output", 44, GREEN, "BOLD").to_edge(UP, buff=0.4)
        i = box("INPUT", "data goes in", BLUE).shift(LEFT * 4.2 + UP * 0.9)
        p = box("PROCESS", "computer works", RUST).shift(UP * 0.9)
        o = box("OUTPUT", "result comes out", GREEN).shift(RIGHT * 4.2 + UP * 0.9)
        s = box("STORAGE", "saved for later", PURPLE).shift(DOWN * 1.35)
        a1 = Arrow(i.get_right(), p.get_left(), color=GREY, stroke_width=8, buff=0.15)
        a2 = Arrow(p.get_right(), o.get_left(), color=GREY, stroke_width=8, buff=0.15)
        a3 = Arrow(p.get_bottom(), s.get_top(), color=GREY, stroke_width=6, buff=0.15)
        self.play(FadeIn(title), run_time=0.5)
        self.play(FadeIn(i, shift=RIGHT * 0.3), run_time=0.6)
        self.play(GrowArrow(a1), FadeIn(p, shift=RIGHT * 0.3), run_time=0.7)
        self.play(GrowArrow(a2), FadeIn(o, shift=RIGHT * 0.3), run_time=0.7)
        self.play(GrowArrow(a3), FadeIn(s, shift=UP * 0.3), run_time=0.7)
        self.wait(0.4)

        # A calculator example travels through the boxes
        tok = Text("7 + 5", font=FONT, font_size=40, color=INK, weight="BOLD").next_to(i, UP, buff=0.35)
        self.play(FadeIn(tok, shift=DOWN * 0.3), run_time=0.5)
        self.play(tok.animate.next_to(p, UP, buff=0.35), run_time=0.8)
        self.play(Circumscribe(p, color=GOLD, fade_out=True), run_time=0.8)
        ans = Text("12", font=FONT, font_size=48, color=GREEN, weight="BOLD").next_to(p, UP, buff=0.35)
        self.play(Transform(tok, ans), run_time=0.5)
        self.play(tok.animate.next_to(o, UP, buff=0.35), run_time=0.8)
        self.play(Indicate(o, color=GOLD), run_time=0.6)
        saved = Text("12", font=FONT, font_size=34, color=PURPLE, weight="BOLD").next_to(s, RIGHT, buff=0.35)
        self.play(FadeIn(saved, shift=LEFT * 0.4), run_time=0.6)
        self.wait(0.5)


class DataToInformation(Scene):
    """Raw numbers go into PROCESS and come out as a useful sentence."""

    def construct(self):
        title = label("Data  →  (process)  →  Information", 44, GREEN, "BOLD").to_edge(UP, buff=0.4)
        self.play(FadeIn(title), run_time=0.5)
        nums = VGroup(*[Text(n, font=FONT, font_size=44, color=BLUE, weight="BOLD") for n in ["45", "78", "62", "90", "55"]])
        nums.arrange(DOWN, buff=0.25).shift(LEFT * 5)
        dlab = label("DATA", 30, BLUE, "BOLD").next_to(nums, UP, buff=0.3)
        self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.3) for n in nums], lag_ratio=0.15), FadeIn(dlab), run_time=1.2)
        p = box("PROCESS", "add, divide, compare", RUST, w=3.4).shift(LEFT * 0.6)
        self.play(FadeIn(p), run_time=0.5)
        self.play(LaggedStart(*[n.animate.move_to(p.get_center()).scale(0.3).set_opacity(0) for n in nums], lag_ratio=0.12),
                  run_time=1.4)
        self.play(Circumscribe(p, color=GOLD, fade_out=True), run_time=0.8)
        info1 = label("Class average: 66", 40, GREEN, "BOLD")
        info2 = label("Top score: 90", 40, GREEN, "BOLD")
        info = VGroup(info1, info2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).shift(RIGHT * 4.2)
        ilab = label("INFORMATION", 30, GREEN, "BOLD").next_to(info, UP, buff=0.35)
        self.play(FadeIn(ilab), Write(info1), run_time=0.9)
        self.play(Write(info2), run_time=0.6)
        self.play(Indicate(info, color=GOLD, scale_factor=1.05), run_time=0.7)
        self.wait(0.5)
