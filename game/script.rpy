label start:
    $ a_name = "???"
    $ t_name = "???"
    $ mc_name = "???"

    jump ch1_main

    # if persistent.playthrough == 0:
    #     jump ch_03

    # elif persistent.playthrough == 1:
    #     jump ch2_main

label endgame(pause_length=4.0):
    $ quick_menu = False
    stop music fadeout 2.0
    scene black
    show end
    with dissolve_scene_full
    pause pause_length
    return