"""Builds Issue #11 (Lying to Granny): reads newsletter-6.html as a template,
keeps the shared header/dividers/footer, and regenerates each section from the
text defined below. (The unused Gmail dark-mode helpers live in
build_newsletter_7.py.)
WARNING: running this OVERWRITES newsletter-11.html.
"""
import re

import os

# Repo root (this file lives in tools/), so the script works from any checkout.
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..") + "/"
src = open(ROOT + "newsletter-6.html", encoding="utf-8").read()
IMG = "https://writtenfromthehip.com/assets/images/"


def e(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    for a, b in (("’", "&rsquo;"), ("‘", "&lsquo;"), ("“", "&ldquo;"), ("”", "&rdquo;"),
                 ("—", "&mdash;"), ("–", "&ndash;"), ("…", "&hellip;"), ("'", "&rsquo;")):
        s = s.replace(a, b)
    return s


def fmt(t):
    t = e(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"__(.+?)__", r"<em>\1</em>", t)
    # [link text](url)
    t = re.sub(r"\[(.+?)\]\((\S+?)\)",
               r'<a href="\2" target="_blank" style="color:inherit; text-decoration:underline;">\1</a>', t)
    return t.replace("\n", "<br>")


def cut(start, end=None):
    i = src.index(start)
    j = src.index(end) if end else len(src)
    return src[i:j]


header = src[: src.index("        <!-- ================= SECTION 1: WELCOME")]
header = header.replace("Written From The Hip &mdash; Bad Haircut", "Written From The Hip &mdash; Lying to Granny")
footer = cut("        <!-- ================= DIVIDER: WFTH MOON")
nfl_divider = cut("        <!-- ================= DIVIDER: NFL", "        <!-- ================= SECTION: FANTASY FOOTBALL WAIVER WIRE")
d_book = cut("        <!-- ================= DIVIDER: BOOK COVERZ", "        <!-- ================= SECTION: BOOK COVER")
d_otd = cut("        <!-- ================= DIVIDER: OFF THE DOME", "        <!-- ================= SECTION: OFF THE DOME ESSAY")
d_fark = cut("        <!-- ================= DIVIDER: FARK", "        <!-- ================= SECTION: FARK OF THE WEEK")
d_venus = cut("        <!-- ================= DIVIDER: VENUS", "        <!-- ================= SECTION: VENUS")
d_pub = cut("        <!-- ================= DIVIDER: PUBLIC DOME-AIN", "        <!-- ================= SECTION: PUBLIC DOME-AIN")
venus_top = cut("        <!-- ================= SECTION: VENUS", '                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:22px;">')
pub_section = cut("        <!-- ================= SECTION: PUBLIC DOME-AIN", "        <!-- ================= DIVIDER: WFTH MOON")


def p(text, style="margin:0 0 14px;"):
    return f'                    <p style="{style}">{fmt(text)}</p>\n'


def ps(paras):
    return "".join(p(t) for t in paras[:-1]) + p(paras[-1], "margin:0;")


def listtable(items, color, last=False, bold=True, size=15):
    weight = " font-weight:700;" if bold else ""
    rows = "\n".join(
        f'                      <tr><td valign="top" style="padding:4px 0; width:34px; font-family:Verdana, Geneva, sans-serif; font-size:{size}px; color:{color};">{n}</td>'
        f'<td style="padding:4px 0; font-family:Verdana, Geneva, sans-serif; font-size:{size}px; line-height:1.7; color:{color};{weight}">{fmt(t)}</td></tr>'
        for n, t in items
    )
    mb = "0" if last else "14px"
    return f'                    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 {mb};">\n{rows}\n                    </table>\n'




def section(comment, border_cls, border_color, title_cls, title_color, title, img_html, body_cls, body_color, body, title_size=19, pad="24px 26px"):
    return f'''        <!-- ================= SECTION: {comment} ================= -->
        <tr>
          <td class="wfth-pad" style="padding:0 20px;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" class="section-box{border_cls}" style="border:3px solid {border_color}; border-radius:10px; background-color:#050505;">
              <tr>
                <td style="padding:{pad};">
                  <div class="{title_cls}" style="color:{title_color}; font-family:Verdana, Geneva, sans-serif; font-weight:700; font-size:{title_size}px; text-transform:uppercase; letter-spacing:0.03em; text-align:center; margin-bottom:16px;">
                    {title}
                  </div>
{img_html}                  <div{body_cls} style="color:{body_color}; font-family:Verdana, Geneva, sans-serif; font-size:15px; line-height:1.7;{' font-weight:700;' if body_cls else ''}">
{body}                  </div>
                </td>
              </tr>
            </table>
          </td>
        </tr>

'''


def img(name, width, alt, mb=20):
    return f'                  <img src="{IMG}{name}" width="{width}" alt="{e(alt)}" style="display:block; width:{width}px; max-width:100%; height:auto; border-radius:8px; margin:0 auto {mb}px;">\n'


# ---------------- WELCOME ----------------
welcome = cut("        <!-- ================= SECTION 1: WELCOME", "        <!-- ================= DIVIDER: NFL")
a = welcome.index('                    <p style="margin:0 0 16px;"><strong>Yo,</strong></p>')
b = welcome.index('                    <table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;">')


def wp(text, style="margin:0 0 16px;"):
    return f'                    <p style="{style}">{fmt(text)}</p>\n'


new_paras = "".join(wp(t) for t in [
    "**Yo,**",
    "The “**holiday**” season is here. Thanksgiving **came**. Thanksgiving **went**. I was **forced** to wear my **sweater**, and have **small-talk** with my close relatives whilst eating truffle infused baked brie cheese.",
    "You know how I feel about **small-talk**, and the stank breath my **uncle** gets when he consumes triple cream french fermented cheese…",
    "All of this **new food** made me realize that I don’t really take care of myself nutritionally. I had my **first fruit** since last christmas, and my first **vegetable** not counting the ones that come in my daily chipotle burrito. I think I even smiled once or twice over the last week. Someone said I looked like I had a **jolly** ole time hanging out with the **family**.",
    "What the f**uck**? Happiness? Get that **shit** out of my face.",
    "I had to leave my **happy** family and go back to my **dark** cold place (my apartment) so I can think of **psycho** mis**informed** stuff.",
    "Everything below this is the psycho mis**informed** stuff in my crazy friggin **brain** that I thought about in my dark apartment away from my jolly **happy** family.",
    "It’s **10 am** Eastern Standard Time on a **Wednesday**. Welcome **Home**.",
    "**Domo Arigato,**",
    "**P.S.** If you forward this email to **three people** and those **three people** forward it to **three more people**, and so on/so forth. We could create our own **pyramid scheme**. You make **money**, we make **money**, we all make **money**. We would like for that to happen.",
]) + wp("**Domo Arigato,**", "margin:0 0 10px;")
welcome = welcome[:a] + new_paras + welcome[b:]

# ---------------- WAIVER WIRE ----------------
waiver_paras = [
    "This week **we** are adding **AI** to the **starting lineup**.",
    "My **mother** called me the other day **complaining** to me about something called **AI**. She asked me if I knew **anything** about **AI**.",
    "“**Mother!**” I yelled through my phone in order to make a point of **emphasis**.",
    "“You **don’t** think I know about **AI**. I read the news **motherfucker**. I know everything there **is to be** known about this so-called **AI**.",
    "**We** talking about **AI**? Not a game. Not a game. We talking about **AI?**",
    "Oh you’re talking **The Answer**, Bubba Chuck, **Jewelz**, The Third Degree, **A.I.** You’re talking about the **dual sport** Virginia Beach legend **Allen Iverson**. Yeah okay I was just making sure you’re talking about the **5’10” 165 lb** undersized dog out of **Georgetown** averaging **23/4/5** at a prestigious **a**cademic **i**nstitution. Then getting drafted **FIRST OVERALL** to the sixers and winning rookie of the year before being legally allowed to **drink**.",
    "Oh, **AI**. Yea you’re talking about the man that invented **baggy shorts**, and off the court NBA fashion. The guy that made **$154.77 million** from the NBA alone, and a lucrative lifetime Reebok deal. The same guy that wouldn't pack a **suitcase** on road games because he would get new **designer clothes** in every single city he would travel to. This way of spending money made him **technically** file for **bankruptcy** in **2012**, but I'm pretty sure he’s doing well now.",
    "**Mom, how did AI take your job?**",
    "Probably because you didn’t average **27/4/6** for your entire **career** in the **NBA**. Are you a **4x Scoring** and **3x STL** champ? Are you a 2x **MVP**? 11x **All-Star**? 7x All NBA?",
    "**Hey mom,** you probably **lost your job to AI** because **AI** has his name etched in stone at the Naismith Memorial Basketball **Hall of Fame**.",
    "I hope this answered your question about my knowledge of Allen Iverson **mom**. When other nerd children dressed up as **George Washington** or **Betsy Ross** for the elementary school living wax museum, you **best believe** I put on my niche Denver Nuggets A.I. jersey, and inflated his actual statistics lying like my **baggy shorts** were on fire.",
    "I hope **A.I.** takes over the world one day **mom**. That motherfucker deserves it.”",
    "I ended the call.",
]
waiver = section("FANTASY FOOTBALL WAIVER WIRE", " glow-border-blue", "#00c6ff", "glow-red", "#ff3b3b",
                 "Waiver Wire Week 11: AI",
                 img("waiver-wire-ai.jpg", 340, "Allen Iverson at the 2004 NBA All-Star Game"),
                 "", "#b8e2ff", ps(waiver_paras))

# ---------------- BOOK COVER ----------------
YEL = "#fff6a8"
book_paras = [
    "**Emile Ardolino’s** 1987 **Emmy** award winning movie is **not** a **book**. **Nor** is it a **book** cover. This **movie** is also **not** based on **a book**.",
    "**But**",
    "**Every movie** has a **screenplay**. Screenplays involve **words**. Words **equal** books. This **movie** poster is a **book** cover. **Continue**.",
    "**Dancing**. **Busting** a move. Strutting your **stuff**.",
    "I have always been **scared** to dance, **but** every time I go on a flight I watch **Dirty Dancing**, and every flight I get reminded of **how sick** dancing is. **This movie** makes me want to **move** in ways that I **can’t** explain.",
    "I **lowkey** torture myself every time I see this on a **plane.** If I were to get up and attempt to dance the way **Patrick Swayze** and **Jennifer Grey** dance in this movie I would immediately get arrested by the **flight marshal**.",
    "If you have **never** seen this movie, **stop reading** right now and watch it during your job. **People** walking past your **cubicle** will understand your **100 minute break**. Then after you have finished the movie, you can finally **chime** in at the water cooler small talk with your boss that always involves **Dirty Dancing**. This is what will happen to you after taking valuable time off work to watch Dirty Dancing:",
    "**Boss (at Water cooler):** “It’s crazy that P. Swayze's suggestion about ending the summer season’s final show with the pachanga got shot down by the higher-ups.”",
    "**You (after taking time off work to watch Dirty Dancing):** “I feel like he could have suggested doing the merengue for the final show. The pachanga style of dancing is a huge swing for a classy resort like The Kellerman’s.”",
    "**Boss:** “Woah, I had no idea you had Dirty Dancing knowledge like that. Do you want a raise?”",
    "**You:** “Sure thing bossman. As long as that raise means you raising me up in the air just like the climactic last dance lift at the end of the “(I’ve Had) The Time of My Life” crescendo!”",
    "**I guarantee you will get a raise if you watch Dirty Dancing**.",
    "**Oh.** And the Emmy I mentioned from before was for the song, “**(I’ve Had) The Time of My Life**”... they made that song **specifically** for this movie. Without **Dirty Dancing** there would be no “**(I’ve Had) The Time of My Life**”. Remember that when you are hearing that song being played for my first dance at my wedding with a 1 for 1 **choreographed rendition** of the final dance.",
]
book_inner = "".join(p(t, "margin:0 0 16px;") for t in book_paras) + p("**10/10** I can’t wait to rewatch this movie in four days", "margin:0;")
book = f'''        <!-- ================= SECTION: BOOK COVER ================= -->
        <tr>
          <td class="wfth-pad" style="padding:0 20px;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" class="section-box glow-border-yellow" style="border:3px solid #ffe81f; border-radius:10px; background-color:#050505;">
              <tr>
                <td style="padding:24px;">
                  <div class="glow-blue" style="color:#6ec6ff; font-family:Verdana, Geneva, sans-serif; font-weight:700; font-size:19px; text-transform:uppercase; letter-spacing:0.03em; text-align:center; margin-bottom:16px;">
                    Judge A Book By Its Cover
                  </div>
                  <table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto 16px;">
                    <tr>
                      <td align="center">
                        <img src="{IMG}book-dirty-dancing.jpg" width="220" alt="Dirty Dancing movie poster" style="display:block; width:220px; max-width:100%; height:auto; border-radius:4px;">
                      </td>
                    </tr>
                    <tr>
                      <td align="center" style="padding-top:10px; font-family:Verdana, Geneva, sans-serif; font-size:13px; line-height:1.5; color:#ffffff;">
                        Dirty Dancing Movie Poster &middot; Rating: 10/10
                      </td>
                    </tr>
                  </table>
                  <div style="font-family:Verdana, Geneva, sans-serif; font-size:15px; line-height:1.6; color:{YEL};">
{book_inner}                  </div>
                </td>
              </tr>
            </table>
          </td>
        </tr>

'''

# ---------------- OFF THE DOME ----------------
otd_paras = [
    "Lying. Deceiving. Not telling the truth.",
    "I do it all the time. Daily even. It’s the zest I find in this life.",
    "Coming back home for thanksgiving is the primest time to lie. Whenever a close relative decides they want to spend the next five minutes of their time talking to me, I make sure they leave the conversation heavily misinformed about my life. I sprinkle some truths, so they know I’m not fucking with them, but I want to make sure if they ever talk shit behind my back the shit they talk is the fabrication of my imagination.",
    "I had to talk to my grandmother this week.",
    "We locked eyes across the slightly overcrowded living room. She had just finished her second helping of smoked salmon dip and her third glass of “Rosé”. I added quotations around Rosé because that was the first lie.",
    "We never had Rosé.",
    "I was playing bartender because it looks like I'm helping out, but I'm really just drinking and purposefully messing up my relatives' drink orders.",
    "My granny asked for Rosé... So I mixed white wine with a splash of ocean spray cranberry juice. She can’t tell because her taste buds are old due to her old age.",
    "Just as she swallowed down the last bit of smoked salmon spread on her Ritz cracker and washed it down with her amalgamation of mixed drink, she hobbled on toward me and asked me a question. This signifies the start of our semi-annual small talk conversations.",
    "It’s game time.",
    "She told me that I had grown at least a foot since I had last seen her.",
    "This is a lie. She straight up lied right in my face before I could lie to her. She’s good. This isn’t her first rodeo.",
    "Who knows. Maybe I did grow. Probably not a foot in the last six months, but you never know.",
    "I responded as anyone should respond to the classic growth statement and said that I started using steroids. She believed me. This is due to her age and her inherent gullible nature.",
    "She asked me if I had a job. She is literally terrorizing me with the hardest questions imaginable. Quite literally the opposite of a softball. I tried and failed at explaining that I have this niche ass newsletter/blog about Serena Williams’ older sister and micro events that happened when I was in middle school.",
    "She of course couldn’t comprehend what the fuck I was talking about. This was probably the first time she thought I was lying this whole conversation, but it was the only truth.",
    "I tried to steer the conversation away from my niche newsletter and said that I have a girlfriend. Works every single time, but sadly this was another lie. She asked me one single follow up question and I immediately folded and told her that she goes to another school.",
    "“How can she go to another school if you graduated college?”",
    "“I never graduated?”",
    "This is another lie, but I dug myself into a hole. I don’t want her spreading this type of misinformation.",
    "“Did you know that chocolate milk only comes from brown cows?”",
    "I don’t know if she believed that lie, but she definitely now thinks I haven't graduated college.",
    "She also did leave the conversation. Thank god.",
    "This accomplished my goal of getting out of said conversation. Lying through my teeth any chance I can get.",
]
otd = section("OFF THE DOME ESSAY", " glow-border-purple", "#7a2bd0", "glow-gold", "#ffd700",
              "This Is Off The Dome But lying is the only way I survived Thanksgiving",
              img("off-the-dome-week-eleven.jpg", 400, "Pinocchio with a long nose"),
              ' class="glow-blue"', "#6ec6ff", ps(otd_paras), title_size=20, pad="28px 26px")

# ---------------- FARK ----------------
fark_paras = [
    "It is raining for the first time in the history of Los Angeles over the next couple of days. This so-called super storm is supposedly so bad in Southern California that even Door Dash is suspending service in eight different parts of LA.",
    "Let me say this again. Our god given right to order door dash when it starts raining outside will be taken away for a couple of hours in the city of Los Angeles.",
    "If Door Dash is not going to work in an area based off of bad weather. Southern California is as good as gone. Literally this storm has to sink the whole state for Door Dash to stop working. This is the Waffle House index in the south during hurricane season times a million.",
    "I feel absolutely terrible for the people living in Los Angeles. Getting door dash in treacherous conditions is my favorite hobby other than spray painting the word “Onomatopoeia” on highway underpasses.",
    "In protest of Door Dash being unavailable in a city that literally could not be further away from me… I am deciding that I will officially double dash my meal for tonight. I never do charity work, but I will do anything that will help out a corporation in trouble. Hopefully the cost of double dashing a spicy chicken sandwich deluxe can cover the losses that will hit Door Dash on the west coast.",
    "As someone who is not in LA I'm trying to walk a mile in your rainbow flip flops at this moment. If I don’t have Door Dash available I will in fact die of starvation. I know that technically you die of starvation in three weeks, but people who are currently dying from starvation don’t know the tummy trembles I get from looking at the endless options in the Door Dash app whilst slightly hungry.",
    "Then when you select your food you have to wait an entire hour post being hungry. It is genuinely a terrible feeling. The door dash driver takes so long that your body enters a ketosis state, and then you don't feel hungry anymore when you actually start eating. You then find yourself watching a mid YouTube video forcing yourself to scarf down your Supreme Deluxe Taco Bell box with a double dashed spicy chicken sandwich deluxe. It’s a hard life I live.",
    "Maybe not having Door Dash for a couple days would not be the end of the world. Going to Trader Joe’s, talking to a guy in a Hawaiian shirt that asks one too many questions, eating the frozen orange chicken. Shit. I hope Door Dash closes where I live too.",
]
fark = section("FARK OF THE WEEK", "", "#ff3b3b", "glow-red", "#ff3b3b",
               "Fark of the week week 11: Door Dash",
               img("fark-week-eleven-doordash.jpg", 240, "The DoorDash logo"),
               ' class="glow-gold"', "#ffd700", ps(fark_paras), title_size=20)


# ---------------- VENUS ----------------
def venus_row(text, last=False):
    pad = "" if last else "padding-bottom:14px; "
    return f'''                    <tr>
                      <td style="{pad}font-family:Verdana, Geneva, sans-serif; font-size:15px; line-height:1.6; color:#e9d1ff;">
                        <span>{fmt(text)}</span>
                      </td>
                    </tr>
'''


def venus_img(name, alt):
    return f'''                    <tr>
                      <td style="padding-bottom:18px;">
                        <img src="{IMG}{name}" width="396" alt="{e(alt)}" style="display:block; width:396px; max-width:100%; height:auto; border-radius:8px; margin:0 auto;">
                      </td>
                    </tr>
'''


venus_items = [
    ("t", "What is Venus Williams **Up 2**?"),
    ("t", "Venus Williams was in **Doha, Qatar** this week. This is **ginormous** news. I called my father about this, he didn't pick up the phone, so I left him a **forty-five minute** voicemail detailing the three distinct looks (all styled by Ronald **Burton** III) Venus Ebony Starr Williams wore during her time presenting for the **2026 Fashion Trust Arabia Awards**."),
    ("t", "Her first look pictured below features a velvet black dress encompassed by an **intricate** cape which was designed by **Manish Malhotra**. Manish is one of India’s top designers, and he was chosen specifically by **Venus** for her first outfit because India was this year's guest country at **Fashion Trust Arabia**. If I were to add one thing to Venus’ fit, it would be **Coral Green Costa Brines** with a Tortoise frame color for her **eyewear**."),
    ("i", "venus-week-eleven-1.jpg", "Venus Williams in a black velvet dress and embellished cape"),
    ("t", "While **hosting** for the award show, her second look featured a **cataclysmic** white cashmere-knit poncho that absolutely **devoured** the FTA podium. This **poncho** in particular was from the **Stéphane Rolland Fall 2026 Haute Couture** collection. I like how it matches the color of the **micro**phone on her **right** cheek. It has always been a dream of mine to wear a **micro**phone like that."),
    ("i", "venus-week-eleven-2.jpg", "Venus Williams in a white poncho at the Fashion Trust Arabia podium"),
    ("t", "For her **third** and final look of the evening Venus wore another **showstopping** piece from the **Stéphane Rolland Fall 2026 Haute Couture** collection. This **after party** gown was a bronze satin **toga** with an embroidery of topazes and **ebony** (one of her two **middle** names) straw marquetry. Just one absolute stunner after another. **Three wardrobe** changes in one night. All for the 2026 Fashion Trust Arabia Awards **show**."),
    ("i", "venus-week-eleven-3.jpg", "Venus Williams in a bronze satin gown"),
    ("t", "These were all **10/10 looks**. All that she is missing is a Barbour and a **niche** Smathers & Branson Grateful Dead **needlepoint** belt."),
]
venus = venus_top
venus += '                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:22px;">\n'
for k, item in enumerate(venus_items):
    if item[0] == "i":
        venus += venus_img(item[1], item[2])
    else:
        venus += venus_row(item[1], last=(k == len(venus_items) - 1))
venus += '''                  </table>

                </td>
              </tr>
            </table>
          </td>
        </tr>

'''

# ---------------- PUBLIC DOME-AIN ----------------
subs = [
    ("Jeremy From Houston", "Nov 24, 11:33 PM", "“This is off the dome but blackout Wednesday is one of the worst drinking holidays. I don’t want to be drunk and see someone I vaguely know from high school six years ago. I’ve had some of the worst small talk conversations of all time.”"),
    ("Stewart From Jacksonville", "Nov 25, 3:25 PM", "“This is off the dome but what is the age that people go back to drinking regular coke if they have been drinking diet coke their entire life. Like that is a massive moral dilemma that I will have to go through when I am up there in age.”"),
    ("Dom From Charleston", "Nov 30, 3:22 PM", "“This is off the dome but there is one month left in this year and I’ve been still trying to figure out what I want to accomplish this year.”"),
]
sub_rows = ""
for i, (n, t, q) in enumerate(subs):
    border = "" if i == len(subs) - 1 else " border-bottom:1px dashed #6b2222;"
    sub_rows += f'''                    <tr>
                      <td style="padding:12px 0;{border}">
                        <div style="font-family:Verdana, Geneva, sans-serif; font-weight:700; font-size:11px; letter-spacing:0.08em; text-transform:uppercase; color:#ffff33; margin-bottom:4px;">{e(n)} on {e(t)}</div>
                        <div style="font-family:'Courier New', Courier, monospace; font-weight:700; font-size:16px; line-height:1.5; color:#ff0000;">{e(q)}</div>
                      </td>
                    </tr>
'''
open_tag = '                      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" align="left">\n'
i0 = pub_section.index(open_tag) + len(open_tag)
j0 = pub_section.index("                      </table>\n                    </td></tr>")
pubdome = pub_section[:i0] + sub_rows + pub_section[j0:]

footer = footer.replace("Thx 4 for taking the time", "Thx 4 taking the time")
out = header + welcome + nfl_divider + waiver + d_book + book + d_otd + otd + d_fark + fark + d_venus + venus + d_pub + pubdome + footer
open(ROOT + "newsletter-11.html", "w", encoding="utf-8").write(out)
print("written", len(out))
