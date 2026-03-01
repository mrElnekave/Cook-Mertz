from manim import *

class BulletPoints(VGroup):
    """
    Example:
bullet_points = BulletPoints(
    r"Leaves: $2^h$ values in $[k]$ ",
    r"Internal Nodes: $2^h - 1$ functions",
    r"Tables: $k^2$ entries per node"
).scale(0.6).next_to(math_n, UP, aligned_edge=LEFT, buff=0.1)
        
    """
    def __init__(
        self, 
        *items, 
        buff=0.2, 
        font_size=24, 
        aligned_edge=LEFT, 
        **kwargs
    ):
        line_items = []
        for item in items:
            # We use Tex here so that $math$ symbols are rendered correctly
            line = Tex(rf"$\bullet$ {item}", font_size=font_size, **kwargs)
            # You can color the dot specifically if you want, 
            # but usually, keeping it consistent with the text is cleaner
            line_items.append(line)
            
        super().__init__(*line_items)
        self.arrange(DOWN, aligned_edge=aligned_edge, buff=buff)

# Example Usage within a Scene:
# bullet_points = BulletPoints(
#     r"Leaves: $2^h$ values in $[k]$ ",
#     r"Internal Nodes: $2^h - 1$ functions",
#     r"Tables: $k^2$ entries per node"
# ).scale(0.6).next_to(math_n, UP, aligned_edge=LEFT, buff=0.1)