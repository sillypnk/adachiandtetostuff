label ch1_main():
    $ chapter = 1

    # style dialogue_kinetic:
    #     color "#ffffff"
    #     size 50
    #     text_align 0.5
    #     xalign 0.5
    # play music bg4 fadein 1.5
    # call screen centered_message(["{bt=10}{=dialogue_kinetic}It's time.{/}{/bt}"]) with dissolve
    # pause 0.5
    # call screen centered_message(["{bt=10}{=dialogue_kinetic}Simulate the creation.{/}{/bt}"]) with dissolve
    # pause 1.5
    # call screen centered_message(["{bt=10}{=dialogue_kinetic}I will wake you up.{/}{/bt}"]) with dissolve
    # stop music fadeout 1.5

    scene bg club_day
    with dissolve_scene_full
    play music bg3 fadein 1.5 volume 0.5

    play sound chair_move
    pause 0.8
    play sound body_fall
    with hpunch

    show screen show_chapter("Chapter 1", "Athazagoraphobia", slide_from_left)
    
    "Ugh..!"
    "Ow... That hurts.."
    "Did I just fell from the table?"
    "What even was that anyway?"

    """
    While I was trying to figure out the person who was talking to me earlier.
    A sudden gust of wind could be felt from an opened window.
    """

    a "zzz..." (ctc="ctc")
    "..?"
    "Is she really sleeping at daytime? Moreover, she's not even bothered with the loud fall I just caused..."
    "{i}Sigh{/i} Okay okay, let's calm down first."
    "That orange haired girl... She seems... familiar though."
    "It wouldn't hurt to sit besides her, right?"

    window hide
    play sound chair_drag
    pause 1.5
    "Yikes, that was loud."
    "..."
    "..."
    "Hmm, look at her... Sleeping without any care to the world."

    a "{i}*yawn*{/i}" (ctc="ctc")
    show adachi at t11(0.75)
    a "Hmm...?" (ctc="ctc")
    a "Who are you?" (ctc="ctc")

    "Hm? What is she doing here?"

    a meh "Oh, seems like I slept again." (ctc="ctc")
    mc "..."
    a neutral "Anyways, what are you doing here?" (ctc="ctc")
    mc "That's supposed to be my question though?"
    mc "—and now that I think about it, I feel like I've been here before, and this interaction already happened."
    a sleep "What are you talking about?" (ctc="ctc")
    mc "..."
    mc "No, it's nothing. Perhaps, it's just my memories messing up with me."
    mc "Do you mind telling me your name?"

    show adachi happy at hop(960, 0.75)
    $ a_name = "Adachi Rei"
    a "Sure, my name is [a_name]! Nice to meet you."
    mc "I am..."

    jump pick_name

label pick_name():
    $ mc_name = renpy.input("Who am I?")
    if mc_name == "Adachi Rei":
        a angry "Huh? That's my name though."
        mc "Oh uh.. sorry."
    elif mc_name == "Kasane Teto" or mc_name == "Teto":
        a angry "Why do you have her name."
        "Shoot."
    elif mc_name == "Tsukumo Shion" or mc_name == "shion":
        a neutral "Shion..."
        "Oops, did I perhaps gave her some flashback?"
    elif mc_name == "PumoReiichi" or mc_name == "pumochii":
        a neutral "oh you're the creator"
        mc "Uh, yeah..."
        jump continue_ch1
    else:
        jump continue_ch1
    
    jump pick_name

label continue_ch1():
    mc "[mc_name]. That's... my name."
    a "Very cool"
    mc "Y-yeah..."

    a "..."
    mc "..."
    a meh "..."
    "This is awkward..."
    mc "I just noticed, why are we in uniforms?"
    a meh "I don't know. I've always had this."
    "...always?"
    mc "Okay... Why are you alone in this classroom though? Don't you have any classmates or anyone that you know?"
    a meh "Oh it's just me here."
    mc "Huh?"
    a "Yeah."
    "Okay, I feel bad for her."

    show adachi happy at hop(960, 0.75)
    a "Since I got someone to talk to... Wanna play rock, paper, and scissors?"
    mc "Uh, alright then."

    show adachi happy at t21(0.75)
    a "Okay. Pick one!"

    jump rps

label rps():
    default player_choice = ""
    default player_score = 0
    default player_played = False
    default adachi_choice = ""
    default adachi_score = 0
    default result = ""

    init python:
        import random

        def get_adachi_choice():
            return random.choice(["rock", "paper", "scissors"])

        def determine_winner(player, adachi):
            if player == adachi:
                return "tie"
            wins = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
            return "player" if wins[player] == adachi else "Adachi Rei"

    menu (screen="choice_right"):
        "Maybe I'll choose.."

        "Rock":
            $ player_choice = "rock"
        "Paper":
            $ player_choice = "paper"
        "Scissors":
            $ player_choice = "scissors"
        # dev stuff
        "Nah, I quit":
            jump ch1_end
        # "Nah, I quit" if player_played:
        #     jump continue_ch01
        
    $ adachi_choice = get_adachi_choice()
    $ result = determine_winner(player_choice, adachi_choice)

    "You chose [player_choice]. Adachi Rei chose [adachi_choice]."
    if result == "tie":
        a meh "Oh, looks like it's a tie.."
        mc "Guh.."
        "Current score: [player_score]. Adachi's score: [adachi_score]"
    elif result == "player":
        a angry "I guess you won this round.."
        $ player_score += 1
        "Current score: [player_score]. Adachi's score: [adachi_score]"
    else:
        show adachi happy at hop(640, 0.75)
        a "Oh, I win!"
        mc "..."
        $ adachi_score += 1
        "Current score: [player_score]. Adachi's score: [adachi_score]"
    
    if adachi_score >= 5:
        a smug "Hehe looks like I win. [adachi_score] over [player_score] hehe"
        mc "..."
        a "Wanna try again?"
        $ adachi_score = 0
        $ player_score = 0
        $ player_played = True
        jump rps
    elif player_score >= 5:
        a angry "..."
        mc "heh."
        $ adachi_score = 0
        $ player_score = 0
        $ player_played = True
        jump rps
    
    jump rps

label ch1_end():
    show adachi neutral at t11(0.75)
    a "Ah—"
    mc "W-what is it?"
    a "I totally forgot I have cleaning duties at my club..."
    mc "Are you serious...?"
    show adachi smug at t11(0.75)
    a "See you [mc_name]~"
    mc "Hey...! Wait—"
    show adachi smug at lhide
    hide adachi
    mc "Well, there she goes.."

    window hide
    show screen show_chapter("Chapter 1", "Athazagoraphobia", slide_to_left)
    pause 2.0
    hide screen show_chapter

    scene black
    with dissolve

    jump ch2_main