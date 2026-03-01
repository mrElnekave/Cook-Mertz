from manim import *
from manim_slides import Slide
from helper import BulletPoints

class Frame9LogSpace(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 9: Visualizing our result", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.next_slide()

        # 2. Venn Diagram Setup (Based on your Drawing)
        # Outer circle: PTIME
        ptime_circle = Circle(radius=2.5, color=BLUE_E).shift(LEFT * 2 + DOWN * 0.5)
        ptime_label = Text("PTIME", font_size=24, color=BLUE_E).next_to(ptime_circle, UL, buff=-0.5)
        
        # Inner circle: LOGSPACE (SPACE(log n))
        logspace_circle = Circle(radius=1.2, color=GREEN_E).move_to(ptime_circle.get_center())
        logspace_label = Text("SPACE(log n)", font_size=20, color=GREEN_E).next_to(logspace_circle, UP, buff=0.1)

        self.play(Create(ptime_circle), Write(ptime_label))
        self.play(Create(logspace_circle), Write(logspace_label))
        self.next_slide()

        # 3. The Movement: Original TEVAL -> New TEVAL
        # Original position: P-Complete but outside LogSpace
        dot_original = Dot(ptime_circle.get_center() + RIGHT * 2, color=RED)
        label_original = Text("Original TEVAL", font_size=18).next_to(dot_original, RIGHT)
        time_text = Tex("$log^2(n)$", font_size=16, color=RED_A).next_to(label_original, DOWN, buff=0.1)

        self.play(FadeIn(dot_original), Write(label_original), Write(time_text))
        self.next_slide()

        # New position: Inside LogSpace
        dot_new = Dot(ptime_circle.get_center() + RIGHT * 1.6, color=YELLOW)
        label_new = Text("New TEVAL", font_size=18).next_to(dot_new, UP, buff=0.2)
        time_text_new = Tex("$O(\log n \cdot \log \log n))$", font_size=16, color=YELLOW_A).next_to(label_new, UP, buff=0.1)
        
        # Arrow indicating the shift
        shift_arrow = Arrow(dot_original.get_center(), dot_new.get_center(), color=YELLOW, buff=0.1)

        self.play(
            GrowArrow(shift_arrow),
            TransformFromCopy(dot_original, dot_new),
            Write(label_new),
            Write(time_text_new)
        )
        self.next_slide()

        # 5. Theoretical Conclusion
        conclusion = BulletPoints(
            r"TEVAL is getting closer to LOGSPACE.",
            r"The 'seperation' between P and L might not exist.",
            font_size=24
        ).to_edge(DOWN, buff=1).to_edge(RIGHT, buff=1)

        # Make an arrow from logspace circle to PTIME circle to indicate the potential collapse
        collapse_arrow = Arrow(logspace_circle.get_left(), ptime_circle.get_left(), color=RED, buff=0.1)

        self.play(FadeIn(conclusion))
        self.next_slide()

        self.play(Indicate(conclusion[1], color=RED))
        self.play(GrowArrow(collapse_arrow))

        self.next_slide()