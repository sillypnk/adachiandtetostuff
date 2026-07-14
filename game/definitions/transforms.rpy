## •❅───✧❅✦❅✧───❅•
#      Transforms 
## •❅───✧❅✦❅✧───❅•
## Scene Transitions ##
# region [SCENE TRANSITIONS]
define dissolve = Dissolve(0.25)
define dissolve_cg = Dissolve(0.75)
define dissolve_scene = Dissolve(1.0)
define dissolve_scene_full = MultipleTransition([
    False, Dissolve(1.0),
    Solid("#000"), Pause(1.0),
    Solid("#000"), Dissolve(1.0),
    True])

define dissolve_scene_half = MultipleTransition([
    Solid("#000"), Pause(1.0),
    Solid("#000"), Dissolve(1.0),
    True])
# endregion

define cg_z = 0.95
## CG Transform Functions ##
# region [CG TRANSFORMS]
transform tcommon(x=960, z=cg_z):
    yanchor 1.0 subpixel True
    on show:
        ypos 1.15
        zoom z*0.95 alpha 0.00
        xcenter x yoffset -20
        easein .25 yoffset 0 zoom z*1.00 alpha 1.00
    on replace:
        alpha 1.00
        parallel:
            easein .25 xcenter x zoom z*1.00
            easein .25 xcenter x
        parallel:
            easein .15 yoffset 0 ypos 1.15

# 1 character on screen
transform t11(z=cg_z):
    tcommon(960, z)

# 2 characters on screen
transform t21(z=cg_z):
    tcommon(640, z)
transform t22(z=cg_z):
    tcommon(1310, z)
# endregion

## CG Animations & Transitions ##
# region [focus]
transform focus(x=960, z=cg_z):
    yanchor 1.0 ypos 1.15 subpixel True
    on show:

        zoom z*0.95 alpha 0.00
        xcenter x yoffset -20
        easein .25 yoffset 0 zoom z*1.05 alpha 1.00
        yanchor 1.0 ypos 1.15
    on replace:
        alpha 1.00
        parallel:
            easein .25 xcenter x zoom z*1.05
        parallel:
            easein .15 yoffset 0
# endregion

# region [zoom]
transform tzoom(x=960, z=cg_z):
    subpixel True
    xcenter x 
    yoffset 0 ypos 1.15 yanchor 1.0
    zoom z*1.00
    easein .5 zoom z*2.30 ypos 2.42

transform z11(z=cg_z):
    tzoom(960, z)

transform z21(z=cg_z):
    tzoom(640, z)
transform z22(z=cg_z):
    tzoom(1310, z)
# endregion

# region [sink]
transform sink(x=960, z=cg_z):
    xcenter x yoffset 0 yanchor 1.0 ypos 1.15 zoom z*1.00 alpha 1.00 subpixel True
    easein .5 ypos 1.20

transform s21(z=cg_z):
    sink(640)
transform s22(z=cg_z):
    sink(1310, z)
# endregion

# region [bounce]
transform bounce(x=960, z=cg_z):
    xcenter x yoffset 0 yanchor 1.0 ypos 1.15 zoom z*1.00 alpha 1.00 subpixel True
    easein 0.3 yoffset -40
    easeout 0.3 yoffset 0
    repeat
# endregion

# region [panic]
transform panic(x=960, z=cg_z):
    xcenter x yoffset 0 yanchor 1.0 ypos 1.15 zoom z*1.00 alpha 1.00 subpixel True

    parallel:
        block:
            linear 0.05 xoffset 10
            linear 0.05 xoffset -10
            repeat
    parallel:
        block:
            linear 0.05 yoffset -5
            linear 0.05 yoffset 5
            repeat


# region [leftin] 
transform leftin(x=640, z=0.95):
    xcenter -300 yoffset 0 yanchor 1.0 ypos 1.15 zoom z*1.00 alpha 1.00 subpixel True
    easein .25 xcenter x

transform l21(z=0.95):
    leftin(640, z)
transform l22(z=0.95):
    leftin(1310, z)
# endregion 

# region [hop]
transform hop(x=960, z=cg_z):
    subpixel True
    xcenter x 
    yoffset 0 yanchor 1.0 ypos 1.15
    zoom z*1.00
    alpha 1.00 
    easein .1 yoffset -20
    easeout .1 yoffset 0

transform h11(z=cg_z):
    hop(960, z)

transform h21(z=cg_z):
    hop(640, z)
transform h22(z=cg_z):
    hop(1310, z)
    
# endregion

# region [hide]
transform hide(z=cg_z):
    subpixel True
    transform_anchor True
    on hide:

        easein .25 zoom z*0.95 alpha 0.00 yoffset -20

transform lhide:
    subpixel True
    on hide:
        easeout .25 xcenter -300

transform rhide:
    subpixel True
    on hide:
        easeout .25 xcenter 2000
# endregion

# transform enter_right(x=640):
#     subpixel True
#     xcenter 2000 
#     yoffset 0 yanchor 1.0 ypos 1.03 
#     alpha 1.00 
#     easein .45 xcenter x
transform slide_from_left:
    xalign 0.0 xoffset -500 yalign 0.0
    easein 1.25 xoffset -110

transform slide_to_left:
    xalign 0.0 xoffset -110 yalign 0.0
    easeout 1.25 xoffset -550