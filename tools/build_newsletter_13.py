"""Builds Issue #13 (Don't Tip Family Owned Small Businesses): reads newsletter-6.html as a template,
keeps the shared header/dividers/footer, and regenerates each section from the
text defined below. (The unused Gmail dark-mode helpers live in
build_newsletter_7.py.)
WARNING: running this OVERWRITES newsletter-13.html.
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
header = header.replace("Written From The Hip &mdash; Bad Haircut", "Written From The Hip &mdash; Don&rsquo;t Tip Family Owned Small Businesses")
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
    "**Sup** people. **Welcome** to the regularly scheduled program of mis**information**.",
    "**Quick** side-**note**, specifically to my **boss**. If you are not my **46 year old** boss, close your eyes and cover your ears for the next **25 seconds**. Tim. Thank **you** so much for signing up to this **COMPLETELY SATIRICAL NEWSLETTER** over the weekend after I told you about it during the **open bar** office christmas **party**.",
    "You probably shouldn't have put in your work email, **but** it’s fine.",
    "**More importantly Tim**…",
    "**Everything** I write is a **lie**. It’s **based** on no actual **truth**. These **opinions** that you will **read** (if you even have the time to read, I know you are an extremely busy man) **below** are completely **not my own**. I **write** these things called “**jokes**” that are entirely meant to **deceive** and **delude** the minds of people like **you**rself. I also work **all** the time during the job that you **pay** me to do, and I loved our conversation during the christmas party about the difference between **GOATA** and **WOATA**.",
    "**Okay**. Everyone can now **open** their eyes.",
    "It’s **10 am** Eastern Standard Time on a **Wednesday**. Welcome **Home**.",
    "**Domo Arigato,**",
    "**P.S.** If you forward this email to **three people** and those **three people** forward it to **three more people**, and so on/so forth. We could create our own **pyramid scheme**. You make **money**, we make **money**, we all make **money**. We would like for that to happen.",
]) + wp("**Domo Arigato,**", "margin:0 0 10px;")
welcome = welcome[:a] + new_paras + welcome[b:]

# ---------------- WAIVER WIRE ----------------
WW = "#b8e2ff"
waiver_body = (
    ps([
        "**This week** I thought we were going to **add Santa** to the **starting** line up, but it turns out this motherfucker **isn't** real.",
        "I just finished my **bi**-weekly phone call with my **mother**. It’s a three minute conversation where I ask her **how** she is doing, and in return she tells me **someone** that I don’t know has **died**. I **sometimes** look forward to these three minutes, **but** after finding out my mother has been **lying** to me for the last 23 years, **I'm never calling her again**.",
    ]).replace('<p style="margin:0;">', '<p style="margin:0 0 14px;">')
    + p("I know you're just as surprised as me. Every year, **Christmas** is the same for everyone:")
    + listtable([
        ("•", "**We** write **Santa** a letter telling him what **we** want for **Christmas**."),
        ("•", "Then **we** give said letter stating the **50-100 items** we want all in **crayon** to **our** mother."),
        ("•", "**Our** mom flies up to the north pole and hands it directly to **St. Nicholas**."),
        ("•", "The **little elves** then make all 50-100 of **our** gifts by hand."),
        ("•", "That Christmas night, **Santa** stumbles down our stairs, and **hooks up** with **our** mom on **our** couch."),
        ("•", "After Santa cheats on **our** father he lays **our** gifts out, drinks a full bottle of **barefoot** rosé, watches **Cheaper By The Dozen**, then drives away."),
    ], WW, bold=False)
    + ps([
        "**Everyone** experiences this exact scenario **every** Christmas.",
        "**This** is the first year I am living away from my parents during the **Christmas** season, and I called my mom to tell her that **my letter** to **santa** was ready, and then she just dropped a **fucking nuke** on me.",
        "I first asked **how** she was doing, she responded with a **random death** that meant nothing to me. Then I asked her the **logistics** behind handing her my letter to Santa if she isn't next to me. **Then** she broke the **news**.",
        "I hung up the phone and **screamed** into my pillow for three hours. **I called her back**.",
        "**“But what about the easter bunny?”**",
        "“You’re **23**.”",
        "“What does that have to do with **ANYTHING**?”",
        "Do you know what it feels like to be **betrayed** by your own fucking mother?",
        "Also, my bad if I just broke the news to you. The tooth fairy is still real. **Trust me**. Last week I **blacked** out, and woke up with two missing teeth. I checked under my pillow and found a thousand bucks, all in $1’s wrapped in **rubber** bands and **plastic** wrap.",
    ])
)
waiver = section("FANTASY FOOTBALL WAIVER WIRE", " glow-border-blue", "#00c6ff", "glow-red", "#ff3b3b",
                 "Waiver Wire: Not Santa I guess",
                 img("waiver-wire-not-santa.jpg", 400, "Santa Claus lying face down in the snow"),
                 "", WW, waiver_body)

# ---------------- BOOK COVER ----------------
YEL = "#fff6a8"
book_paras = [
    "Before **you** ask.",
    "A physical **video game** is a **book**. When you open a physical **video game** cover, there is always a manual with **words** on the **inside** that you choose **not** to **read**. Just like how when we “read” books, we open the **book** cover and always **disregard** the **words** on the **inside**. This means that **video games** equal **books**.",
    "**Comprende?**",
    "This is a story about how **technological** innovation made me think all **video games** were **fat**phobic.",
    "**1.8 million years ago**: Our early ancestors called **Homo Erectus** invented **fire**, so they could get a good **Maillard reaction** when searing a **ribeye**.",
    "**4500-3500 BC**: Someone invented the **wheel** because no one was able to drive with **square** wheels.",
    "**1893**: Nikola Tesla made **electricity** widely available. This **invention** led directly to his second invention, the **Cyber Truck** that same year.",
    "**1997**: The **shammgod** dribble was invented by **God Shammgod**, which led to **me** making the seventh grade basketball **C** team.",
    "**2007**: Nintendo **Wii** invented the white **Wii** balance board. This led directly to the best invention of all time, **Wii** Fit, and **Wii** Fit Plus.",
    "One **Christmas** I was given the **Wii** fit white **board** and two video games. **Wii Fit** and **Wii Fit Plus**. This was my first introduction to video games which made me think that all video games were supposed to be **extremely** fatphobic.",
    "Was this **Christmas** gift of **weightloss** video games a **huge dig** from my **parents**?",
    "**Of course it was**, but that’s not the point. **These** created everlasting memories for my **childhood**.",
    "Getting a stomach **cramp** while on a **virtual** run.",
    "Getting a stomach **cramp** while playing **virtual** soccer.",
    "Getting a stomach **cramp** while **virtually** skiing.",
    "Without Wii Fit, I would not have survived childhood. These games created an itch that could never be scratched by any other games.",
]
book_inner = "".join(p(t, "margin:0 0 16px;") for t in book_paras) + p("Except for **Kinect Sports**. Definitely more on that later.", "margin:0;")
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
                        <img src="{IMG}book-wii-fit.jpg" width="220" alt="Wii Fit video game cover" style="display:block; width:220px; max-width:100%; height:auto; border-radius:4px;">
                      </td>
                    </tr>
                    <tr>
                      <td align="center" style="padding-top:10px; font-family:Verdana, Geneva, sans-serif; font-size:13px; line-height:1.5; color:#ffffff;">
                        Wii Fit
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
OTD = "#6ec6ff"
otd_before = [
    "I went out with my friend last Thursday morning to get scones, as one does with their friend, and it was the last time I will ever spend money at a family-owned small business.",
    "It was a mom and pop place where the only two workers were the mom and her son. There was only one thing on the menu. A scone with fresh butter and homemade blackberry jam. This was the type of place where everyone knew everyone on a first name basis.",
    "A family owned joint that would put a smile on anyone’s face that walked through the swinging doors. A place where it’s most likely going to get swallowed up by private equity in the coming years, but I hit this spot at just the right time.",
    "It reminded me of my local Chipotle, if everyone at my local chipotle was related to each other, and don’t scoff at me when I order four hard shell tacos.",
    "Yeah. I walk a different path than the rest. The common sheep choose burritos or bowls. The popular loner wolf chooses the four hard shell tacos.",
    "Whenever I sit down to eat said four hard shell chipotle tacos while watching Georgia State Police pit maneuver compilations on youtube, I empty the contents out of the hard shell tacos in the bowl it came with. Then, I break up the hard shell tacos to make chips that are then utilized to dip into the make-shift taco bowl.",
    "“FREE CHIPS!” I scream to myself while watching a Chevy impala fly off the side of a highway.",
    "The ending price for four hard shell chicken tacos does come out to $17.55. The cost of the grub is technically more than a chicken bowl with chips. Also, the inside contents of four Chipotle hard shell tacos hold the equivalent to half of an actual bowl, so at the end of my meal I’m usually left with a lot of broken taco shells, but this whole experience does two things for me:",
]
otd_after = [
    "That was a slight tangent about my chipotle order.",
    "Moving forwardly now.",
    "The price for a scone and a drip coffee that burnt the ever living shit out of my mouth came out to $6.50 (My Chipotle order minus $11.05). I felt like this price was justified due to the fact that this was a family owned establishment.",
    "I mean I literally ordered the food while watching a grandmother make the scone through the glass five feet away from me (exactly like my local chipotle).",
    "Right as I was about to pay for the scone something awful happened to me. The owner of the scone bakery flipped over the tablet and asked me the last words you ever wanna hear:",
    "“The tablet here is gonna ask you a quick question.”",
    "“What kind of question is tip 15% 20% 25%?” I screamed…",
    "The grandmother making the scones five feet behind the man (her son) looked in terror at me.",
    "I tried to explain to him that I don’t tip. That not tipping is part of my cool European lifestyle. The same reason why I’m wearing a women’s extra small V-neck shirt, skintight denim capris, and platform foam flip flops.",
    "The line behind me started to grow. I became uneasy due to the fact that my capris were cutting the circulation out of my legs, and that this was the first confrontation I have ever been a part of.",
    "Then… the son said, AND I QUOTE, “No Problem, just select no tip.” I mean. The gall of this small business owner to tell ME what to do.",
    "“You know what? Fuck you. I’m tipping 25%, I'm not letting another man tell me what to do.”",
    "I clicked the 25% button to pay $8.13 and another screen popped up asking me if I wanted to round up to $9 for the SPCA.",
    "“I don’t adopt.” I said with a grin.",
    "I tapped to pay (my wallet couldn't fit in the pocket of my tight capris) the full $8.13, and my card declined, so my “friend” ended up paying for both of us.",
    "He tipped. Coward.",
    "I took a bite of my freshly made scone with blackberry jam, and a blackberry seed got lodged in between my teeth. Since I don't floss, it’s still there, serving as a reminder to never support family owned small businesses, unless they are of course bought up by PE.",
    "That was the hardest experience of my life.",
]
otd_body = (
    "".join(p(t) for t in otd_before)
    + listtable([
        ("1.", "It’s a moral victory of earning the free flavorless and stale taco shell chips."),
        ("2.", "I earned this “thing” by using my “hands” which is the closest thing to blue collar that I will ever be."),
    ], OTD)
    + ps(otd_after)
)
otd = section("OFF THE DOME ESSAY", " glow-border-purple", "#7a2bd0", "glow-gold", "#ffd700",
              "This Is Off The Dome But tipping a small family-owned business ruined my life",
              img("off-the-dome-week-thirteen.jpg", 420, "A tip screen asking for 15%, 20% or 25% on a $6.50 order"),
              ' class="glow-blue"', OTD, otd_body, title_size=20, pad="28px 26px")

# ---------------- FARK ----------------
fark_paras = [
    "This week’s fark is Michigan football’s new head coach Jake Dickert.",
    "In this niche community that we have built here at Written From The Hip, some of these amazing, extremely based, weekly readers, have gone, or are currently students at the University of Michigan. A great academic institution that has absolutely zero skeletons in the closet.",
    "For these people, I just want to say I am completely unbiased in this situation.",
    "I am someone who is currently a distinguished alum from THE Wake Forest University. A person who graduated in an appropriate amount of time with grades. I am also a compulsive liar and an overall bad/evil person, which makes me very qualified to talk about a person like Jake Dickert.",
    "The list below is Jake Dickert’s football coaching resume. The type of coaching resume that helped him land his new job at Michigan. Tell me if you notice anything in particular:",
    "1908: Started as a water color art teacher at the Academy of Fine Arts in Vienna, Austria. He was known to fail a lot of art students who would later grow to be major political figures in the surrounding areas.",
    "1914: Graduate Assistant at Bosnia and Herzegovina University where he aided in the assassination of Archduke Franz Ferdinand. This triggered the diplomatic crisis that led to World War 1.",
    "1975: Took a break from football and was a math tutor at The Dalton School on Manhattan’s Upper East Side. His biggest accomplishment was helping his fellow teacher and close friend Jeffrey Epstein to get a job at the investment firm Bear Stearns, which later launched Jeff’s financial career.",
    "1986: Wide Receivers Coach at Nuclear Reactor University in Pripyat, Ukraine. At 1:23 a.m. on April 26th, 1986, coach Jake Dickert threw a football at a button that triggered the initial blast at the Chernobyl Nuclear Power Plant.",
    "1994-1996: He started a football team in southern Afghanistan with a small group of former mujahideen fighters. By 1996 they won the league by capturing the capital, Kabul.",
    "2010: Offensive coordinator at the State University of Haiti, where he called the play that scored a game winning touchdown. The crowd reaction from the game winning touchdown triggered a 7.0 Magnitude earthquake.",
    "2025-2026: Head Coach for Wake Forest University (19% Acceptance Rate, average SAT 1450, ACT 33, I got in test-optional but it still counts). Dickert went 12-1 for the Demon Deacons in his sophomore season which was the best in the school's history. He even made the Rose Bowl, but then, yeah. That will be the furthest he will ever lead a football team.",
    "2026 - ∞: Head Coach for Michigan. Go wolverines! What the fuck is a buckeye? Am I right?",
    "What a resume. I’m expecting huge things for coach Dickert in the next coming years.",
]
fark = section("FARK OF THE WEEK", "", "#ff3b3b", "glow-red", "#ff3b3b",
               "Fark of the week week 13: Jake Dickert",
               img("fark-week-thirteen-dickert.jpg", 400, "Jake Dickert yelling and celebrating", mb=8)
               + '                  <p style="margin:0 0 20px; text-align:center; font-family:Verdana, Geneva, sans-serif; font-size:13px; font-style:italic; color:#ffffff;">Pictured above is Jake Dickert &ldquo;celebrating&rdquo; on to his players after a win</p>\n',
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
    "**What’s Venus Up 2:**",
    "Earlier this week **Venus Williams** played in the **São Paulo Super Match** against **Naná Silva** who is **16 years old**.",
    "**Okay.** So she technically lost in straight sets to someone who is technically **thirty years younger** than her. So what?",
    "Venus is **46 years young.** I looked at all of my readers' demographics, and we have **one 46 year-old** off-the-domer. So this next section is specifically for this **46 year-old,** who, I can tell, is judging Venus right now for losing her 16th singles match in a row.",
    "What are **you** doing at **46-years old**?",
    "Probably not playing tennis in Brazil. When **you were 46** you definitely didn’t have a biopic about your childhood where Will Smith plays your father. I guarantee that when **you were 46**, you were not a minority owner of the 1-12 Miami Dolphins.",
    "**At 46**, did you own an athleisure brand that grosses over $23,000 annually?",
    "I think not.",
    "**When you were 46**, did you have your own line in Crate & Barrel with a Lawn Club 5-Piece L-Shaped Power Triple-Reclining Sectional Sofa that retails for an absolute steal of a price at $5,695.95?",
    "Nope.",
    "Are you **a 46 year-old** with a six step morning skincare routine, starting with a detoxifying tea tree cream cleanser, and ending with a drop of rose oil?",
    "Fuck no, you don’t.",
    "**Are you a Jehovah’s witness?**",
    "Honestly. You probably are. **You are a 46 year-old Jehovah’s Witness**. That’s the only thing you have in common with **Venus Ebony Starr Williams**.",
    "The next time you think of making fun of Venus for losing her 16th straight singles match to a 16 year old…think again **Tim**.",
]
venus = venus_top
venus += '                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:22px;">\n'
venus += f'''                    <tr>
                      <td style="padding-bottom:18px;">
                        <img src="{IMG}venus-week-thirteen.jpg" width="340" alt="Venus Williams: The age gap in Venus' latest match, 30 years" style="display:block; width:340px; max-width:100%; height:auto; border-radius:8px; margin:0 auto;">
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
    ("Matthew From New York", "Dec 11th, 1:10 PM", "“This is off the dome but why does life only give us two options to be smart at. You’re either street smart or book smart. What if you're neither of the two options? Where's the third option?”"),
    ("Jake From Arlington", "Dec 13th, 8:28 PM", "“This is off the dome but I’m always confused on how mimes get stuck in a box. This is the world they create for themselves. If I were a mime I would get stuck in a mansion.”"),
    ("Tommy From Boston", "Dec 14th, 1:29 PM", "“This is off the dome but I wonder what Phil Swift is up to. Like I really hope he is doing well. I’m always a little worried about what that man is capable of.”"),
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

# footer buttons: each word in its own cell so words spread edge to edge and
# letters never split up (email apps ignore text-align-last / vw tricks).
# Letters cycle yellow, blue, red, green, purple; a letter that matches the
# button color uses a darker shade so it never disappears (some apps drop text-shadow).
RAINBOW = ["#ffe81f", "#1e90ff", "#ff0000", "#39ff14", "#b026ff"]
def rainbow(text, swap=None):
    out, k = [], 0
    for ch in text:
        if ch == " ":
            out.append(" ")
            continue
        c = RAINBOW[k % len(RAINBOW)]
        if swap and c in swap:
            c = swap[c]
        out.append('<span style="color:' + c + ';">' + ch + "</span>")
        k += 1
    return "".join(out)

OUTLINE = "text-shadow:-1px -1px 0 #000, 1px -1px 0 #000, -1px 1px 0 #000, 1px 1px 0 #000;"
def word_button(text, href, bg, radius, size, cls, swap, upper=False, extra_style="", target=True):
    words = text.split(" ")
    cells = []
    for i, w in enumerate(words):
        align = "left" if i == 0 else ("right" if i == len(words) - 1 else "center")
        pad = "padding:4px 0 4px 16px;" if i == 0 else ("padding:4px 16px 4px 0;" if i == len(words) - 1 else "padding:4px 0;")
        if i > 0:  # equal-width spacer between words
            cells.append('                      <td style="font-size:0; line-height:0;">&nbsp;</td>')
        cells.append(
            '                      <td width="1" align="' + align + '" style="' + pad + ' white-space:nowrap;">'
            '<a href="' + href + '"' + (' target="_blank"' if target else "") + ' class="' + cls + '" style="font-family:Verdana, Geneva, sans-serif; font-weight:700; font-size:' + str(size) + 'px; line-height:1.1; ' + OUTLINE + (" text-transform:uppercase;" if upper else "") + ' text-decoration:none; white-space:nowrap;">'
            + rainbow(w, swap) + "</a></td>")
    return ('            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:' + bg + '; border-radius:' + radius + ';' + extra_style + '">\n'
            '              <tr>\n                <td style="padding:0;">\n'
            '                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">\n                    <tr>\n'
            + "\n".join(cells) + '\n                    </tr>\n                  </table>\n                </td>\n              </tr>\n            </table>\n')

# phones: smaller button text so each button stays on one line
header = header.replace("    .wfth-hide-mobile { display:none !important; }\n",
    "    .wfth-hide-mobile { display:none !important; }\n"
    "    .wfth-btn-join { font-size:17px !important; }\n    .wfth-btn-fwd { font-size:14px !important; }\n"
    "  }\n  @media (max-width: 420px) {\n"
    "    .wfth-btn-join { font-size:12px !important; }\n    .wfth-btn-fwd { font-size:10px !important; }\n", 1)

# make the footer as wide as the section boxes (same side padding)
footer = footer.replace('<td align="center" style="padding:36px 24px 14px;">', '<td align="center" class="wfth-pad" style="padding:36px 20px 14px;">', 1)

# subscribe button -> "Click To Join Our Loving Family" + family progress bar under it
FAMILY_COUNT = "699"
join_btn = word_button("Click To Join Our Loving Family", "https://writtenfromthehip.com/page.html?p=subscribe",
                       "#39ff14", "6px", 24, "wfth-btn-join", {"#39ff14": "#0b6b00"}, upper=True)
progress = """            <table role="presentation" width="480" cellpadding="0" cellspacing="0" border="0" style="width:480px; max-width:100%; margin-top:18px; margin-bottom:12px;">
              <tr>
                <td align="center" width="120" style="width:120px; padding-right:10px; line-height:1.3; font-family:Verdana, Geneva, sans-serif; font-weight:700; font-size:13px; color:#39ff14;">""" + FAMILY_COUNT + """ current family members</td>
                <td style="padding:0;">
                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:2px solid #39ff14; border-radius:9px; background-color:#0b1a0e;">
                    <tr>
                      <td width="3%" style="width:3%; height:14px; line-height:14px; font-size:0; background-color:#39ff14; border-radius:7px 0 0 7px;">&nbsp;</td>
                      <td style="height:14px; line-height:14px; font-size:0;">&nbsp;</td>
                    </tr>
                  </table>
                </td>
                <td align="center" width="120" style="width:120px; padding-left:10px; line-height:1.3; font-family:Verdana, Geneva, sans-serif; font-weight:700; font-size:13px; color:#ffe81f;">A Trillion future members</td>
              </tr>
              <tr>
                <td colspan="3" align="center" style="padding-top:24px; font-family:Verdana, Geneva, sans-serif; font-weight:700; font-size:13px; color:#6ec6ff;">family goal <span style="color:#39ff14;">""" + FAMILY_COUNT + """</span>/<span style="color:#ffe81f;">A Trillion</span></td>
              </tr>
            </table>
"""
# "forward this email" box: opens a new email with this issue's link in it
from urllib.parse import quote
ISSUE_FILE = "newsletter-13.html"
ISSUE_NAME = "Don't Tip Family Owned Small Businesses"
fwd_subject = "Written From The Hip - " + ISSUE_NAME
fwd_body = "You need to read this week's Written From The Hip: " + ISSUE_NAME + "\n\nhttps://writtenfromthehip.com/" + ISSUE_FILE + "\n\nJoin the family: https://writtenfromthehip.com/page.html?p=subscribe"
fwd_href = "mailto:?subject=" + quote(fwd_subject) + "&amp;body=" + quote(fwd_body)
forward = word_button("click to forward this email or we will find you.", fwd_href, "#ff0000", "24px", 20,
                      "wfth-btn-fwd", {"#ff0000": "#7a0000"}, extra_style=" margin-top:4px;", target=False)

# swap the template's Subscribe button table for the new join button + bar + forward button
i0 = footer.index('            <table role="presentation" cellpadding="0" cellspacing="0" border="0">\n              <tr>\n                <td align="center" style="background-color:#39ff14;')
i1 = footer.index("            </table>\n", i0) + len("            </table>\n")
footer = footer[:i0] + join_btn + progress + forward + footer[i1:]
out = header + welcome + nfl_divider + waiver + d_book + book + d_otd + otd + d_fark + fark + d_venus + venus + d_pub + pubdome + footer
open(ROOT + "newsletter-13.html", "w", encoding="utf-8").write(out)
print("written", len(out))
