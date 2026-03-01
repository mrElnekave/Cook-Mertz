
# from manim import *


# from manim import *

# # class TreeEvalDefinition(Scene):
# #     def construct(self):
# #         # 1. Setup Title
# #         title = Text("Frame 2: The Tree Evaluation Problem", font_size=32).to_edge(UP)
# #         self.play(Write(title))

# #         # 2. Generate Binary Tree (Height h=3 for visualization)
# #         # TreeEval is parameterized by alphabet size k and height h [cite: 24]
# #         tree = Graph(
# #             vertices=list(range(7)),
# #             edges=[(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)],
# #             layout="tree",
# #             root_vertex=0,
# #             vertex_config={"radius": 0.25, "fill_color": BLUE_E}
# #         ).shift(UP * 0.5)

# #         # 3. Label Internal Nodes and Leaves
# #         # Internal nodes have functions f: [k] x [k] -> [k] 
# #         f_labels = VGroup(*[
# #             MathTex(f"f_{i}", font_size=24).next_to(tree[i], UR, buff=0.1) 
# #             for i in range(3)
# #         ])
        
# #         # Leaves have values in [k] 
# #         leaf_labels = VGroup(*[
# #             MathTex(f"x_{i}", font_size=24).next_to(tree[i+3], DOWN, buff=0.2) 
# #             for i in range(4)
# #         ])

# #         self.play(Create(tree), run_time=2)
# #         self.play(FadeIn(f_labels), FadeIn(leaf_labels))
# #         self.wait(1)

# #         # 4. Dimension Braces (Height h)
# #         brace_h = BraceBetweenPoints(tree[3].get_left() + LEFT*0.5, tree[0].get_left() + LEFT*0.5, direction=LEFT)
# #         text_h = brace_h.get_text("Height $h$").scale(0.8)
# #         self.play(Create(brace_h), Write(text_h))

# #         # 5. Input Size (n) Breakdown
# #         # An instance has size 2^h * poly(k) 
# #         # Specifically: n ≈ 2^h * k^2 * log k 
# #         math_n = MathTex(
# #             r"n \approx 2^h \cdot k^2 \cdot \log k", 
# #             color=YELLOW
# #         ).to_edge(DOWN, buff=1.2)
        
# #         # description = BulletList(
# #         #     "Leaves: $2^h$ values in $[k]$ ",
# #         #     "Internal Nodes: $2^h - 1$ functions ",
# #         #     "Tables: $k^2$ entries per node ",
# #         #     font_size=24
# #         # ).to_edge(RIGHT, buff=0.5).shift(UP*0.5)

# #         self.play(Write(math_n))
# #         # self.play(FadeIn(description, shift=LEFT))
# #         self.wait(3)

# from manim import *

# class Frame2ProblemDefinition(Scene):
#     def construct(self):
#         # 1. Setup Title
#         title = Text("Frame 2: The Tree Evaluation Problem", font_size=32).to_edge(UP)
#         self.play(Write(title))

#         # 2. Define Node Positions (Root at top, Leaves at bottom)
#         # We use a spacing variable to easily add "air" between elements
#         buff_val = 0.3
        
#         # Root f1 at the top
#         p_f1 = UP * 1.5
#         p_f2 = p_f1 + DOWN * 1.5 + LEFT * 1.5
#         p_f3 = p_f1 + DOWN * 1.5 + RIGHT * 1.5
        
#         # Intermediate level
#         p_dots_v = p_f3 + DOWN * 0.75
#         p_dots_v_2 = p_f2 + DOWN * 0.75
#         p_fh = p_dots_v + DOWN * 1.0
#         p_pseudo = p_dots_v_2 + DOWN * 1.0
        
#         # Leaf positions (Aligned at the bottom level)
#         bot_y = p_fh[1] - 1.2
#         p_x1 = np.array([p_f2[0] - 0.5, bot_y, 0])
#         p_x2 = np.array([p_f2[0] + 0.5, bot_y, 0])
#         p_x_far_left = np.array([p_fh[0] - 0.5, bot_y, 0])
#         p_x_far_right = np.array([p_fh[0] + 0.5, bot_y, 0])

#         # 3. Create Nodes and Labels
#         nodes = VGroup(
#             MathTex("f_1").move_to(p_f1),
#             MathTex("f_2").move_to(p_f2),
#             MathTex("f_3").move_to(p_f3),
#             MathTex(r"\vdots").move_to(p_dots_v),
#             MathTex(r"\vdots").move_to(p_dots_v_2),
#             MathTex("f_{h/2-1}").move_to(p_fh),
#             MathTex("x_1").move_to(p_x1),
#             MathTex("x_2").move_to(p_x2),
#             MathTex("x_{2^h-1}").move_to(p_x_far_left),
#             MathTex("x_{2^h}").move_to(p_x_far_right),
#         )

#         # 4. Helper function to create buffered lines (space between line and element)
#         def get_buffered_line(start_point, end_point, buffer=0.25):
#             direction = end_point - start_point
#             unit_direction = direction / np.linalg.norm(direction)
#             return Line(
#                 start_point + unit_direction * buffer, 
#                 end_point - unit_direction * buffer
#             )

#         # 5. Create Edges with buffering
#         edges = VGroup(
#             get_buffered_line(p_f1, p_f2), 
#             get_buffered_line(p_f1, p_f3),
#             get_buffered_line(p_pseudo, p_x1), 
#             get_buffered_line(p_pseudo, p_x2),
#             get_buffered_line(p_fh, p_x_far_left), 
#             get_buffered_line(p_fh, p_x_far_right),
#             # Horizontal dots to show tree width
#             MathTex(r"\dots").move_to((p_f2 + p_f3)/2 + DOWN * 1.0)
#         )

#         # 6. Animation: Build Tree
#         self.play(Create(nodes[0:3]), Create(edges[0:2]))
#         self.play(Write(nodes[3]), Write(nodes[4]))
#         self.play(FadeIn(nodes[5:]), Create(edges[2:6]), Write(edges[6]))

#         # 6. Add Dimension Brace (Height h)
#         h_brace = BraceBetweenPoints(
#             np.array([-4.5, p_f1[1], 0]), 
#             np.array([-4.5, bot_y, 0]), 
#             direction=LEFT
#         )
#         h_text = h_brace.get_text("Height $h$").scale(0.8)
#         self.play(Create(h_brace), Write(h_text))

#         # 7. Input Space Data (Manual Bullet List - Adjusted for screen visibility)
#         math_n = MathTex(r"n \approx 2^h \cdot k^2 \log k", color=YELLOW).scale(0.8).to_edge(DR, buff=0.2)
        
#         bullet_points = VGroup(
#             Tex(r"$\bullet$ Leaves: $2^h$ values in $[k]$"),
#             Tex(r"$\bullet$ Internal Nodes: $2^h - 1$ functions"),
#             Tex(r"$\bullet$ Tables: $k^2$ entries per node")
#         ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).scale(0.6).next_to(math_n, UP, aligned_edge=LEFT, buff=0.1)

#         self.play(Write(math_n))
#         self.play(FadeIn(bullet_points, shift=UP))
#         self.wait(2)

from manim import *
import numpy as np

class Frame2ProblemDefinition(Scene):
    def construct(self):
        # 1. Setup Title - Pushed slightly down from the absolute top
        title = Text("Frame 2: The Tree Evaluation Problem", font_size=32).to_edge(UP, buff=0.5)
        self.play(Write(title))

        # 2. Define Node Positions (Root at top, Leaves at bottom)
        # Using a centralized coordinate system
        p_f1 = UP * 1.5
        p_f2 = p_f1 + DOWN * 1.5 + LEFT * 1.5
        p_f3 = p_f1 + DOWN * 1.5 + RIGHT * 1.5
        
        p_dots_v = p_f3 + DOWN * 0.75
        p_dots_v_2 = p_f2 + DOWN * 0.75
        p_fh = p_dots_v + DOWN * 1.0
        p_pseudo = p_dots_v_2 + DOWN * 1.0
        
        bot_y = p_fh[1] - 1.2
        p_x1 = np.array([p_f2[0] - 0.5, bot_y, 0])
        p_x2 = np.array([p_f2[0] + 0.5, bot_y, 0])
        p_x_far_left = np.array([p_fh[0] - 0.5, bot_y, 0])
        p_x_far_right = np.array([p_fh[0] + 0.5, bot_y, 0])

        # 3. Create Nodes and Edges
        # We group them to center the whole structure later
        nodes = VGroup(
            MathTex("f_1").move_to(p_f1),
            MathTex("f_2").move_to(p_f2),
            MathTex("f_3").move_to(p_f3),
            MathTex(r"\vdots").move_to(p_dots_v),
            MathTex(r"\vdots").move_to(p_dots_v_2),
            MathTex("f_{h/2-1}").move_to(p_fh),
            MathTex("x_1").move_to(p_x1),
            MathTex("x_2").move_to(p_x2),
            MathTex("x_{2^h-1}").move_to(p_x_far_left),
            MathTex("x_{2^h}").move_to(p_x_far_right),
        )

        def get_buffered_line(start_point, end_point, buffer=0.25):
            direction = end_point - start_point
            unit_direction = direction / np.linalg.norm(direction)
            return Line(start_point + unit_direction * buffer, end_point - unit_direction * buffer)

        edges = VGroup(
            get_buffered_line(p_f1, p_f2), 
            get_buffered_line(p_f1, p_f3),
            get_buffered_line(p_pseudo, p_x1), 
            get_buffered_line(p_pseudo, p_x2),
            get_buffered_line(p_fh, p_x_far_left), 
            get_buffered_line(p_fh, p_x_far_right),
            MathTex(r"\dots").move_to((p_f2 + p_f3)/2 + DOWN * 1.0)
        )

        # Group and Center the Tree
        full_tree = VGroup(nodes, edges)
        full_tree.center().shift(LEFT * 0.5) # Shift left to make room for labels on right

        # 4. Animation: Build Tree
        self.play(Create(nodes[0:3]), Create(edges[0:2]))
        self.play(Write(nodes[3]), Write(nodes[4]))
        self.play(FadeIn(nodes[5:]), Create(edges[2:6]), Write(edges[6]))

        # 5. Add Dimension Brace (Height h) - Anchored to tree position
        h_brace = Brace(full_tree, LEFT, buff=0.3)
        h_text = h_brace.get_text("Height $h$").scale(0.8)
        self.play(Create(h_brace), Write(h_text))

        # 6. Input Space Data - Using better alignment to prevent off-screen text
        # Leaves: 2^h values in [k] 
        # Internal Nodes: 2^h - 1 functions 
        # Tables: k^2 entries per node 
        # Total n: n ≈ 2^h * k^2 * log k 
        math_n = MathTex(r"n \approx 2^h \cdot k^2 \log k", color=YELLOW).scale(0.8)
        bullet_points = VGroup(
            Tex(r"$\bullet$ Leaves: $2^h$ values in $[k]$"),
            Tex(r"$\bullet$ Internal Nodes: $2^{h/2} - 1$ functions"),
            Tex(r"$\bullet$ Tables: $k^2$ entries per node"),
            Tex(r"$\bullet$ $f_i: [k] \times [k] \rightarrow [k]$ (table or oracle)"),
            Tex(r"$\bullet$ Each value $|[k]| = \log k$ bits")
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).scale(0.6)

        # Position text group in the lower right area
        text_group = VGroup(bullet_points, math_n).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        text_group.to_corner(DR, buff=0.5)

        self.play(Write(math_n))
        self.play(FadeIn(bullet_points, shift=UP))
        self.wait(2)