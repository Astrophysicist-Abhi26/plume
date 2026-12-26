"""Draws docs/sumit.svg: a cartoon young scientist, not a likeness. Bold ink lines, flat shading, a white mouse on his shoulder,
a plain tiger butterfly landing on his finger, and lab goggles that drop when he is tapped (class "cool" on the svg) or now and then
by themselves.  Run from the repository root: python tools/make_avatar.py"""
import math
import os
import re

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "sumit.svg")
INK = "#0c2b33"
HAIR, HAIR2, SHINE = "#1d1614", "#33241f", "#6d4a3b"
SKIN, SHADE, BLUSH = "#d9a074", "#bd7f55", "#ee8262"
HOOD, HOOD2, HOOD3 = "#ff8a2e", "#d9651a", "#ffb067"

STYLE = """
.who{transform-origin:220px 430px;animation:sway 6.4s ease-in-out infinite}@keyframes sway{0%,100%{transform:rotate(-1.2deg)}50%{transform:rotate(1.2deg)}}
.head{transform-origin:214px 300px;animation:nod 7.5s ease-in-out infinite}@keyframes nod{0%,100%{transform:rotate(-2.4deg)}45%,60%{transform:rotate(2.6deg)}}
.eye{transform-box:fill-box;transform-origin:center;animation:blink 5.4s infinite}@keyframes blink{0%,93%,100%{transform:scaleY(1)}96%{transform:scaleY(.08)}}
.brow{animation:brow 7.5s ease-in-out infinite}@keyframes brow{0%,38%,72%,100%{transform:none}46%,64%{transform:translateY(-6px)}}
.arm{transform-origin:352px 440px;animation:arm 3.8s ease-in-out infinite}@keyframes arm{50%{transform:translateY(-4px) rotate(-1.4deg)}}
.wing{transform-origin:0 0;animation:flap 1.5s ease-in-out infinite}@keyframes flap{0%,46%,100%{transform:scaleX(1)}23%{transform:scaleX(.34)}60%{transform:scaleX(.7)}74%{transform:scaleX(1)}}
.nose{transform-box:fill-box;transform-origin:center;animation:sniff .42s ease-in-out infinite}@keyframes sniff{50%{transform:translate(1.6px,-1.6px) scale(1.1)}}
.mhead{transform-origin:86px 262px;animation:peek 5.2s ease-in-out infinite}@keyframes peek{0%,100%{transform:rotate(3deg)}40%,62%{transform:rotate(-9deg)}}
.wisk{transform-origin:112px 250px;animation:wisk .42s ease-in-out infinite}@keyframes wisk{50%{transform:rotate(5deg)}}
.tail{fill:none;animation:tail 4s ease-in-out infinite;transform-origin:52px 300px}@keyframes tail{50%{transform:rotate(6deg)}}
.scent{stroke-dasharray:10 13;animation:scent 2.2s linear infinite}@keyframes scent{to{stroke-dashoffset:-46}}
.goggles{animation:goggles 15s ease-in-out infinite;transition:transform .35s cubic-bezier(.3,1.5,.5,1)}
@keyframes goggles{0%,64%,90%,100%{transform:translateY(0)}67%,87%{transform:translateY(80px)}}
.glint{animation:glint 15s linear infinite}@keyframes glint{0%,69%{transform:translateX(-90px)}76%,100%{transform:translateX(170px)}}
.cool .goggles{animation:none;transform:translateY(80px)}.cool .brow{animation:none;transform:translateY(-8px)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def eye(cx, side):
    """side -1 is the eye on the left of the picture."""
    x = lambda v: f"{cx + side * v:.1f}"
    lid = f"M{x(-15)} 217C{x(-11)} 203 {x(9)} 201 {x(16)} 214"
    return (f'<g class="eye"><path d="{lid}C{x(13)} 229 {x(-10)} 231 {x(-15)} 217Z" fill="#fff"/>'
            f'<circle cx="{cx + 2}" cy="216" r="9.8" fill="#3a2114"/><circle cx="{cx + 2}" cy="218" r="6.2" fill="#6d4226"/><circle cx="{cx + 2}" cy="216" r="4.9" fill="#120b08"/>'
            f'<circle cx="{cx + 5.6}" cy="212" r="3.3" fill="#fff"/><circle cx="{cx - 1.8}" cy="220.6" r="1.5" fill="#fff"/>'
            f'<path d="{lid}" fill="none" stroke="{INK}" stroke-width="4.6" stroke-linecap="round"/></g>')


def wisp(d, c, w=9):
    return f'<path class="scent" d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity=".75"/>'


def butterfly():
    wing = ('<path d="M2 3C20 -2 38 13 31 28C25 40 7 34 1 11Z" fill="#ffa95c"/><path d="M1 0C7 -26 33 -50 51 -43C61 -38 46 -8 2 3Z" fill="#ff8a2e"/>'
            '<path d="M32 -45C43 -51 58 -47 54 -34C50 -23 42 -15 35 -11C41 -22 41 -34 32 -45Z" fill="#3a1c10" stroke="none"/>'
            '<g fill="#fff" stroke="none"><circle cx="45" cy="-39" r="3"/><circle cx="47" cy="-30" r="2.4"/><circle cx="42" cy="-24" r="2"/></g>'
            '<g fill="#3a1c10" stroke="none"><circle cx="15" cy="12" r="2"/><circle cx="22" cy="18" r="2"/><circle cx="13" cy="22" r="1.8"/></g>')
    return (f'<g transform="translate(344 196) rotate(16)"><g stroke="{INK}" stroke-width="4" stroke-linejoin="round"><g class="wing">{wing}</g><g transform="scale(-1 1)"><g class="wing">{wing}</g></g></g>'
            f'<ellipse cx="0" cy="6" rx="4.4" ry="17" fill="#3a1c10"/><circle cx="0" cy="-14" r="5.6" fill="#3a1c10"/><circle cx="-2" cy="-15" r="1.3" fill="#fff"/><circle cx="2.4" cy="-15" r="1.3" fill="#fff"/>'
            '<path d="M-2 -18C-5 -28 -10 -32 -14 -33M2 -18C5 -28 10 -32 14 -33" fill="none" stroke="#3a1c10" stroke-width="2.6" stroke-linecap="round"/><circle cx="-14" cy="-33" r="2.2" fill="#3a1c10"/><circle cx="14" cy="-33" r="2.2" fill="#3a1c10"/></g>')


def mouse():
    return (f'<g stroke="{INK}" stroke-width="4.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<g class="tail"><path d="M54 306C30 312 20 334 34 352" stroke-width="9.6"/><path d="M54 306C30 312 20 334 34 352" stroke="#ffb3b8" stroke-width="4.6"/></g>'
            f'<path d="M48 314C40 280 58 258 84 258C110 260 122 288 116 316C98 326 62 326 48 314Z" fill="#fffaf0"/><path d="M58 312C54 292 62 278 72 274" fill="none" stroke="#d8cfc0" stroke-width="4"/>'
            f'<g class="mhead"><ellipse cx="66" cy="220" rx="15" ry="16" fill="#fffaf0"/><ellipse cx="66" cy="221" rx="8" ry="9.4" fill="#ffb3b8" stroke="none"/>'
            f'<path d="M56 250C52 228 74 218 94 228C108 235 118 242 121 248C121 258 100 270 80 270C66 270 58 262 56 250Z" fill="#fffaf0"/>'
            f'<ellipse cx="88" cy="221" rx="12.6" ry="14.6" fill="#fffaf0" transform="rotate(14 88 221)"/><ellipse cx="88" cy="222" rx="6.8" ry="8.6" fill="#ffb3b8" stroke="none" transform="rotate(14 88 222)"/>'
            f'<circle cx="98" cy="242" r="4.4" fill="{INK}" stroke="none"/><circle cx="99.6" cy="240.2" r="1.6" fill="#fff" stroke="none"/><path d="M108 259C104 262 100 262 97 260" fill="none" stroke-width="2.8"/>'
            f'<g class="nose"><ellipse cx="121" cy="248" rx="5.4" ry="4.6" fill="#ff7f8e" stroke-width="3"/></g>'
            f'<g class="wisk"><path d="M110 252L130 240M111 254L134 253M110 256L129 266" fill="none" stroke="#fff7e4" stroke-width="2"/></g></g>'
            f'<path d="M74 318C70 306 82 300 88 308M98 318C96 306 108 302 112 310" fill="#ffc9cc" stroke-width="3.8"/></g>')


def avatar():
    bg = ('<circle cx="220" cy="226" r="190" fill="#17505a"/><g clip-path="url(#sm-disc)"><circle cx="220" cy="196" r="190" fill="url(#sm-glow)"/>'
          + wisp("M20 392C70 340 34 296 82 250S70 158 122 118S140 60 190 36", "#ff8a2e") + wisp("M430 350C392 316 420 272 386 236S404 150 352 110S350 58 300 30", "#ffcf52")
          + wisp("M52 420C110 372 88 330 128 292", "#6fdc98", 7) + wisp("M412 420C360 388 400 340 360 300", "#ff7f8e", 7)
          + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff7e4" opacity=".5"/>' for x, y, r in ((74, 128, 3), (120, 74, 2.4), (330, 70, 3), (386, 170, 2.6), (58, 200, 2.2), (292, 52, 2), (156, 56, 2.6))) + "</g>"
          f'<circle cx="220" cy="226" r="190" fill="none" stroke="{INK}" stroke-width="7"/><circle cx="220" cy="226" r="190" fill="none" stroke="url(#sm-rim)" stroke-width="3.4"/>')
    hood_back = f'<path d="M118 322C104 270 142 246 214 246C288 246 326 270 312 322Z" fill="{HOOD2}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    body = (f'<path d="M184 268H246V318C246 336 184 336 184 318Z" fill="{SHADE}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M52 446C54 372 84 336 140 318L176 304C186 328 246 328 256 304L292 318C350 336 380 372 384 446Z" fill="{HOOD}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M176 304C186 328 246 328 256 304L268 309C262 348 170 348 163 309Z" fill="{HOOD3}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M190 336C188 358 190 372 187 390M242 336C244 356 241 370 245 384" fill="none" stroke="#fff7e4" stroke-width="5" stroke-linecap="round"/><circle cx="187" cy="393" r="5" fill="#fff7e4" stroke="{INK}" stroke-width="3"/><circle cx="245" cy="387" r="5" fill="#fff7e4" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M96 446C100 412 104 392 112 374M334 446C332 412 326 392 318 374" fill="none" stroke="{HOOD2}" stroke-width="6" stroke-linecap="round"/>'
            # a small brain badge
            f'<g transform="translate(284 384)"><circle r="21" fill="#fff7e4" stroke="{INK}" stroke-width="4"/><path d="M-1 -11C-9 -14 -14 -7 -12 -2C-16 3 -11 10 -5 9C-3 12 -1 11 -1 9ZM2 -11C10 -14 15 -7 13 -2C17 3 12 10 6 9C4 12 2 11 2 9Z" fill="#ff7f8e" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/></g>')
    face = (f'<path d="M136 214C124 208 120 226 126 238C130 248 138 250 144 246M288 214C300 208 304 226 298 238C294 248 286 250 280 246" fill="{SKIN}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M140 176C134 238 142 270 176 292C198 306 230 306 252 292C284 270 292 238 286 176C280 124 148 122 140 176Z" fill="{SKIN}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M150 252C160 274 176 290 196 296C222 302 250 294 264 274C246 288 208 292 184 280C168 272 158 264 150 252Z" fill="{SHADE}" opacity=".55"/>'
            f'<ellipse cx="164" cy="246" rx="13" ry="7.5" fill="{BLUSH}" opacity=".45"/><ellipse cx="264" cy="246" rx="13" ry="7.5" fill="{BLUSH}" opacity=".45"/>'
            + eye(184, -1) + eye(244, 1) +
            f'<g class="brow"><path d="M163 194C172 183 190 182 202 190" fill="none" stroke="{HAIR}" stroke-width="8.4" stroke-linecap="round"/></g><path d="M228 189C240 181 256 183 266 193" fill="none" stroke="{HAIR}" stroke-width="8.4" stroke-linecap="round"/>'
            f'<path d="M215 214C213 226 206 236 209 242C213 247 220 246 224 243" fill="none" stroke="{INK}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M184 256C198 262 234 262 248 253C246 276 232 284 216 284C200 284 188 274 184 256Z" fill="#7c2a24" stroke="{INK}" stroke-width="4.6" stroke-linejoin="round"/><path d="M189 260C204 264 230 264 243 258L241 266C226 271 206 271 192 267Z" fill="#fff"/><path d="M202 280C208 273 224 273 231 279C222 285 210 285 202 280Z" fill="#ff7f8e"/>')
    hair = (f'<path d="M134 210C116 170 122 122 160 104C172 80 214 74 236 88C272 82 306 112 302 150C308 172 300 196 291 210C290 190 286 176 276 166C262 172 246 168 236 158C224 172 200 172 188 160C176 174 158 176 148 172C140 182 137 196 134 210Z" fill="{HAIR}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M158 118C170 102 188 100 198 108M214 98C230 92 248 98 256 110M270 118C282 126 288 140 286 152" fill="none" stroke="{SHINE}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M150 150C160 156 176 154 184 144M200 150C212 156 226 152 232 142M250 148C260 154 272 152 278 146" fill="none" stroke="{HAIR2}" stroke-width="6" stroke-linecap="round"/>')
    lens = "M150 112C150 102 158 98 170 98H206C212 98 215 104 219 104C223 104 226 98 232 98H262C274 98 282 102 282 112V134C282 146 274 151 262 151H238C228 151 226 140 217 140C208 140 206 151 196 151H170C158 151 150 146 150 134Z"
    goggles = (f'<g class="goggles"><path d="M150 122C142 122 136 128 131 136M282 122C290 122 296 128 301 136" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M150 122C142 122 136 128 131 136M282 122C290 122 296 128 301 136" fill="none" stroke="#6fdc98" stroke-width="6" stroke-linecap="round"/>'
               f'<path d="{lens}" fill="url(#sm-lens)" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/><path d="{lens}" fill="none" stroke="#6fdc98" stroke-width="5.6" stroke-linejoin="round"/>'
               f'<g clip-path="url(#sm-lenses)"><path class="glint" d="M172 92L152 158H170L190 92ZM198 92L178 158H185L205 92Z" fill="#fff" opacity=".7"/></g></g>')
    arm = (f'<g class="arm"><path d="M322 446C322 400 330 366 342 338L386 348C390 382 392 412 388 446Z" fill="{HOOD}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M370 374C374 402 376 422 374 446H388C392 410 390 382 386 348L372 346Z" fill="{HOOD2}"/>'
           f'<path d="M337 342C352 332 378 336 391 348L387 364C374 352 350 350 335 359Z" fill="{HOOD3}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
           # a hand with one finger up, thumb across the folded ones
           f'<path d="M344 340C336 326 332 308 336 294L334 236C333 221 354 219 355 234L358 278C364 270 376 272 378 282C386 280 393 286 392 296C398 298 401 304 399 312C396 326 390 338 384 344C372 338 358 336 344 340Z" fill="{SKIN}" stroke="{INK}" stroke-width="5.4" stroke-linejoin="round"/>'
           f'<path d="M359 280V298M378 284V300M392 298L388 310" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/><path d="M337 300C334 312 342 322 356 320C368 322 376 316 375 308C373 301 364 301 356 304C348 306 342 304 337 300Z" fill="{SKIN}" stroke="{INK}" stroke-width="4.4" stroke-linejoin="round"/>'
           f'<path d="M339 231C339 224 349 223 350 230L350 235L339 236Z" fill="#f3cda9"/>{butterfly()}</g>')
    style = re.sub(r"(^|[}\n])\.(?!cool)", r"\1.sumit .", STYLE).replace(".cool ", ".sumit.cool ").replace("{*{", "{.sumit *{")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="sumit" viewBox="0 0 440 440" role="img" aria-labelledby="st sd"><title id="st">Sumit</title>'
            f'<desc id="sd">Cartoon of a young scientist with wavy dark hair and lab goggles, in an orange hoodie, with a white mouse on his shoulder and a butterfly landing on his finger.</desc>'
            f'<style>{style}</style><defs><clipPath id="sm-disc"><circle cx="220" cy="226" r="190"/></clipPath><clipPath id="sm-body"><path d="M0 0H440V226H410A190 190 0 0 1 30 226H0Z"/></clipPath><clipPath id="sm-lenses"><path d="{lens}"/></clipPath>'
            f'<radialGradient id="sm-glow" cx="50%" cy="48%"><stop offset="0" stop-color="#ffcf52" stop-opacity=".55"/><stop offset=".5" stop-color="#6fdc98" stop-opacity=".22"/><stop offset="1" stop-color="#6fdc98" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="sm-lens" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fd6ff" stop-opacity=".82"/><stop offset=".55" stop-color="#2f8fb0" stop-opacity=".72"/><stop offset="1" stop-color="#ffcf52" stop-opacity=".7"/></linearGradient>'
            f'<linearGradient id="sm-rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fd6ff"/><stop offset=".5" stop-color="#6fdc98"/><stop offset="1" stop-color="#ffcf52"/></linearGradient></defs>'
            f'{bg}<g clip-path="url(#sm-body)"><g class="who">{hood_back}{body}<g class="head">{face}{hair}{goggles}</g>{mouse()}</g>{arm}</g></svg>')


if __name__ == "__main__":
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(avatar())
