init python:
    renpy.register_shader("my.vhs_effect",variables="""
        uniform float u_time;
        uniform sampler2D tex0;
        varying vec2 v_tex_coord;
    """,fragment_200="""
        vec2 uv=v_tex_coord;
        uv.x+=sin(uv.y*10.0+u_time*5.0)*0.002;
        uv.x+=cos(uv.y*100.0+u_time*20.0)*0.001;
        vec4 color=texture2D(tex0,uv);
        float red=texture2D(tex0,uv+vec2(0.002,0.0)).r;
        float blue=texture2D(tex0,uv-vec2(0.002,0.0)).b;
        color.r=red;
        color.b=blue;
        float scanline=sin(v_tex_coord.y*600.0)*0.05;
        color.rgb-=(scanline*color.a);
        gl_FragColor=color;
    """)

transform VHSCustom:
    mesh True
    shader ("renpy.texture", "my.vhs_effect")