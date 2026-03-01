from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame5bRootsOfUnity(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 5b: Roots of Unity Aside", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        
        # 2. The Core Problem vs. The Solution
        # We want P(0) but we evaluate P(alpha)
        problem = MathTex(r"P(0) = \hat{f}(x_1, \dots, x_n)").scale(0.8).to_edge(LEFT, buff=1).shift(UP*1.5)
        solution = MathTex(r"P(\alpha) = \hat{f}(\alpha \tau_1 + x_1, \dots, \alpha \tau_n + x_n)").scale(0.8).next_to(problem, DOWN, buff=0.4, aligned_edge=LEFT)
        
        self.play(Write(problem))
        self.play(Write(solution))
        self.next_slide()

        # 3. The Roots of Unity Formula
        # Summing over m points to recover the root
        formula = MathTex(
            r"\sum_{j=1}^{m} m^{-1} p(\omega_{m}^{j}\tau_{1}+x_{1},\dots,\omega_{m}^{j}\tau_{n}+x_{n}) = p(x_{1},\dots,x_{n})"
        ).scale(0.7).set_color(YELLOW).shift(DOWN * 0.5)
        
        formula_rect = SurroundingRectangle(formula, color=YELLOW, buff=0.2)
        
        self.play(Write(formula))
        self.play(Create(formula_rect))
        self.next_slide()

        # 4. Parameter Constraints
        # Field size and degree requirements
        constraints = BulletPoints(
            r"$\kappa$ is a field where $|\kappa| - 1 = m > d$.",
            r"Degree $d = 2\lceil \log k \rceil$, so we pick $|\kappa| \approx O(\log k)$.",
            r"The polynomial $p$ must map $\kappa^n \rightarrow \kappa$.",
            font_size=24
        ).to_edge(LEFT, buff=1).shift(DOWN * 2.2)

        self.play(FadeIn(constraints))
        self.next_slide()

        # 5. Why Bitwise?
        # Linking the bitwise polynomials to the field requirement
        bitwise_logic = VGroup(
            Tex(r"Why use $(\hat{f}_u)_i$?", color=ORANGE, font_size=28),
            Tex(r"It outputs a single bit $\{0, 1\} \subset \kappa$.", font_size=24)
        ).arrange(DOWN, buff=0.1).to_edge(RIGHT, buff=1).shift(DOWN * 3.5)

        self.play(FadeIn(bitwise_logic, shift=LEFT))
        self.next_slide()