label ch2_main():
    $ chapter = 2

    style dialogue_kinetic:
        color "#ffffff"
        size 50
        text_align 0.5
        xalign 0.5
    call screen centered_message(["{bt=10}{=dialogue_kinetic}Are you satisfied?{/}{/bt}"]) with dissolve
    pause 0.5
    call screen centered_message(["{bt=10}{=dialogue_kinetic}The story is yet to end.{/}{/bt}","{bt=10}{=dialogue_kinetic}It's still the beginning.{/}{/bt}" ]) with dissolve
    pause 1.5
    call screen centered_message(["{bt=10}{=dialogue_kinetic}I bid you luck.{/}{/bt}"]) with dissolve

    scene bg club_day
    with dissolve
    play music main fadein 1.5 volume 0.5

    show screen show_chapter("Chapter 2", "A Machine Love", slide_from_left)

    "...!"
    "What the hell...?"
    "That voice again..."

    play sound sliding_door_open
    pause 1.0
    play sound sliding_door_slam
    with hpunch
    "..!"
    "That scared me holy sh*t."
    mc "You gotta chill out with that door man."
    t "Ya-hoo~!" (ctc="ctc")
    "She scared the crap out of me and now she's coming in with a weird greeting."
    show teto at t11
    t "Hm...? Is it just you in this room?" (ctc="ctc")
    mc "Yeah? Why?"
    t "Hm..." (ctc="ctc")
    t smug "Well, alright!" (ctc="ctc")
    "Wow, so not even an apology for that sudden slam?"
    mc "{i}Sigh{/i}. What seems to be your business here?"
    $ t_name = "Kasane Teto"
    show teto happy at hop
    t "I am {color=#fc1d58}Kasane Teto{/color}! I came here to see my childhood friend, {color=#ff8347}Adachi Rei{/color}!"
    mc "She isn't here. She went outside and ran off. Don't ask me beyond that."
    t neutral "Oh, okay."
    "Well, I'm glad she understands easily."
    t "So, who are you?"
    mc "You should've asked that first. The name's [mc_name], nice to meet you."
    t happy "Hehe, likewise."
    mc "How did you even became friends with {color=#ff8347}Adachi Rei{/color}?"
    t smug "Oh, she helped me back a lot when we were kids!"
    mc "I see..."
    mc "By any chance, is she popular?"
    t neutral "Hm, well I do think she's half popular and half not..."
    t happy "But I will always be her #1 biggest fan :3"
    show teto happy at bounce
    t "I just really like how she sings, she dresses, her habits, everything about her! She's so cool and handsome!!"
    "I never really asked but okay."
    "Wait, I feel like this is beyond being her #1 biggest fan though?"
    mc "You... Do you have feelings for her or something?"
    show teto nervous at hop
    t "Huh...?"
    pause 0.5
    with hpunch
    t blush_alt "HUH!?!?!??!!!?!?"
    t "W-what!? N-no??? What made you think that??"
    "I definitely hit a jackpot."
    mc "Well, the way you compliment and praise her is quite beyond being her biggest fan aren't ya?"
    t "T-that's...!"
    show teto blush at hop
    t "A-anyhow...! I don't have feelings for her!"
    mc "Oh c'mon, stop pretending. I already know it lol."
    t blush_alt "...Haha. I uh... Am I done for...?"
    mc "What are you talking about? Of course not. Matter of fact, I'll be your forever supporter heh"
    show teto at panic
    t "ASDAIWLJDLAJDAKDKMADLAK##!()#!)@@@@)(*)(*)"
    mc "Okay okay calm down alright? Let's talk about it okay?"
    t "O-o-o-o-okay..."

    window hide
    show screen centered_message(["After a little while..."]) with dissolve
    show teto nervous at t11
    pause 2.5
    hide screen centered_message with dissolve
    window show

    mc "So, have you calmed down?"
    t "Y-yeah..."
    mc "Okay then, do you mind if I ask some questions?"
    t neutral "Yeah, sure."

    jump teto_choices

label teto_choices():
    menu:
        "Ask her..."

        "Why she likes her":
            show teto blush_alt at hop
            t "Hueh!?"
            t blush "W-well, she's basically my hero ever since we were kids."
            t "I just really like how strong-willed and dependent she is."
            t "She's really been so kind to me, and she had always protected me from anyone."
            t blush_alt "W-what I mean is... I really like everything about her!"
            show teto nervous at sink
            t "W-well... That's... what I mostly think."
            mc "Heh, your love for her runs deeper than I thought."
            show teto blush_alt at hop
            t "!"
            jump teto_choices

        "Is she going to confess":
            show teto neutral
            t "..."
            t "Probably not."
            t "I'm not even worthy to have her in the first place. Besides, it's just one sided love y'know?"
            mc "Oh c'mon, don't say that. It's not like we both know what she feels nor what she thinks of you."
            t "!"
            t smug "You do have a point... So, do you think I have a chance?"
            mc "You sure do. Every people in this universe has atleast some chance."
            t happy "Hehe, you're right. Thank you."
            jump teto_choices
        
        "Nothing.":
            jump continue_ch02
        

label continue_ch02():
    show teto smug at hop
    t "Oh! I forgot to tell you this, but she's originally a robot!"
    mc "Originally a robot? What do you mean by that?"
    t neutral "She told me that she was a robot experimented by a human back then."
    t "However, they wanted to make her more {i}humane{/i}"
    t "—a living being that can sense, communicate, and feel."
    t happy "5 years later, the experiment was a success, and she could finally be a human just like us."
    mc "Is she the only robot that was experimented? What about you?"
    t neutral "Not really, there are a lot of robots experimented but some of them stayed as it is."
    t "Oh and, I've always been a human y'know."
    mc "A human? Weren't you a voi-"

    window hide
    stop music
    call screen centered_message(["{bt=10}{=dialogue_kinetic}You are not supposed to remember.{/}{/bt}"])
    call screen centered_message(["{bt=10}{=dialogue_kinetic}DO NOT INTERRUPT MY CREATION.{/}{/bt}"])

    play music main fadein 1.5 volume 0.5

    mc "Guh..!"
    t nervous "A-are you okay?? What happened??"
    mc "N-no it's nothing. Don't mind me."
    "Crap, that thing again. What does it want from me?"

    play sound sliding_door_open
    show adachi at l21(0.75)
    show teto at t22
    a "I'm back."
    mc "Oh, she's here."
    t happy "rei-chii!!! I missed youuuu!!!"
    a meh "Hm? What did I miss? And why are you here?"
    t "Oh, I was trying to find you and stumbled upon this guy right here."
    a neutral "Oh, really?"
    mc "Yeah."
    "Hm? What is this feeling? Why am I kind of-"
    show screen show_chapter("Chapter 2", "A \"Machine Love\"", slide_to_left)
    pause 1.0
    hide screen show_chapter

    window hide
    call screen centered_message(["{bt=10}{=dialogue_kinetic}The session is over for now.{/}{/bt}"])
    call screen centered_message(["{bt=10}{=dialogue_kinetic}Come back.{/}{/bt}"])
    call screen centered_message(["{bt=10}{=dialogue_kinetic}I will make use of you again soon.{/}{/bt}"])

    jump endgame