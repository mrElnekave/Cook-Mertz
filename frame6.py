from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame6ProtocolCleanup(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 6: The Protocol & The Clean-Up", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        
        # 2. Setup Registers (Ra, Rb, Rc)
        def create_register(content, label, color, position):
            box = Rectangle(height=0.8, width=1.8, color=color)
            label_tex = MathTex(label).scale(0.7).next_to(box, UP, buff=0.1)
            inside_tex = MathTex(content, color=YELLOW).scale(.7).move_to(box.get_center())
            return VGroup(box, inside_tex, label_tex).move_to(position)

        reg_a = create_register(r"\tau_1", "R_a", BLUE, LEFT * 3 + UP * 1.5)
        reg_b = create_register(r"\tau_2", "R_b", BLUE, ORIGIN + UP * 1.5)
        reg_c = create_register(r"0", "R_c", GREEN, RIGHT * 3 + UP * 1.5)
        
        registers = VGroup(reg_a, reg_b, reg_c)
        self.play(Create(registers))
        self.next_slide()

        # 3. The Alpha Loop Logic (Steps 1-4)
        # Using a loop to show the iterative accumulation
        loop_header = Text("Loop for each j in [1, m]:", font_size=24, color=ORANGE).next_to(registers, DOWN, buff=0.5).to_edge(LEFT, buff=0.75)
        self.play(Write(loop_header))

        steps = BulletPoints(
            r"Shift: $R_a \leftarrow \alpha_j \cdot \tau_1$, $R_b \leftarrow \alpha_j \cdot \tau_2$",
            r"Offset: $R_a \leftarrow \alpha_j \tau_1 + y$, $R_b \leftarrow \alpha_j \tau_2 + z$",
            r"Accumulate: $R_c \leftarrow R_c + m^{-1} \hat{f}(R_a, R_b)$"
        ).scale(0.8).next_to(loop_header, DOWN, aligned_edge=LEFT, buff=0.3).shift(RIGHT * 0.5)

        # Step 1: Shift
        self.play(Write(steps[0]))
        shift_val = MathTex(r"\alpha_j \tau_1", color=YELLOW).scale(0.7).move_to(reg_a[1])
        self.play(Transform(reg_a[1], shift_val))

        shift_val2 = MathTex(r"\alpha_j \tau_2", color=YELLOW).scale(0.7).move_to(reg_b[1])
        self.play(Transform(reg_b[1], shift_val2))
        self.next_slide()

        # Step 2: Offset (Left Child y)
        self.play(Write(steps[1]))
        fuzzy_val = MathTex(r"\alpha_j \tau_1 + y", color=ORANGE).scale(0.7).move_to(reg_a[1])
        self.play(Transform(reg_a[1], fuzzy_val))

        fuzzy_val2 = MathTex(r"\alpha_j \tau_2 + z", color=ORANGE).scale(0.7).move_to(reg_b[1])
        self.play(Transform(reg_b[1], fuzzy_val2))
        self.next_slide()

        # Step 4: Accumulate into Rc
        self.play(Write(steps[2]))
        # Updated accumulation formula for Slide 6
        rc_accum = MathTex(
            r"R_c + m^{-1} \hat{f}(", 
            r"\alpha_j \tau_1 + y, \\", # The \\ forces the line break
            r"\alpha_j \tau_2 + z)"
        ).scale(0.35).move_to(reg_c[1])
        self.play(Transform(reg_c[1], rc_accum))
        self.play(Indicate(reg_c[1]))
        self.next_slide()

        # 4. The Clean-Up (The Reverse)
        cleanup_header = Text("The Clean-Up (Reverse Steps):", font_size=20, color=RED).next_to(steps, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(Write(cleanup_header))

        cleanup_steps = BulletPoints(
            r"Un-Offset: Subtrace $y$ to get $\alpha \tau_1$",
            r"Un-Shift: Divide by $\alpha$ to restore $\tau_1$"
        ).scale(0.8).next_to(cleanup_header, DOWN, aligned_edge=LEFT, buff=0.3)

        # Un-Offset
        self.play(Write(cleanup_steps[0]))
        self.play(Transform(reg_a[1], shift_val))
        self.play(Transform(reg_b[1], shift_val2))
        
        # Un-Shift
        self.play(Write(cleanup_steps[1]))
        original_tau = MathTex(r"\tau_1", color=YELLOW).scale(0.7).move_to(reg_a[1])
        self.play(Transform(reg_a[1], original_tau))

        original_tau2 = MathTex(r"\tau_2", color=YELLOW).scale(0.7).move_to(reg_b[1])
        self.play(Transform(reg_b[1], original_tau2))
        self.next_slide()

        # 5. Final Result
        final_msg = MathTex(r"R_c = P(0) = f(y, z)", color=GREEN).scale(1.2).to_edge(RIGHT, buff=0.5)
        rc_accum = MathTex(r"\hat{f}(y, z)", color=YELLOW).scale(0.7).move_to(reg_c[1])

        self.play(Write(final_msg))
        self.play(Transform(reg_c[1], rc_accum))
        self.next_slide()