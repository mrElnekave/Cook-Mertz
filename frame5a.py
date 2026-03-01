# from manim import *
# from manim_slides import Slide
# import numpy as np
# from helper import BulletPoints

# class Frame5aMovingToPolynomials(Slide):
#     def construct(self):
#         # 1. Setup Title
#         title = Text("Frame 5a: Moving to Polynomials", font_size=32).to_edge(UP, buff=0.5)
#         self.play(Write(title))
#         self.next_slide()

#         # 2. The Multilinear Extension Formula
#         # We replace the discrete function f with its polynomial extension f_hat
#         f_hat_formula = MathTex(
#             r"\hat{f}_{u}(y,z) = \sum_{\beta, \gamma \in \{0, 1\}^{\lceil \log k \rceil}} f_{u}(\beta, \gamma) \cdot \mathbb{1}(y=\beta) \cdot \mathbb{1}(z=\gamma)"
#         ).scale(0.8).shift(UP * 1.5)
        
#         self.play(Write(f_hat_formula))
#         self.next_slide()

#         # 3. Arithmetizing the Indicator Function
#         # Showing how a logical "if-then" becomes a degree-log(k) polynomial
#         indicator_logic = MathTex(
#             r"\mathbb{1}(y=\beta) = \prod_{j=1}^{\lceil \log k \rceil} (y_j \cdot \beta_j + (1-y_j) \cdot (1-\beta_j))"
#         ).scale(0.7).next_to(f_hat_formula, DOWN, buff=0.5).set_color(BLUE)
        
#         indicator_desc = Tex(
#             r"Checks if each bit matches: ($1,1$) or ($0,0$).",
#             font_size=24
#         ).next_to(indicator_logic, DOWN, buff=0.2)

#         self.play(Write(indicator_logic))
#         self.play(FadeIn(indicator_desc))
#         self.next_slide()

#         # 4. Degree and Recovery Analysis
#         # Explaining why d+1 points are the magic number
#         analysis = BulletPoints(
#             r"$\beta, \gamma$ are just values, so $f_u(\beta, \gamma)$ is a constant coefficient.",
#             r"Degree: $\lceil \log k \rceil$ in $y$ + $\lceil \log k \rceil$ in $z$ = $2\lceil \log k \rceil$ total.",
#             font_size=24
#         ).next_to(indicator_desc, DOWN, buff=0.5)

#         self.play(FadeIn(analysis))
#         self.next_slide()

#         # 5. Transition to Bitwise Evaluation
#         # The protocol computes each bit of the output as a separate polynomial
#         bitwise_formula = MathTex(
#             r"(\hat{f}_{u}(y,z))_{i} = \sum_{\beta, \gamma \in \{0, 1\}^{\lceil \log k \rceil}} (f_{u}(\beta, \gamma))_{i} \cdot \mathbb{1}(y=\beta) \cdot \mathbb{1}(z=\gamma)"
#         ).scale(0.7).to_edge(DOWN, buff=0.8).set_color(YELLOW)
        
#         bitwise_note = Tex(
#             r"Specifying the function for each bit, still degree $2\lceil \log k \rceil$. We will see how this is important.",
#             font_size=20
#         ).next_to(bitwise_formula, UP, buff=0.1)

#         self.play(Write(bitwise_formula), FadeIn(bitwise_note))
#         self.next_slide()

from manim import *
from manim_slides import Slide
import numpy as np
from helper import BulletPoints

class Frame5aMovingToPolynomials(Slide):
    def construct(self):
        # 1. Setup Title
        title = Text("Frame 5a: Moving to Polynomials", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))
        
        # 2. Initial Function Definition
        # f: [k] x [k] -> [k]
        f_def = MathTex(r"f_u: [k] \times [k] \rightarrow [k]").scale(0.9).shift(UP * 2.2)
        f_desc = Tex("Discrete function table", font_size=24, color=GRAY).next_to(f_def, UP, buff=0.1)
        
        self.play(Write(f_def), FadeIn(f_desc))
        self.next_slide()

        # 3. The Multilinear Extension Formula
        # Replacing \mathbb{1} with I for better readability
        f_hat_formula = MathTex(
            r"\hat{f}_{u}(y,z) = \sum_{\beta, \gamma \in \{0, 1\}^{\lceil \log k \rceil}} f_{u}(\beta, \gamma) \cdot I(y=\beta) \cdot I(z=\gamma)"
        ).scale(0.8).move_to(UP * 1.0)
        
        self.play(FadeOut(f_desc), f_def.animate.scale(0.7).to_edge(LEFT, buff=0.5).shift(UP*0.5))
        self.play(Write(f_hat_formula))
        self.next_slide()

        # 4. Arithmetizing the Indicator Function
        # (yj * betaj) + (1-yj) * (1-betaj)
        indicator_logic = MathTex(
            r"I(y=\beta) = \prod_{j=1}^{\lceil \log k \rceil} (y_j \cdot \beta_j + (1-y_j) \cdot (1-\beta_j))"
        ).scale(0.7).next_to(f_hat_formula, DOWN, buff=0.5).set_color(BLUE)
        
        indicator_desc = Tex(
            r"Checks bit-matches: ($1,1$) or ($0,0$)",
            font_size=24
        ).next_to(indicator_logic, DOWN, buff=0.1)

        self.play(Write(indicator_logic))
        self.play(FadeIn(indicator_desc))
        self.next_slide()

        # Fade out the indicator explanation to make room for the analysis
        self.play(FadeOut(indicator_desc))
        self.play(FadeOut(indicator_logic))

        bitwise_formula = MathTex(
            r"(\hat{f}_{u}(y,z))_{i} = \sum_{\beta, \gamma \in \{0, 1\}^{\lceil \log k \rceil}} (f_{u}(\beta, \gamma))_{i} \cdot I(y=\beta) \cdot I(z=\gamma)"
        ).scale(0.7).next_to(f_hat_formula, DOWN, buff=0.5).set_color(YELLOW)
        self.play(Write(bitwise_formula))
        self.next_slide()

        # 6. Analysis and Bitwise Formula
        analysis = BulletPoints(
            r"$\beta, \gamma$ are constants; $f_u(\beta, \gamma)$ is a coefficient.",
            r"Degree: $\lceil \log k \rceil$ in $y$ + $\lceil \log k \rceil$ in $z$ = $2\lceil \log k \rceil$ total.",
            font_size=24
        ).to_edge(LEFT, buff=0.5).shift(DOWN * 1.5)

        self.play(FadeIn(analysis))
        
        self.next_slide()

        
        # 5. The Core Concept: Bits as Variables
        # This is the most important conceptual shift
        variable_shift = VGroup(
            Tex(r"Treat bits of $y, z$ as variables $x_i$", font_size=28, color=YELLOW),
            MathTex(r"x = y \, || \, z \in \mathbb{K}^{2\lceil \log k \rceil}", color=YELLOW),
            Tex(r"$\hat{f}$ is now a polynomial in $2\lceil \log k \rceil$ variables.", font_size=24)
        ).arrange(DOWN, buff=0.2).to_corner(DR, buff=0.5).shift(UP * 0.5)
        self.play(FadeIn(variable_shift, shift=LEFT))
        self.next_slide()
