from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame3bOffsetOperation(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 3b: The Specific Offset Operation", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        
        # 2. Setup Registers (Reusing your helper from 3a)
        def create_register(content, label, color, position):
            box = Rectangle(height=1, width=2, color=color)
            label_tex = MathTex(label).scale(0.8).next_to(box, UP, buff=0.1)
            inside_tex = MathTex(content, color=YELLOW).scale(.8).move_to(box.get_center())
            return VGroup(box, inside_tex, label_tex).move_to(position)

        reg_a = create_register(r"\tau_1", "R_a", BLUE, LEFT * 3 + UP * 1)
        reg_b = create_register(r"\tau_2", "R_b", BLUE, ORIGIN + UP * 1)
        reg_c = create_register(r"R_c", "R_c", GREEN, RIGHT * 3 + UP * 1)
        
        registers = VGroup(reg_a, reg_b, reg_c)
        self.play(Create(registers))
        self.next_slide()

        # 3. The Offset Formula
        # This is the primary tool for moving through the tree
        formula = MathTex(
            r"Offset(u, R_a, R_b, R_c, \text{sign})",
            r"\Rightarrow",
            r"R_c \leftarrow R_c + \text{sign} \cdot TEVAL_u(x)"
        ).scale(0.8).next_to(registers, DOWN, buff=0.8)
        
        self.play(Write(formula[0]))
        self.play(Write(formula[1:]))
        self.next_slide()

        # 4. Animate the Update Logic
        # Forward (+) Update
        forward_text = Text("Forward (+): Add subtree result", font_size=24, color=YELLOW).next_to(formula, DOWN)
        self.play(Write(forward_text))
        
        new_rc_val = MathTex(r"R_c + TEVAL_u(x)", color=YELLOW).scale(0.4).move_to(reg_c[1])
        self.play(Transform(reg_c[1], new_rc_val), run_time=1)
        self.play(Indicate(reg_c[1]))
        self.next_slide()

        # Backward (-) Update
        backward_text = Text("Backward (-): Uncompute result", font_size=24, color=RED).move_to(forward_text)
        self.play(Transform(forward_text, backward_text))
        
        restored_rc_val = MathTex(r"R_c", color=YELLOW).scale(0.8).move_to(reg_c[1])
        self.play(Transform(reg_c[1], restored_rc_val), run_time=1)
        self.play(Indicate(reg_c[1]))
        self.next_slide()

       