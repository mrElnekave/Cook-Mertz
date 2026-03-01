from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame8Conclusion(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 8: Final Space Analysis", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.next_slide()

        loop_header = Text("Loop for each j in [1, m]:", font_size=24, color=ORANGE).to_edge(RIGHT, buff=1.25).shift(UP * 1.5)
        self.play(Write(loop_header))

        steps = BulletPoints(
            r"Shift: $R_a \leftarrow \alpha_j \cdot \tau_1$, $R_b \leftarrow \alpha_j \cdot \tau_2$",
            r"Offset: $R_a \leftarrow \alpha_j \tau_1 + y$, $R_b \leftarrow \alpha_j \tau_2 + z$",
            r"Accumulate: $R_c \leftarrow R_c + m^{-1} \hat{f}(R_a, R_b)$"
        ).scale(0.8).next_to(loop_header, DOWN, aligned_edge=LEFT, buff=0.3).shift(RIGHT * 0.5)
        self.play(Write(steps))
        self.next_slide()

        # Red arrows
        arrow_to_title = Arrow(title.get_bottom() + DOWN * 0.3, title.get_bottom(), color=RED, buff=0)
        arrow_to_offset = Arrow(steps[1].get_right() + RIGHT * 0.5, steps[1].get_right(), color=RED, buff=0)
        
        self.play(Write(arrow_to_title), Write(arrow_to_offset))
        self.next_slide()

        # 2. Visual: The Algorithm Highlights
        # Showing the two main components of space usage
        algo_text = VGroup(
            Text("1. Alpha Loop (m iterations per level)", font_size=24, color=ORANGE),
            Text("2. Catalytic Registers (Storing field elements)", font_size=24, color=BLUE)
        ).arrange(DOWN, aligned_edge=LEFT).shift(UP * 1.5).to_edge(LEFT, buff=1)
        
        self.play(FadeIn(algo_text))
        self.next_slide()

        # 3. Component 1: Recursion & Loop State
        # Tracking 'j' in [m] at each level
        loop_space = MathTex(
            r"\text{Loop State: } O(h \cdot \log m) = O(h \cdot \log |\kappa|)",
            color=ORANGE
        ).scale(0.8).to_edge(LEFT, buff=1).shift(DOWN*0.5)
        
        self.play(Indicate(algo_text[0]), Write(loop_space))
        self.next_slide()

        # 4. Component 2: Register Size
        # log k elements, each log|K| bits
        reg_size_math = VGroup(
            MathTex(r"\text{Each Register stores } \log k \text{ elements of } \kappa"),
            MathTex(r"\text{Register Space: } O(\log k \cdot \log |\kappa|)", color=BLUE)
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.7).next_to(loop_space, DOWN, buff=0.4, aligned_edge=LEFT)

        self.play(Indicate(algo_text[1]), Write(reg_size_math))
        self.next_slide()

        # 5. The Grand Total
        # Summing the components and substituting values
        total_formula = MathTex(
            r"\text{Total Space: } O((h + \log k) \cdot \log |\kappa|)",
            color=YELLOW
        ).scale(0.7).to_edge(RIGHT, buff=.5).shift(DOWN*0.5)

        # Substituting h = log k = log n and log|K| = log log k
        substitution = VGroup(
            MathTex(r"\text{Set } h = \log k = \log n"),
            MathTex(r"|\kappa| > 2\log k + 1 \Rightarrow \log |\kappa| = O(\log \log k)")
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.6).next_to(total_formula, DOWN, buff=0.3)

        self.play(Write(total_formula))
        self.play(FadeIn(substitution))
        self.next_slide()

        # 6. Final Result vs Naive
        final_result = MathTex(
            r"O(\log n \cdot \log \log n)", 
            color=GREEN
        ).scale(1.3).shift(DOWN * 2.5)
        
        vs_naive = MathTex(r"\ll O(\log^2 n)", color=RED).scale(0.8).next_to(final_result, RIGHT, buff=0.5)

        self.play(Transform(total_formula, final_result))
        self.play(Write(vs_naive))
        self.play(Indicate(final_result))
        self.next_slide()