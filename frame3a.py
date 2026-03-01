from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame3aCatalyticSpace(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 3a: The Magic of Catalytic Space", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        
        # 2. Setup Registers
        # We represent the registers as boxes with labels
        def create_register(content, label, color, position):
            box = Rectangle(height=1, width=2, color=color)
            label_tex = MathTex(label).scale(0.8).next_to(box, UP, buff=0.1)
            inside_tex = MathTex(content, color=YELLOW).scale(.8).move_to(box.get_center())
            return VGroup(box, inside_tex, label_tex).move_to(position)

        reg_a = create_register(r"0", "R_a", BLUE, LEFT * 3 + UP * 1)
        reg_b = create_register(r"0", "R_b", BLUE, ORIGIN + UP * 1)
        reg_c = create_register(r"0", "R_c", GREEN, RIGHT * 3 + UP * 1)
        
        registers = VGroup(reg_a, reg_b, reg_c)
        self.play(Create(registers))
        self.next_slide()

        # Add initial "noise" (tau) to R_a and R_b
        # tau_a = MathTex(r"\tau_1", color=YELLOW).scale(0.8).move_to(reg_a.get_center())
        # tau_b = MathTex(r"\tau_2", color=YELLOW).scale(0.8).move_to(reg_b.get_center())
        
        # self.play(FadeIn(tau_a), FadeIn(tau_b))
        # self.next_slide()
        tau_a = MathTex(r"\tau_1", color=YELLOW).scale(0.8).move_to(reg_a[1])
        self.play(Transform(reg_a[1], tau_a), run_time=0.1)

        tau_b = MathTex(r"\tau_2", color=YELLOW).scale(0.8).move_to(reg_b[1])
        self.play(Transform(reg_b[1], tau_b), run_time=0.1)

        self.next_slide()


        # 3. Setup Basic Tree
        # Root with Left (L) and Right (R) children
        p_root = DOWN * 1 + RIGHT * 2
        p_l = p_root + DOWN * 1.5 + LEFT * 1.5
        p_r = p_root + DOWN * 1.5 + RIGHT * 1.5
        
        root_node = MathTex("ROOT").move_to(p_root)
        l_node = MathTex("L").move_to(p_l)
        r_node = MathTex("R").move_to(p_r)
        
        edges = VGroup(Line(p_root, p_l, buff=0.3), Line(p_root, p_r, buff=0.3))
        tree = VGroup(root_node, l_node, r_node, edges)
        
        self.play(FadeIn(tree))
        self.next_slide()

        # 4. Animation: The Catalytic Execution
        # Pointer indicating current node
        pointer = Arrow(UP, DOWN, color=RED).scale(0.5).next_to(root_node, UP)
        self.play(FadeIn(pointer))
        
        # Move to L and show R_a changing ("dirtying")
        self.play(pointer.animate.next_to(l_node, UP))
        
        # Simulation of complex internal calculation in L
        random_noise = ["12", "\pi", "0xBEEF", "42"]
        for val in random_noise:
            temp_tex = MathTex(val, color=RED).scale(0.6).move_to(reg_a[1])
            self.play(Transform(reg_a[1], temp_tex), run_time=0.3)
        
        # Simulation of complex internal calculation in R
        for val in random_noise:
            temp_tex = MathTex(val, color=RED).scale(0.6).move_to(reg_b[1])
            self.play(Transform(reg_b[1], temp_tex), run_time=0.3)

        self.next_slide()
        
        # Move back to Root and restore R_a
        self.play(pointer.animate.next_to(root_node, UP))
        original_label = tau_a
        self.play(Transform(reg_a[1], original_label))

        self.play(pointer.animate.next_to(root_node, UP))
        original_label_b = tau_b
        self.play(Transform(reg_b[1], original_label_b))
        
        # Highlight that tau_1 is still there and valid
        self.play(Indicate(reg_a[1]), color=YELLOW)
        self.play(Indicate(reg_b[1]), color=YELLOW)

        self.next_slide()
        

        TEVAL = MathTex(r"TEVAL_{root}(x)", color=YELLOW).scale(0.6).move_to(reg_c[1])
        self.play(Transform(reg_c[1], TEVAL), run_time=0.1)

        self.next_slide()
        
        # 5. Concept Text
        concept = BulletPoints(
            "Registers are 'borrowed' but must be cleaned.",
            "Only the accumulator ($R_c$) is permanently modified.",
            "This replaces the stack growth as space is constant.",
            font_size=24
        ).to_edge(DOWN, buff=1.5).to_edge(LEFT, buff=0.5)
        
        self.play(FadeIn(concept))
        self.next_slide()