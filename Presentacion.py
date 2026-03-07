from manim import *
from manim_slides import Slide

def ExamplePair(self):
        # ------------------ TÍTULO ------------------
        titulo = Text("Ejemplo no bien fundado")
        
        # ------------------ ECUACIONES ------------------
        eq1 = MathTex(r"X = \{Y, Z\}")
        eq2 = MathTex(r"Y = \{0\}")
        eq3 = MathTex(r"Z = \{0, X\}")
        
        # ------------------ SISTEMA IZQUIERDA ------------------
        sistema = VGroup(eq1, eq2, eq3)
        sistema.arrange(DOWN, aligned_edge=LEFT)
        sistema.to_edge(LEFT)
        
        # ------------------ FLECHA ------------------
        flecha = Arrow(LEFT, RIGHT).scale(1.2)
        flecha.next_to(sistema, RIGHT, buff=0.5)
        
        # ------------------ ECUACIONES ------------------
        q_actual = MathTex(
            "X", "=", r"\{",
            "Y", ",",
            "Z",
            r"\}"
        ).next_to(flecha, RIGHT, buff=0.5)      
        
        q2 = MathTex(
            "X", "=", r"\{",
            "Y", ",",
            r"\{",
            "0", ",",
            "X",
            r"\}",
            r"\}"
        ).next_to(flecha, RIGHT, buff=0.5)
        
        q3 = MathTex(
            "X", "=", r"\{",
            r"\{",
            "0",
            r"\}", ",",
            r"\{",
            "0", ",",
            "X",
            r"\}",
            r"\}"
        ).next_to(flecha, RIGHT, buff=0.5)

        pair = MathTex(r"X = \langle 0,X \rangle")
        
        # ========== GRAFO PAR ==========
        altura_grafo = DOWN * 0.7
        vertices = [
            "X",
            "{0}",
            "{0,X}",
            "0",
        ]

        edges = [
            ("X", "{0}"),
            ("{0}", "0"),
            ("{0,X}", "0")
        ]


        layout = {
            "X": UP * 2,
            "{0}": LEFT * 2,
            "{0,X}": RIGHT * 2,
            "0": DOWN * 2,
        }

        edge_config = {
            "tip_config": {
                "tip_length": 0.15, "tip_width": 0.15
            }
        }

        g = DiGraph(
            vertices,
            edges,
            layout=layout,
            labels=False,
            edge_config=edge_config
        )

        g.scale(1.1)
        g.shift(ORIGIN + altura_grafo)

        # -------- LABELS MATEMÁTICAS --------
        label_X = MathTex(r"X = \langle 0,X \rangle")
        label_0set = MathTex(r"\{0\}")
        label_0X = MathTex(r"\{0,X\}")
        label_0 = MathTex("0")

        # Posicionarlas por fuera de los nodos
        label_X.next_to(g["X"], RIGHT, buff=0.2)
        label_0set.next_to(g["{0}"], LEFT, buff=0.2)
        label_0X.next_to(g["{0,X}"], RIGHT, buff=0.2)
        label_0.next_to(g["0"], DOWN, buff=0.2)

        # Direcciones entre nodos
        dir_X_to_Z = g["{0,X}"].get_center() - g["X"].get_center()
        dir_Z_to_X = -dir_X_to_Z

        # Puntos en el borde
        start1 = g["X"].get_boundary_point(dir_X_to_Z)
        end1 = g["{0,X}"].get_boundary_point(dir_Z_to_X)

        start2 = g["{0,X}"].get_boundary_point(dir_Z_to_X)
        end2 = g["X"].get_boundary_point(dir_X_to_Z)

        # Arcos
        arc1 = ArcBetweenPoints(start1, end1, angle=0.6)
        arc2 = ArcBetweenPoints(start2, end2, angle=0.6)

        arc1.add_tip(tip_length=0.15, tip_width= 0.15)
        arc2.add_tip(tip_length=0.15, tip_width= 0.15)

        root = g["X"]
        
        # Animaciones --------
        
        self.play(Write(titulo))
        self.next_slide() 
        
        self.play(
            titulo.animate.to_edge(UP)
        )
        
        self.play(LaggedStart(*[Write(eq) for eq in sistema], lag_ratio=0.2))
        self.next_slide() 

        self.play(GrowArrow(flecha))
        self.play(TransformFromCopy(eq1, q_actual))
        self.next_slide() 
        
        self.play(
            Indicate(q_actual[5], color=PURE_MAGENTA),
            Indicate(eq3, color=PURE_MAGENTA)
        )
        self.next_slide() 

        self.play(TransformMatchingTex(q_actual, q2))
        q_actual = q2
        self.next_slide() 
        
        self.play(
            Indicate(q_actual[3], color=PURE_MAGENTA),
            Indicate(eq2, color=PURE_MAGENTA)
        )
        self.next_slide() 

        self.play(TransformMatchingTex(q_actual, q3))
        q_actual = q3
        self.next_slide() 

        self.play(TransformMatchingTex(q_actual, pair))
        q_actual = pair
        self.next_slide() 

        self.play(
            FadeOut(sistema),
            FadeOut(flecha),
            q_actual.animate.to_edge(LEFT)
        )
        self.next_slide() 

        self.play(FadeIn(root, scale=0.5),
                    TransformMatchingTex(q_actual, label_X),
                    root.animate.scale(1.2)
                )
        self.next_slide() 

        # Primera arista + nodo {0}
        self.play(
            Create(g.edges[("X", "{0}")]),
            FadeIn(g["{0}"], scale=0.5),
            FadeIn(label_0set)
        )
        self.next_slide() 

        # Nodo {0,X} + arcos
        self.play(
            FadeIn(g["{0,X}"], scale=0.5),
            FadeIn(label_0X),
            Create(arc1),
            Create(arc2)
        )
        self.next_slide() 

        # Nodo 0 + aristas finales
        self.play(
            Create(g.edges[("{0}", "0")]),
            Create(g.edges[("{0,X}", "0")]),
            FadeIn(g["0"], scale=0.5),
            FadeIn(label_0)
        )
        
        self.next_slide()
        self.wipe(self.mobjects, direction=UP)


def EstructuraProposicion(self):
        titulo = Text("¿Qué vamos a modelar?")

        self.play(Write(titulo))
        self.next_slide() 

        texto = MathTex(r"(q)\quad p\ \text{no cumple} \ E")

        self.play(titulo.animate.to_edge(UP), Write(texto))
        self.next_slide() 

        # Ecuación separada en partes
        eq = MathTex(
            "q", "=", r"\langle", "E", ",", "p", ",", "0", r"\rangle"
        )

        titulo_como = Text("¿Cómo vamos a modelar?").move_to(titulo)

        eq.scale(1.3)

        self.play(
            Write(eq),
            texto.animate.to_edge(UL + DOWN*2),
            Transform(titulo, titulo_como)
        )
        self.next_slide() 

        # Colores
        eq[0].set_color(RED)      # q
        eq[3].set_color(ORANGE)   # E
        eq[5].set_color(BLUE)     # p
        eq[7].set_color(PINK)     # 0

        # Etiquetas
        predicado = Text("Predicado", color=ORANGE).scale(0.6)
        sujeto = Text("Sujeto", color=BLUE).scale(0.6)
        valor = Text("Valor", color=PINK).scale(0.6)
        proposicion = Text("Proposición", color=RED).scale(0.6)

        predicado.next_to(eq[3], UP, buff=1.2).shift(LEFT*0.2)
        sujeto.next_to(eq[5], DOWN, buff=1.2).shift(RIGHT*0.2)
        valor.next_to(eq[7], UP, buff=1.2).shift(RIGHT*0.2)
        proposicion.next_to(eq[0], DOWN, buff=1.2).shift(LEFT*0.2)

        # Líneas con puntito
        line_pred = Line(predicado.get_bottom(), eq[3].get_top(), buff=0.05)
        line_val = Line(valor.get_bottom(), eq[7].get_top(), buff=0.05)
        line_prop = Line(proposicion.get_top(), eq[0].get_bottom(), buff=0.05)
        line_suj = Line(sujeto.get_top(), eq[5].get_bottom(), buff=0.05)

        self.play(
            *[FadeToColor(eq[i], eq[i].get_color()) for i in [0,3,5,7]],
            FadeIn(predicado), Create(line_pred),
            FadeIn(sujeto), Create(line_suj),
            FadeIn(valor), Create(line_val),
            FadeIn(proposicion), Create(line_prop),
        )

        self.next_slide()
        self.wipe(self.mobjects, direction=UP)


def EjemplosEstructura(self):

        # =========================
        #        EJEMPLOS
        # =========================

        texto_par = MathTex(
            r"(q)\quad \text{2 es par}"
        ).scale(0.8)

        texto_binario = MathTex(
            r"(q)\quad p_1\ y \ p_2 \ \text{son falsas}"
        ).scale(0.8)

        texto_self = MathTex(
            r"(q)\quad q\ \text{no es verdadera}"
        ).scale(0.8)

        eq_par = MathTex(
            "q", "=", r"\langle", "es\_par", ",", "2", ",", "1", r"\rangle"
        )

        eq_binario = MathTex(
            "q", "=", r"\langle", "es\_falso", ",", "p_1", ",","p_2", ",", "1", r"\rangle"
        )

        eq_self = MathTex(
            "q", "=", r"\langle", "es\_verdadera", ",", "q", ",", "0", r"\rangle"
        )

        ej1 = VGroup(texto_par, eq_par).arrange(DOWN, buff=0.3)
        ej2 = VGroup(texto_binario, eq_binario).arrange(DOWN, buff=0.3)
        ej3 = VGroup(texto_self, eq_self).arrange(DOWN, buff=0.3)

        ejemplos = VGroup(ej1, ej2, ej3).arrange(DOWN, buff=0.8)

        self.play(FadeIn(ejemplos))

        self.next_slide()
        self.wipe(self.mobjects, direction=UP)

        
def Pipeline(self):
        # ------------------ ECUACIONES ------------------
        eq1 = MathTex(r"q = \{E_{-}, Epp0\}")
        eq2 = MathTex(r"E_{-} = \{E\}")
        eq3 = MathTex(r"Epp0 = \{E, pp0\}")
        eq4 = MathTex(r"pp0 = \{p_{-}, p0\}")
        eq5 = MathTex(r"p0 = \{p, 0\}")
        eq6 = MathTex(r"p_{-} = \{p\}")

        # ------------------ TÍTULO ------------------
        titulo = Text("Visualización en Hypersets")
        self.play(Write(titulo))
        titulo.to_edge(UP)

        # ------------------ SISTEMA IZQUIERDA ------------------
        sistema = VGroup(eq1, eq2, eq3, eq4, eq5, eq6)
        sistema.arrange(DOWN, aligned_edge=LEFT)
        sistema.to_edge(LEFT)

        self.play(LaggedStart(*[Write(eq) for eq in sistema], lag_ratio=0.2))
        self.next_slide() 

        # ------------------ FLECHA ------------------
        flecha = Arrow(LEFT, RIGHT).scale(1.2)
        flecha.next_to(sistema, RIGHT, buff=0.5)

        self.play(GrowArrow(flecha))
        self.next_slide() 

        # ------------------ ECUACIONES ------------------
        solucion = MathTex(
            "q", "=", r"\{",
            r"\{E\}", ",",
            r"\{",
            r"E", ",",
            r"\{",
            r"\{p\}", ",",
            r"\{p,0\}",
            r"\}",
            r"\}",
            r"\}"
        ).next_to(flecha, RIGHT, buff=0.5)

        self.play(Write(solucion))
        self.next_slide() 

        double_pair = MathTex(
            r"q = \langle E, \langle p, 0 \rangle\rangle",
            color= PURE_MAGENTA
        ).next_to(flecha, RIGHT, buff=0.5)

        self.play(TransformMatchingTex(solucion, double_pair))
        self.next_slide() 

        basic_terna = MathTex(
            r"q = \langle E, p, 0 \rangle",
            color= PURE_MAGENTA
        ).next_to(flecha, RIGHT, buff=0.5)

        self.play(TransformMatchingTex(double_pair, basic_terna))
        self.next_slide() 
        
        self.play(
            FadeOut(sistema),
            FadeOut(flecha),
            basic_terna.animate.to_edge(LEFT)
        )

        # Grafo
        vertices = list(range(10))

        edges = [
            (0,1),
            (0,2),
            (1,7),
            (2,7),
            (2,3),
            (3,5),
            (3,4),
            (4,9),
            (5,9),
            (5,6),
            (6,8),
        ]

        layout = {
            0:  [0, 2, 0],      
            1:  [-0.5, 1, 0],
            2:  [0.5, 1, 0],
            7:  [-0.5, 0, 0],
            3:  [1, 0, 0],
            5:  [1.5, -1, 0],
            4:  [0.5, -1, 0],
            6:  [1.5, -2, 0],
            8:  [1.5, -3, 0],
            9:  [0.5, -2, 0],
        }
        vertex_config = {
            "color": PURE_MAGENTA,
        }

        edge_config = {
            "stroke_width": 2,
            "tip_config": {
                "tip_length": 0.15,
                "tip_width": 0.15
            },
            "color": PURE_MAGENTA,
        }

        g = DiGraph(
            vertices,
            edges,
            layout=layout,
            labels=False,
            edge_config= edge_config,
            vertex_config= vertex_config,
        )

        root_text = MathTex(r"q = \langle E, p, 0 \rangle", color= PURE_MAGENTA)
        root_text.next_to(g[0], RIGHT, buff=0.3)

        E_text = MathTex(r"\{ E\}").scale(0.8)
        E_text.next_to(g[1], LEFT, buff=0.2)

        e_text = MathTex(r"E").scale(0.8)
        e_text.next_to(g[7], DOWN, buff=0.2)

        eqp0_text = MathTex(r"\{ E, \langle p, 0 \rangle\}").scale(0.8)
        eqp0_text.next_to(g[2], RIGHT, buff=0.2)

        subgraph_text = MathTex(r"\langle p, 0 \rangle")
        subgraph_text.next_to(g[3], RIGHT, buff=0.2)

        p_text = MathTex(r"\{ p \}").scale(0.8)
        p_text.next_to(g[4], LEFT, buff=0.2)

        P_text = MathTex(r"\{ p, 0\}").scale(0.8)
        P_text.next_to(g[5], RIGHT, buff=0.2)

        C_text = MathTex(r"\{0\}").scale(0.8)
        C_text.next_to(g[6], RIGHT, buff=0.2)

        c_text = MathTex(r"0").scale(0.8)
        c_text.next_to(g[8], DOWN, buff=0.2)

        final_text = MathTex(r"p")
        final_text.next_to(g[9], LEFT, buff=0.2)

        spoiler_text = MathTex(r"G_p")
        spoiler_text.next_to(g[9], DOWN, buff=0.2)

        self.play(FadeIn(g[0]),
            TransformMatchingTex(basic_terna, root_text)
        )
        self.next_slide() 

        # todos los vértices + todas las aristas juntos
        self.play(
            *[FadeIn(v) for k, v in g.vertices.items() if k != 0],
            *[Create(e) for e in g.edges.values()],
            FadeIn(final_text),
            FadeIn(subgraph_text),
            FadeIn(eqp0_text),
            FadeIn(E_text),
            FadeIn(e_text),
            FadeIn(C_text),
            FadeIn(c_text),
            FadeIn(P_text),
            FadeIn(p_text),
            FadeIn(spoiler_text),
            run_time=2
        )

        self.next_slide()
        self.wipe(self.mobjects, direction=UP)


def LiarEq(self):
        # ------------------ TÍTULO ------------------
        titulo = Text("Autorreferencia")
        self.play(Write(titulo))
        self.play(titulo.animate.to_edge(UP))

        basic_terna = MathTex(
            r"q = \langle E, q, 0 \rangle",
            color= PURE_MAGENTA
        )
        self.add(basic_terna)
        self.next_slide() 
        
        self.play(basic_terna.animate.to_corner(UL * 2))

        # Grafo
        vertices = list(range(9))

        edges = [
            (0,1),
            (0,2),
            (1,7),
            (2,7),
            (2,3),
            (3,5),
            (3,4),
            (5,6),
            (6,8),
        ]

        layout = {
            0:  [0, 2, 0],    
            1:  [-0.5, 1, 0],
            2:  [0.5, 1, 0],
            7:  [-0.5, 0, 0],
            3:  [1, 0, 0],
            5:  [1.5, -1, 0],
            4:  [0.5, -1, 0],
            6:  [1.5, -2, 0],
            8:  [1.5, -3, 0],
        }

        vertex_config = {
            "color": PURE_MAGENTA,
        }

        edge_config = {
            "stroke_width": 2,
            "tip_config": {
                "tip_length": 0.15,
                "tip_width": 0.15
            },
            "color": PURE_MAGENTA,
        }

        g = DiGraph(
            vertices,
            edges,
            layout=layout,
            labels=False,
            edge_config= edge_config,
            vertex_config= vertex_config,
        )

        root_text = MathTex(r"q = \langle E, q, 0 \rangle", color= PURE_MAGENTA)
        root_text.next_to(g[0], RIGHT, buff=0.3)

        e_text = MathTex(r"E").scale(0.8)
        e_text.next_to(g[7], RIGHT, buff=0.2)

        subgraph_text = MathTex(r"\langle q, 0 \rangle").scale(0.6)
        subgraph_text.next_to(g[3], RIGHT, buff=0.2)

        c_text = MathTex(r"0").scale(0.6)
        c_text.next_to(g[8], DOWN, buff=0.2)

        # Direcciones entre nodos
        dir_4_to_0 = g[0].get_center() - g[4].get_center()
        dir_5_to_0 = g[0].get_center() - g[5].get_center()

        # Puntos en el borde
        start1 = g[4].get_center()
        start2 = g[5].get_center()
        end1 = g[0].get_boundary_point(-dir_4_to_0)
        end2 = g[0].get_boundary_point(-dir_5_to_0)

        # Arcos
        arc1 = ArcBetweenPoints(start1, end1, angle=-2.5,
                                stroke_width=2,
                                color=PURE_MAGENTA
                                )
        arc2 = ArcBetweenPoints(start2, end2, angle=-3.5,
                                stroke_width=2,
                                color=PURE_MAGENTA
                                )

        arc1.add_tip(tip_length=0.15, tip_width= 0.15)
        arc2.add_tip(tip_length=0.15, tip_width= 0.15)
        
        self.next_slide() 
        
        # todos los vértices + todas las aristas juntos
        self.play(
            Create(g),
            Create(arc1),
            Create(arc2),
            TransformMatchingTex(basic_terna, root_text),
            FadeIn(subgraph_text),
            FadeIn(e_text),
            FadeIn(c_text),
            run_time=2
        )

        self.next_slide()
        self.wipe(self.mobjects, direction=UP)

        
def DualSystem(self):
        rosa = PURE_MAGENTA
        amarillo = PURE_YELLOW
        # ------------------ TÍTULO ------------------
        titulo = Text("Referencia mutua")
        self.play(Write(titulo))
        self.play(titulo.animate.to_edge(UP))

        root_text = MathTex(r"q = \langle E, p, 0 \rangle", color=rosa)
        self.add(root_text)

        final_text = MathTex(r"p = \langle E, q, 1 \rangle", color=amarillo)
        final_text.next_to(root_text, DOWN, aligned_edge=LEFT)
        self.add(final_text)
        self.next_slide() 

        sistema= VGroup(root_text, final_text)
        self.play(sistema.animate.to_corner(UL * 2))

        # Grafo
        vertices = list(range(18))

        edges = [
            (0,1),(0,2),(1,14),(2,14),(2,3),
            (3,5),(3,4),(4,7),(4,6),(5,7),
            (6,15),(7,8),(7,9),(8,16),(9,16),
            (9,10),(10,12),(10,11),
            (11,13),(13,17),
        ]

        layout = {
            0:  [0, 4, 0],      

            1:  [-0.5, 3, 0],
            2:  [0.5, 3, 0],

            14: [-0.5, 2, 0],
            3:  [1, 2, 0],

            5:  [1.5, 1, 0],
            4:  [0.5, 1, 0],

            7:  [2, 0, 0],
            8:  [1.5, -1, 0],
            9:  [2.5, -1, 0],
            6:  [0.5, 0, 0],

            16: [1.5, -2, 0],
            10: [3, -2, 0],
            15: [0.5, -1, 0],

            12: [2.5, -3, 0],
            11: [3.5, -3, 0],

            13: [3.5, -4, 0],
            17: [3.5, -5, 0],
        }

        vertex_config = {
            0: {"color": rosa},
            1: {"color": rosa},
            2: {"color": rosa},
            14: {"color": rosa},
            3 : {"color": rosa},
            15: {"color": rosa},
            6: {"color": rosa},
            5: {"color": rosa},
            4: {"color": rosa},

            7: {"color": amarillo},
            8: {"color": amarillo},
            9: {"color": amarillo},
            16: {"color": amarillo},
            10: {"color": amarillo},
            12: {"color": amarillo},
            11: {"color": amarillo},
            13: {"color": amarillo},
            17: {"color": amarillo},
        }

        edge_config = {
            "stroke_width": 2,
            "tip_config": {"tip_length": 0.15, "tip_width": 0.15},

            # Rosa 
            (0,1): {"color": rosa},
            (0,2): {"color": rosa},
            (1,14): {"color": rosa},
            (2,14): {"color": rosa},
            (2,3): {"color": rosa},
            (3,5): {"color": rosa},
            (3,4): {"color": rosa},
            (4,7): {"color": rosa},
            (4,6): {"color": rosa},
            (5,7): {"color": rosa},
            (6,15): {"color": rosa},

            # Amarillo

            (7,8): {"color": amarillo},
            (7,9): {"color": amarillo},
            (8,16): {"color": amarillo},
            (9,16): {"color": amarillo},
            (9,10): {"color": amarillo},
            (10,12): {"color": amarillo},
            (10,11): {"color": amarillo},
            (11,13): {"color": amarillo},
            (13,17): {"color": amarillo},
        }

        g = DiGraph(
            vertices,
            edges,
            layout=layout,
            labels=False,
            vertex_config=vertex_config,
            edge_config=edge_config,
        )

        g.scale(0.6)

        label_q = MathTex(r"q = \langle E, p, 0 \rangle", color=rosa).scale(0.6)
        label_q.next_to(g[0], RIGHT, buff=0.2)

        label_p = MathTex(r"p = \langle E, q, 1 \rangle", color=amarillo).scale(0.6)
        label_p.next_to(g[7], RIGHT, buff=0.2)

        label_0 = MathTex(r"0").scale(0.6)
        label_0.next_to(g[15], DOWN, buff=0.2)

        label_1 = MathTex(r"1").scale(0.6)
        label_1.next_to(g[17], DOWN, buff=0.2)

        label_E1 = MathTex(r"E").scale(0.6)
        label_E1.next_to(g[14], DOWN, buff=0.2)

        label_E2 = MathTex(r"E").scale(0.6)
        label_E2.next_to(g[16], DOWN, buff=0.2)

        # Direcciones entre nodos
        dir_X_to_Z = g[12].get_center() - g[0].get_center()
        dir_Z_to_X = -dir_X_to_Z

        # Puntos en el borde
        start1 = g[12].get_boundary_point(dir_X_to_Z)
        end1 = g[0].get_boundary_point(dir_Z_to_X)

        start2 = g[11].get_boundary_point(dir_X_to_Z)
        end2 = g[0].get_boundary_point(dir_Z_to_X)

        # Arcos
        arc1 = ArcBetweenPoints(start1, end1, angle=-2.5,
                                stroke_width=2,
                                stroke_color= PURE_YELLOW
                                )
        arc2 = ArcBetweenPoints(start2, end2, angle=-3,
                                stroke_width=2,
                                stroke_color= PURE_YELLOW
                                )

        arc1.add_tip(tip_length=0.1, tip_width= 0.1)
        arc2.add_tip(tip_length=0.1, tip_width= 0.1)

        self.play(Create(g),
                    TransformMatchingTex(root_text, label_q),
                    TransformMatchingTex(final_text, label_p),
                    FadeIn(label_0),
                    FadeIn(label_1),
                    FadeIn(label_E1),
                    FadeIn(label_E2),
                    run_time=3)
        self.play(Create(arc1), Create(arc2))

        self.next_slide()
        self.wipe(self.mobjects, direction=UP)

def YabloSystem(self):
        cyan = PURE_CYAN
        verde = PURE_GREEN
        # ------------------ TÍTULO ------------------
        titulo = Text("Referencias descendientes")
        self.play(Write(titulo))
        self.play(titulo.animate.to_edge(UP))

        yablo_s1 = MathTex(
            r"s_1 = \langle E, s_2, s_3, \dots, 0 \rangle",
            color=cyan
        )
        self.add(yablo_s1)

        yablo_s2 = MathTex(
            r"s_2 = \langle E, s_3, \dots, 0 \rangle",
            color=verde
        )
        yablo_s2.next_to(yablo_s1, DOWN, aligned_edge=LEFT)
        self.add(yablo_s2)

        dots = MathTex(r"\vdots")
        dots.next_to(yablo_s2, DOWN)
        self.add(dots)

        self.next_slide()

        root_text = MathTex(
            r"s_1 = \langle E, s_2, s_3, 0 \rangle",
            color=cyan
        ).move_to(yablo_s1)

        final_text = MathTex(
            r"s_2 = \langle E, s_3, 0 \rangle",
            color=verde
        ).move_to(yablo_s2)

        self.play(
            TransformMatchingTex(yablo_s1, root_text),
            TransformMatchingTex(yablo_s2, final_text),
            FadeOut(dots)
        )

        self.next_slide()
        sistema= VGroup(root_text, final_text)
        self.play(sistema.animate.to_corner(UL * 3))

        # Grafo
        vertices = list(range(19))

        edges = [
            (0,1),(0,2),(1,14),(2,14),(2,3),
            (3,5),(3,4),(4,7),(4,6),(5,7),
            (6,15),(7,8),(7,9),(8,16),(9,16),
            (9,10),(10,12),(10,11),(12,18), (11,18),
            (11,13),(13,17),
        ]

        layout = {
            0:  [0, 4, 0],        

            1:  [-0.5, 3, 0],
            2:  [0.5, 3, 0],

            14: [-0.5, 2, 0],
            3:  [1, 2, 0],

            5:  [1.5, 1, 0],
            4:  [0.5, 1, 0],

            7:  [2, 0, 0],
            8:  [1.5, -1, 0],
            9:  [2.5, -1, 0],
            6:  [0.5, 0, 0],

            16: [1.5, -2, 0],
            10: [3, -2, 0],
            15: [0.5, -1, 0],

            12: [2.5, -3, 0],
            18: [2.5, -4, 0],
            11: [3.5, -3, 0],

            13: [3.5, -4, 0],

            17: [3.5, -5, 0],
        }

        vertex_config = {
            0: {"color": cyan},
            1: {"color": cyan},
            2: {"color": cyan},
            14: {"color": cyan},
            3 : {"color": cyan},
            15: {"color": cyan},
            6: {"color": cyan},
            5: {"color": cyan},
            4: {"color": cyan},

            7: {"color": verde},
            8: {"color": verde},
            9: {"color": verde},
            16: {"color": verde},
            10: {"color": verde},
            12: {"color": verde},
            11: {"color": verde},
            13: {"color": verde},
            17: {"color": verde},
            18: {"color": verde},
        }

        edge_config = {
            "stroke_width": 2,
            "tip_config": {"tip_length": 0.15, "tip_width": 0.15},

            # Cyan
            (0,1): {"color": cyan},
            (0,2): {"color": cyan},
            (1,14): {"color": cyan},
            (2,14): {"color": cyan},
            (2,3): {"color": cyan},
            (3,5): {"color": cyan},
            (3,4): {"color": cyan},
            (4,7): {"color": cyan},
            (4,6): {"color": cyan},
            (5,7): {"color": cyan},
            (6,15): {"color": cyan},

            # Verde
            (7,8): {"color": verde},
            (7,9): {"color": verde},
            (8,16): {"color": verde},
            (9,16): {"color": verde},
            (9,10): {"color": verde},
            (10,12): {"color": verde},
            (10,11): {"color": verde},
            (11,13): {"color": verde},
            (13,17): {"color": verde},
            (12,18): {"color": verde},
            (11,18): {"color": verde},
        }

        g = DiGraph(
            vertices,
            edges,
            layout=layout,
            labels=False,
            vertex_config=vertex_config,
            edge_config=edge_config,
        )

        g.scale(0.6)

        label_q = MathTex(r"s_1 = \langle E, s_2, s_3, 0 \rangle", color=cyan).scale(0.6)
        label_q.next_to(g[0], RIGHT, buff=0.2)

        label_subs1 = MathTex(r"\langle s_2, s_3, 0 \rangle").scale(0.6)
        label_subs1.next_to(g[3], RIGHT, buff=0.2)

        label_subs2 = MathTex(r"s_2 = \langle E, s_3, 0 \rangle", color=verde).scale(0.6)
        label_subs2.next_to(g[7], RIGHT, buff=0.2)

        label_p = MathTex(r"\langle s_3, 0 \rangle").scale(0.6)
        label_p.next_to(g[10], RIGHT, buff=0.2)

        label_0 = MathTex(r"0").scale(0.6)
        label_0.next_to(g[15], DOWN, buff=0.2)

        label_1 = MathTex(r"0").scale(0.6)
        label_1.next_to(g[17], DOWN, buff=0.2)

        label_E1 = MathTex(r"E").scale(0.6)
        label_E1.next_to(g[14], DOWN, buff=0.2)

        label_E2 = MathTex(r"E").scale(0.6)
        label_E2.next_to(g[16], DOWN, buff=0.2)

        label_s3 = MathTex(r"s_3").scale(0.6)
        label_s3.next_to(g[18], DOWN, buff=0.2)

        # Direcciones hacia el nodo raíz 
        dir_X_to_Y = g[18].get_center() - g[5].get_center()

        # Puntos en el borde
        start1 = g[5].get_center()
        end1 = g[18].get_boundary_point(-dir_X_to_Y)

        # Arcos
        arc1 = ArcBetweenPoints(start1, end1, angle=1.7,
                                stroke_width=3,
                                color=cyan
                                )
        arc1.add_tip(tip_length=0.15, tip_width= 0.15)

        self.play(Create(g),
                    TransformMatchingTex(root_text, label_q),
                    TransformMatchingTex(final_text, label_p),
                    FadeIn(label_0),
                    FadeIn(label_1),
                    FadeIn(label_E1),
                    FadeIn(label_E2),
                    FadeIn(label_s3),
                    FadeIn(label_subs1),
                    FadeIn(label_subs2),
                    Create(arc1),
                    run_time=3)
        self.next_slide()
        self.wipe(self.mobjects, direction=UP)

def BorderGraph(self):
        # ------------------ TÍTULO ------------------
        titulo = Text("Inclosure Scheme")
        self.play(Write(titulo))
        self.play(titulo.animate.to_edge(UP))

        case1 = MathTex(r"x \subseteq \Omega")
        case2 = MathTex(r"x = \Omega")
        self.play(case1.animate.to_corner(UL * 3))
        
        # Primer grafo, solo una arista
        vertices = ["Omega", "x"]

        edges = [
            ("x", "Omega"),
        ]

        vertex_config = {
            "Omega": {"radius": 0.5},
            "x": {"radius": 0.5},
        }

        # Labels en LaTeX
        labels = {
            "Omega": MathTex(r"\Omega", color=BLACK),
            "x": MathTex(r"x", color=BLACK),
        }

        g = DiGraph(
            vertices,
            edges,
            layout="planar",
            labels=labels,
            vertex_config=vertex_config,
        )

        self.play(Create(g))

        # -------- Arcos y labels --------
        edge1 = g.edges[("x", "Omega")] 
        label1 = MathTex(r"\delta(x)\in")
        label1.next_to(edge1, UP, buff=0.1)

        self.play(Write(label1))

        # Puntos en el borde
        start1 = g["Omega"].get_boundary_point(DOWN)
        end1 = g["x"].get_boundary_point(DOWN)

        # Arco1
        arc1 = ArcBetweenPoints(start1, end1, angle=1.7,
                                stroke_width=3
                            )
        arc1.add_tip(tip_length=0.3, tip_width= 0.3)

        # Puntos del borde superior izquierdo y derecho
        left_point = g["x"].get_boundary_point(LEFT + UP)
        right_point = g["x"].get_boundary_point(RIGHT + UP)

        arc2 = ArcBetweenPoints(
            left_point,
            right_point,
            angle=-4.5,
            stroke_width=2
        )

        arc2.add_tip(tip_length=0.3, tip_width=0.3)

        label2 = MathTex(r"\delta(x)\notin")
        label2.next_to(arc2, UP, buff=0.1)
        
        self.play(Create(arc2), Write(label2), Create(arc1))
        titulo2 = Text("Contradicción")
        self.next_slide()
        
        self.play(FadeOut(g), FadeOut(label1), FadeOut(label2), FadeOut(arc2), FadeOut(titulo),
                    FadeOut(arc1),
                    titulo2.animate.to_edge(UP),
                    FadeOut(case1),
                    case2.animate.to_corner(UL * 3))

        # Segundo grafo
        vertices = ["x"]

        edges = [
            ("x", "x"),
        ]

        vertex_config = {
            "x": {"radius": 0.5},
        }

        # Labels en LaTeX
        labels = {
            "x": MathTex(r"\Omega", color=BLACK),
        }

        g1 = DiGraph(
            vertices,
            edges,
            layout="planar",
            labels=labels,
            vertex_config=vertex_config,
        )

        self.play(Create(g1))

        # -------- Arco manual sobre x --------
        # Puntos del borde superior izquierdo y derecho
        left_point = g1["x"].get_boundary_point(LEFT + UP)
        right_point = g1["x"].get_boundary_point(RIGHT + UP)

        arc3 = ArcBetweenPoints(
            left_point,
            right_point,
            angle=-4.5,
            stroke_width=2
        )
        
        arc3.add_tip(tip_length=0.3, tip_width=0.3)

        label2 = MathTex(r"\delta(\Omega)\in \land \ \delta(\Omega)\notin")
        label2.next_to(arc3, UP, buff=0.1)

        self.play(Create(arc3), Write(label2))
        
        self.next_slide()
        self.wipe(self.mobjects, direction=UP)

class Main(Slide):
    def construct(self):
        self.wait_time_between_slides = 0.1
        ExamplePair(self)
        self.next_slide()
        EstructuraProposicion(self)
        self.next_slide()
        EjemplosEstructura(self)
        self.next_slide()
        Pipeline(self)
        self.next_slide()
        LiarEq(self)
        self.next_slide()
        DualSystem(self)
        self.next_slide()
        YabloSystem(self)
        self.next_slide()
        BorderGraph(self)
        