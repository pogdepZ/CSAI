import os

with open("scene.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

# keep lines 1 to 367
original_part = "".join(lines[:367])

new_scenes = """
# Customized classes for the 13 scenes of the new script
class Scene1(MovingCameraScene):
    def construct(self):
        title = Text("Chúng ta nhìn thế giới như thế nào?", font_size=24, color=GREY_B).to_edge(UP)
        frame = make_frame(width=10.0, height=5.5).shift(DOWN * 0.1)
        self.play(FadeIn(title), Create(frame), run_time=1.5)
        self.wait(2.0)
        
        road = ImageMobject("assets/road.png").set_width(10.0).shift(DOWN * 1.8)
        self.play(FadeIn(road), run_time=1.5)
        
        tree = ImageMobject("assets/tree.png").set_height(2.5).shift(LEFT * 3.5 + DOWN * 0.5)
        ped = ImageMobject("assets/pedestrian.png").set_height(1.8).shift(LEFT * 1.2 + DOWN * 0.8)
        car = ImageMobject("assets/car.png").set_height(1.8).shift(RIGHT * 1.5 + DOWN * 0.8)
        sign = ImageMobject("assets/sign.png").set_height(1.8).shift(RIGHT * 3.8 + DOWN * 0.8)
        
        self.play(LaggedStart(
            FadeIn(tree, shift=UP*0.1),
            FadeIn(ped, shift=UP*0.1),
            FadeIn(car, shift=LEFT*0.2),
            FadeIn(sign, shift=UP*0.1),
            lag_ratio=0.3, run_time=2.5
        ))
        
        box_car = SurroundingRectangle(car, color=BLUE_B, buff=0.15, stroke_width=2.5)
        label_car = Text("Xe ô tô", font_size=18, color=BLUE_B).next_to(box_car, UP, buff=0.1)
        
        box_ped = SurroundingRectangle(ped, color=RED, buff=0.15, stroke_width=2.5)
        label_ped = Text("Người đi bộ", font_size=18, color=RED).next_to(box_ped, UP, buff=0.1)
        
        box_tree = SurroundingRectangle(tree, color=GREEN_C, buff=0.15, stroke_width=2.5)
        label_tree = Text("Cây", font_size=18, color=GREEN_C).next_to(box_tree, UP, buff=0.1)
        
        box_sign = SurroundingRectangle(sign, color=YELLOW_C, buff=0.15, stroke_width=2.5)
        label_sign = Text("Biển báo", font_size=18, color=YELLOW_C).next_to(box_sign, UP, buff=0.1)
        
        self.wait(2.5)
        self.play(Create(box_car), FadeIn(label_car), run_time=1.0)
        self.wait(2.5)
        self.play(Create(box_ped), FadeIn(label_ped), run_time=1.0)
        self.wait(2.5)
        self.play(Create(box_tree), FadeIn(label_tree), run_time=1.0)
        self.wait(3.5)
        self.play(Create(box_sign), FadeIn(label_sign), run_time=1.0)
        
        self.wait(5.0)
        self.play(Indicate(box_car, color=BLUE_B), Indicate(box_ped, color=RED), Indicate(box_tree, color=GREEN_C), Indicate(box_sign, color=YELLOW_C), run_time=2.5)
        self.wait(14.0)

class Scene2(MovingCameraScene):
    def construct(self):
        title = Text("Máy tính chỉ nhìn thấy pixels", font_size=24, color=GREY_B).to_edge(UP)
        frame = make_frame(width=10.0, height=5.5).shift(DOWN * 0.1)
        
        car = ImageMobject("assets/car.png").set_height(2.5).shift(DOWN * 0.5)
        
        self.play(FadeIn(title), Create(frame), FadeIn(car), run_time=1.5)
        self.wait(2.5)
        
        self.play(self.camera.frame.animate.scale(0.35).move_to(car.get_center()), run_time=2.5)
        
        pixel_grid = VGroup()
        rows, cols = 6, 8
        cell_size = 0.18
        for r in range(rows):
            for c in range(cols):
                val = np.random.uniform(0.1, 0.9)
                col = interpolate_color(BLACK, BLUE_B, val)
                sq = Square(side_length=cell_size, color="#12253d", stroke_width=0.3)
                sq.set_fill(col, opacity=0.95)
                sq.move_to(car.get_center() + np.array([(c - cols/2)*cell_size, (r - rows/2)*cell_size, 0]))
                pixel_grid.add(sq)
                
        self.play(FadeOut(car), FadeIn(pixel_grid), run_time=2.0)
        self.wait(2.5)
        
        num_grid = VGroup()
        for sq in pixel_grid[::4]: 
            num = DecimalNumber(np.random.uniform(0, 1), num_decimal_places=1, font_size=6, color=WHITE, mob_class=Text)
            num.move_to(sq.get_center())
            num_grid.add(num)
            
        self.play(FadeIn(num_grid), run_time=2.0)
        self.wait(4.0)
        
        self.play(self.camera.frame.animate.scale(1/0.35).move_to(ORIGIN), run_time=2.0)
        self.wait(3.0)

class Scene3(Scene):
    def construct(self):
        title = Text("Machine Learning hoạt động ra sao?", font_size=24, color=GREY_B).to_edge(UP)
        
        nodes = VGroup()
        input_layer = VGroup(*[Circle(radius=0.15, color=BLUE, fill_opacity=0.8).shift(LEFT*2.5 + UP*y) for y in [-1.2, -0.4, 0.4, 1.2]])
        hidden_layer = VGroup(*[Circle(radius=0.15, color=TEAL, fill_opacity=0.8).shift(UP*y) for y in [-1.5, -0.7, 0.1, 0.9, 1.7]])
        output_layer = VGroup(*[Circle(radius=0.15, color=YELLOW, fill_opacity=0.8).shift(RIGHT*2.5 + UP*y) for y in [-0.5, 0.5]])
        
        nodes.add(input_layer, hidden_layer, output_layer)
        
        connections = VGroup()
        for i_node in input_layer:
            for h_node in hidden_layer:
                connections.add(Line(i_node.get_right(), h_node.get_left(), stroke_width=1, color=GRAY, stroke_opacity=0.4))
        for h_node in hidden_layer:
            for o_node in output_layer:
                connections.add(Line(h_node.get_right(), o_node.get_left(), stroke_width=1, color=GRAY, stroke_opacity=0.4))
                
        self.play(FadeIn(title), FadeIn(nodes), FadeIn(connections), run_time=1.5)
        self.wait(2.0)
        
        cat_box = RoundedRectangle(width=1.0, height=1.0, corner_radius=0.1, color=BLUE, fill_opacity=0.2).scale(0.8).shift(LEFT * 4.5 + UP * 0.5)
        cat_img = ImageMobject("assets/cat.png").set_height(0.6).move_to(cat_box.get_center())
        cat_sample = Group(cat_box, cat_img)

        not_cat_box = RoundedRectangle(width=1.0, height=1.0, corner_radius=0.1, color=RED, fill_opacity=0.2).scale(0.8).shift(LEFT * 4.5 + DOWN * 0.5)
        not_cat_img = ImageMobject("assets/not_cat.png").set_height(0.6).move_to(not_cat_box.get_center())
        not_cat_sample = Group(not_cat_box, not_cat_img)

        self.play(FadeIn(cat_sample), FadeIn(not_cat_sample), run_time=1.5)
        self.play(cat_sample.animate.shift(RIGHT * 1.8), not_cat_sample.animate.shift(RIGHT * 1.8), run_time=2.0)
        self.play(FadeOut(cat_sample), FadeOut(not_cat_sample), run_time=1.0)
        self.wait(1.5)
        
        signals = VGroup()
        for _ in range(15):
            line = connections[np.random.randint(len(connections))]
            signal = Dot(color=YELLOW_B, radius=0.06).move_to(line.get_start())
            signals.add(signal)
            self.play(signal.animate.move_to(line.get_end()), run_time=0.4, rate_func=linear)
            
        self.play(FadeOut(signals))
        self.wait(1.5)
        
        accuracy_label = Text("Độ chính xác (Train):", font_size=18, color=GREY_B).shift(DOWN * 2.2 + LEFT * 1.0)
        accuracy_num = DecimalNumber(10, num_decimal_places=0, font_size=24, color=GREEN_C, mob_class=Text).next_to(accuracy_label, RIGHT, buff=0.15)
        percent_sign = Text("%", font_size=24, color=GREEN_C).next_to(accuracy_num, RIGHT, buff=0.05)
        self.play(FadeIn(accuracy_label), FadeIn(accuracy_num), FadeIn(percent_sign), run_time=1.0)
        
        self.play(ChangeDecimalToValue(accuracy_num, 98), run_time=3.5)
        self.wait(2.0)
        
        cat_result_box = RoundedRectangle(width=2.0, height=0.8, corner_radius=0.1, color=GREEN, fill_opacity=0.3).shift(RIGHT * 2.5 + UP * 2.0)
        cat_text = Text("Mèo: 98%", font_size=20, color=GREEN).move_to(cat_result_box.get_center())
        self.play(Create(cat_result_box), Write(cat_text), run_time=1.5)
        self.wait(6.5)

class Scene4(Scene):
    def construct(self):
        title = Text("Thách thức ngoài thế giới thực (Out-of-Distribution)", font_size=22, color=GREY_B).to_edge(UP)
        self.play(FadeIn(title), run_time=1.5)
        self.wait(2.0)
        
        left_box = RoundedRectangle(width=5.0, height=4.2, corner_radius=0.12, color=GRAY_D, fill_opacity=0.3).shift(LEFT * 3.1 + DOWN * 0.2)
        left_title = Text("Huấn luyện (Quen thuộc)", font_size=16, color=WHITE).next_to(left_box, UP, buff=0.1)
        self.play(Create(left_box), FadeIn(left_title), run_time=1.5)
        
        grass = Rectangle(width=4.8, height=0.6, color=GREEN_D, fill_opacity=0.8).move_to(left_box.get_bottom() + UP * 0.4)
        cat_img = ImageMobject("assets/cat.png").set_height(1.4).move_to(left_box.get_center() + DOWN * 0.25)
        cat = Group(grass, cat_img)
        self.play(FadeIn(cat), run_time=1.5)
        self.wait(2.0)
        
        pred_left = Text("Dự đoán: Mèo (99%)", font_size=18, color=GREEN_C).move_to(left_box.get_center() + UP * 1.2)
        check = Text("✓ Nhận diện đúng", font_size=20, color=GREEN).next_to(pred_left, DOWN, buff=0.15)
        self.play(FadeIn(pred_left), FadeIn(check), run_time=1.5)
        self.wait(4.0)
        
        right_box = RoundedRectangle(width=5.0, height=4.2, corner_radius=0.12, color=GRAY_D, fill_opacity=0.3).shift(RIGHT * 3.1 + DOWN * 0.2)
        right_title = Text("Thực tế (Mới lạ / Thay đổi)", font_size=16, color=WHITE).next_to(right_box, UP, buff=0.1)
        self.play(Create(right_box), FadeIn(right_title), run_time=1.5)
        
        snow = Rectangle(width=4.8, height=0.6, color=WHITE, fill_opacity=0.9).move_to(right_box.get_bottom() + UP * 0.4)
        cat_snow = ImageMobject("assets/cat_snow.png").set_height(1.4).move_to(right_box.get_center() + DOWN * 0.25)
        self.play(FadeIn(Group(snow, cat_snow)), run_time=1.5)
        self.wait(2.5)
        
        cat_hidden = ImageMobject("assets/cat_hidden.png").set_height(1.4).move_to(right_box.get_center() + DOWN * 0.25)
        self.play(FadeTransform(cat_snow, cat_hidden), run_time=1.5)
        self.wait(3.0)
        
        pred_right = Text("Dự đoán: Không rõ (92%)", font_size=18, color=RED_C).move_to(right_box.get_center() + UP * 1.2)
        cross = Text("✗ Nhận diện sai", font_size=20, color=RED).next_to(pred_right, DOWN, buff=0.15)
        self.play(FadeIn(pred_right), FadeIn(cross), run_time=1.5)
        self.wait(18.0)

class Scene5(Scene):
    def construct(self):
        title = Text("Structured Representation (Biểu diễn có cấu trúc)", font_size=22, color=GREY_B).to_edge(UP)
        self.play(FadeIn(title), run_time=1.5)
        self.wait(4.0)
        
        car_node = Group(Circle(radius=0.9, color=BLUE_B, fill_opacity=0.2), ImageMobject("assets/car.png").set_height(0.8), Text("Xe ô tô", font_size=16).shift(UP*1.2)).shift(UP * 1.2)
        ped_node = Group(Circle(radius=0.9, color=RED, fill_opacity=0.2), ImageMobject("assets/pedestrian.png").set_height(0.8), Text("Người đi bộ", font_size=16).shift(UP*1.2)).shift(LEFT * 3.2 + DOWN * 1.2)
        road_node = Group(Circle(radius=0.9, color=GRAY, fill_opacity=0.2), ImageMobject("assets/road.png").set_width(1.0), Text("Mặt đường", font_size=16).shift(UP*1.2)).shift(RIGHT * 3.2 + DOWN * 1.2)
        sign_node = Group(Circle(radius=0.9, color=YELLOW_C, fill_opacity=0.2), ImageMobject("assets/sign.png").set_height(0.8), Text("Biển báo", font_size=16).shift(UP*1.2)).shift(DOWN * 1.2)
        
        self.play(FadeIn(car_node), FadeIn(ped_node), FadeIn(road_node), FadeIn(sign_node), run_time=2.0)
        self.wait(4.0)
        
        arrow1 = Arrow(ped_node[0].get_top(), car_node[0].get_left(), color=YELLOW_C, stroke_width=3)
        label1 = Text("Đứng cạnh", font_size=14, color=YELLOW_C).next_to(arrow1.get_center(), UP * 0.5 + LEFT * 0.2)
        
        arrow2 = Arrow(car_node[0].get_right(), road_node[0].get_top(), color=YELLOW_C, stroke_width=3)
        label2 = Text("Di chuyển trên", font_size=14, color=YELLOW_C).next_to(arrow2.get_center(), UP * 0.5 + RIGHT * 0.2)
        
        arrow3 = Arrow(ped_node[0].get_right(), sign_node[0].get_left(), color=YELLOW_C, stroke_width=3)
        label3 = Text("Gần", font_size=14, color=YELLOW_C).next_to(arrow3.get_center(), DOWN * 0.5)
        
        arrow4 = Arrow(sign_node[0].get_right(), road_node[0].get_left(), color=YELLOW_C, stroke_width=3)
        label4 = Text("Nằm cạnh", font_size=14, color=YELLOW_C).next_to(arrow4.get_center(), DOWN * 0.5)
        
        self.play(GrowArrow(arrow1), FadeIn(label1), run_time=1.5)
        self.play(GrowArrow(arrow2), FadeIn(label2), run_time=1.5)
        self.play(GrowArrow(arrow3), FadeIn(label3), run_time=1.5)
        self.play(GrowArrow(arrow4), FadeIn(label4), run_time=1.5)
        self.wait(20.0)

class Scene6(Scene):
    def construct(self):
        title = Text("Khả năng tổng quát hóa có hệ thống (Compositionality)", font_size=22, color=GREY_B).to_edge(UP)
        self.play(FadeIn(title), run_time=1.5)
        self.wait(3.0)
        
        b1 = ImageMobject("assets/lego_red.png").set_height(1.2).shift(LEFT * 2.5 + DOWN * 1.5)
        b2 = ImageMobject("assets/lego_blue.png").set_height(1.2).shift(DOWN * 1.5)
        b3 = ImageMobject("assets/lego_yellow.png").set_height(1.2).shift(RIGHT * 2.5 + DOWN * 1.5)
        self.play(FadeIn(b1), FadeIn(b2), FadeIn(b3), run_time=2.0)
        self.wait(3.0)
        
        self.play(b1.animate.move_to(DOWN * 0.5 + LEFT * 0.6), b2.animate.move_to(DOWN * 0.5 + RIGHT * 0.6), run_time=2.0)
        roof = Polygon(np.array([-1.4, -0.2, 0]), np.array([1.4, -0.2, 0]), np.array([0, 1.0, 0]), color=ORANGE, fill_opacity=0.95)
        self.play(b3.animate.move_to(UP * 0.1), FadeIn(roof), run_time=2.0)
        self.wait(4.0)
        
        truck_bed = b1.animate.move_to(DOWN * 0.5 + LEFT * 0.8)
        truck_cab = b2.animate.move_to(DOWN * 0.2 + RIGHT * 0.8)
        cargo = b3.animate.move_to(UP * 0.4 + LEFT * 0.8)
        
        wheel1 = Circle(radius=0.25, color=BLACK, fill_opacity=1.0).move_to(DOWN * 1.0 + LEFT * 0.8)
        wheel2 = Circle(radius=0.25, color=BLACK, fill_opacity=1.0).move_to(DOWN * 1.0 + RIGHT * 0.8)
        
        self.play(FadeOut(roof), truck_bed, truck_cab, cargo, FadeIn(wheel1), FadeIn(wheel2), run_time=2.5)
        self.wait(15.0)

class Scene7(Scene):
    def construct(self):
        title = Text("Object-Centric Learning", font_size=22, color=GREY_B).to_edge(UP)
        self.play(FadeIn(title), run_time=1.5)
        self.wait(5.0)
        
        car = ImageMobject("assets/car.png").set_height(1.2).shift(LEFT * 3.0 + UP * 1.2)
        ped = ImageMobject("assets/pedestrian.png").set_height(1.2).shift(LEFT * 3.0 + DOWN * 0.2)
        tree = ImageMobject("assets/tree.png").set_height(1.5).shift(LEFT * 3.0 + DOWN * 1.5)
        self.play(FadeIn(car), FadeIn(ped), FadeIn(tree), run_time=2.0)
        self.wait(4.0)
        
        v1 = make_vector([0.9, 0.1, 0.8, 0.2], BLUE_B).shift(RIGHT * 1.5 + UP * 1.2).scale(0.8)
        v2 = make_vector([0.1, 0.9, 0.2, 0.7], RED).shift(RIGHT * 1.5 + DOWN * 0.2).scale(0.8)
        v3 = make_vector([0.3, 0.2, 0.9, 0.1], GREEN_C).shift(RIGHT * 1.5 + DOWN * 1.5).scale(0.8)
        
        l1 = Text("Vector 1 (Xe ô tô)", font_size=16, color=BLUE_B).next_to(v1, RIGHT, buff=0.2)
        l2 = Text("Vector 2 (Người đi bộ)", font_size=16, color=RED).next_to(v2, RIGHT, buff=0.2)
        l3 = Text("Vector 3 (Cây)", font_size=16, color=GREEN_C).next_to(v3, RIGHT, buff=0.2)
        
        a1 = Arrow(car.get_right(), v1.get_left(), color=BLUE_B, stroke_width=3)
        a2 = Arrow(ped.get_right(), v2.get_left(), color=RED, stroke_width=3)
        a3 = Arrow(tree.get_right(), v3.get_left(), color=GREEN_C, stroke_width=3)
        
        self.play(GrowArrow(a1), FadeIn(v1), FadeIn(l1), run_time=1.5)
        self.play(GrowArrow(a2), FadeIn(v2), FadeIn(l2), run_time=1.5)
        self.play(GrowArrow(a3), FadeIn(v3), FadeIn(l3), run_time=1.5)
        self.wait(12.0)

class Scene8(Scene):
    def construct(self):
        title = Text("Từ Feature Map đến Slots", font_size=22, color=GREY_B).to_edge(UP)
        self.play(FadeIn(title), run_time=1.5)
        self.wait(2.0)
        
        mesh = NumberPlane(
            x_range=[-3, 0, 0.5],
            y_range=[-2, 2, 0.5],
            background_line_style={"stroke_color": TEAL, "stroke_width": 1.5, "stroke_opacity": 0.3}
        ).shift(LEFT * 2.8 + DOWN * 0.2)
        mesh_label = Text("Bản đồ đặc trưng (Feature Map)", font_size=16, color=TEAL).next_to(mesh, UP, buff=0.15)
        self.play(Create(mesh), FadeIn(mesh_label), run_time=2.0)
        self.wait(3.0)
        
        slots = VGroup()
        for i, y in enumerate([1.2, -0.2, -1.6]):
            slot = RoundedRectangle(width=2.5, height=0.9, corner_radius=0.1, color=GRAY_C, stroke_width=2.5)
            slot.shift(RIGHT * 2.5 + UP * y)
            label = Text(f"Slot {i+1} [Trống]", font_size=16, color=GRAY_B).move_to(slot.get_center())
            slots.add(VGroup(slot, label))
            
        self.play(LaggedStart(*[FadeIn(s, shift=UP*0.1) for s in slots], lag_ratio=0.3, run_time=2.5))
        self.wait(3.0)
        
        flows = VGroup()
        for s in slots:
            flow = Arrow(mesh.get_right(), s[0].get_left(), color=TEAL, stroke_width=2.5)
            flows.add(flow)
            
        self.play(LaggedStart(*[GrowArrow(f) for f in flows], lag_ratio=0.2, run_time=2.0))
        self.wait(8.0)

class Scene9(Scene):
    def construct(self):
        title = Text("Cơ chế cạnh tranh (Competitive Attention)", font_size=22, color=GREY_B).to_edge(UP)
        self.play(FadeIn(title), run_time=1.5)
        self.wait(4.0)
        
        s1 = RoundedRectangle(width=1.8, height=0.8, corner_radius=0.1, color=BLUE_B, stroke_width=3).shift(LEFT*2.8 + UP*1.8)
        s1_lbl = Text("Slot 1 (Xe)", font_size=14, color=BLUE_B).move_to(s1.get_center())
        s2 = RoundedRectangle(width=1.8, height=0.8, corner_radius=0.1, color=RED, stroke_width=3).shift(UP*1.8)
        s2_lbl = Text("Slot 2 (Người)", font_size=14, color=RED).move_to(s2.get_center())
        s3 = RoundedRectangle(width=1.8, height=0.8, corner_radius=0.1, color=GREEN_C, stroke_width=3).shift(RIGHT*2.8 + UP*1.8)
        s3_lbl = Text("Slot 3 (Cây)", font_size=14, color=GREEN_C).move_to(s3.get_center())
        
        slots = VGroup(s1, s1_lbl, s2, s2_lbl, s3, s3_lbl)
        self.play(FadeIn(slots), run_time=2.0)
        self.wait(3.0)
        
        obj_car = ImageMobject("assets/car.png").set_height(1.0).shift(LEFT*2.8 + DOWN*1.8)
        obj_ped = ImageMobject("assets/pedestrian.png").set_height(1.0).shift(DOWN*1.8)
        obj_tree = ImageMobject("assets/tree.png").set_height(1.2).shift(RIGHT*2.8 + DOWN*1.8)
        
        objs = Group(obj_car, obj_ped, obj_tree)
        self.play(FadeIn(objs), run_time=2.0)
        self.wait(3.0)
        
        lines = VGroup()
        for slot in [s1, s2, s3]:
            for obj in [obj_car, obj_ped, obj_tree]:
                line = Line(slot.get_bottom(), obj.get_top(), stroke_width=1.5, color=YELLOW_C, stroke_opacity=0.3)
                lines.add(line)
        self.play(Create(lines), run_time=2.0)
        self.wait(5.0)
        
        strong_lines = VGroup(
            Line(s1.get_bottom(), obj_car.get_top(), stroke_width=4.5, color=BLUE_B, stroke_opacity=0.9),
            Line(s2.get_bottom(), obj_ped.get_top(), stroke_width=4.5, color=RED, stroke_opacity=0.9),
            Line(s3.get_bottom(), obj_tree.get_top(), stroke_width=4.5, color=GREEN_C, stroke_opacity=0.9)
        )
        
        self.play(FadeOut(lines), Create(strong_lines), run_time=2.5)
        self.wait(12.0)

class Scene10(Scene):
    def construct(self):
        title = Text("Từ Grid đến Set Representation", font_size=22, color=GREY_B).to_edge(UP)
        self.play(FadeIn(title), run_time=1.5)
        self.wait(2.0)
        
        grid = NumberPlane(
            x_range=[-2, 2, 0.5],
            y_range=[-1.5, 1.5, 0.5],
            background_line_style={"stroke_color": TEAL, "stroke_width": 2, "stroke_opacity": 0.5}
        ).scale(0.65).shift(LEFT * 3.0 + DOWN * 0.2)
        grid_lbl = Text("Lưới không gian (Grid)", font_size=16, color=TEAL).next_to(grid, UP, buff=0.15)
        
        self.play(Create(grid), FadeIn(grid_lbl), run_time=2.0)
        self.wait(3.0)
        
        arrow = Arrow(LEFT * 0.6, RIGHT * 0.6, color=YELLOW_C, stroke_width=4.5).shift(DOWN * 0.2)
        arrow_lbl = Text("Slot Attention", font_size=14, color=YELLOW_C).next_to(arrow, UP, buff=0.1)
        self.play(GrowArrow(arrow), FadeIn(arrow_lbl), run_time=1.5)
        self.wait(3.0)
        
        set_text = Text(
            "S = { v1, v2, v3 }",
            font_size=36,
            color=WHITE
        ).shift(RIGHT * 3.0 + DOWN * 0.2)
        set_lbl = Text("Tập hợp Vector (Set)", font_size=16, color=WHITE).next_to(set_text, UP, buff=0.4)
        
        self.play(Write(set_text), FadeIn(set_lbl), run_time=2.0)
        self.wait(8.0)

class Scene11(Scene):
    def construct(self):
        title = Text("Thành công trên dữ liệu nhân tạo (CLEVR)", font_size=22, color=GREY_B).to_edge(UP)
        frame = make_frame(width=10.0, height=5.5).shift(DOWN * 0.1)
        self.play(FadeIn(title), Create(frame), run_time=1.5)
        self.wait(3.0)
        
        sphere = Circle(radius=0.55, color=RED, fill_opacity=0.9).shift(LEFT * 2.5 + DOWN * 0.5)
        cube = Square(side_length=1.1, color=BLUE, fill_opacity=0.9).shift(DOWN * 0.5)
        cylinder = RoundedRectangle(width=0.8, height=1.3, corner_radius=0.1, color=YELLOW, fill_opacity=0.9).shift(RIGHT * 2.5 + DOWN * 0.4)
        
        self.play(LaggedStart(FadeIn(sphere), FadeIn(cube), FadeIn(cylinder), lag_ratio=0.3, run_time=2.5))
        self.wait(5.0)
        
        mask1 = Circle(radius=0.62, color=RED, stroke_width=4.5).move_to(sphere)
        mask2 = Square(side_length=1.2, color=BLUE, stroke_width=4.5).move_to(cube)
        mask3 = RoundedRectangle(width=0.9, height=1.4, corner_radius=0.1, color=YELLOW, stroke_width=4.5).move_to(cylinder)
        
        lbl_mask = Text("Phân vùng không giám sát", font_size=18, color=GREEN_C).next_to(frame, DOWN, buff=0.18)
        
        self.play(Create(mask1), Create(mask2), Create(mask3), FadeIn(lbl_mask), run_time=2.5)
        self.wait(8.0)

class Scene12(Scene):
    def construct(self):
        title = Text("Nhưng thế giới thực phức tạp hơn", font_size=22, color=GREY_B).to_edge(UP)
        self.play(FadeIn(title), run_time=1.5)
        self.wait(2.0)
        
        left_box = RoundedRectangle(width=5.0, height=4.2, corner_radius=0.12, color=GRAY_D, fill_opacity=0.3).shift(LEFT * 3.1 + DOWN * 0.2)
        left_title = Text("Mô phỏng (Đơn giản)", font_size=16, color=WHITE).next_to(left_box, UP, buff=0.1)
        self.play(Create(left_box), FadeIn(left_title), run_time=1.5)
        
        sphere = Circle(radius=0.6, color=RED, fill_opacity=0.9).move_to(left_box.get_center() + DOWN * 0.3)
        self.play(FadeIn(sphere), run_time=1.5)
        self.wait(3.0)
        
        right_box = RoundedRectangle(width=5.0, height=4.2, corner_radius=0.12, color=GRAY_D, fill_opacity=0.3).shift(RIGHT * 3.1 + DOWN * 0.2)
        right_title = Text("Thế giới thực (Phức tạp)", font_size=16, color=WHITE).next_to(right_box, UP, buff=0.1)
        self.play(Create(right_box), FadeIn(right_title), run_time=1.5)
        
        real_car = ImageMobject("assets/car_realistic.png").set_height(2.0).move_to(right_box.get_center() + DOWN * 0.2)
        self.play(FadeIn(real_car), run_time=2.0)
        self.wait(5.0)
        
        fail_mask = Polygon(
            right_box.get_center() + np.array([-1.2, -0.6, 0]),
            right_box.get_center() + np.array([1.3, -0.6, 0]),
            right_box.get_center() + np.array([0.8, 0.4, 0]),
            right_box.get_center() + np.array([-1.0, 0.6, 0]),
            color=RED, stroke_width=3, fill_opacity=0.15
        )
        fail_lbl = Text("Mặt nạ phân vùng bị lỗi/nhiễu", font_size=14, color=RED).next_to(right_box.get_bottom(), UP, buff=0.18)
        
        self.play(Create(fail_mask), FadeIn(fail_lbl), run_time=2.0)
        self.wait(10.0)

class Scene13(Scene):
    def construct(self):
        title = Text("Chuyển sang phần tiếp theo", font_size=24, color=GREY_B).to_edge(UP)
        self.play(FadeIn(title), run_time=1.5)
        self.wait(2.0)
        
        start_pt = LEFT * 3.5 + DOWN * 0.5
        end_pt = RIGHT * 3.5 + DOWN * 0.5
        bridge = Line(start_pt, end_pt, color=GRAY, stroke_width=5)
        lbl_start = Text("Dữ liệu nhân tạo\\n(Đơn giản)", font_size=16, color=WHITE).next_to(start_pt, DOWN, buff=0.15)
        lbl_end = Text("Dữ liệu thực tế\\n(Phức tạp)", font_size=16, color=WHITE).next_to(end_pt, DOWN, buff=0.15)
        
        self.play(Create(bridge), FadeIn(lbl_start), FadeIn(lbl_end), run_time=2.5)
        self.wait(3.0)
        
        question = Text("?", font_size=48, color=YELLOW_C, weight=BOLD).move_to(DOWN * 0.1)
        self.play(FadeIn(question, shift=UP * 0.2), Flash(question, color=YELLOW_C, flash_radius=0.7), run_time=2.0)
        self.wait(4.0)
        
        slogan = Text("Từ điểm ảnh đến đối tượng, từ đối tượng đến suy luận.", font_size=26, color=WHITE, weight=BOLD).shift(UP * 1.5)
        self.play(Write(slogan), run_time=3.5)
        self.wait(5.0)
"""

with open("scene.py", "w", encoding="utf-8") as f:
    f.write(original_part)
    f.write(new_scenes)

print("Updated scene.py successfully!")
