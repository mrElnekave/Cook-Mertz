from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame4aFuzzyInput(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 4a: The 'Fuzzy' Input Problem", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))

        line = Tex(r"Goal: Compute $f(y, z)$ int $R_c$ using registers $R_a$ and $R_b$.", font_size=24).to_edge(LEFT, buff=1).next_to(title, DOWN, buff=0.5)
        self.play(Write(line))
        self.next_slide()
        
        # 2. Setup Registers (Reusing the helper logic)
        def create_register(content, label, color, position):
            box = Rectangle(height=1, width=2, color=color)
            label_tex = MathTex(label).scale(0.8).next_to(box, UP, buff=0.1)
            inside_tex = MathTex(content, color=YELLOW).scale(.8).move_to(box.get_center())
            return VGroup(box, inside_tex, label_tex).move_to(position)

        reg_a = create_register(r"\tau_1", "R_a", BLUE, LEFT * 3 + UP * 1)
        reg_b = create_register(r"\tau_2", "R_b", BLUE, ORIGIN + UP * 1)
        reg_c = create_register(r"0", "R_c", GREEN, RIGHT * 3 + UP * 1)
        
        registers = VGroup(reg_a, reg_b, reg_c)
        self.play(Create(registers))
        self.next_slide()

        # 3. The "Pollution" Animation
        # We run Offset on the children, adding y and z to the existing tau values
        val_y = MathTex("y", color=WHITE).scale(0.8).next_to(reg_a, DOWN, buff=0.5)
        val_z = MathTex("z", color=WHITE).scale(0.8).next_to(reg_b, DOWN, buff=0.5)
        
        self.play(FadeIn(val_y), FadeIn(val_z))
        self.play(
            val_y.animate.move_to(reg_a[1]),
            val_z.animate.move_to(reg_b[1]),
        )
        self.play(FadeOut(val_y), FadeOut(val_z))
        
        # New "Fuzzy" content
        fuzzy_a = MathTex(r"\tau_1 + y", color=ORANGE).scale(0.8).move_to(reg_a[1])
        fuzzy_b = MathTex(r"\tau_2 + z", color=ORANGE).scale(0.8).move_to(reg_b[1])
        
        self.play(Transform(reg_a[1], fuzzy_a), Transform(reg_b[1], fuzzy_b))
        self.next_slide()

        # 4. The Dilemma
        # We want f(y, z) but we have f(tau+y, tau+z)
        dilemma = MathTex(
            r"f(y, z)", r"\neq", r"f(\tau_1 + y, \tau_2 + z)"
        ).scale(0.9).next_to(registers, DOWN, buff=1.2)
        
        dilemma[1].set_color(RED)
        
        self.play(Write(dilemma))
        self.next_slide()

        # 5. The Constraint Text
        problem_points = BulletPoints(
            r"Conflict: Registers are 'polluted' by initial values $\tau_1, \tau_2$.",
            r"Constraint: Cannot clear registers (must preserve $\tau$ for higher levels).",
            font_size=24
        ).to_edge(DOWN, buff=0.8).to_edge(LEFT, buff=1)

        self.play(FadeIn(problem_points))
        self.next_slide()