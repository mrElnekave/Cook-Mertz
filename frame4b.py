# from manim import *
# from manim_slides import Slide
# import numpy as np
# from helper import BulletPoints

# class Frame4bPolynomialRescue(Slide):
#     def construct(self):
#         # 1. Setup Title
#         title = Text("Frame 4b: Polynomials to the Rescue", font_size=32).to_edge(UP, buff=0.5)
#         self.play(Write(title))
        
#         # 2. Mathematical Setup (Input Modification)
#         # Showing how we parameterize the registers with alpha
#         inputs = VGroup(
#             MathTex(r"R_a(\alpha) = \alpha \cdot \tau_1 + x"),
#             MathTex(r"R_b(\alpha) = \alpha \cdot \tau_2 + y")
#         ).arrange(DOWN, aligned_edge=LEFT).scale(0.8).to_edge(LEFT, buff=1).shift(UP*0.5)
        
#         observation = MathTex(r"\text{Note: } \alpha=0 \Rightarrow (x, y)", color=YELLOW).scale(0.7).next_to(inputs, DOWN, buff=0.4)

#         self.play(Write(inputs))
#         self.play(Write(observation))
#         self.next_slide()

#         # 3. Visualizing the Polynomial P(alpha)
#         # Create axes for the graph
#         axes = Axes(
#             x_range=[-1, 4, 1],
#             y_range=[-1, 4, 1],
#             axis_config={"include_tip": False},
#             x_length=5,
#             y_length=4
#         ).scale(0.7).to_edge(RIGHT, buff=1).shift(DOWN*0.5)
        
#         labels = axes.get_axis_labels(x_label=r"\alpha", y_label=r"P(\alpha)")
        
#         # Define a quadratic-looking curve for P(alpha)
#         # P(alpha) = 0.5(alpha-1)^2 + 1
#         curve = axes.plot(lambda x: 0.3 * (x - 1.5)**2 + 1, x_range=[0, 3.5], color=BLUE)
        
#         self.play(Create(axes), Write(labels))
#         self.play(Create(curve))
#         self.next_slide()

#         # 4. Evaluating at d+1 points
#         # Show points along the curve for alpha = 1, 2, 3
#         points = VGroup()
#         for a_val in [1, 2, 3]:
#             dot = Dot(axes.c2p(a_val, 0.3 * (a_val - 1.5)**2 + 1), color=ORANGE)
#             label = MathTex(rf"\alpha_{a_val}").scale(0.5).next_to(dot, UP)
#             points.add(VGroup(dot, label))
            
#         self.play(FadeIn(points))
#         self.next_slide()

#         # 5. Recovering P(0)
#         # Highlight the point where alpha = 0
#         target_dot = Dot(axes.c2p(0, 0.3 * (0 - 1.5)**2 + 1), color=YELLOW)
#         target_label = MathTex(r"P(0) = f(x, y)", color=YELLOW).scale(0.6).next_to(target_dot, LEFT)
        
#         self.play(Create(target_dot), Write(target_label))
#         self.play(Indicate(target_dot), Indicate(target_label))
#         self.next_slide()

#         # 6. Solution Summary
#         solution_points = BulletPoints(
#             r"Treat $f$ as a polynomial $\hat{f}$ of degree $d$.",
#             r"Evaluate $P(\alpha) = \hat{f}(R_a(\alpha), R_b(\alpha))$ at $d+1$ points.",
#             r"Interpolate to 'see' the curve and recover $P(0)$.",
#             font_size=24
#         ).to_edge(DOWN, buff=0.6).to_edge(LEFT, buff=1)

#         self.play(FadeIn(solution_points))
#         self.next_slide()

from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame4bPolynomialRescue(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 4b: Polynomials to the Rescue", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        
        # 2. Input Parameterization
        # Ra(alpha) = alpha * tau_1 + x
        inputs = VGroup(
            MathTex(r"R_a(\alpha) = \alpha \cdot \tau_1 + x"),
            MathTex(r"R_b(\alpha) = \alpha \cdot \tau_2 + y")
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.8).to_edge(LEFT, buff=1).shift(UP*1.0)
        
        self.play(Write(inputs))
        self.next_slide()

        # 3. Defining P(alpha)
        # P(alpha) = f(Ra(alpha), Rb(alpha))
        p_def = MathTex(
            r"P(\alpha) = f(R_a(\alpha), R_b(\alpha))", 
            color=BLUE
        ).scale(0.8).next_to(inputs, DOWN, buff=0.5)
        
        # The goal: P(0) = f(x, y)
        p_goal = MathTex(
            r"P(0) = f(x, y)", 
            color=YELLOW
        ).scale(0.8).next_to(p_def, DOWN, buff=0.3)

        self.play(Write(p_def))
        self.wait(0.5)
        self.play(Write(p_goal))
        self.next_slide()

        axes = Axes(
            x_range=[-1, 4, 1], y_range=[-1, 4, 1],
            x_length=5, y_length=4,
            axis_config={"include_tip": False}
        ).scale(0.7).to_edge(RIGHT, buff=0.8).shift(DOWN*0.5)
        self.play(Create(axes), Write(labels))


        # 4. Evaluating at d+1 points
        # Show points along the curve for alpha = 1, 2, 3
        points = VGroup()
        for a_val in [1, 2, 3]:
            dot = Dot(axes.c2p(a_val, 0.3 * (a_val - 1.5)**2 + 1), color=ORANGE)
            label = MathTex(rf"\alpha_{a_val}").scale(0.5).next_to(dot, UP)
            points.add(VGroup(dot, label))
            
        self.play(FadeIn(points))
        self.next_slide()

        # 4. Graphing the Curve
        
        labels = axes.get_axis_labels(x_label=r"\alpha", y_label=r"P(\alpha)")
        curve = axes.plot(lambda x: 0.3 * (x - 1.5)**2 + 1, x_range=[0, 3.5], color=BLUE)
        
        self.play(Create(curve))
        self.next_slide()

        # 5. Recovery: The Yellow Dot at P(0)
        # We don't have P(0) directly, but it exists on the curve
        target_dot = Dot(axes.c2p(0, 0.3 * (0 - 1.5)**2 + 1), color=YELLOW)
        target_label = MathTex(r"P(0)", color=YELLOW).scale(0.6).next_to(target_dot, LEFT)
        
        self.play(FadeIn(target_dot), Write(target_label))
        self.play(Indicate(target_dot))
        self.next_slide()

        # 6. The Arithmetization Pivot: f -> f_hat
        # To make this work, f must be a polynomial
        arith_text = Text("Requirement: f must be a polynomial", font_size=24, color=ORANGE).to_edge(DOWN, buff=1.8)
        self.play(Write(arith_text))
        
        # Transition f to f_hat in all formulas
        f_hat_def = MathTex(r"P(\alpha) = \hat{f}(R_a(\alpha), R_b(\alpha))", color=BLUE).scale(0.8).move_to(p_def)
        f_hat_goal = MathTex(r"P(0) = \hat{f}(x, y)", color=YELLOW).scale(0.8).move_to(p_goal)
        
        self.play(
            Transform(p_def, f_hat_def),
            Transform(p_goal, f_hat_goal)
        )
        self.next_slide()

        # 7. Final Bullet Point: Degree and Points
        # A degree d polynomial needs d+1 points
        bullets = BulletPoints(
            r"Requires $d+1$ points to uniquely define $\hat{f}$.",
            r"Evaluate at $\alpha_1, \alpha_2, \dots, \alpha_{d+1}$ to recover $P(0)$.",
            font_size=24
        ).to_edge(DOWN, buff=0.5).to_edge(LEFT, buff=1)

        self.play(FadeIn(bullets))
        self.next_slide()