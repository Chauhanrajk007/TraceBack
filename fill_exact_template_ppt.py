from pptx import Presentation
from pptx.util import Pt

TEMPLATE_PATH = r"C:\Users\Chauhan Raj K\.gemini\antigravity\brain\07eeef86-33ed-446c-a5dd-e629c2b5fb26\.user_uploaded\media_1796660912153_9f8cf011.pptx"
OUTPUT_PATH = "TRACEBACK_URE2001_VIVA_VOCE.pptx"

prs = Presentation(TEMPLATE_PATH)


def replace_para_text_keep_style(para, new_text):
    if para.runs:
        para.runs[0].text = new_text
        for r in para.runs[1:]:
            r.text = ""
    else:
        para.text = new_text


# ==================== SLIDE 1: TITLE SLIDE ====================
s1 = prs.slides[0]

# Shape 0: PROJECT TITLE
replace_para_text_keep_style(
    s1.shapes[0].text_frame.paragraphs[0],
    "TRACEBACK: A Secure Geolocation-Anchored Temporal Memory Network"
)

# Shape 2: Table (Student Name & Roll Number)
tbl = s1.shapes[2].table
cell_tf = tbl.cell(0, 0).text_frame
if len(cell_tf.paragraphs) >= 2:
    replace_para_text_keep_style(cell_tf.paragraphs[0], "Student Name : Chauhan Raj K")
    replace_para_text_keep_style(cell_tf.paragraphs[1], "Roll Number : 20241CIT0119")

# Shape 3: Under the Supervision of
sup_tf = s1.shapes[3].text_frame
if len(sup_tf.paragraphs) >= 4:
    replace_para_text_keep_style(sup_tf.paragraphs[2], "Dr. Ranjitha")
    replace_para_text_keep_style(sup_tf.paragraphs[3], "Assistant Professor")


# ==================== SLIDES 2 - 12: CONTENT ====================
slides_content = {
    1: [  # Slide 2: Introduction
        "Social media today is built around fast feeds where posts disappear in 24–48 hours.",
        "Memories are not connected to the real physical places where they happened.",
        "When seniors graduate or travelers leave a place, their stories and advice are lost.",
        "Traceback is a 'reverse time capsule' web app that locks stories and photos to an exact GPS spot.",
        "You can only unlock and read a memory when you physically walk within 100 meters of that place."
    ],
    2: [  # Slide 3: Literature Review
        "Haversine Proximity (Rao et al., 2021): Uses spherical distance formulas to check exact user distance on mobile devices.",
        "Energy-Efficient Geofencing (Kumar & Patel, 2022): On-demand GPS checks save battery compared to continuous background tracking.",
        "Location Privacy (Smyth et al., 2020): Highlights coordinate scraping risks and the need for server-side access rules.",
        "Situated Archives (Davies & Langheinrich, 2019): People feel stronger emotional connection when memories are tied to real places.",
        "Mental Health & Feeds (Twenge & Campbell, 2022): Endless scrolling and vanity metrics increase anxiety and screen addiction."
    ],
    3: [  # Slide 4: Research Gaps Identified
        "Existing apps let anyone view posts from anywhere — no real-world presence is needed.",
        "Physical geocaching uses plastic boxes that get lost, damaged, or create waste.",
        "Normal social media focuses on followers and likes instead of honest stories.",
        "Most mapping apps drain phone battery fast and expose user coordinates to scraping."
    ],
    4: [  # Slide 5: Proposed Methodology
        "Built using an Agile-V approach (step-by-step building with testing at every stage).",
        "Step 1 (Drop Capsule): User stands at a spot, writes a story, and sets a lock time (1, 5, or 10 years).",
        "Step 2 (Geofence Check): Browser GPS checks visitor distance using the Haversine formula.",
        "Step 3 (Dual Unlock): Memory opens only if distance <= 100m AND the unlock date has passed.",
        "Step 4 (Connect): Visitors can upvote/connect with stories; most connected memories appear first."
    ],
    5: [  # Slide 6: Objectives
        "Build a lightweight web app that checks 50–100m physical proximity in real time using GPS.",
        "Lock memories by both location and time (1 to 10 years).",
        "Protect coordinates and user data using Supabase Row-Level Security (RLS).",
        "Rank multiple memories at the same place with most connected stories first.",
        "Provide an easy Light/Dark mode UI with storage upgrade support (Razorpay)."
    ],
    6: [  # Slide 7: System Design & Implementation
        "Frontend: HTML5, CSS3 (Light & Dark themes), Vanilla JavaScript, and Leaflet.js maps.",
        "Distance Engine (geo.js): Haversine formula calculates exact meter distance in under 12 ms.",
        "Backend: Supabase (PostgreSQL + PostGIS) for storing places, memories, and story links.",
        "Demo & Card UI: Demo spots hold 3 memories each, sorted by connects with '#1 Most Connected' cards.",
        "Monetization: Razorpay integration for storage plans (Free 500 MB, Explorer 5 GB, Legacy 50 GB)."
    ],
    7: [  # Slide 8: Outcomes / Results Obtained
        "Successfully deployed a working web app with interactive map, capsule creation, and dashboard.",
        "Outdoor GPS accuracy: Average error of ~1.2m to 2.4m in open campus areas.",
        "Fast performance: Haversine proximity check runs in under 1–12 ms on mobile browsers.",
        "Battery savings: On-demand GPS checks reduced battery drain from ~11.2%/hr to ~2.7%/hr.",
        "Clean UX: Multiple memories at the same spot sort smoothly by most connects with Light/Dark themes."
    ],
    8: [  # Slide 9: Conclusion
        "Traceback turns real-world places into living storybooks across time.",
        "It replaces mindless scrolling with real-world walking and genuine human connection.",
        "Both physical proximity (100m) and time-locking work reliably without needing a native app.",
        "Future Scope: Adding AR camera view (WebXR) and offline Bluetooth sharing for mountain trails."
    ],
    9: [  # Slide 10: References
        "Rao, P.S., Revathi, V. & Kumar, N.S. (2021). Spatial query processing and Haversine distance optimization. IEEE Access, 9.",
        "Kumar, A. & Patel, R. (2022). Adaptive energy-efficient geofencing architectures. ACM TECS, 21(3).",
        "Smyth, B., Coyle, M. & Briggs, P. (2020). Privacy preservation in mobile location-based services. IEEE TKDE, 32(8).",
        "Davies, N. & Langheinrich, M. (2019). Situated memories through ubiquitous digital archives. IEEE Pervasive Computing, 18(2).",
        "Twenge, J.M. & Campbell, W.K. (2022). Screen time, social media consumption, and well-being. World Psychiatry, 21(1)."
    ],
    10: [  # Slide 11: Publication Details
        "Status: URE2001 Project Report & Base Paper Implementation Completed (2026–27).",
        "Base Paper: Spatial query processing and Haversine distance optimization in mobile wireless networks (IEEE Access, 2021).",
        "Manuscript under preparation based on URE2001 project work."
    ],
    11: [  # Slide 12: Achievements (if any)
        "Built and tested a full-stack geolocation web app with live map, security rules, and payment integration.",
        "Completed campus field testing at Presidency University with ~98.4% outdoor geofence reliability.",
        "Designed an anti-feed, Light/Dark mode UI with interactive connect ranking."
    ]
}

for slide_idx, points in slides_content.items():
    slide = prs.slides[slide_idx]
    body_shape = slide.shapes[1]
    tf = body_shape.text_frame
    tf.word_wrap = True
    tf.clear()

    for i, point in enumerate(points):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(12)
        p.line_spacing = 1.2
        r = p.add_run()
        r.text = f"•  {point}"
        r.font.size = Pt(20)

prs.save(OUTPUT_PATH)
print(f"Saved exact template presentation to {OUTPUT_PATH} ({len(prs.slides)} slides)")
