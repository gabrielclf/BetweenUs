init 100 python:
    if "relationship_meter" not in config.overlay_screens:
        config.overlay_screens.append("relationship_meter")

    if "relationship_meter" not in config.per_frame_screens:
        config.per_frame_screens.append("relationship_meter")

    def get_left_bar_layers(_color):
        layers = [
            Transform("images/gui/loveometer/relationship_bar.png"),
            Transform("images/gui/loveometer/relationship_bar_fill.png", matrixcolor=TintMatrix(_color))
        ]

        return Fixed(*layers, xfit=True, yfit=True)

screen relationship_meter():
    zorder 200

    $ target = get_active_relationship()

    if target is not None:

        $ score = relationships[target]
        $ info = RELATIONSHIP_INFO[target]

        hbox at loveometer_fade:
            pos (90, 20)
            spacing -15
            order_reverse True

            # Coração
            fixed:
                fit_first True

                # 1. Coração MAIOR (define o tamanho da caixa e fica no fundo)
                add Transform(
                    "images/gui/loveometer/heart.png",
                    zoom=1.1
                ):
                    yoffset -1

                # 2. Coração MENOR (fica por cima e centralizado no maior)
                add Transform(
                    "images/gui/loveometer/heart.png",
                    matrixcolor=TintMatrix(info["color"])
                ):
                    align (0.5, 0.5)

            hbox:
                yalign 0.5
                yoffset 4
                xoffset -33

                # Barra
                bar:
                    value AnimatedValue(
                        score,
                        100,
                        delay=1.5
                    )

                    xysize (388, 58)

                    left_bar get_left_bar_layers(info["color"])

                    right_bar "images/gui/loveometer/relationship_bar.png"

                    thumb None
                    left_gutter 0
                    right_gutter 0

            # Porcentagem
            hbox:
                yoffset 4
                text "[score]%" outlines [ (3, "#ffffff", 0, 0) ]:
                    font "fonts/CormorantGaramond.ttf"
                    size 85
                    color info["color"]
                    bold True

transform loveometer_fade:
    alpha 0.0
    easein 0.4 alpha 1.0
    on hide:
        easeout 0.4 alpha 0.0