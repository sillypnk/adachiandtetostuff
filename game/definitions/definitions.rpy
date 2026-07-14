# define s = DynamicCharacter('s_name', image='stella', what_prefix='"', what_suffix='"',  ctc_position="fixed")
# define c = DynamicCharacter('c_name', image='chris', what_prefix='"', what_suffix='"',  ctc_position="fixed")

# # TODO: Characters
# define k = DynamicCharacter('k_name', image='kyouto', what_prefix='"', what_suffix='"',  ctc_position="fixed")
# define h = DynamicCharacter('h_name', image='haru', what_prefix='"', what_suffix='"',  ctc_position="fixed")
# define d = DynamicCharacter('d_name', image='nhaydrel', what_prefix='"', what_suffix='"',  ctc_position="fixed")
# define r = DynamicCharacter('r_name', image='ramirez', what_prefix='"', what_suffix='"',  ctc_position="fixed")

## •❅───✧❅✦❅✧───❅•
#     Characters
## •❅───✧❅✦❅✧───❅•
define narrator = Character(ctc="ctc", what_prefix='(', what_suffix=')', ctc_position="fixed")

define mc = DynamicCharacter('mc_name', ctc="ctc", ctc_position="fixed", cb_name = "mc")
define a = DynamicCharacter('a_name', ctc="ctc_adachi", ctc_position="fixed", image="adachi")
define t = DynamicCharacter('t_name',  ctc="ctc_teto", ctc_position="fixed", image="teto")

default mandela_slots = {"left": ("v1", ""), "right": ("v2", "")}
define v1 = Character("Victim 1", screen="mandela_say", show_speaker="left", show_slot_char="v1", image="teto")
define v2 = Character("Victim 2", screen="mandela_say", show_speaker="right", show_slot_char="v2", image="adachi")
define v3 = Character("Victim 3", screen="mandela_say", show_speaker="right", show_slot_char="v3", image="miku")

## •❅───✧❅✦❅✧───❅•
#    Game Variables
## •❅───✧❅✦❅✧───❅•
# for persistent variables
# default persistent.<variable_name> = <variable_value>
# default <variable_name> = <variable_value>
default chapter = 1
default persistent.playthrough = 0

## •❅───✧❅✦❅✧───❅•
#  Character Sprites
## •❅───✧❅✦❅✧───❅•
## (It is much better to separate them each expressions or body changes.
## That way, the artist won't have a hard time doing a bunch of work.)
# layeredimage <character>:
    # always:
    #     "images/<character>/body.png"

    # group <part>:
    #     attribute <expression> default:
    #         "images/<character>/<part>_<expression>.png"
    #     attribute <expression>:
    #         "images/<character>/<part>_<expression>.png"
layeredimage teto:
    always:
        "images/cg/kasane_teto/base.png"

    group exp:
        attribute neutral default:
            "images/cg/kasane_teto/neutral.png"
        attribute happy:
            "images/cg/kasane_teto/happy.png"
        attribute nervous:
            "images/cg/kasane_teto/nervous.png"
        attribute blush:
            "images/cg/kasane_teto/blush.png"
        attribute blush_alt:
            "images/cg/kasane_teto/blush_alt.png"
        attribute smug:
            "images/cg/kasane_teto/smug.png"
        attribute trying_not_to_laugh:
            "images/cg/kasane_teto/trying_not_to_laugh.png"

transform adjust_adachi_exp():
    zoom 0.21
    ypos 140
    xcenter 280

layeredimage adachi:
    always:
        "images/cg/adachi_rei/base.png"

    group expressions:
        at adjust_adachi_exp

        attribute neutral default:
            "images/cg/adachi_rei/neutral.png"
        attribute happy:
            "images/cg/adachi_rei/happy.png"
        attribute meh:
            "images/cg/adachi_rei/meh.png"
        attribute smug:
            "images/cg/adachi_rei/smug.png"
        attribute sleep:
            "images/cg/adachi_rei/sleep.png"
        attribute angry:
            "images/cg/adachi_rei/angry.png"

image miku:
    "images/cg/DivaNewRef.webp"
    zoom 0.5
    xoffset -50


## •❅───✧❅✦❅✧───❅•
#  [Assets] : Audio
## •❅───✧❅✦❅✧───❅•
## Syntax:
## define audio.<name> = "<src>"
define audio.bg1 = "audio/paper-plane-by-declan-dp.mp3"
define audio.bg2 = "audio/sans.mp3"
define audio.bg3 = "audio/on dreams.mp3"
define audio.bg4 = "audio/Out of the cold, into the Warmth.mp3"
define audio.main = "audio/2.ogg"

define audio.suspense = "audio/suspense_buildup.mp3"
define audio.chair_move = "audio/chair_move.mp3"
define audio.chair_drag = "audio/chair_drag.mp3"
define audio.body_fall = "audio/body_fall.mp3"
define audio.clock_ticking = "audio/clock_ticking.mp3"
define audio.sliding_door_open = "audio/sliding_door_open.mp3"
define audio.sliding_door_slam = "audio/sliding_door_slam.mp3"
define audio.vhs = "audio/static-noise-1.mp3"
define audio.vhs_m1 = "audio/Hazy-Darkness.mp3"