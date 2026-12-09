"""Builds Issue #12 (Don't Try New Things): reads newsletter-6.html as a template,
keeps the shared header/dividers/footer, and regenerates each section from the
text defined below. (The unused Gmail dark-mode helpers live in
build_newsletter_7.py.)
WARNING: running this OVERWRITES newsletter-12.html.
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
header = header.replace("Written From The Hip &mdash; Bad Haircut", "Written From The Hip &mdash; Don&rsquo;t Try New Things")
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
    "I **feel** like the only thing this **newsletter** is missing is a **huge** advertisement that blocks **half** the screen. I want to **sell** out so badly for this **niche** community I have **built** for myself.",
    "If you’re **new** here. Literally go **fuck** yourself. If this is your **second** time reading this newsletter that is filled to the brim with mis**information**… I find you physically **attractive**. If this is your **third** to **twelfth** time reading… I also find you physically **attractive**.",
    "For the **first** time readers once more. If you decide to read **next week’s** issue which would make you a **second** time reader, I still would like for you to **literally go fuck yourself** once more.",
    "It’s **10 am** Eastern Standard Time on a **Wednesday**. Welcome **Home**.",
    "**Domo Arigato,**",
    "**P.S.** If you forward this email to **three people** and those **three people** forward it to **three more people**, and so on/so forth. We could create our own **pyramid scheme**. You make **money**, we make **money**, we all make **money**. We would like for that to happen.",
]) + wp("**Domo Arigato,**", "margin:0 0 10px;")
welcome = welcome[:a] + new_paras + welcome[b:]

# ---------------- WAIVER WIRE ----------------
waiver_paras = [
    "This **week** we are adding **my spotify twin** to the starting **lineup**.",
    "I’m not **gonna** lie, my spotify twin being a **68** year old from a **yurt village** in the outer edge of **Uzbekistan** did surprise me **slightly**.",
    "My **ninety thousand** minutes of listening to **eighty-seven** different playlists spanning across over **four hundred** genres is somehow similar to someone that eats **borscht soup** on a nightly basis while tending to his **sheep**.",
    "According to **Spotify**, me and my **Uzbek** friend both hop from **The Black Keys** to **Kodak Black**, and **sixteen** of our top **twenty** artists are the **same**. We each played **The Race** by **Tay K** more than **fifty times**. I mean this guy is absolutely **based** as **fuck**.",
    "My listening age is **26** due to my love for **boy bands** and **melodic rap**. Does this mean that this **68 year old** has a young listening age as well? Either this **guy's grandson** is on his account or he’s the coolest **Uzbek** grandpa of all time.",
    "**According** to my twin’s library he played **Ron Artest** by **Babyface Ray** and **42 Dugg** twenty-seven times. I have never listened to the song and it’s a **fucking** banger. This guy's **Detroit** rap taste has levels.",
    "My sound status was also **single**, but I bet his status was definitely **a love triangle**. This guy probably gets around in his village of **fifty-three people**.",
    "I really want to get to **know** this man. We even have the same **astrological** sign.",
]
waiver = section("FANTASY FOOTBALL WAIVER WIRE", " glow-border-blue", "#00c6ff", "glow-red", "#ff3b3b",
                 "Waiver Wire Week 12: My 68 year old Spotify Twin from Uzbekistan",
                 img("waiver-wire-spotify-twin.jpg", 340, "Spotify audio twin card: Khayat, Uzbekistan, age 68, Scorpio"),
                 "", "#b8e2ff", ps(waiver_paras))

# ---------------- BOOK COVER ----------------
YEL = "#fff6a8"
book_paras = [
    "**“What do you wanna be when you are older?”**",
    "An **astronaut**? A **poet**? A **sandwich artist**?",
    "When I was growing up I always wanted to be a **Guinness World Records Adjudicator**.",
    "**You know.**",
    "The guy in the snazzy **blue suit** with the **light blue tie**, holding a **stop watch** and a **Guinness Officially Amazing certificate**. My **9-5** would be going to some guy's **crib** and watching him pop balloons blindfolded for hours. I’m staring **daggers** into his soul **five inches** away from him taking my job **way** too **seriously**.",
    "I’m making sure he isn't **breaking** any of the rules that I am **making up** right there on the **spot**. Yelling at him profusely when he does in fact break one of my **fake rules**.",
    "“The sound of the balloon popping wasn’t loud enough… **YOU’RE WASTING MY FUCKING TIME HERE TOMMY.**”",
    "I’ve got places to be **Tommy**. I have to **adjudicate** a **world record** for the longest **chimichanga** for my **lunch break**.",
    "When he finally does break the record we **celebrate**, go to the bar, drink on him of **course**. I give him the certificate, say my famous line.",
    "“**Tommy! You’re officially amazing!**”",
    "Yeah **Tommy**. You’re **officially amazing** for popping balloons blindfolded without using your **hands**. He’s the world record holder for this extremely **niche** thing that no one in human history has ever done. Then I get paid **ten grand** for showing up.",
    "That job is **literally** a cheat code.",
    "All this Guinness book of world record talk is **really** making me want to **break** a world record **today**.",
    "Most reels sent **while** standing on one foot **while** eating an **uncrustable**.",
    "This has **100%** never been done before.",
    "I just did it. In one minute I sent **fifteen** reels **while** balancing on one foot **while** scarfing down a **pb and j**. Try and beat that.",
    "I’m officially amazing I guess.",
]
book_inner = "".join(p(t, "margin:0 0 16px;") for t in book_paras) + p("**7/10 I like bubbles**.", "margin:0;")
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
                        <img src="{IMG}book-guinness-2012.jpg" width="220" alt="Guinness World Records 2012 book cover" style="display:block; width:220px; max-width:100%; height:auto; border-radius:4px;">
                      </td>
                    </tr>
                    <tr>
                      <td align="center" style="padding-top:10px; font-family:Verdana, Geneva, sans-serif; font-size:13px; line-height:1.5; color:#ffffff;">
                        The 2012 Guinness Book of World Records &middot; Rating: 7/10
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
JCP = "Teorge at the JCPenney Portrait Studio"


def otd_imgs(*names):
    """one photo centered, or two side by side, between paragraphs"""
    if len(names) == 1:
        return f'                    <img src="{IMG}{names[0]}" width="300" alt="{JCP}" style="display:block; width:300px; max-width:100%; height:auto; border-radius:8px; margin:6px auto 20px;">\n'
    cells = "".join(
        f'<td width="50%" valign="top" style="padding:0 {"6px 0 0" if i == 0 else "0 0 6px"};"><img src="{IMG}{n}" width="264" alt="{JCP}" style="display:block; width:100%; max-width:264px; height:auto; border-radius:8px; margin:0 auto;"></td>'
        for i, n in enumerate(names))
    return f'                    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:6px 0 20px;"><tr>{cells}</tr></table>\n'


O = "off-the-dome-week-twelve-"
otd_items = [
    "“life moves pretty fast. If you don't stop and look around once in a while you could miss it” - The guy from the movie",
    "That is a pretty deep quote that I don’t feel like looking into. On Sunday I was doing my weekly hour long mind meditation where I scroll reels at 2x speed while watching a split screen with one side of the TV being NFL redzone and the other side being The Pursuit of Happiness on mute.",
    "During this meditative state, a man on my 2x speed reel sesh told me that the reason why people think their lives go by quickly is because that person doesn’t try new things. The more you get into a routine of doing the same thing over and over again your life begins to go into warp speed hyper drive. You end up waking up one day and you’re… *gulp* 23, watching Will Smith sell portable bone-density scanners while Chig Okonkwo catches a seven yard out-route.",
    "After that reel I immediately turned off my phone, then forgot what I was doing, so I went back on reels to figure out what I was supposed to do, found the reel that reminded me what I was doing and began my journey of trying one new thing, so my life can feel longer.",
    "As someone who has done most things, this was a hard thing to think about. I decided to look into a mirror and think harder.",
    "“I have never done a group photoshoot at the JCPenney Portrait Studio!” I screamed.",
    "I called my “friends” to join me for a fun JCPenney group photoshoot. Three didn't answer my call and two said that they were busy, so I ventured alone to my local JCPenney.",
    "On this 55 minute venture I decided that since I would be alone that I would try to get serious actor headshots. I do not plan on becoming an actor in the near future, but you never know in the far future.",
    "I signed up for a time slot, and it said it was going to cost me $14.99 (the same cost as a double chicken bowl at chipotle minus 32 cents if you don’t round up for charity). When I finally got to the JCPenney portrait studio, I explained to the professional photographer that I would be doing a solo photo shoot. He looked at me strangely.",
    "“Serious or silly photos?” Jose, the photographer asked…",
    "I explained to him that the question he asked me was in fact a stupid one, and said that I wanted serious.",
    "“I want to act in serious movies. I want to look like I sell medical devices, then cry and clap my hands as people walk past me on a busy San Francisco street.”",
    "The photographer set up the lighting and immediately put me in two extremely serious positions. I decided to use a soft smile.",
    ("img", O + "2.jpg", O + "3.jpg"),
    "Jose then told me to utilize my glasses because it’s my strongest facial feature. I tried my hardest to take that as a compliment.",
    ("img", O + "4.jpg"),
    "I got tired and asked if I could sit down to take a break. Jose obliged. Then he snuck a photo of me right as I hit the criss-cross-applesauce. When I tried to stand up he yelled at me to get on my stomach and look at the camera. I didn’t want to question his artistic expertise so I did as I was told. I could tell these photos were turning out great. Trying something new was truly paying off.",
    ("img", O + "5.jpg", O + "6.jpg"),
    "Jose asked if I wanted to use props. Of course I said yes. Serious actors like me use props in movies like guns or cool expensive watches. I didn’t realize that I took these photos during the holiday season, so the only options were scarfs, snow globes, ornaments, teddy bears, and presents. I guess I could be a serious hallmark actor?",
    ("img", O + "7.jpg", O + "8.jpg"),
    "Safe to say I was in my natural element. Then Jose turned off all of the lights, and turned on one spotlight.",
    "“I need you to look extremely serious.”",
    "I threw the snowman snowglobe on the ground. It shattered in a million pieces.",
    "“I thought you would never ask.”",
    "I wiped my soft smile off my face, and looked at the cold cement ground beneath my feet.",
    "*flash* The final picture was taken.",
    "“This is the best photo I have ever taken of anybody in my time at the JCPenney Portrait Studio.”",
    ("img", O + "9.jpg"),
    "“Are you aware of the pricing for solo studio photoshoots?”",
    "Tears were welling in my eyes. I was still in shock thinking about the photo he took of me, but I told him I paid the $14.99. He scoffed at me, and told me that was just the booking fee. My stomach went inside my balls.",
    "Jose explained to me that a twenty five picture solo shoot was going to run me $300, but since I’m a college student (I’m not) the final cost would be $275.",
    "Have you ever been in debt to a JCPenney? I didn’t have enough money on me, and this motherfucker (god bless Jose’s soul. I had the best time of my life taking these photos) told me I had to download Klarna and go on a monthly payment plan.",
    "So now for the next twenty-eight months I'm going to have to pay this JCPenney 10 bucks. I have a monthly subscription of twenty five digital photos of myself.",
    "It’s hard to say in this moment while typing this if trying this new thing made me perceive my own lifespan as longer than what it really is. What I do know is that I can’t die within the next two years because I have to pay off this motherfucker named Jose.",
    "Luckily for you guys these photos of me make a perfectly insane holiday calendar. Click the link below if you want to purchase.",
    ("img", O + "10.jpg", O + "11.jpg"),
    "[https://forms.gle/GzbPfUrB6NqDSdNk8](https://forms.gle/GzbPfUrB6NqDSdNk8)",
]
otd_body = ""
for k, it in enumerate(otd_items):
    if isinstance(it, tuple):
        otd_body += otd_imgs(*it[1:])
    else:
        otd_body += p(it, "margin:0;" if k == len(otd_items) - 1 else "margin:0 0 14px;")
otd = section("OFF THE DOME ESSAY", " glow-border-purple", "#7a2bd0", "glow-gold", "#ffd700",
              "This Is Off The Dome But don&rsquo;t try new things.",
              f'                  <img src="{IMG}{O}1.jpg" width="100%" alt="Will Smith in a crowd on a busy street in The Pursuit of Happyness" style="display:block; max-width:548px; border-radius:8px; margin:0 auto 20px;">\n',
              ' class="glow-blue"', "#6ec6ff", otd_body, title_size=20, pad="28px 26px")

# ---------------- FARK ----------------
fark_paras = [
    "The MLB started their lockout for next season on December 2nd at 12:01 EST. This happened due to numbers and money stuff between the players and the owners that I can’t comprehend due to my mental capacity nor do I care about because I chose to play a real sport growing up in Lacrosse.",
    "What I do know about season lockouts is that the next MLB season will be delayed until this money stuff between the owners and the players gets settled.",
    "This opens the door wide the fuck open for the greatest show on turf to absolutely dominate the open time slots and empty ball parks until the MLB season starts.",
    "I plan on becoming the biggest Savannah Banana fan ever this spring once this MLB season gets delayed. The average age for this fake baseball experience is 6.2 years old, but WE as in YOU and ME, US, are here to change that.",
    "All summer long we are doing a 9999 challenge (9 beers 9 hotdogs 9 choreographed dances 9 innings) for every Loco Beach Coconuts vs. Texas Tailgaters game. This would literally be the best experience money can buy.",
    "These teams literally sell out 100,000 seat stadiums in a blink of an eye, imagine the stadiums they would need to play in without actual baseball on the television. Next stop, Roman coliseum. Fuck it, The Party Animals and The Indianapolis Clowns are playing their season opener on the moon.",
    "Can you bet on fake baseball? If so, imagine the parlays you could cook up. Over under 4.5 hip gyrations before next pitch, parlayed with the guy on stilts anytime hit for +15000. I mean that’s gotta hit, right?",
    "I’m really hoping the MLB just dissolves at this point. Banana Ball is speaking to me.",
]
fark = section("FARK OF THE WEEK", "", "#ff3b3b", "glow-red", "#ff3b3b",
               "Fark of the week week 12: Major League Baseball",
               img("fark-week-twelve-mlb.jpg", 260, "The MLB logo"),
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


venus_rows = [
    "**What’s Venus Up 2 This Week?**",
    "Venus went on a **research** trip to **Milan** for her new **Crate and Barrel** collaboration. She posted a video of herself on instagram touching different fabrics and saying stuff like “**Curation in the color is a specialty.**” This is all **extremely** interesting, but I am profusely frustrated with one **quandary** in particular. This video was posted five days ago, on her instagram page with over **2 million** “followers”. The video is sitting at **665 likes** and **30 comments**.",
    "You heard me right. A former WTA **world rank number 1** is sitting at **665 likes** and **30 comments**.",
    "**WHAT THE FUCK ARE WE DOING HERE**",
    "This is **blasphemy**. A complete and utter **desecration** and **irreverence** from her “**fans**” towards Venus. The **like rate** is sitting at **0.0301%**. That’s one like for every **3,323**. This math is all off the top of my head by the way, my brain works differently when it’s about Venus.",
    "Why even follow her if you aren't going to **like, comment, share, repost, bookmark** and **save** every single post. Her fans should treat every single post of Venus like it’s her winning Wimbledon five times between 2000 and 2008.",
    "Yeah sure you were a fan of hers when she beat **Serena Williams** in the 2001 **US Open final** (6–2, 6–4), but were you a fan of hers when she lost (2-6, 3-6) to world rank 114 **Mary Stoiana** in the **first round** of the **2026 Prudential Hong Kong Tennis Open**? I guess not.",
    "We want real Venus Williams fans here at Written From The Hip. If you are a true “Off the domer” you would like the **shit** out of the **4 minute** Crate and Barrel instagram post of her talking about the **soft shades** of pink she can use for her upcoming **upholstered** bouclé chaise lounge **chair**.",
    "**Do better world.**",
]
venus = venus_top
venus += '                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:22px;">\n'
venus += f'''                    <tr>
                      <td style="padding-bottom:18px;">
                        <img src="{IMG}venus-week-twelve.jpg" width="396" alt="Venus Williams Instagram post with 665 likes and 30 comments" style="display:block; width:396px; max-width:100%; height:auto; border-radius:8px; margin:0 auto;">
                      </td>
                    </tr>
'''
for k, t in enumerate(venus_rows):
    venus += venus_row(t, last=(k == len(venus_rows) - 1))
venus += '''                  </table>

                </td>
              </tr>
            </table>
          </td>
        </tr>

'''

# ---------------- PUBLIC DOME-AIN ----------------
subs = [
    ("Dan From Winston-Salem", "Dec 3rd, 2:00 PM", "“This is off the dome but the best way of easing tension when a sex scene comes on while watching a movie with your parents is to explain the stylistic choices of the scene. Your parents will be too bored to care about the porking happening on screen, but they will also be mildly impressed by your liberal arts education.”"),
    ("Charlie From Newark", "Dec 5th, 4:56 PM", "“This is off the dome but I love a good globe. I want a globe on a rolling stand in my room that opens up and uncovers either a bottle of scotch or the next clue to the mystery I need to solve.”"),
    ("Dom From Charleston", "Dec 7th, 2:54 PM", "“This is off the dome but this is the first weekend that I haven’t worn flip flops in eight months, and I’ve never been more sad.”"),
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
open(ROOT + "newsletter-12.html", "w", encoding="utf-8").write(out)
print("written", len(out))
