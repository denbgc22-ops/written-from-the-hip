/* Builds every page out of config.js. You shouldn't need to edit this file. */

const esc = (s) =>
  String(s == null ? "" : s).replace(
    /[&<>"']/g,
    (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m])
  );

// escapes text, then turns **word** into <strong>word</strong> -- lets a
// config string bold just a phrase without allowing arbitrary HTML
const escBold = (s) => esc(s).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");

const planetHref = (p) => p.href || "page.html?p=" + encodeURIComponent(p.id);
const findPlanet = (id) => SITE.planets.filter((p) => p.id === id)[0];
const findScript = (id) => (SITE.scripts || []).filter((s) => s.id === id)[0];
const findBio = (id) => (SITE.bios || []).filter((b) => b.id === id)[0];

/* Renders a label with each letter sized on a curve: smallest at the two
   ends, growing to the biggest letter in the middle. minSize/maxSize are in px. */
function arcLabel(name, minSize, maxSize) {
  const chars = String(name == null ? "" : name).split("");
  const n = chars.length;
  const center = (n - 1) / 2;
  return chars
    .map(function (ch, i) {
      const dist = center === 0 ? 0 : Math.abs(i - center) / center; // 0 = middle, 1 = ends
      const size = maxSize - (maxSize - minSize) * dist;
      return (
        '<span style="font-size:' +
        size.toFixed(1) +
        'px">' +
        esc(ch === " " ? " " : ch) +
        "</span>"
      );
    })
    .join("");
}

function legalHTML(cls) {
  return '<div class="legal ' + (cls || "") + '">' + esc(SITE.legal) + "</div>";
}

/* the top bar every sub page shares: the corner moon (marked "WFTH") that
   links home, plus an optional ribbon line of text next to it */
function topbarHTML(ribbonText) {
  return (
    '<div class="topbar">' +
    '<a class="corner" href="index.html" title="Home">' +
    '<span class="corner-moon">' +
    '<img src="assets/images/moon.png" alt="Home">' +
    '<span class="corner-mark">WFTH</span>' +
    "</span></a>" +
    '<div class="rule">' +
    (ribbonText ? '<span class="ribbon-text">' + esc(ribbonText) + "</span>" : "") +
    "</div></div>"
  );
}

/* the vertical list of every planet down the left edge of a sub page, so
   you can jump straight from one planet to another */
function planetNavHTML() {
  return (
    '<nav class="planet-nav" aria-label="Planets">' +
    SITE.planets
      .filter((p) => !p.hideInNav) // hideInNav: true leaves it off this list
      .map(
        (p) =>
          '<a href="' +
          esc(planetHref(p)) +
          '">' +
          planetSVG(p.art, 30) +
          "<span>" +
          esc(p.name) +
          "</span></a>"
      )
      .join("") +
    "</nav>"
  );
}

function moonHTML(size) {
  // shrink the title until it fits the disc on one line, whatever it says
  const fs = Math.min(size * 0.115, (size * 0.78) / (0.60 * Math.max(SITE.title.length, 1)));
  return (
    '<div class="moon" style="width:' +
    size +
    "px;height:" +
    size +
    'px">' +
    '<img src="assets/images/moon.png" alt="' +
    esc(SITE.title) +
    '">' +
    '<div class="moon-text">' +
    '<div class="moon-title" style="font-size:' +
    fs.toFixed(1) +
    'px"><a href="page.html?p=subscribe">' +
    esc(SITE.title) +
    "</a></div>" +
    (SITE.issue
      ? '<div class="moon-issue" style="font-size:' +
        (fs * 0.8).toFixed(1) +
        "px;margin-top:" +
        (size * 0.09).toFixed(0) +
        'px">' +
        esc(SITE.issue) +
        "</div>"
      : "") +
    "</div></div>"
  );
}

/* ------------------------------------------------------------------ home -- */

/* the pull-quote banner across the top of the home page */
function quoteBannerHTML() {
  const q = SITE.pullQuote;
  if (!q || !q.text) return "";
  return (
    '<div class="quote-text">' +
    esc(q.text).replace(
      /\[([^\]]+)\]\(([^)\s]+)\)/g,
      '<a class="quote-link" href="$2" target="_blank" rel="noopener">$1</a>'
    ) +
    "</div>" +
    (q.attribution || q.attributionImage
      ? '<div class="quote-attribution">' +
        (q.attribution ? "<span>" + esc(q.attribution) + "</span>" : "") +
        (q.attributionImage
          ? '<a class="quote-attribution-img" href="' +
            esc(q.attributionHref || "#") +
            '" target="_blank" rel="noopener"><img src="' +
            esc(q.attributionImage) +
            '" alt="' +
            esc(q.attributionImageAlt || "") +
            '"></a>'
          : "") +
        "</div>"
      : "")
  );
}

function renderHome() {
  const banner = document.getElementById("quote-banner");
  if (banner) banner.innerHTML = quoteBannerHTML();

  const stage = document.getElementById("stage");
  let html = moonHTML(300);
  // hideOnHome: true leaves a planet off the home page (it still shows in
  // the planet list on the other pages), e.g. Site Map
  const homePlanets = SITE.planets.filter((p) => !p.hideOnHome);
  homePlanets.forEach(function (p) {
    html +=
      '<a class="node" href="' +
      esc(planetHref(p)) +
      '" style="left:' +
      p.x +
      "%;top:" +
      p.y +
      '%">' +
      '<span class="label">' +
      arcLabel(p.name, 9, 13) +
      "</span>" +
      planetSVG(p.art, p.size || 54) +
      "</a>";
  });
  stage.innerHTML = html;

  const list = document.getElementById("node-list");
  if (list) {
    list.innerHTML = homePlanets
      .map(
        (p) =>
          '<a href="' +
          esc(planetHref(p)) +
          '">' +
          planetSVG(p.art, 38) +
          '<span class="label">' +
          arcLabel(p.name, 11, 15) +
          "</span></a>"
      )
      .join("");
  }

  const mm = document.getElementById("mobile-moon");
  if (mm) mm.innerHTML = moonHTML(230);

  const foot = document.getElementById("home-footer");
  if (foot) {
    foot.innerHTML =
      (SITE.homeSubscribeLine ? '<div class="home-subscribe-line">' + esc(SITE.homeSubscribeLine) + "</div>" : "") +
      '<div class="social-row">' +
      (SITE.socialLinks || [])
        .map(
          (l) =>
            '<a href="' +
            esc(l.href) +
            '" target="_blank" class="social-icon"><img src="' +
            esc(l.icon) +
            '" alt="' +
            esc(l.label) +
            '"></a>'
        )
        .join("") +
      "</div>" +
      '<div class="row">' +
      SITE.footerLinks
        .map((l) => '<a href="' + esc(l.href) + '">' + esc(l.label) + "</a>")
        .join("") +
      "</div>" +
      legalHTML();
  }

  fitStage();
  window.addEventListener("resize", fitStage);
}

/* scales the star field down so the whole constellation always fits */
function fitStage() {
  const wrap = document.querySelector(".stage-wrap");
  const stage = document.getElementById("stage");
  if (!wrap || !stage) return;
  const scale = Math.min(1, (wrap.clientWidth - 24) / 1000);
  stage.style.transform = "scale(" + scale + ")";
  wrap.style.height = 700 * scale + "px";
}

/* -------------------------------------------------------------- sub page -- */

const LINK_TOP_PAD = 46; // px, before the first link
const LINK_ROW_HEIGHT = 34; // px, vertical space per link
const LINK_BOTTOM_PAD = 30; // px, after the last link

function linkStyle(layout, i, total) {
  if (layout === "left") {
    return "left:22px;top:" + (LINK_TOP_PAD + i * LINK_ROW_HEIGHT) + "px;text-align:left";
  }
  if (layout === "diagonal") {
    return (
      "right:" +
      (14 + i * 3) +
      "%;top:" +
      (16 + i * 14) +
      "%;transform:rotate(-9deg);transform-origin:right center"
    );
  }
  return "right:22px;top:" + (LINK_TOP_PAD + i * LINK_ROW_HEIGHT) + "px;text-align:right";
}

/* panels default to 258px tall; grow it for pages with enough links that
   the fixed row spacing above would otherwise run past the bottom */
function panelHeight(total) {
  return Math.max(258, LINK_TOP_PAD + total * LINK_ROW_HEIGHT + LINK_BOTTOM_PAD);
}

/* splits a link list into side-by-side columns (filling the first column
   before the next) instead of one long vertical list, e.g. panel.columns:2 */
function linkGridStyle(i, perCol, cols) {
  const col = Math.floor(i / perCol);
  const row = i % perCol;
  const colWidth = 100 / cols;
  const xPct = colWidth * col + colWidth / 2;
  return (
    "left:" +
    xPct.toFixed(1) +
    "%;top:" +
    (LINK_TOP_PAD + row * LINK_ROW_HEIGHT) +
    "px;transform:translateX(-50%);text-align:center;white-space:nowrap"
  );
}

function renderPage() {
  const id = new URLSearchParams(location.search).get("p");
  const p = findPlanet(id);
  if (!p || !p.page) {
    location.replace("index.html");
    return;
  }

  document.title = p.name + " \u2014 " + SITE.title;
  const pg = p.page;
  const panel = pg.panel || {};
  const oval = pg.oval || {};
  const links = pg.links || [];
  const roster = pg.roster || [];
  const columns = pg.columns || [];
  const familyBox = pg.familyBox || null;

  // panel.linkCols splits the link list into side-by-side columns (filling
  // the first column before the next) instead of one long vertical list.
  const linkCols = panel.linkCols || 1;
  const linkPerCol = Math.ceil(links.length / linkCols);
  const linksHTML = links
    .map(
      (l, i) =>
        '<a href="' +
        esc(l.href) +
        '" style="' +
        (linkCols > 1 ? linkGridStyle(i, linkPerCol, linkCols) : linkStyle(panel.layout, i, links.length)) +
        ";color:" +
        (panel.link || "#ffe14d") +
        (l.wrap
          ? ";white-space:pre-line;display:block;max-width:min(300px, calc(100% - 44px));line-height:1.35;left:50%;transform:translateX(-50%);text-align:center;font-size:19px;text-shadow:2px 3px 3px rgba(0,0,0,0.85),0 0 12px rgba(0,0,0,0.6)"
          : "") +
        '">' +
        esc(l.label) +
        "</a>"
    )
    .join("");

  // A roster page (photo + name, side by side) replaces the usual link list.
  const rosterHTML = roster
    .map(
      (r) =>
        '<a class="roster-half" href="' +
        esc(r.href) +
        '"><img class="roster-photo" src="' +
        esc(r.photo) +
        '" alt="' +
        esc(r.name) +
        '"><span class="roster-name">' +
        esc(r.name) +
        "</span>" +
        (r.height || r.weight
          ? '<span class="roster-meta">' + esc([r.height, r.weight].filter(Boolean).join(" — ")) + "</span>"
          : "") +
        "</a>"
    )
    .join("");

  // A columns page (two side-by-side link labels, e.g. "Short Scripts" /
  // "Off The Domes") also replaces the usual link list.
  const columnsHTML = columns
    .map(
      (c) =>
        '<a class="panel-column" href="' +
        esc(c.href) +
        '"><span class="panel-column-label" style="color:' +
        (panel.link || "#ffe14d") +
        '">' +
        esc(c.label) +
        "</span></a>"
    )
    .join("");

  // An optional pointing photo, e.g. a mascot gesturing at the link above it.
  // Its exact top position is set after render, once we can measure how
  // tall the (possibly wrapped) link text actually came out.
  const POINTER_SIZE = 130;
  const pointerHTML = pg.pointer
    ? '<img class="panel-pointer" src="' + esc(pg.pointer.photo) + '" alt="" style="left:50%;transform:translateX(-50%)">'
    : "";

  // A family-box page (a heading plus a photo, both centered) also replaces
  // the usual link list — e.g. "Join The WFTH Family!" on Subscribe. An
  // optional banner line renders above the heading, glowing yellow.
  const familyBoxHTML = familyBox
    ? '<div class="panel-family">' +
      (familyBox.banner
        ? '<div class="panel-family-banner">' + esc(familyBox.banner) + "</div>"
        : "") +
      '<div class="panel-family-heading" style="color:' +
      (panel.link || "#ffe14d") +
      '">' +
      esc(familyBox.heading) +
      "</div>" +
      (familyBox.photo ? '<img class="panel-family-photo" src="' + esc(familyBox.photo) + '" alt="">' : "") +
      "</div>"
    : "";

  // an optional decorative photo pinned to the side of a links panel, with
  // its own glow color (e.g. the shorts photo on Teorge's Shorts)
  const panelPhotoHTML = pg.panelPhoto
    ? '<img class="panel-side-photo" style="filter:drop-shadow(0 0 6px ' +
      (pg.panelPhoto.glow || "#39ff14") +
      ") drop-shadow(0 0 14px " +
      (pg.panelPhoto.glow || "#39ff14") +
      ')" src="' +
      esc(pg.panelPhoto.photo) +
      '" alt="">'
    : "";

  const panelInnerHTML = roster.length
    ? '<div class="roster">' + rosterHTML + "</div>"
    : columns.length
    ? '<div class="panel-columns">' + columnsHTML + "</div>"
    : familyBox
    ? familyBoxHTML
    : linksHTML + pointerHTML + panelPhotoHTML;
  const panelH = pg.pointer
    ? 258 // provisional; corrected below once the link's real height is known
    : roster.length || columns.length
    ? 260
    : familyBox
    ? familyBox.banner
      ? 420
      : 380
    : panel.layout === "diagonal"
    ? 258
    : panelHeight(linkCols > 1 ? linkPerCol : links.length);
  // a page with no links, roster, columns, family box or pointer photo has
  // nothing to put in the panel, so skip the empty box rather than show an
  // unused gradient block
  const panelIsEmpty = !roster.length && !links.length && !pg.pointer && !columns.length && !familyBox;

  // pg.extraBoxes: more boxes styled just like the main one (an oval over
  // a gradient panel), each holding a grid of clickable green-circle photos
  // with a name under each -- e.g. "Waiver Wire Pickups" on Waiver Wire.
  // box.ring recolors the circles (e.g. red on Fark); box.oval.glow makes
  // the oval text glow like the page's own oval
  const extraBoxesHTML = (pg.extraBoxes || [])
    .map((box) => {
      const bo = box.oval || {};
      const bp = box.panel || {};
      const label = bo.label || "";
      const size = label.length <= 16 ? 21 : Math.max(11, 21 * (16 / label.length));
      // box.sidePhotos: true flanks this box with the page's own two side
      // photos (e.g. the glowing Venus cutouts), or pass {left, right}
      const sp = box.sidePhotos === true ? pg.sidePhotos : box.sidePhotos;
      const sideImg = (src) => (src ? '<img class="side-photo" src="' + esc(typeof src === "string" ? src : src.photo) + '" alt="">' : "");
      return (
        (sp ? '<div class="side-photos-row extra-side-row">' + sideImg(sp.left) : "") +
        '<div class="billboard">' +
        '<div class="oval" style="background:radial-gradient(circle at 34% 26%, ' +
        tint(bo.fill) +
        ", " +
        (bo.fill || "#1f74c4") +
        ')"><span style="color:' +
        (bo.text || "#ffe14d") +
        ";font-size:" +
        size.toFixed(1) +
        "px" +
        (bo.glow ? ";text-shadow:0 0 10px " + (bo.text || "#ffe14d") + "cc,0 0 24px " + (bo.text || "#ffe14d") + "99" : "") +
        '">' +
        esc(label) +
        "</span></div>" +
        '<div class="panel panel-grid" style="' +
        (box.ring ? "--ring:" + box.ring + ";--ring-glow:" + box.ring + "99;--ring-hover:" + box.ring + "e6;" : "") +
        "background:linear-gradient(160deg, " +
        (bp.from || "#2a6ea8") +
        ", " +
        (bp.to || "#0c2438") +
        ')">' +
        (box.lines
          ? // box.lines: a list of text entries instead of photos (e.g. the
            // Venus Fun Facts). Each is {lead, text, href, url}: lead is the
            // bold start ("Week 1:"), href links the "(Click ...)" bit at the
            // end (or the whole entry if it has none), url shows a clickable
            // web address under the text
            '<div class="box-lines">' +
            box.lines
              .map((l) => {
                let body = escBold(l.text || "");
                if (l.href) {
                  const a = '<a class="box-line-link" href="' + esc(l.href) + '">';
                  body = /\([^()]*\)\s*$/.test(body)
                    ? body.replace(/\(([^()]*)\)\s*$/, a + "($1)</a>")
                    : a + body + "</a>";
                }
                return (
                  '<p class="box-line">' +
                  (l.lead ? '<span class="box-line-lead">' + esc(l.lead) + "</span> " : "") +
                  body +
                  (l.url
                    ? '<br><a class="box-line-url" href="' + esc(l.url) + '" target="_blank" rel="noopener">' + esc(l.url) + "</a>"
                    : "") +
                  "</p>"
                );
              })
              .join("") +
            "</div>"
          : '<div class="roster-grid">' +
        (box.items || [])
          .map(
            (r) =>
              '<a class="roster-cell" href="' +
              esc(r.href) +
              '"><img class="roster-photo" src="' +
              esc(r.photo) +
              '" alt="' +
              esc(r.name) +
              '"' +
              (r.position ? ' style="object-position:' + esc(r.position) + '"' : "") +
              '><span class="roster-name">' +
              esc(r.name) +
              "</span></a>"
          )
          .join("") +
        "</div>") +
        "</div></div>" +
        (sp ? sideImg(sp.right) + "</div>" : "")
      );
    })
    .join("");

  // an optional big call-to-action below the blurb: a label plus a photo,
  // the whole thing one click target (e.g. "read this story")
  const storyLinkHTML = pg.storyLink
    ? '<a class="story-link" href="' +
      esc(pg.storyLink.href) +
      '"><span class="story-link-label">' +
      esc(pg.storyLink.label) +
      "</span>" +
      (pg.storyLink.photo ? '<img class="story-link-photo" src="' + esc(pg.storyLink.photo) + '" alt="">' : "") +
      "</a>"
    : "";

  // a second, differently-colored line below the main blurb (e.g. calling
  // out this week's specific Fark by name in its own glow color, or a
  // second issue link stacked under the Latest Issue blurb). Optional href
  // makes it clickable, underlining only on hover like the main blurb link.
  const blurbLines = (list, extraStyle) =>
    (Array.isArray(list) ? list : list ? [list] : [])
    .map(
      (sb) =>
        '<p class="blurb" style="white-space:pre-line;text-align:center;font-weight:700;' +
        (extraStyle || "") +
        "color:" +
        (sb.color || "#ff3b3b") +
        ";text-shadow:0 0 10px " +
        (sb.color || "#ff3b3b") +
        "cc,0 0 22px " +
        (sb.color || "#ff3b3b") +
        '99;">' +
        (sb.href
          ? '<a class="blurb-link" href="' + esc(sb.href) + '" style="color:inherit;">' + escBold(sb.text) + "</a>"
          : escBold(sb.text)) +
        "</p>"
    )
    .join("");
  const subBlurbHTML = blurbLines(pg.subBlurb);
  // pg.photoLinks: more lines just like subBlurb, shown under the center
  // photo (e.g. every past week's Fark, each linking to its write-up)
  const photoLinksHTML = pg.photoLinks
    ? '<div class="photo-links">' + blurbLines(pg.photoLinks, "font-size:15px;margin:10px auto;") + "</div>"
    : "";

  // a standalone centered photo below the blurb(s), with its own glow color
  // centerPhoto.photos (an array) shows several photos side by side instead
  const centerGlow = (pg.centerPhoto && pg.centerPhoto.glow) || "#ff3b3b";
  const centerPhotoHTML = pg.centerPhoto
    ? pg.centerPhoto.photos
      ? '<div class="center-photos">' +
        pg.centerPhoto.photos
          .map((src) => '<img src="' + esc(src) + '" alt="" style="filter:drop-shadow(0 0 18px ' + centerGlow + ');">')
          .join("") +
        "</div>"
      : '<img class="center-photo" src="' +
        esc(pg.centerPhoto.photo) +
        '" alt="" style="' +
        (pg.centerPhoto.maxWidth ? "max-width:" + pg.centerPhoto.maxWidth + "px;width:90%;" : "") +
        "filter:drop-shadow(0 0 18px " +
        centerGlow +
        ');">'
    : "";

  // one or more static "stream entry"-styled posts embedded on a page (e.g.
  // reader-submitted quotes on Public Dome-ain), reusing the exact look of
  // the live Stream Of Consciousness feed (Off The Dome) so they read as
  // part of the same running commentary. pg.streamPost can be a single
  // {name, time, text} object or an array of them.
  const streamPosts = pg.streamPost ? (Array.isArray(pg.streamPost) ? pg.streamPost : [pg.streamPost]) : [];
  const streamPostHTML = streamPosts.length
    ? '<div class="stream-feed" style="overflow:visible;max-height:none;">' +
      streamPosts
        .map(
          (post) =>
            '<div class="stream-entry"><time>' +
            esc(post.name) +
            " on " +
            esc(post.time) +
            "</time><p>" +
            esc(post.text) +
            "</p>" +
            (post.note ? '<p class="stream-note">' + esc(post.note) + "</p>" : "") +
            "</div>"
        )
        .join("") +
      "</div>"
    : "";

  // an empty bookshelf: a gradient box with a few shelf lines, standing in
  // for a case of book covers to be added later. pg.books places actual
  // cover photos in it -- each sits in a numbered compartment (0 = top),
  // stacked left-to-right in the order given within that same compartment.
  const SHELF_H = 80; // .bookshelf is 320px tall / 4 even rows
  const BOOK_W = 54;
  const BOOK_H = 72;
  const shelfCounts = {};
  const bookHTML = (b) => {
    const shelf = b.shelf || 0;
    const slot = shelfCounts[shelf] || 0;
    shelfCounts[shelf] = slot + 1;
    const top = (shelf + 1) * SHELF_H - BOOK_H - 2;
    const left = "calc(4% + " + slot * (BOOK_W + 10) + "px)";
    // hint shows the caption above the book, only on hover, right at the
    // top of its golden glow
    const hint = b.caption ? '<span class="bookshelf-book-hint">' + esc(b.caption) + "</span>" : "";
    // a book with no href (e.g. a magazine with nothing to buy) is shown
    // but isn't a link
    const tag = b.href ? "a" : "span";
    return (
      "<" +
      tag +
      ' class="bookshelf-book"' +
      // our own pages (like a book's review) open in the same tab; outside
      // links open a new one
      (b.href ? ' href="' + esc(b.href) + '"' + (/^https?:/.test(b.href) ? ' target="_blank"' : "") : "") +
      ' style="top:' +
      top +
      "px;left:" +
      left +
      ";width:" +
      BOOK_W +
      "px;height:" +
      BOOK_H +
      'px;"><img src="' +
      esc(b.photo) +
      '" alt="">' +
      hint +
      "</" +
      tag +
      ">"
    );
  };
  const bookshelfHTML = pg.bookshelf
    ? '<div class="bookshelf">' +
      [1, 2, 3].map((i) => '<div class="bookshelf-line" style="top:' + ((i * 100) / 4).toFixed(1) + '%"></div>').join("") +
      (pg.books || []).map(bookHTML).join("") +
      "</div>"
    : "";

  // the oval normally just shows the planet's name; oval.label lets a page
  // show something longer/different instead, auto-shrinking the font so it
  // still fits the fixed-height oval. oval.glow adds a bright glow (instead
  // of the usual flat drop-shadow) for extra emphasis.
  const ovalLabel = oval.label || p.name;
  const ovalFontSize = ovalLabel.length <= 16 ? 21 : Math.max(11, 21 * (16 / ovalLabel.length));
  const ovalTextColor = oval.text || "#ffe14d";

  // an optional glowing banner across the very top of the page, above the
  // oval. Either a plain string (yellow text, yellow glow) or
  // { text, color, glow } -- glow defaults to color when not set, so a
  // banner can still glow a different color than its own text fill.
  const topBannerText = typeof pg.topBanner === "string" ? pg.topBanner : pg.topBanner && pg.topBanner.text;
  const topBannerColor = (pg.topBanner && pg.topBanner.color) || "#ffe81f";
  const topBannerGlow = (pg.topBanner && pg.topBanner.glow) || topBannerColor;
  const topBannerHTML = topBannerText
    ? '<div class="page-top-banner" style="color:' +
      topBannerColor +
      ";text-shadow:0 0 10px " +
      topBannerGlow +
      "cc,0 0 24px " +
      topBannerGlow +
      '99">' +
      esc(topBannerText) +
      "</div>"
    : "";

  // optional photos flanking the oval on either side (e.g. two Venus photos
  // around the Venus oval). A plain string keeps the old inert-photo
  // behavior; an object with an href makes it a clickable icon with a
  // golden hover glow and a "hint" label that appears above it on hover
  // (e.g. the "Click Me" email icons on Public Dome-ain).
  const sidePhotos = pg.sidePhotos || null;
  // sidePhotosOverlap pulls each photo toward the oval by this many px,
  // beyond whatever the row's flex gap already leaves (negative margin on
  // the side facing the billboard, since the billboard's own internal
  // padding around the oval is what actually keeps them apart).
  const sidePhotoPullStyle = (dir) =>
    pg.sidePhotosOverlap ? "margin-" + dir + ":-" + pg.sidePhotosOverlap + "px;" : "";
  const sidePhotoGlowStyle = (glow) =>
    glow ? "filter:drop-shadow(0 0 14px rgba(0,0,0,0.6)) drop-shadow(0 0 16px " + glow + ");" : "";
  const sidePhotoHTML = (side, dir) => {
    if (!side) return "";
    const src = typeof side === "string" ? side : side.photo;
    const glow = typeof side === "object" && side.glow;
    const style = sidePhotoGlowStyle(glow) + sidePhotoPullStyle(dir);
    const styleAttr = style ? ' style="' + style + '"' : "";
    if (typeof side === "string" || !side.href) {
      return '<img class="side-photo" src="' + esc(src) + '" alt=""' + styleAttr + ">";
    }
    return (
      '<a class="side-photo-icon" href="' +
      esc(side.href) +
      '"><img class="side-photo" src="' +
      esc(src) +
      '" alt=""' +
      styleAttr +
      ">" +
      (side.hoverLabel ? '<span class="side-photo-icon-hint">' + esc(side.hoverLabel) + "</span>" : "") +
      "</a>"
    );
  };

  document.getElementById("page").innerHTML =
    planetNavHTML() +
    topbarHTML(pg.ribbon) +
    topBannerHTML +
    (sidePhotos
      ? '<div class="side-photos-row"' +
        (pg.sidePhotosGap != null ? ' style="gap:' + pg.sidePhotosGap + 'px;"' : "") +
        ">" +
        sidePhotoHTML(sidePhotos.left, "right")
      : "") +
    '<div class="billboard">' +
    '<div class="oval" style="' +
    (panelIsEmpty ? "margin-bottom:40px;" : "") +
    "background:radial-gradient(circle at 34% 26%, " +
    tint(oval.fill) +
    ", " +
    (oval.fill || "#1f74c4") +
    ')"><span style="color:' +
    ovalTextColor +
    ";font-size:" +
    ovalFontSize.toFixed(1) +
    "px" +
    (oval.glow
      ? ";text-shadow:0 0 10px " +
        ovalTextColor +
        "cc,0 0 24px " +
        ovalTextColor +
        "99"
      : "") +
    '">' +
    esc(ovalLabel) +
    "</span></div>" +
    (panelIsEmpty
      ? ""
      : '<div class="panel" style="height:' +
        panelH +
        "px;background:linear-gradient(160deg, " +
        (panel.from || "#2a6ea8") +
        ", " +
        (panel.to || "#0c2438") +
        ')">' +
        panelInnerHTML +
        "</div>") +
    "</div>" +
    (sidePhotos ? sidePhotoHTML(sidePhotos.right, "left") + "</div>" : "") +
    // extraBoxes sit right under the main box, or with extraBoxesBelow
    // under the center photo instead (e.g. Past Farks on Fark)
    (pg.extraBoxesBelow ? "" : extraBoxesHTML) +
    (pg.blurb
      ? (pg.blurbBox
          ? '<div class="blurb-box" style="' +
            (pg.blurbBox.width ? "width:" + pg.blurbBox.width + "px;" : "") +
            "background:linear-gradient(160deg, " +
            (pg.blurbBox.from || "#f08a1e") +
            ", " +
            (pg.blurbBox.to || "#8a3a00") +
            ')">'
          : "") +
        '<p class="blurb' +
        // the has-orb right-padding keeps left-aligned text clear of the
        // floating corner orb; a centered blurb should ignore it, or the
        // padding drags the visual center off from the oval above it
        (p.orb && !pg.blurbCenter ? " has-orb" : "") +
        (pg.blurbBox ? " blurb-boxed" : "") +
        '" style="white-space:pre-line;' +
        (panelIsEmpty || pg.blurbCenter ? "text-align:center;" : "") +
        (pg.blurbColor ? "color:" + pg.blurbColor + ";" : "") +
        (pg.blurbBold ? "font-weight:700;" : "") +
        (pg.blurbSmall ? "font-size:14px;" : "") +
        (pg.blurbMarginTop ? "margin-top:" + pg.blurbMarginTop + "px;" : "") +
        (pg.blurbMaxWidth ? "max-width:" + pg.blurbMaxWidth + "px;margin-left:auto;margin-right:auto;" : "") +
        // blurbGlow: true reuses blurbColor for the glow (the original
        // behavior); a color string glows a different color than the fill
        (pg.blurbGlow && (typeof pg.blurbGlow === "string" || pg.blurbColor)
          ? "text-shadow:0 0 10px " +
            (typeof pg.blurbGlow === "string" ? pg.blurbGlow : pg.blurbColor) +
            "cc,0 0 22px " +
            (typeof pg.blurbGlow === "string" ? pg.blurbGlow : pg.blurbColor) +
            "99;"
          : "") +
        (pg.blurbFont === "oval"
          ? "font-family:Verdana,Geneva,sans-serif;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;line-height:1.4;"
          : pg.blurbFont === "sans"
          ? "font-family:Verdana,Geneva,sans-serif;"
          : "") +
        '">' +
        (pg.blurbHref
          ? '<a class="blurb-link" href="' + esc(pg.blurbHref) + '" style="color:inherit;">' + escBold(pg.blurb) + "</a>"
          : escBold(pg.blurb)) +
        "</p>" +
        (pg.blurbBox ? "</div>" : "")
      : "") +
    subBlurbHTML +
    streamPostHTML +
    centerPhotoHTML +
    photoLinksHTML +
    (pg.extraBoxesBelow === true ? extraBoxesHTML : "") +
    bookshelfHTML +
    storyLinkHTML +
    // extraBoxesBelow: "story" puts them under the story link instead
    // (e.g. the Venus boxes under Click to play game)
    (pg.extraBoxesBelow === "story" ? extraBoxesHTML : "") +
    (pg.subscribeForm
      ? '<form class="subscribe-form" id="subscribeForm">' +
        '<input type="email" id="subscribeEmail" placeholder="you@email.com" required>' +
        '<button type="submit">Become Family</button>' +
        "</form>" +
        '<div class="subscribe-status" id="subscribeStatus"></div>'
      : "") +
    (p.orb
      ? '<a class="orb' +
        (p.orb.icon ? " orb-icon" : "") +
        '" href="' +
        esc(p.orb.href) +
        '">' +
        (p.orb.icon ? '<img src="' + esc(p.orb.icon) + '" alt="' + esc(p.orb.label || "Email") + '">' : esc(p.orb.label)) +
        "</a>"
      : "") +
    '<a class="backlink" href="index.html">Back to the home page</a>' +
    legalHTML("page-legal");

  if (pg.pointer) {
    const panelEl = document.querySelector(".panel");
    const linkEl = panelEl.querySelector("a");
    const imgEl = panelEl.querySelector(".panel-pointer");
    const gap = pg.pointer.gap != null ? pg.pointer.gap : 24;
    const top = linkEl.offsetTop + linkEl.offsetHeight + gap;
    imgEl.style.top = top + "px";
    panelEl.style.height = top + POINTER_SIZE + 24 + "px";
  }

  if (pg.subscribeForm) wireSubscribeForm();
}

/* wires the email-capture form on Subscribe to a Netlify Function
   (netlify/functions/subscribe.js), which adds the address to a Resend
   Audience server-side — the Resend API key must never reach the browser,
   so the actual API call can't happen directly from this client-side code. */
function wireSubscribeForm() {
  const formEl = document.getElementById("subscribeForm");
  const emailEl = document.getElementById("subscribeEmail");
  const statusEl = document.getElementById("subscribeStatus");

  formEl.addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = emailEl.value.trim();
    if (!email) return;
    const btn = formEl.querySelector("button");
    btn.disabled = true;
    statusEl.textContent = "Joining…";
    statusEl.className = "subscribe-status";
    try {
      const res = await fetch("/.netlify/functions/subscribe", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.error || "Couldn't save that.");
      emailEl.value = "";
      statusEl.textContent = "Check Your Email/Spam For A Surprise";
      statusEl.className = "subscribe-status ok";
    } catch (err) {
      statusEl.textContent = "Couldn't save that — try again.";
      statusEl.className = "subscribe-status error";
    } finally {
      btn.disabled = false;
    }
  });
}

/* lighter version of a hex color, for the oval highlight */
function tint(hex) {
  if (!hex || hex[0] !== "#" || hex.length !== 7) return "#ffffff";
  const n = (i) => Math.min(255, parseInt(hex.substr(i, 2), 16) + 70).toString(16).padStart(2, "0");
  return "#" + n(1) + n(3) + n(5);
}

/* ---------------------------------------------------------------- script -- */

function renderScript() {
  const id = new URLSearchParams(location.search).get("s");
  const s = findScript(id);
  if (!s) {
    location.replace("index.html");
    return;
  }

  // an article reflows its hard-wrapped source lines into even paragraphs;
  // a screenplay (the default) keeps its literal spacing/line breaks
  const bodyHTML = s.reflow
    ? '<div class="script-body-article">' +
      s.body
        .split(/\n\s*\n/)
        .map((para) => "<p>" + esc(para.replace(/\s*\n\s*/g, " ").trim()) + "</p>")
        .join("") +
      "</div>"
    : '<pre class="script-body">' + esc(s.body) + "</pre>";

  document.title = s.title + " — " + SITE.title;
  document.getElementById("script").innerHTML =
    planetNavHTML() +
    topbarHTML() +
    '<h1 class="script-title">' +
    esc(s.title) +
    "</h1>" +
    bodyHTML +
    '<a class="backlink" href="' +
    esc(s.backHref || "page.html?p=teorges-shorts") +
    '">' +
    esc(s.backLabel || "Back to Teorge's Shorts") +
    "</a>" +
    legalHTML("page-legal");
}

/* -------------------------------------------------------- off the domes -- */

/* lists every script tagged as part of the "off the dome" series, each
   one linking straight to its script page */
function renderOffTheDomes() {
  document.title = "Off The Domes — " + SITE.title;
  const items = (SITE.scripts || []).filter((s) => s.series === "off-the-dome");
  document.getElementById("dome-list").innerHTML =
    planetNavHTML() +
    topbarHTML() +
    '<h1 class="script-title">Off The Domes</h1>' +
    '<div class="list-page">' +
    (items.length
      ? items.map((s) => '<a href="script.html?s=' + esc(s.id) + '">' + esc(s.title) + "</a>").join("")
      : '<p class="blurb" style="text-align:center;">Nothing up here yet.</p>') +
    "</div>" +
    '<a class="backlink" href="index.html">Back to the home page</a>' +
    legalHTML("page-legal");
}

/* ------------------------------------------------------------------ bio -- */

function renderBio() {
  const id = new URLSearchParams(location.search).get("b");
  const b = findBio(id);
  if (!b) {
    location.replace("index.html");
    return;
  }

  const statsHTML = (b.stats || [])
    .map(
      (s) =>
        '<div class="bio-stat"><span class="bio-stat-label">' +
        esc(s.label) +
        '</span><span class="bio-stat-value">' +
        esc(s.value) +
        "</span></div>"
    )
    .join("");

  const statLineHTML = b.statLine
    ? '<div class="stat-line-wrap"><table class="stat-line"><thead><tr>' +
      b.statLine.columns.map((c) => "<th>" + esc(c) + "</th>").join("") +
      "</tr></thead><tbody>" +
      b.statLine.rows
        .map((row) => "<tr>" + row.map((v) => "<td>" + esc(v) + "</td>").join("") + "</tr>")
        .join("") +
      "</tbody></table></div>"
    : "";

  document.title = b.name + " — " + SITE.title;
  document.getElementById("bio").innerHTML =
    planetNavHTML() +
    topbarHTML() +
    '<div class="bio-card">' +
    '<img class="bio-photo" src="' +
    esc(b.photo) +
    '" alt="' +
    esc(b.name) +
    '">' +
    '<h1 class="bio-name">' +
    esc(b.name) +
    "</h1>" +
    '<div class="bio-stats">' +
    statsHTML +
    "</div>" +
    statLineHTML +
    "</div>" +
    '<a class="backlink" href="page.html?p=lineup">Back to Waiver Wire</a>' +
    legalHTML("page-legal");
}

/* -------------------------------------------------------------- site map -- */

function renderSitemap() {
  const rows = SITE.planets
    .filter((p) => p.page)
    .map(function (p) {
      // mapBlurb/mapLinks let a row read differently on the site map than
      // on the planet's actual page, e.g. a short one-liner here instead of
      // the full storyLink/panel setup. Falls back to the normal page text.
      const blurb = p.page.mapBlurb || p.page.blurb || "";
      const links = (p.page.mapLinks || p.page.links || [])
        .map((l) => '<a href="' + esc(l.href) + '">' + esc(l.label) + "</a>")
        .join("");
      return (
        "<tr>" +
        '<td class="icon"><a href="' +
        esc(planetHref(p)) +
        '"><span class="name">' +
        arcLabel(p.name, 7.5, 10.5) +
        "</span>" +
        planetSVG(p.art, 40) +
        "</a></td>" +
        "<td>" +
        esc(blurb) +
        "</td>" +
        '<td class="links">' +
        links +
        "</td>" +
        "</tr>"
      );
    })
    .join("");

  document.getElementById("map-body").innerHTML = rows;
  document.getElementById("map-legal").innerHTML = esc(SITE.legal);
  document.getElementById("map-sub").textContent = SITE.title;
}
