"""Landing page."""
from datetime import date
from pathlib import Path
import streamlit as st
from PIL import Image
from engine import config as C
from ui import theme
from ui.state import go, go_as

GALLERY = Path(__file__).resolve().parent.parent / "data" / "gallery"


def gallery_pairs():
    """data/gallery/<name>_before.jpg + <name>_after.jpg (or .png) → list of (name, before, after)."""
    out = []
    for b in sorted(GALLERY.glob("*_before.*")):
        name = b.name.rsplit("_before", 1)[0]
        a = next(iter(GALLERY.glob(f"{name}_after.*")), None)
        if a:
            out.append((name.replace("-", " ").replace("_", " ").title(), b, a))
    return out


def hero_photo():
    """data/hero.(jpg|png|webp), else the first gallery 'after' image, else None."""
    root = GALLERY.parent
    for ext in ("jpg", "jpeg", "png", "webp"):
        if (root / f"hero.{ext}").exists():
            return root / f"hero.{ext}"
    pairs = gallery_pairs()
    return pairs[0][2] if pairs else None


AUDIENCE = '<div class="aud-banner">For Homeowners and HOAs in Santa Clara County</div>'
HEADLINE = '<h1 class="hero-title">Replace Your Lawn with a <em>Drought-Tolerant Garden</em></h1>'
LEAD = ('<p class="hero-sub">Upload a photo of your lawn and see it transformed into a water-wise garden. '
        'From there, see the rebates you qualify for and find local landscapers to bring it to life.</p>')
SHIELD = ('<svg class="shield" viewBox="0 0 24 24" aria-hidden="true">'
          '<path d="M12 2 4 5v6c0 5.2 3.4 9.6 8 11 4.6-1.4 8-5.8 8-11V5z" fill="#2E5A43"/>'
          '<path d="m8.3 12.2 2.6 2.6 5-5.3" fill="none" stroke="#F4F1EA" stroke-width="2.2" '
          'stroke-linecap="round" stroke-linejoin="round"/></svg>')
TRUST = ('<div class="trust"><div class="t">' + SHIELD + 'Complies with</div><div class="row">'
         '<span>Valley Water Rebate Program</span><span>California MWELO</span>'
         '<span>AB 1572</span><span>CIMIS climate data</span></div></div>')
HOME_CSS = """<style>
.aud-banner { background: #2E5A43; color: #F4F1EA !important; text-align: center; font-size: 1.25rem; font-weight: 600; letter-spacing: .01em; padding: .5rem 1rem; border-radius: 12px; margin: 0 0 1.6rem; }
.trust .t { display: flex; align-items: center; justify-content: center; gap: .45rem; }
.trust .shield { width: 1.7rem; height: 1.7rem; flex: none; filter: drop-shadow(0 1px 1px rgba(0,0,0,.25)); }
.photo-credit { position: absolute; left: 1.25rem; right: auto; bottom: 1.25rem; margin: 0; width: max-content;
  font-size: .82rem; font-style: italic; color: #fff; background: rgba(0,0,0,.45); padding: 3px 10px; border-radius: 99px; }
@media (max-width: 1100px) { .photo-credit { position: static; text-align: left; margin-top: .6rem; } }
.roadmap .rm-t { font-family: 'Inter', system-ui, sans-serif !important; font-size: 1.2rem !important; line-height: 1.5 !important; }
.countdown { font-size: 1.05rem !important; }
.hero-title { font-size: clamp(1.8rem, 3vw, 2.7rem) !important; font-weight: 600 !important; line-height: 1.1 !important; text-align: center; color: #1D2A22 !important; margin: 0 0 1.4rem !important; padding: 0 !important; }
@media (min-width: 900px) { .hero-title { white-space: nowrap; } }
.hero-title em { font-style: normal !important; color: #2E5A43 !important; }
.hero-sub { font-size: 1.2rem !important; line-height: 1.6 !important; color: #4E5348 !important; text-align: center; max-width: 60rem; margin: 1.4rem auto .4rem !important; }
.st-key-herophoto { position: relative; min-height: 460px !important; }
.st-key-herophoto [data-testid="stElementContainer"] { position: static !important; }
.st-key-herophoto .trust { position: absolute; right: 1.25rem; bottom: 1.25rem; margin: 0; text-align: right; max-width: 34%; }
.st-key-herophoto .trust .t { justify-content: flex-end; color: rgba(255,255,255,.85); }
.st-key-herophoto .trust .row { flex-direction: column; align-items: flex-end; gap: .1rem; margin-top: .35rem;
  font-size: 1.05rem; line-height: 1.25; color: #fff; text-shadow: 0 1px 8px rgba(0,0,0,.55); }
@media (max-width: 1100px) {
  .st-key-herophoto .trust { position: static; max-width: none; text-align: center; margin-top: 1rem; }
  .st-key-herophoto .trust .t { justify-content: center; }
  .st-key-herophoto .trust .row { flex-direction: row; justify-content: center; align-items: center; gap: .4rem .5rem; }
}
.st-key-cta_home button, .st-key-cta_hoa button { padding: .9rem 2rem !important; min-height: 3.4rem; }
.st-key-cta_home button p, .st-key-cta_hoa button p { font-size: 1.15rem !important; }
</style>"""


# ───────────────────────────── hero ──────────────────────────────────────────
def photo_hero(path):
    img = Image.open(path).convert("RGB"); img.thumbnail((1800, 1800))
    st.markdown(f"<style>.st-key-herophoto {{ background-image: linear-gradient(180deg, rgba(0,0,0,0) 40%, "
                f"rgba(0,0,0,.55)), url('data:image/jpeg;base64,{theme.img_b64(img, 80)}'); }}</style>",
                unsafe_allow_html=True)
    with st.container(key="herophoto"):
        st.markdown(TRUST, unsafe_allow_html=True)
        st.markdown('<div class="photo-credit">Landscape design generated by verdanti.ai at '
                        'The Lakes HOA, Mountain View</div>', unsafe_allow_html=True)


def dark_hero():
    with st.container(key="hero"):
        left, right = st.columns([1.25, 1], gap="large")
        with left:
            st.markdown(TRUST, unsafe_allow_html=True)
        with right:
            st.markdown(theme.SPRIG, unsafe_allow_html=True)

# ───────────────────────────── sections ──────────────────────────────────────
def roadmap(steps, dark=False):
    rows = "".join(f'<div class="rm-row"><div class="rm-dot">{i}</div><div class="rm-t">{t}</div></div>'
                   for i, t in enumerate(steps, 1))
    return f'<div class="roadmap{" dark" if dark else ""}">{rows}</div>'


def _today():
    """Today in California, so the countdown ticks over at local midnight."""
    try:
        from zoneinfo import ZoneInfo
        from datetime import datetime
        return datetime.now(ZoneInfo("America/Los_Angeles")).date()
    except Exception:
        return date.today()


def for_homeowners():
    cap = C.REBATE_CAP["single_family"]
    with st.container(key="homeband"):
        left, right = st.columns([0.75, 1.25], gap="large")
        with left:
            st.markdown('<div class="section-title" style="margin-top:0">For homeowners</div>',
                        unsafe_allow_html=True)
            st.button("Design my yard  →", type="primary", on_click=go_as, args=("studio", "Independent homeowner"), key="cta_home")
        with right:
            st.markdown(roadmap([
                "verdanti.ai designs your garden and shows it on a photo of your yard",
                "Apply for the Valley Water rebate before removing any lawn",
                "Pass the pre-inspection, then finish within 90 days",
                "Plant it yourself or hire a landscaper, using the verdanti.ai plan",
                "Get your rebate check after the final inspection",
            ]), unsafe_allow_html=True)


def for_hoas():
    days = (date.fromisoformat(C.AB1572_DEADLINES["HOA / common interest development common areas"]) - _today()).days
    with st.container(key="hoaband"):
        left, right = st.columns([1, 1.15], gap="large")
        with left:
            st.markdown(f'<div class="section-title" style="margin-top:0">For HOAs</div>'
                        f'<div class="countdown"><span>{max(days, 0):,}</span> days until AB 1572</div>'
                        f'<p class="lead">From <b>January 1, 2029</b>, California law bans watering nonfunctional turf in '
                        f'HOA common areas with drinking water, including the strips along sidewalks, entries, medians and '
                        f'building edges.</p>'
                        f'<p class="lead">Board votes, budgets, member notices, bids and installation take months. '
                        f'Communities that start now can still use Valley Water\'s rebate before the funding runs out.</p>',
                        unsafe_allow_html=True)
            st.button("Plan our common areas  →", type="primary", on_click=go_as, args=("studio", "HOA"), key="cta_hoa")
        with right:
            st.markdown(roadmap([
                "verdanti.ai designs every common-area lawn using your approved plant list",
                "The board reviews the designs and votes",
                "Apply for the Valley Water rebate and pass the pre-inspection",
                "Collect landscaper bids with the verdanti.ai plan",
                "Phased installation before 2029",
            ], dark=True), unsafe_allow_html=True)


FAQS = [
    ("When do I need to apply for the Valley Water rebate?",
     "Before you remove any lawn. Valley Water requires an application and a pre-inspection first. Projects started early don't "
     "qualify, and sites that are denied can't reapply for three years."),
    ("How much of my project will rebates cover?",
     "It depends on how you do it. At $2 or more per square foot, a 500 sq ft lawn earns at least $1,000. Doing it yourself typically "
     "costs about $3 to $8 per square foot, so the rebate can cover a quarter to two-thirds. Hiring a landscaper in California "
     "typically runs $15 to $25 per square foot, so the rebate covers about a tenth. Each design in the studio shows the "
     "numbers for your own lawn."),
    ("How much upkeep does a water-wise garden need?",
     "Less than a lawn. There is no mowing or weekly watering. Plants need regular water their first year while roots establish. "
     "After that, most need only occasional deep watering in summer, fresh mulch about once a year, and a light trim once or twice a year."),
    ("How does verdanti.ai create my design?",
     "It reads your photo for sun, shade, trees and the style of your house, then chooses plants only from Valley Water's "
     "rebate-qualifying list. You see the garden on a photo of your own yard, along with the full plant list."),
    ("What happens to my sprinklers?",
     "Spray sprinklers are usually converted to drip irrigation, which waters roots directly. Valley Water also offers rebates "
     "for drip conversion and smart controllers."),
    ("What happens to my photos?",
     "Your project saves to a private link so you can come back to it, and you can delete it anytime on My designs. "
     "Photos are sent to OpenAI to create the design; OpenAI doesn't use them for training."),
]


def faqs():
    st.markdown('<div class="section-title">FAQs</div>', unsafe_allow_html=True)
    with st.container(key="faq"):
        for q, a in FAQS:
            with st.expander(q):
                st.markdown(a.replace("$", "\\$"))


def render():
    st.markdown(HOME_CSS, unsafe_allow_html=True)
    st.markdown(AUDIENCE, unsafe_allow_html=True)
    st.markdown(HEADLINE, unsafe_allow_html=True)
    photo = hero_photo()
    photo_hero(photo) if photo else dark_hero()
    st.markdown(LEAD, unsafe_allow_html=True)
    pairs = gallery_pairs()
    if len(pairs) > 1:
        st.markdown('<div class="section-title">Real yards, redesigned</div>', unsafe_allow_html=True)
        cols = st.columns(2, gap="large")
        for i, (name, b, a) in enumerate(pairs[1:5]):
            with cols[i % 2]:
                theme.before_after(Image.open(b), Image.open(a))
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    for_homeowners()
    st.markdown('<div style="height:2.4rem"></div>', unsafe_allow_html=True)
    for_hoas()
    faqs()
    with st.container(key="floatcta"):
        st.button("Design my lawn  →", on_click=go, args=("studio",), key="floatbtn")
    theme.footer()
