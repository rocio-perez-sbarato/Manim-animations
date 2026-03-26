Aclaraciones

- El código está un poco desprolijo pero está. Lo que más me costó fue posicionar los nodos de los grafos y armar grafos cíclicos (para eso tuve que construir las aristas a mano con la función ArcBetweenPoints).
  - Recomiendo basarse en los ejemplos que da Manim para grafos dirigidos: https://docs.manim.community/en/stable/reference/manim.mobject.graph.DiGraph.html.
- Para hacer las diapositivas, usé la librería manim-slides: https://manim-slides.eertmans.be/latest/quickstart.html. Es lo mismo que manim normal pero con un método llamado next_slide, que te arma las transiciones entre diapositivas. Tiene de bueno que permite pasar las animaciones a formato pdf y a formato hmtl. A ese html lo podés abrir en cualquier navegador y listo. 
- La clave del código es la función Main. Le pasás todas las animaciones divididas en distintos bloques de código y lo une en una sola animación. Saqué esta idea de este repo: https://github.com/amstrdm/episteme-manim-slides/tree/main. 
     - Si hiciera todo de nuevo, usaría ese template!