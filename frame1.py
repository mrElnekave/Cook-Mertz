from manim import *
from manim_slides import Slide
from helper import BulletPoints

class Frame1Context(Slide):
    def construct(self):
        # 1. Title and Citation
        title = Text("Frame 1: The Context", font_size=32).to_edge(UP, buff=0.5)
        paper_cite = Text(
            "“Tree Evaluation is in Space O(log n log log n)”\nJames Cook and Ian Mertz (STOC 2024)", 
            font_size=18, color=GRAY
        ).next_to(title, DOWN, buff=0.2)
        
        self.play(Write(title))
        self.play(FadeIn(paper_cite))
        self.next_slide()

        # 2. Complexity Venn Diagram
        # TIME(t^c) is the larger circle (Polynomial Time)
        time_circle = Circle(radius=2.5, color=BLUE).shift(LEFT * 2.5).shift(DOWN * 0.5)
        time_label = MathTex(r"TIME(t^c) \text{ [P]}", font_size=24).next_to(time_circle, UL, buff=-0.5)
        
        # SPACE(log t) is the smaller circle (Logarithmic Space)
        space_circle = Circle(radius=1.0, color=GREEN).move_to(time_circle.get_center())
        space_label = MathTex(r"SPACE(\log t) \text{ [L]}", font_size=20, color=GREEN).next_to(space_circle, UP, buff=0.1)

        self.play(Create(time_circle), Write(time_label))
        self.play(Create(space_circle), Write(space_label))
        
        self.next_slide()
        # Placement of TEVAL: Historically thought to be outside L
        teval_dot = Dot(time_circle.get_center() + RIGHT * 1.6, color=RED)
        teval_label = Text("TEVAL", font_size=20, color=RED).next_to(teval_dot, RIGHT, buff=0.2)
        
        self.play(FadeIn(teval_dot), Write(teval_label))
        self.next_slide()

        # 3. The Theoretical Bound: SPACE(log t) \subseteq TIME(t^c)
        proof_box = RoundedRectangle(corner_radius=0.1, height=2.5, width=6, color=YELLOW_E).to_edge(RIGHT, buff=0.5)
        proof_text = VGroup(
            MathTex(r"SPACE(\log t) \subseteq TIME(t^c)").scale(0.8),
            Tex(r"States: $2^{O(\log t)} = t^{O(1)} = t^c$", font_size=24),
            Tex(r"More steps $\Rightarrow$ repeated configuration (loop).", font_size=24),
            Tex(r"Thus, log space implies polynomial time.", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(proof_box)

        self.play(Create(proof_box), Write(proof_text))
        self.next_slide()

        # 4. The Shift: Bringing TEVAL Closer
        # Animate the dot moving toward the green circle
        new_teval_pos = space_circle.get_center() + RIGHT * 0.8
        move_arrow = Arrow(teval_dot.get_center(), new_teval_pos, color=YELLOW)
        
        warning_text = Text(
            "Warning from this paper: TEVAL is moving closer to L.\nIs it still a good candidate for separation?", 
            font_size=20, color=YELLOW
        ).to_edge(DOWN, buff=0.8).to_edge(RIGHT, buff=0.8)

        self.play(GrowArrow(move_arrow), teval_dot.animate.move_to(new_teval_pos))
        self.play(Write(warning_text))
        self.next_slide()