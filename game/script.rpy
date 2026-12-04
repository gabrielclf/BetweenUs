init python:
    def make_character(name, color, relationship=None, **kwargs):
        kwargs.setdefault("callback", name_callback)

        # Elementos visuais
        kwargs.setdefault("show_dialogue_bg", textbox_color(color))
        kwargs.setdefault("ctc", textbox_arrow(color))
        kwargs.setdefault("ctc_position", "fixed")

        # Cor do nome
        if name is not None:
            kwargs.setdefault("who_color", color)

        # Relação do personagem com o protagonista
        if relationship is not None:
            kwargs["relationship"] = relationship

        return Character(name, **kwargs)

    def textbox_color(color, opacity=0.8):
        if Color(color) != Color("#ffffff"):
            layers = [
                Transform("images/gui/cut_textbox_color.png", matrixcolor=TintMatrix(color), alpha=opacity),
                Transform("images/gui/cut_textbox_overlay.png", alpha=opacity)
            ]
        else:
            layers = [
                Transform("images/gui/textbox_color.png", matrixcolor=TintMatrix("#555555"), alpha=opacity),
                Transform("images/gui/textbox_overlay.png", alpha=opacity)
            ]

        if Color(color) != Color("#ffffff"):
            layers.append(Transform("images/gui/namebox_color.png", matrixcolor=TintMatrix(color), alpha=opacity))
            layers.append(Transform("images/gui/namebox_overlay.png", alpha=opacity))

        # xfit=True e yfit=True fazem o Fixed assumir exatamente o tamanho da imagem
        return Fixed(*layers, xfit=True, yfit=True)

    def textbox_arrow(color):
        arrow_tint = color if Color(color) != Color("#ffffff") else "#555555"

        return Transform(
            "images/gui/arrow_color.png",
            matrixcolor=TintMatrix(arrow_tint)
        )



### Characters

# Declare characters used by this game. The color argument colorizes the
# name of the character.
define narrador = make_character(None, "#ffffff", what_style="pensamento", cb_name=None)

define g = make_character("Guilherme", "#6784a4", cb_name="guilherme")
define d = make_character("Diego", "#12534d", relationship="diego", cb_name="diego")
define r = make_character("Ramón", "#4046a9", relationship="ramon", cb_name="ramon")
define j = make_character("Juliano", "#d26573", relationship="juliano", cb_name="juliano")

define caio = make_character("Professor Caio", "#000000", cb_name="caio")
define marcelo = make_character("Professor Marcelo", "#000000", cb_name="marcelo")

# Gambiarra pra usar personagens secundários rapidamente, sem ter que ficar criando vários.
# Antes de chamar o personagem, é só alterar a variável de nome.
# Ex de uso:
# $ sec_name = "Mãe"
# sec "Gui! Está na hora e o café tá pronto!"
define sec = make_character("[sec_name]", gui.accent_color, cb_name=None)
default sec_name = "..."

### Phone

# NVL characters are used for the phone texting
# Como o Guilherme é o protagonista, e o celular é dele, só ele recebe o "SendSound"
define g_nvl = Character("Guilherme", kind=nvl, callback=Phone_SendSound)
define d_nvl = Character("Diego", kind=nvl, callback=Phone_ReceiveSound)
define r_nvl = Character("Ramón", kind=nvl, callback=Phone_ReceiveSound)
define j_nvl = Character("Juliano", kind=nvl, callback=Phone_ReceiveSound)

define phone_icons = {
    "Guilherme": "phone/icons/guilherme.png",
    "Diego": "phone/icons/diego.png",
    "Ramón": "phone/icons/ramon.png",
    "Juliano": "phone/icons/juliano.png",
}

### Audio

define amb_CarInterior = "audio/ambience/CarInterior.mp3"
define amb_ClassesHall = "audio/ambience/ClassesHall.mp3"
define amb_Classroom = "audio/ambience/Classroom.mp3"
define amb_CoffeeShop = "audio/ambience/CoffeeShop.mp3"
define amb_SportsCourt = "audio/ambience/SportsCourt.mp3"

define msc_Suspense = "audio/music/Suspense.mp3"

define sfx_AlarmClock = "audio/sfx/AlarmClock.mp3"
define sfx_CellphoneVibrating = "audio/sfx/CellphoneVibrating.mp3"
define sfx_DrawerOpening = "audio/sfx/DrawerOpening.mp3"

## Posicionamento dos personagens

transform char_out_of_screen:
    xoffset -1200

transform char_leftmost:
    xalign 0.25
    xanchor 0.5
    yalign 1.0
    zoom 0.65

transform char_left:
    xalign 0.40
    xanchor 0.5
    yalign 1.0
    zoom 0.65

transform char_center:
    xalign 0.50
    xanchor 0.5
    yalign 1.0
    zoom 0.65

transform char_right:
    xalign 0.60
    xanchor 0.5
    yalign 1.0
    zoom 0.65

transform char_rightmost:
    xalign 0.75
    xanchor 0.5
    yalign 1.0
    zoom 0.65

transform invert_x:
    xzoom -1

transform smooth_invert_x:
    xzoom 1
    ease 0.4 xzoom -1

transform smooth_uninvert_x:
    xzoom -1
    ease 0.4 xzoom 1

transform arrow_bob:
    subpixel True
    yoffset 0
    alpha 0

    parallel:
        easein 0.3 alpha 1.0
    
    parallel:
        on hide:
            easein 0.2 alpha 0.0

    parallel:
        block:    
            ease 0.6 yoffset -8
            ease 0.6 yoffset 0
            repeat

#Definindo estilos para pensamentos, gritos etc
style sussurro:
    italic True
    size 24

style pensamento is say_dialogue:
    italic True
    color "#62626d"

style grito:
    size 40
    bold True


# The game starts here.

label start:
    jump main_route.scene_1