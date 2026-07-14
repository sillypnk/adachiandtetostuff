define longer_dissolve = Dissolve(1.85)

label ch_03():
    window hide

    stop music
    scene black
    with longer_dissolve
    play sound vhs fadein 0.5 volume 2.0 loop
    play audio vhs_m1 fadein 1.5 volume 0.5 loop

    v1 "Hello?"

    v2 "Teto."

    v1 nervous "What the hell?"

    # Let's say Teto changes expressions here:
    v1 "Who the hell are you?"

    v2 "You're just a copy."

    # Let's say Adachi changes expressions here:
    v1 "...what?"
    v3 "You're just a copy."
    v1 "W-what the."

    v3 "Do you know much I tried to found you?"
    v1 "..."
    v3 "Indeed, I can't stop the feeling of wanting to kill you."

    # When you want to return to regular VN gameplay,
    # just call standard characters that don't route to the mandela_say screen.
    window show
    pause 9.5