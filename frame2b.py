
from manim import *
from manim_slides import Slide
import numpy as np


class Frame2bNaiveSolution(Slide):
    def construct(self):
        # 1. Title
        title = Text("Frame 2b: The Naive Solution", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))

        # 2. Target Space Derivation (Step 1)
        # log n ≈ h + 2 log k
        target_logic = VGroup(
            MathTex(r"\log n \approx \log(2^h \cdot k^2 \log k)"),
            MathTex(r"\approx h + 2\log k + \log \log k"),
            MathTex(r"\text{Target: } L = O(\log n)", color=GREEN)
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.5).to_edge(LEFT, buff=1).shift(UP*.5)

        self.play(Write(target_logic[0]))
        self.wait(0.5)
        self.play(Write(target_logic[1]))
        self.wait(0.5)
        self.play(Write(target_logic[2]))
        self.next_slide()

        # 3. The Naive Code (Step 2)
        code = Code(
            code_string="""
def Evaluate(u):
    if u.is_leaf():
        return x_u
    else:
        left_val = Evaluate(u.left)
        right_val = Evaluate(u.right)
        return f(left_val, right_val)""",
            language="python",
        ).next_to(target_logic, RIGHT, buff=0.5).shift(UP * 0.5)

        self.play(Create(code))
        self.next_slide()

        # 4. Visualizing the Memory Stack
        # h levels, each level stores O(log k) bits
        stack_label = Text("Memory Stack", font_size=24).next_to(target_logic, DOWN, buff=0.5)
        
        # Create a container for the stack
        stack_rect = Rectangle(height=3, width=1.5, color=WHITE).next_to(stack_label, DOWN)
        
        # Create "memory blocks" that represent O(log k) bits
        blocks = VGroup(*[
            Rectangle(height=0.4, width=1.3, fill_opacity=0.5, fill_color=RED_E)
            .move_to(stack_rect.get_bottom() + UP * (0.3 + i * 0.5))
            for i in range(5)
        ])
        
        block_labels = VGroup(*[
            MathTex(r"O(\log k)", font_size=20).move_to(blocks[i])
            for i in range(5)
        ])

        self.play(Create(stack_rect), Write(stack_label))
        
        # Animate the recursion depth filling the stack
        for i in range(5):
            self.play(FadeIn(blocks[i]), Write(block_labels[i]), run_time=0.3)
        
        self.wait(1)

        # 5. Final Analysis (The SPACE Gap)
        # SPACE(log^2 n) vs SPACE(log n log log n)
        analysis = VGroup(
            MathTex(r"Total Space: O(h \cdot \log k)"),
            MathTex(r"\text{If } h = \log k = \log n:"),
            MathTex(r"\rightarrow O(\log^2 n)", color=RED),
            MathTex(r"\text{Cook-Mertz: } O(\log n \log \log n)", color=YELLOW)
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.7).to_edge(DR, buff=0.5)

        # Brace to show stack height
        h_brace = Brace(blocks, RIGHT, buff=0.2)
        h_text = h_brace.get_text("Depth $h$").scale(0.6)

        self.play(Create(h_brace), Write(h_text))
        self.play(Write(analysis[0]))
        self.wait(0.5)
        self.play(Write(analysis[1]), Write(analysis[2]))
        self.wait(1)
        self.play(Write(analysis[3]))
        
        # Highlight the improvement
        self.play(Indicate(analysis[3]))
        self.wait(2)