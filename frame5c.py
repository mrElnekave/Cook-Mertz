from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame5cPracticalApplication(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 5c: How We Can Use It", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.next_slide()

        formula = MathTex(
            r"\sum_{j=1}^{m} m^{-1} p(\omega_{m}^{j}\tau_{1}+x_{1},\dots,\omega_{m}^{j}\tau_{n}+x_{n}) = p(x_{1},\dots,x_{n})"
        ).scale(0.7).set_color(YELLOW).shift(UP * 2.2)

        # self.play(FadeOut(f_desc), f_def.animate.scale(0.7).to_edge(LEFT, buff=0.5).shift(UP*0.5))
        self.play(Write(formula))
        self.next_slide()

        self.play(formula.animate.scale(0.9).to_edge(LEFT, buff=0.5).shift(UP*0.5))


        # 2. Re-defining the Noisy Inputs
        # Ra, Rb as field variables even though y,z are bits
        input_vars = VGroup(
            MathTex(r"R_{a,i}(\alpha) = \alpha \cdot \tau_{1,i} + y_i"),
            MathTex(r"R_{b,i}(\alpha) = \alpha \cdot \tau_{2,i} + z_i")
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.8).to_edge(LEFT, buff=1).shift(UP*1.0)
        
        field_note = Tex(
            r"Note: $y_i, z_i \in \{0, 1\}$, but $R_{a,i}, R_{b,i} \in \kappa$",
            font_size=24, color=YELLOW
        ).next_to(input_vars, DOWN, buff=0.4)

        self.play(Write(input_vars))
        self.play(FadeIn(field_note))
        self.next_slide()

        # 3. The Sampling Strategy
        # alpha_j are the m-th roots of unity
        alpha_def = MathTex(
            r"\alpha_j = \omega_m^j \quad \text{for } j \in \{1, \dots, m\}"
        ).scale(0.8).shift(RIGHT * 2.5 + UP * 1.5)
        
        self.play(Write(alpha_def))
        self.next_slide()

        # 4. The Recovery Step
        # Summing the evaluations to get the clean f(y,z)
        recovery_step = VGroup(
            Tex(r"1. Compute $m^{-1} \cdot \hat{f}(R_a(\alpha_j), R_b(\alpha_j))$ for each $\alpha_j$", font_size=28),
            Tex(r"2. Sum evaluations to cancel catalytic noise $\tau$", font_size=28),
            MathTex(r"\sum_{j=1}^{m} m^{-1} \hat{f}(\alpha_j\tau_{1}+x_{1},\dots,\alpha_j\tau_{n}+x_{n}) \Rightarrow \hat{f}(y, z) = f(y, z)", color=GREEN).scale(0.5)
        ).arrange(DOWN, buff=0.4).shift(DOWN * 0.5).shift(RIGHT * 2.5)

        self.play(FadeIn(recovery_step[0]))
        self.play(FadeIn(recovery_step[1]))
        self.play(Write(recovery_step[2]))
        self.next_slide()

        # 5. Technical Constraints
        # Highlighting the importance of the field size
        bullets = BulletPoints(
            r"What does this mean for our register sizes?",
            r"Each register stores an element of $\log k$ elements of $\kappa$ instead of a single bit.",
            r"Thus each register is O(\log k * \log |\kappa|)",
            font_size=24
        ).to_edge(DOWN, buff=0.8).to_edge(LEFT, buff=1)

        self.play(FadeIn(bullets))
        self.next_slide()