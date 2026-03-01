from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame7RootEvaluation(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 7: Computing TEVAL at Root", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.next_slide()

        # 2. Register Initialization
        # For the final root call, we start with "clean" registers (0)
        def create_register(content, label, color, position):
            box = Rectangle(height=0.8, width=1.8, color=color)
            label_tex = MathTex(label).scale(0.7).next_to(box, UP, buff=0.1)
            inside_tex = MathTex(content, color=YELLOW).scale(.7).move_to(box.get_center())
            return VGroup(box, inside_tex, label_tex).move_to(position)

        reg_a = create_register(r"0", "R_a", BLUE, LEFT * 3 + UP * 0.5)
        reg_b = create_register(r"0", "R_b", BLUE, ORIGIN + UP * 0.5)
        reg_c = create_register(r"0", "R_c", GREEN, RIGHT * 3 + UP * 0.5)
        
        registers = VGroup(reg_a, reg_b, reg_c)
        self.play(Create(registers))
        self.next_slide()

        # 3. The Final Offset Call
        # Calling Offset on the root node
        root_call = MathTex(
            r"Offset(root, R_a=0, R_b=0, R_c=0, +)"
        ).scale(0.9).next_to(registers, DOWN, buff=1.0)
        
        self.play(Write(root_call))
        self.play(Indicate(root_call))
        self.next_slide()

        # 4. Result Accumulation
        # Rc now contains the value of the root
        final_val = MathTex(r"R_c = 0 + TEVAL_{root}(x)", color=GREEN).scale(1.1).next_to(root_call, DOWN, buff=0.8)
        
        # Animate the value appearing in the register
        rc_content = MathTex(r"TEVAL_{root}", color=YELLOW).scale(0.6).move_to(reg_c[1])
        
        self.play(Write(final_val))
        self.play(Transform(reg_c[1], rc_content))
        self.play(Indicate(reg_c))
        self.next_slide()
