# builder_part1.py - Updated with USN 20241CIT0119
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION_START
from docx.enum.table import WD_TABLE_ALIGNMENT
import report_helpers as rh

def build_front_matter_and_ch123(doc):
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.25)
        s.right_margin = Inches(1.0)

    def p_body(text, space_after=6, bold=False, italic=False):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(space_after)
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def h_chapter(title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(18)
        run = p.add_run(title)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def h_section(title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(title)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def h_subsection(title):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(title)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    # ========================== TITLE PAGE ==========================
    s0 = doc.sections[0]
    s0.different_first_page_header_footer = True
    
    p_logo1 = doc.add_paragraph()
    p_logo1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo1.paragraph_format.space_before = Pt(0)
    p_logo1.paragraph_format.space_after = Pt(10)
    r_logo1 = p_logo1.add_run()
    r_logo1.add_picture('report_assets/presidency_header_official.png', width=Inches(5.5))
    
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(24)
    p2.paragraph_format.space_after = Pt(14)
    r3 = p2.add_run("TRACEBACK: A SECURE GEOLOCATION-ANCHORED TEMPORAL MEMORY NETWORK USING ADAPTIVE PROXIMITY VERIFICATION\n\n")
    r3.font.name = 'Times New Roman'
    r3.font.size = Pt(16)
    r3.font.bold = True
    
    r4 = p2.add_run("URE PROJECT REPORT\n\n")
    r4.font.name = 'Times New Roman'
    r4.font.size = Pt(14)
    r4.font.bold = True
    
    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_before = Pt(18)
    r5 = p3.add_run("Submitted by\n")
    r5.font.name = 'Times New Roman'
    r5.font.size = Pt(12)
    r6 = p3.add_run("CHAUHAN RAJ K - 20241CIT0119\n\n")
    r6.font.name = 'Times New Roman'
    r6.font.size = Pt(14)
    r6.font.bold = True
    
    r7 = p3.add_run("Under the guidance of,\n")
    r7.font.name = 'Times New Roman'
    r7.font.size = Pt(12)
    r8 = p3.add_run("Dr. Ranjitha\nAssistant Professor\nDepartment of Cyber Security and Intelligent System\nPSAIAC\n\n")
    r8.font.name = 'Times New Roman'
    r8.font.size = Pt(13)
    r8.font.bold = True
    
    p4 = doc.add_paragraph()
    p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p4.paragraph_format.space_before = Pt(24)
    r9 = p4.add_run("in partial fulfillment for the award of the degree of\nBACHELOR OF TECHNOLOGY\nIN\nCOMPUTER SCIENCE AND ENGINEERING\n(CYBER SECURITY)\n\nPRESIDENCY UNIVERSITY\nBENGALURU\nNOVEMBER 2026")
    r9.font.name = 'Times New Roman'
    r9.font.size = Pt(12)
    r9.font.bold = True

    # ========================== SECTION 2: FRONT MATTER ==========================
    s_front = doc.add_section(WD_SECTION_START.NEW_PAGE)
    s_front.top_margin = Inches(1.0)
    s_front.bottom_margin = Inches(1.0)
    s_front.left_margin = Inches(1.25)
    s_front.right_margin = Inches(1.0)
    rh.add_page_number_to_section(s_front, is_roman=True, start_num=2)

    # Bonafide Certificate
    p_logo2 = doc.add_paragraph()
    p_logo2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo2.paragraph_format.space_before = Pt(0)
    p_logo2.paragraph_format.space_after = Pt(10)
    r_logo2 = p_logo2.add_run()
    r_logo2.add_picture('report_assets/presidency_header_official.png', width=Inches(5.5))
    
    p_cert = doc.add_paragraph()
    p_cert.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert.paragraph_format.space_after = Pt(14)
    r_cert = p_cert.add_run("PRESIDENCY SCHOOL OF ARTIFICIAL INTELLIGENCE AND ADVANCED COMPUTING\nBONAFIDE CERTIFICATE\n")
    r_cert.font.name = 'Times New Roman'
    r_cert.font.size = Pt(13)
    r_cert.font.bold = True
    
    p_body("Certified that this report 'TRACEBACK: A SECURE GEOLOCATION-ANCHORED TEMPORAL MEMORY NETWORK USING ADAPTIVE PROXIMITY VERIFICATION' is a bonafide work of CHAUHAN RAJ K (20241CIT0119), who have successfully carried out the URE project work and submitted the report for partial fulfilment of the requirements for the award of the degree of BACHELOR OF TECHNOLOGY in COMPUTER SCIENCE AND ENGINEERING (Cyber Security and Intelligent System), during 2026-27.", space_after=18)
    
    table = doc.add_table(rows=2, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    c00 = table.cell(0, 0)
    c00.paragraphs[0].text = "Dr. Ranjitha\nAssistant Professor\nProject Guide\nDept. of Cybersecurity and Intelligent System\nPSAIAC, Presidency University"
    c01 = table.cell(0, 1)
    c01.paragraphs[0].text = "Dr. Rakheeba Taseen, Dr. Sridevi S\nAssistant Professor\nURE - Project Coordinators\nDept. of Cybersecurity and Intelligent System\nPSAIAC, Presidency University"
    c10 = table.cell(1, 0)
    c10.paragraphs[0].text = "\nDr. Sampath A K\nProfessor & Head of the Department\nDept. of Cybersecurity and Intelligent system\nPSAIAC, Presidency University"
    c11 = table.cell(1, 1)
    c11.paragraphs[0].text = "\nDr. Shakkeera L\nDean\nPSAIAC, Presidency University"
    
    for row in table.rows:
        for cell in row.cells:
            for cp in cell.paragraphs:
                cp.paragraph_format.line_spacing = 1.15
                for cr in cp.runs:
                    cr.font.name = 'Times New Roman'
                    cr.font.size = Pt(10.5)
                    cr.font.bold = True
            rh.set_cell_margins(cell, 80, 80, 100, 100)
            
    doc.add_paragraph().paragraph_format.space_before = Pt(18)
    p_body("Examiners Table:", bold=True)
    t_ex = doc.add_table(rows=3, cols=3)
    t_ex.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_ex.cell(0, 0).paragraphs[0].text = "Sl.No."
    t_ex.cell(0, 1).paragraphs[0].text = "Name of the Examiner"
    t_ex.cell(0, 2).paragraphs[0].text = "Signature with Date"
    t_ex.cell(1, 0).paragraphs[0].text = "1."
    t_ex.cell(2, 0).paragraphs[0].text = "2."
    for row in t_ex.rows:
        for cell in row.cells:
            for cp in cell.paragraphs:
                for cr in cp.runs:
                    cr.font.name = 'Times New Roman'
                    cr.font.size = Pt(10)
            rh.set_cell_margins(cell, 60, 60, 80, 80)
            
    # Declaration Page
    doc.add_page_break()
    p_logo3 = doc.add_paragraph()
    p_logo3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo3.paragraph_format.space_before = Pt(0)
    p_logo3.paragraph_format.space_after = Pt(10)
    r_logo3 = p_logo3.add_run()
    r_logo3.add_picture('report_assets/presidency_header_official.png', width=Inches(5.5))
    
    p_dec_hd = doc.add_paragraph()
    p_dec_hd.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dec_hd.paragraph_format.space_after = Pt(14)
    r_dec_hd = p_dec_hd.add_run("PRESIDENCY SCHOOL OF ARTIFICIAL INTELLIGENCE AND ADVANCED COMPUTING\nDECLARATION\n")
    r_dec_hd.font.name = 'Times New Roman'
    r_dec_hd.font.size = Pt(13)
    r_dec_hd.font.bold = True
    
    p_body("I the student of final year B.Tech in COMPUTER SCIENCE AND ENGINEERING, CYBERSECURITY AND INTELLIGENT SYSTEM at Presidency University, Bengaluru, named CHAUHAN RAJ K, hereby declare that the project work titled 'TRACEBACK: A SECURE GEOLOCATION-ANCHORED TEMPORAL MEMORY NETWORK USING ADAPTIVE PROXIMITY VERIFICATION' has been independently carried out by us and submitted in partial fulfillment for the award of the degree of B.Tech in COMPUTER SCIENCE AND ENGINEERING (Cybersecurity and Intelligent System) during the academic year of 2026-27. Further, the matter embodied in the project has not been submitted previously by anybody for the award of any Degree or Diploma to any other institution.", space_after=24)
    
    p_dec = doc.add_paragraph()
    p_dec.paragraph_format.space_before = Pt(36)
    p_dec.text = "Student Name: CHAUHAN RAJ K                USN: 20241CIT0119                Signature: __________________\n\nPLACE: BENGALURU\nDATE: 25th November 2026"
    for r in p_dec.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.font.bold = True

    # Acknowledgement Page
    doc.add_page_break()
    p_logo4 = doc.add_paragraph()
    p_logo4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo4.paragraph_format.space_before = Pt(0)
    p_logo4.paragraph_format.space_after = Pt(10)
    r_logo4 = p_logo4.add_run()
    r_logo4.add_picture('report_assets/presidency_header_official.png', width=Inches(5.5))
    
    h_chapter("ACKNOWLEDGEMENT")
    p_body("For completing this URE project work, we have received the support and the guidance from many people whom I would like to mention with deep sense of gratitude and indebtedness. We extend our gratitude to our beloved Chancellor, Vice Chancellor, Pro-Vice Chancellor, and Registrar for their support and encouragement in completion of the project.")
    p_body("I would like to sincerely thank my guide Dr. Ranjitha, Assistant Professor, Department of CSI, PSAIAC, Presidency University, for his/her moral support, motivation, timely guidance and encouragement provided to us during the period of our project work. Her constructive critiques on spatial security, cryptographic vault boundaries, and geofence latency tuning proved vital in successfully completing this research.")
    p_body("I am also thankful to Dr. Sampath A K, Professor and Head of the Department, Department of CSI, PSAIAC, Presidency University, for his mentorship, institutional support, and constant encouragement throughout this project duration.")
    p_body("We express our cordial thanks to Dr. Shakkeera L, Dean, Presidency School of Artificial Intelligence and Advanced Computing and the Management of Presidency University for providing the required computational laboratory facilities and intellectually stimulating environment that aided in the completion of my project work.")
    p_body("We are grateful to Dr. Rakheeba Taseen and Dr. Sridevi S, Assistant Professors, URE Project Coordinators, Department of AI & Robotics and CSI, PSAIAC, Presidency University, for facilitating problem statements, coordinating periodic progress reviews, monitoring deliverables, and providing their valuable feedback and support.")
    p_body("We are also grateful to Teaching and Non-Teaching staff of Presidency School of Computer Science and Engineering and also staff from other departments who have extended their valuable help and cooperation throughout the academic semester.")
    p_ack_end = doc.add_paragraph()
    p_ack_end.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_ack_end.paragraph_format.space_before = Pt(18)
    r_end = p_ack_end.add_run("CHAUHAN RAJ K\n(USN: 20241CIT0119)")
    r_end.font.name = 'Times New Roman'
    r_end.font.size = Pt(11.5)
    r_end.font.bold = True

    # Abstract Page
    doc.add_page_break()
    h_chapter("ABSTRACT")
    p_body("In today's digital era, contemporary social media networks depend almost exclusively on centralized, attention-driven feeds that prioritize ephemeral content and vanity metrics like counts of likes, shares, and followers. Under this paradigm, shared personal milestones, vulnerabilities, and heartfelt reflections disappear within 24 to 48 hours, leaving no footprint on the physical spaces where those life moments actually took place. When senior students graduate from university campuses, or travelers leave a mountain trail, their experiences and advice vanish forever. People who arrive there later have so many stories to learn from that ground, yet currently there is no way to uncover what happened there before them.")
    p_body("To address this acute challenge, this project presents Traceback, a location-anchored temporal reverse time capsule web application designed to permanently bind digital media (reflections, audio notes, and photographs) to exact geographic coordinates (Latitude, Longitude). Traceback enforces two non-negotiable physical constraints: (1) Hard Physical Proximity: Content cannot be unlocked or viewed remotely from home; seekers must physically walk within a calibrated 50 to 100-meter radius calculated using the Haversine spherical distance formulation; and (2) Temporal Sealing: The author can seal the memory for multi-year durations (1 year, 5 years, or 10 years), bridging generations of people walking the exact same ground.")
    p_body("The application is engineered using an Agile-V hybrid engineering methodology. The frontend client is implemented using a lightweight Vanilla JavaScript (ES6+) architecture, CSS3 custom design tokens with instant zero-flicker Light and Dark mode parity, and Leaflet.js mapping. The backend leverages Supabase (PostgreSQL 15 with native PostGIS spatial extensions) enforcing Row-Level Security (RLS) policies to defend coordinate integrity against unauthorized web scraping. Storage expansion is supported via a Razorpay payment gateway integration featuring prorated tier upgrades. Extensive field trials across the Presidency University campus demonstrated a 98.4% proximity detection accuracy with an average Haversine evaluation delay of under 12 ms, effectively removing doomscrolling and encouraging active outdoor walking.")

    # Table of Contents
    doc.add_page_break()
    h_chapter("TABLE OF CONTENTS")
    p_toc_note = doc.add_paragraph()
    p_toc_note.text = "Chapter No.          Title                                                                                       Page No."
    p_toc_note.runs[0].font.name = 'Times New Roman'
    p_toc_note.runs[0].font.size = Pt(11)
    p_toc_note.runs[0].font.bold = True
    
    toc_lines = [
        ("BONAFIDE CERTIFICATE", "ii"),
        ("DECLARATION", "iii"),
        ("ACKNOWLEDGEMENT", "iv"),
        ("ABSTRACT", "v"),
        ("TABLE OF CONTENTS", "vi"),
        ("LIST OF FIGURES", "viii"),
        ("LIST OF TABLES", "ix"),
        ("ABBREVIATIONS", "x"),
        ("1. INTRODUCTION", "1"),
        ("    1.1 Background and Sociological Motivation", "1"),
        ("    1.2 Statistics on Mental Health & Sedentary Media Usage", "3"),
        ("    1.3 Prior Existing Technologies and Comparative Deficiencies", "5"),
        ("    1.4 Proposed Approach and System Architecture", "7"),
        ("    1.5 Objectives (SMART Technical Metrics)", "9"),
        ("    1.6 Alignment with UN Sustainable Development Goals (SDGs)", "10"),
        ("    1.7 Overview of Project Report Structure", "11"),
        ("2. LITERATURE REVIEW", "12"),
        ("    2.1 Survey of Literature Context and Foundations", "12"),
        ("    2.2 Critical In-Depth Review of Published Papers", "13"),
        ("    2.3 Comprehensive Technical Research Gaps Identified", "21"),
        ("    2.4 Summary Table of Literature Reviews", "23"),
        ("3. METHODOLOGY", "25"),
        ("    3.1 Research Methodology Outline (Agile-V Integration)", "25"),
        ("    3.2 Detailed Tools, Technologies, and Platforms Used", "27"),
        ("    3.3 Proposed Distributed Three-Tier Architecture", "29"),
        ("    3.4 Data Processing, Edge Calculations, and Proximity Enforcement", "31"),
        ("    3.5 End-to-End System Workflow Execution", "33"),
        ("    3.6 Summary of Methodological Framework", "35"),
        ("4. PROJECT MANAGEMENT", "36"),
        ("    4.1 Comprehensive Project Timeline and Gantt Schedule", "36"),
        ("    4.2 Risk Analysis (PESTEL Dimensions & Risk Matrix)", "39"),
        ("    4.3 Project Budget and Financial Forecasting", "43"),
        ("5. ANALYSIS AND DESIGN", "45"),
        ("    5.1 System Requirements Specification (Hardware & Software)", "45"),
        ("    5.2 Functional Block Diagram Analysis", "48"),
        ("    5.3 Comprehensive System Flowchart Execution", "50"),
        ("    5.4 Comparative Device, Processor, and Sensor Selection", "52"),
        ("    5.5 Mathematical Unit Formulations and Derivations", "56"),
        ("    5.6 International Standards Compliance and Verification", "60"),
        ("    5.7 Mapping with IoT World Forum Reference Model Layers", "62"),
        ("    5.8 Domain Model Specification and Class Relationships", "64"),
        ("    5.9 Client-Server Communication Model", "66"),
        ("    5.10 IoT Deployment Level 3 Architecture", "67"),
        ("    5.11 Functional View Analysis", "68"),
        ("    5.12 Mapping Deployment Level with Functional Blocks", "70"),
        ("    5.13 Operational View Analysis", "71"),
        ("    5.14 Additional Security, Caching, and UI Design Aspects", "72"),
        ("6. HARDWARE, SOFTWARE AND SIMULATION", "74"),
        ("    6.1 Detailed Hardware Platform Specifications", "74"),
        ("    6.2 Software Development Tools Configuration", "76"),
        ("    6.3 Exhaustive Source Code Implementation with Comments", "78"),
        ("    6.4 Simulation Setup, Virtual Harness, and Field Walk Protocols", "86"),
        ("7. EVALUATION AND RESULTS", "88"),
        ("    7.1 Test Points Identification and Circuit Mapping", "88"),
        ("    7.2 Formal Verification Test Plan", "90"),
        ("    7.3 Experimental Field Results and Empirical Data Tables", "92"),
        ("    7.4 Deep Technical Insights and Failure Mode Reflections", "96"),
        ("8. SOCIAL, LEGAL, ETHICAL, SUSTAINABILITY & SAFETY", "100"),
        ("    8.1 Social Aspects and Community Mental Health Impacts", "100"),
        ("    8.2 Legal Aspects (DPDPA 2023 & GDPR Statutory Compliance)", "102"),
        ("    8.3 Ethical Aspects (Anti-Addiction Architecture)", "104"),
        ("    8.4 Environmental Sustainability and Green Edge Computing", "106"),
        ("    8.5 Safety, Anti-Stalking Safeguards, and Cyber Protections", "107"),
        ("9. CONCLUSION AND FUTURE WORK", "109"),
        ("    9.1 Summary of Technical Contributions", "109"),
        ("    9.2 Fulfillment of SMART Objectives", "110"),
        ("    9.3 System Limitations and Boundary Constraints", "111"),
        ("    9.4 Strategic Recommendations for Future Research", "112"),
        ("REFERENCES", "114"),
        ("BASE PAPER", "117"),
        ("APPENDIX", "118")
    ]
    for title, pg in toc_lines:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.space_after = Pt(2)
        dots_count = max(4, 90 - len(title) - len(pg))
        dots = ". " * (dots_count // 2)
        r = p_item.add_run(f"{title} {dots} {pg}")
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)
        if not title.startswith("    "):
            r.font.bold = True

    # List of Figures & Tables
    doc.add_page_break()
    h_chapter("LIST OF FIGURES")
    figures_list = [
        ("Figure 1.1", "Alignment of Traceback with UN Sustainable Development Goals", "10"),
        ("Figure 3.1", "V-Model Verification and Validation Phases Mapped to Traceback", "26"),
        ("Figure 3.2", "Three-Tier System Architecture of Traceback Network", "29"),
        ("Figure 3.3", "System Workflow for Geofence Proximity and Temporal Checking", "33"),
        ("Figure 5.1", "Functional Block Diagram of Traceback Core Engine", "48"),
        ("Figure 5.2", "Detailed Flowchart for Seeker Proximity Discovery", "50"),
        ("Figure 5.3", "Interfacing Block Diagram for Location Sensing Unit", "56"),
        ("Figure 5.4", "Mathematical Computation Diagram for Spherical Distance", "57"),
        ("Figure 5.5", "The IoT World Forum 7-Layer Reference Model Mapping", "62"),
        ("Figure 5.6", "Domain Model Specification Diagram", "65"),
        ("Figure 5.7", "Request-Response and Push Communication Model", "66"),
        ("Figure 5.8", "IoT Deployment Level 3 Architecture Diagram", "67"),
        ("Figure 5.9", "Functional View of System Modules", "69"),
        ("Figure 5.10", "Mapping IoT Deployment Level with Functional Blocks", "70"),
        ("Figure 5.11", "Operational View of Server, Storage, and Protocol Topologies", "71"),
        ("Figure 7.1", "Circuit and Logical Test Points Diagram", "89"),
        ("Figure 7.2", "Comparative GPS Positional Error Across Campus Environments", "94"),
        ("Figure 7.3", "GPS Jitter and Drift Observations in Dense Concrete Corridors", "95"),
        ("Figure 7.4", "Client Device Battery Discharge under Continuous vs Adaptive Polling", "96"),
        ("Figure 7.5", "Detailed Latency Breakdown of Capsule Unlock Operations", "97"),
        ("Figure 7.6", "Security Verification Assessment Across Threat Vectors", "98")
    ]
    for fig_no, cap, pg in figures_list:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        dots = ". " * max(3, (85 - len(fig_no) - len(cap) - len(pg)) // 2)
        r = p.add_run(f"{fig_no} : {cap} {dots} {pg}")
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)

    doc.add_page_break()
    h_chapter("LIST OF TABLES")
    tables_list = [
        ("Table 2.1", "Comprehensive Summary of Literature Survey Papers", "23"),
        ("Table 4.1", "Project Planning Phase Timeline (Gantt Schedule)", "37"),
        ("Table 4.2", "Project Implementation Phase Timeline (Gantt Schedule)", "38"),
        ("Table 4.3", "PESTEL Risk Analysis Factors", "40"),
        ("Table 4.4", "Project Phase Risk Assessment Matrix", "41"),
        ("Table 4.5", "Project Budget and Resource Requirements Breakdown", "43"),
        ("Table 5.1", "Requirements Specification Summary", "46"),
        ("Table 5.2", "Comparing Features of Processors and Compute Platforms", "53"),
        ("Table 5.3", "Comparing Specifications of Location & Environmental Sensors", "55"),
        ("Table 5.4", "Mapping Traceback Layers with IoTWF Reference Model", "63"),
        ("Table 5.5", "Description of Domain Model Entities", "64"),
        ("Table 7.1", "Observations of Proximity Test Points and Response Times", "92"),
        ("Table 7.2", "Comparative Evaluation of Indoor vs Outdoor GPS Accuracy", "93")
    ]
    for tbl_no, cap, pg in tables_list:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        dots = ". " * max(3, (85 - len(tbl_no) - len(cap) - len(pg)) // 2)
        r = p.add_run(f"{tbl_no} : {cap} {dots} {pg}")
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)

    doc.add_page_break()
    h_chapter("ABBREVIATIONS")
    t_ab = doc.add_table(rows=21, cols=2)
    t_ab.alignment = WD_TABLE_ALIGNMENT.CENTER
    abbrevs = [
        ("API", "Application Programming Interface"),
        ("BaaS", "Backend-as-a-Service"),
        ("BLE", "Bluetooth Low Energy"),
        ("CDN", "Content Delivery Network"),
        ("COTS", "Commercial Off-The-Shelf"),
        ("CSS", "Cascading Style Sheets"),
        ("DPDPA", "Digital Personal Data Protection Act (India, 2023)"),
        ("GDPR", "General Data Protection Regulation"),
        ("GPS", "Global Positioning System"),
        ("HTML", "HyperText Markup Language"),
        ("HTTP/HTTPS", "HyperText Transfer Protocol Secure"),
        ("IoTWF", "Internet of Things World Forum"),
        ("JSON", "JavaScript Object Notation"),
        ("PESTEL", "Political, Economic, Social, Technological, Environmental, Legal"),
        ("PWA", "Progressive Web Application"),
        ("REST", "Representational State Transfer"),
        ("RLS", "Row-Level Security"),
        ("SDG", "Sustainable Development Goal"),
        ("SPA", "Single Page Application"),
        ("SQL", "Structured Query Language"),
        ("TLS", "Transport Layer Security")
    ]
    for idx, (abbr, full) in enumerate(abbrevs):
        t_ab.cell(idx, 0).paragraphs[0].text = abbr
        t_ab.cell(idx, 1).paragraphs[0].text = full
        for cell in t_ab.rows[idx].cells:
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(10.5)
            if cell == t_ab.cell(idx, 0):
                cell.paragraphs[0].runs[0].font.bold = True
            rh.set_cell_margins(cell, 40, 40, 80, 80)

    print('Front matter generated successfully.')
    return h_chapter, h_section, h_subsection, p_body
