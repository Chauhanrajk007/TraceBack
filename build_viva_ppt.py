import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Colors
NAVY = RGBColor(0x1B, 0x36, 0x5D)
ACCENT = RGBColor(0x31, 0x5E, 0xFB)
GOLD = RGBColor(0xD9, 0x77, 0x06)
DARK_TEXT = RGBColor(0x1C, 0x23, 0x33)
MUTED = RGBColor(0x5A, 0x65, 0x7D)
LIGHT_BG = RGBColor(0xF4, 0xF6, 0xFB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LINE_COLOR = RGBColor(0xDC, 0xE2, 0xEE)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]


def add_footer(slide, slide_num, total_slides):
    # Thin bottom line
    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(6.95), Inches(12.133), Pt(1)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = LINE_COLOR
    line.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.6), Inches(7.02), Inches(9.0), Inches(0.35))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = "URE2001 - University Research Experience Viva-Voce  |  Chauhan Raj K (20241CIT0119)"
    p.font.name = "Calibri"
    p.font.size = Pt(11)
    p.font.color.rgb = MUTED

    tb_r = slide.shapes.add_textbox(Inches(11.2), Inches(7.02), Inches(1.533), Inches(0.35))
    tf_r = tb_r.text_frame
    pr = tf_r.paragraphs[0]
    pr.alignment = PP_ALIGN.RIGHT
    pr.text = f"{slide_num} / {total_slides}"
    pr.font.name = "Calibri"
    pr.font.size = Pt(11)
    pr.font.bold = True
    pr.font.color.rgb = NAVY


def add_header(slide, title_text, subtitle_text=None):
    # Top accent bar
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.7), Inches(0.35), Inches(11.9), Inches(0.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = "Calibri"
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = NAVY

    if subtitle_text:
        p2 = tf.add_paragraph()
        p2.text = subtitle_text
        p2.font.name = "Calibri"
        p2.font.size = Pt(14)
        p2.font.color.rgb = MUTED

    # Subtle divider under header
    div = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.25), Inches(1.4), Pt(3.5)
    )
    div.fill.solid()
    div.fill.fore_color.rgb = ACCENT
    div.line.fill.background()


def add_bullets_slide(title_text, bullets, slide_num, total_slides, image_path=None, subtitle=None):
    slide = prs.slides.add_slide(blank_layout)
    add_header(slide, title_text, subtitle)

    text_width = Inches(7.2) if image_path and os.path.exists(image_path) else Inches(11.8)

    # Card container behind bullets
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.7), Inches(1.55), text_width, Inches(5.1)
    )
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = LIGHT_BG
    card.line.color.rgb = LINE_COLOR
    card.line.width = Pt(1)

    tb = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), text_width - Inches(0.6), Inches(4.6))
    tf = tb.text_frame
    tf.word_wrap = True

    for idx, b in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(14)
        p.line_spacing = 1.25

        if isinstance(b, tuple):
            lead, rest = b
            r1 = p.add_run()
            r1.text = f"•  {lead} "
            r1.font.name = "Calibri"
            r1.font.size = Pt(19)
            r1.font.bold = True
            r1.font.color.rgb = NAVY

            r2 = p.add_run()
            r2.text = rest
            r2.font.name = "Calibri"
            r2.font.size = Pt(18)
            r2.font.color.rgb = DARK_TEXT
        else:
            r = p.add_run()
            r.text = f"•  {b}"
            r.font.name = "Calibri"
            r.font.size = Pt(19)
            r.font.color.rgb = DARK_TEXT

    if image_path and os.path.exists(image_path):
        img_card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.15), Inches(1.55), Inches(4.5), Inches(5.1)
        )
        img_card.adjustments[0] = 0.03
        img_card.fill.solid()
        img_card.fill.fore_color.rgb = WHITE
        img_card.line.color.rgb = LINE_COLOR
        img_card.line.width = Pt(1)
        slide.shapes.add_picture(image_path, Inches(8.3), Inches(2.05), width=Inches(4.2))

    add_footer(slide, slide_num, total_slides)
    return slide


TOTAL_SLIDES = 13

# ==================== SLIDE 1: TITLE SLIDE ====================
s1 = prs.slides.add_slide(blank_layout)

# Top bar
top_bar = s1.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.18)
)
top_bar.fill.solid()
top_bar.fill.fore_color.rgb = NAVY
top_bar.line.fill.background()

# Official Presidency University Logo if present
logo_path = "report_assets/presidency_header_official.png"
if os.path.exists(logo_path):
    s1.shapes.add_picture(logo_path, Inches(3.35), Inches(0.35), width=Inches(6.6))

# Viva-Voce Badge
badge = s1.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE, Inches(3.8), Inches(1.75), Inches(5.733), Inches(0.45)
)
badge.adjustments[0] = 0.5
badge.fill.solid()
badge.fill.fore_color.rgb = ACCENT
badge.line.fill.background()
btf = badge.text_frame
bp = btf.paragraphs[0]
bp.alignment = PP_ALIGN.CENTER
bp.text = "URE2001 - UNIVERSITY RESEARCH EXPERIENCE VIVA-VOCE"
bp.font.name = "Calibri"
bp.font.size = Pt(13)
bp.font.bold = True
bp.font.color.rgb = WHITE

# Project Title
tb_title = s1.shapes.add_textbox(Inches(0.9), Inches(2.35), Inches(11.533), Inches(1.4))
ttf = tb_title.text_frame
ttf.word_wrap = True
tp = ttf.paragraphs[0]
tp.alignment = PP_ALIGN.CENTER
tp.text = "PROJECT TITLE: TRACEBACK\nA Secure Geolocation-Anchored Temporal Memory Network"
tp.font.name = "Calibri"
tp.font.size = Pt(28)
tp.font.bold = True
tp.font.color.rgb = NAVY

# Details Box
details_box = s1.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.8), Inches(3.95), Inches(9.733), Inches(2.8)
)
details_box.adjustments[0] = 0.04
details_box.fill.solid()
details_box.fill.fore_color.rgb = LIGHT_BG
details_box.line.color.rgb = LINE_COLOR
details_box.line.width = Pt(1)

dtf = s1.shapes.add_textbox(Inches(2.15), Inches(4.1), Inches(9.0), Inches(2.5)).text_frame
dtf.word_wrap = True

lines = [
    ("Batch Number: ", "[Your Batch No.]"),
    ("Student Name: ", "Chauhan Raj K"),
    ("Roll Number: ", "20241CIT0119"),
    ("Under the Supervision of: ", "Dr. Ranjitha, Assistant Professor"),
    ("Department & School: ", "School of Computer Science Engineering, Presidency University")
]
for i, (k, v) in enumerate(lines):
    p = dtf.paragraphs[0] if i == 0 else dtf.add_paragraph()
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(6)
    rk = p.add_run()
    rk.text = k
    rk.font.name = "Calibri"
    rk.font.size = Pt(17)
    rk.font.bold = True
    rk.font.color.rgb = NAVY
    rv = p.add_run()
    rv.text = v
    rv.font.name = "Calibri"
    rv.font.size = Pt(17)
    rv.font.color.rgb = DARK_TEXT


# ==================== SLIDE 2: INTRODUCTION ====================
add_bullets_slide(
    "Introduction",
    [
        ("Fast Social Feeds:", "Modern social media posts vanish in 24–48 hours and aren't tied to real places."),
        ("Lost Stories:", "When students graduate or travelers leave a place, their advice and memories are lost."),
        ("What is Traceback?", "A 'reverse time capsule' web app that locks stories and photos to an exact GPS spot."),
        ("Physical Presence:", "You can only unlock a memory when you physically walk within 100 meters of that spot."),
        ("Simple Goal:", "Turn real-world places into living storybooks for whoever walks there next.")
    ],
    2, TOTAL_SLIDES,
    subtitle="Why Traceback matters"
)

# ==================== SLIDE 3: LITERATURE REVIEW ====================
add_bullets_slide(
    "Literature Review",
    [
        ("Haversine Proximity (Rao et al., 2021):", "Uses spherical math to check exact user distance on mobile phones."),
        ("Battery-Friendly Geofencing (Kumar & Patel, 2022):", "On-demand GPS checks save battery compared to constant background tracking."),
        ("Location Privacy (Smyth et al., 2020):", "Shows why coordinate data must be protected from scraping."),
        ("Place-Based Memories (Davies & Langheinrich, 2019):", "People feel stronger emotional connection when stories are tied to physical places."),
        ("Screen Time & Well-Being (Twenge & Campbell, 2022):", "Endless feeds and vanity metrics increase stress and phone addiction.")
    ],
    3, TOTAL_SLIDES,
    subtitle="Key research foundations"
)

# ==================== SLIDE 4: RESEARCH GAPS IDENTIFIED ====================
add_bullets_slide(
    "Research Gaps Identified",
    [
        ("Remote Viewing:", "Existing apps let anyone view posts from home — no real-world visit is needed."),
        ("Physical Geocaching Limits:", "Plastic boxes get lost, damaged, or create litter."),
        ("Vanity Metrics:", "Normal social apps chase followers and views instead of honest memories."),
        ("Battery & Privacy Issues:", "Continuous GPS tracking drains battery fast and exposes exact locations.")
    ],
    4, TOTAL_SLIDES,
    subtitle="Problems in existing systems"
)

# ==================== SLIDE 5: PROPOSED METHODOLOGY ====================
add_bullets_slide(
    "Proposed Methodology",
    [
        ("Agile-V Approach:", "Built step-by-step and tested at every stage."),
        ("1. Drop Capsule:", "User stands at a spot, writes a story, and picks a lock duration (1, 5, or 10 years)."),
        ("2. Check Distance:", "Browser GPS + Haversine formula checks how far the visitor is."),
        ("3. Dual Unlock:", "Memory opens only if distance is <= 100m AND the lock date has passed."),
        ("4. Connect & Rank:", "Visitors can upvote/connect with stories; most connected stories appear first.")
    ],
    5, TOTAL_SLIDES,
    image_path="report_assets/fig_3_3_flow.png",
    subtitle="How Traceback works step by step"
)

# ==================== SLIDE 6: OBJECTIVES ====================
add_bullets_slide(
    "Objectives",
    [
        "Check 50–100m physical proximity in real time using mobile browser GPS.",
        "Lock memories by both physical location and future unlock time (1–10 years).",
        "Protect coordinates and user data with Supabase Row-Level Security (RLS).",
        "Rank multiple memories at the same place with most connected stories first.",
        "Provide a clean Light/Dark mode UI with storage upgrade plans (Razorpay)."
    ],
    6, TOTAL_SLIDES,
    subtitle="Core project goals"
)

# ==================== SLIDE 7: SYSTEM DESIGN & IMPLEMENTATION ====================
add_bullets_slide(
    "System Design & Implementation",
    [
        ("Frontend:", "HTML5, CSS3 (Light & Dark themes), Vanilla JS, and Leaflet.js maps."),
        ("Distance Engine (geo.js):", "Haversine formula computes meter distance in under 12 ms."),
        ("Backend:", "Supabase (PostgreSQL + PostGIS) for places, memories, and story links."),
        ("Demo & Card UI:", "Demo spots hold 3 memories each, ranked by connects with '#1 Most Connected' cards."),
        ("Payments:", "Razorpay integration for storage tiers (500 MB Free, 5 GB Explorer, 50 GB Legacy).")
    ],
    7, TOTAL_SLIDES,
    image_path="report_assets/fig_3_2_arch.png",
    subtitle="Architecture and modules"
)

# ==================== SLIDE 8: OUTCOMES / RESULTS OBTAINED ====================
add_bullets_slide(
    "Outcomes / Results Obtained",
    [
        ("Working Web App:", "Live map, capsule creation, demo preview mode, and personal dashboard."),
        ("Outdoor GPS Accuracy:", "~1.2m to 2.4m average error in open campus testing."),
        ("Fast Execution:", "Haversine distance check runs in under 1–12 ms on mobile browsers."),
        ("Battery Savings:", "On-demand GPS reduced drain from ~11.2%/hr to ~2.7%/hr."),
        ("Clean Ranking UI:", "Multiple memories at the same place sort smoothly by most connects.")
    ],
    8, TOTAL_SLIDES,
    image_path="report_assets/fig_7_4_battery.png",
    subtitle="Measured performance and field results"
)

# ==================== SLIDE 9: CONCLUSION ====================
add_bullets_slide(
    "Conclusion",
    [
        "Traceback turns physical places into shared storybooks across time.",
        "It replaces endless scrolling with outdoor walking and real human connection.",
        "Both location locking (100m) and time locking work cleanly in any mobile browser.",
        ("Future Work:", "Add WebXR Augmented Reality markers and offline Bluetooth sharing for trails.")
    ],
    9, TOTAL_SLIDES,
    subtitle="Summary and future scope"
)

# ==================== SLIDE 10: REFERENCES ====================
add_bullets_slide(
    "References",
    [
        "Rao, P.S., Revathi, V. & Kumar, N.S. (2021). Spatial query processing and Haversine distance optimization. IEEE Access, 9.",
        "Kumar, A. & Patel, R. (2022). Adaptive energy-efficient geofencing architectures. ACM TECS, 21(3).",
        "Smyth, B., Coyle, M. & Briggs, P. (2020). Privacy preservation in mobile location-based services. IEEE TKDE, 32(8).",
        "Davies, N. & Langheinrich, M. (2019). Situated memories through ubiquitous digital archives. IEEE Pervasive Computing, 18(2).",
        "Twenge, J.M. & Campbell, W.K. (2022). Screen time, social media, and well-being. World Psychiatry, 21(1)."
    ],
    10, TOTAL_SLIDES,
    subtitle="Key academic citations"
)

# ==================== SLIDE 11: PUBLICATION DETAILS ====================
add_bullets_slide(
    "Publication Details",
    [
        ("Status:", "URE2001 Project Report & Base Paper Implementation Completed (2026–27)."),
        ("Base Paper:", "Spatial query processing and Haversine distance optimization (IEEE Access, 2021)."),
        ("Manuscript:", "Research paper draft under preparation based on URE2001 project work.")
    ],
    11, TOTAL_SLIDES,
    subtitle="Paper & documentation status"
)

# ==================== SLIDE 12: ACHIEVEMENTS ====================
add_bullets_slide(
    "Achievements (if any)",
    [
        "Built a complete full-stack geolocation web app with live map, security rules, and Razorpay billing.",
        "Completed campus field testing at Presidency University with ~98.4% outdoor geofence reliability.",
        "Designed an anti-feed, Light/Dark mode UI with interactive connect ranking."
    ],
    12, TOTAL_SLIDES,
    subtitle="Key milestones reached"
)

# ==================== SLIDE 13: THANK YOU ====================
s13 = prs.slides.add_slide(blank_layout)
bar13 = s13.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.18)
)
bar13.fill.solid()
bar13.fill.fore_color.rgb = ACCENT
bar13.line.fill.background()

tb13 = s13.shapes.add_textbox(Inches(1.2), Inches(2.2), Inches(10.933), Inches(3.0))
tf13 = tb13.text_frame
tf13.word_wrap = True

p_ty = tf13.paragraphs[0]
p_ty.alignment = PP_ALIGN.CENTER
p_ty.text = "Thank You!"
p_ty.font.name = "Calibri"
p_ty.font.size = Pt(54)
p_ty.font.bold = True
p_ty.font.color.rgb = NAVY

p_qt = tf13.add_paragraph()
p_qt.alignment = PP_ALIGN.CENTER
p_qt.space_before = Pt(18)
p_qt.text = "“People come and go. Places remain. Their stories can stay behind.”"
p_qt.font.name = "Calibri"
p_qt.font.size = Pt(22)
p_qt.font.italic = True
p_qt.font.color.rgb = ACCENT

p_qa = tf13.add_paragraph()
p_qa.alignment = PP_ALIGN.CENTER
p_qa.space_before = Pt(28)
p_qa.text = "Questions?"
p_qa.font.name = "Calibri"
p_qa.font.size = Pt(24)
p_qa.font.bold = True
p_qa.font.color.rgb = DARK_TEXT

add_footer(s13, 13, TOTAL_SLIDES)

out_file = "TRACEBACK_URE_VIVA_VOCE.pptx"
prs.save(out_file)
print(f"Saved presentation to {out_file} ({len(prs.slides)} slides)")
