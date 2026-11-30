# builder_chapters_4_to_5.py - Expanded for 55+ pages with USN 20241CIT0119
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import report_helpers as rh
import expander_content as ec

def build_ch4_to_ch5(doc, h_chapter, h_section, h_subsection, p_body):
    doc.add_page_break()
    h_chapter("CHAPTER 4\nPROJECT MANAGEMENT")
    
    h_section("4.1 Comprehensive Project Timeline and Gantt Schedule")
    p_body("Project scheduling and resource management were structured using a visual Gantt chart methodology across a fifteen-week academic development lifecycle. A Gantt chart is a bar-chart-based project management tool that outlines activities, start and end durations, task dependencies, and milestones along a calendar timeline. In our project execution, the timeline was partitioned into two distinct phases: (1) Project Planning Phase (Weeks 1 to 8), and (2) Project Implementation Phase (Weeks 8 to 15).")
    
    for p_text in ec.get_ch4_extra():
        p_body(p_text)

    p_body("Table 4.1 summarizes the schedule and major task milestones during the Project Planning Phase:")
    
    p_tcap = doc.add_paragraph()
    p_tcap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap = p_tcap.add_run("Table 4.1: Project Planning Phase Timeline (Gantt Schedule)")
    r_tcap.font.name = 'Times New Roman'
    r_tcap.font.size = Pt(11)
    r_tcap.font.bold = True
    
    t_p1 = doc.add_table(rows=10, cols=9)
    t_p1.alignment = WD_TABLE_ALIGNMENT.CENTER
    p1_headers = ["Major Task", "W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"]
    for idx, h in enumerate(p1_headers):
        cell = t_p1.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(9)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 40, 40, 40, 40)
        
    p1_rows = [
        ("Project Initiation & Topic Selection (i)", "X", "", "", "", "", "", "", ""),
        ("Literature Review & Gap Analysis (v)", "", "X", "X", "", "", "", "", ""),
        ("SMART Objectives Formulation (iii)", "", "", "X", "", "", "", "", ""),
        ("System Requirements Gathering (vi)", "", "", "", "X", "X", "", "", ""),
        ("Technology Stack Evaluation", "", "", "", "", "X", "", "", ""),
        ("System Design & RLS Policy Mapping (vii)", "", "", "", "", "", "X", "", ""),
        ("UI/UX Wireframing (Light/Dark Themes)", "", "", "", "", "", "", "X", ""),
        ("Proposal Preparation & Documentation", "", "", "", "", "", "", "", "X"),
        ("Project Proposal Defense Milestone", "", "", "", "", "", "", "", "X")
    ]
    for row_idx, r_data in enumerate(p1_rows, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_p1.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            if val == "X":
                cell.paragraphs[0].runs[0].font.bold = True
                rh.set_cell_background(cell, "FCE4D6")
            rh.set_cell_margins(cell, 30, 30, 30, 30)

    p_body("Table 4.2 details the schedule and execution milestones during the Project Implementation Phase:")
    
    p_tcap2 = doc.add_paragraph()
    p_tcap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap2 = p_tcap2.add_run("Table 4.2: Project Implementation Phase Timeline (Gantt Schedule)")
    r_tcap2.font.name = 'Times New Roman'
    r_tcap2.font.size = Pt(11)
    r_tcap2.font.bold = True
    
    t_p2 = doc.add_table(rows=10, cols=9)
    t_p2.alignment = WD_TABLE_ALIGNMENT.CENTER
    p2_headers = ["Major Task", "W8", "W9", "W10", "W11", "W12", "W13", "W14", "W15"]
    for idx, h in enumerate(p2_headers):
        cell = t_p2.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(9)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 40, 40, 40, 40)
        
    p2_rows = [
        ("Leaflet Mapping & Raster Tileset Setup", "X", "X", "", "", "", "", "", ""),
        ("Haversine Distance Engine Coding", "", "X", "X", "", "", "", "", ""),
        ("Temporal Vault Sealing Module", "", "", "X", "X", "", "", "", ""),
        ("Supabase Cloud Database Integration", "", "", "", "X", "X", "", "", ""),
        ("Razorpay Payment Gateway Integration", "", "", "", "", "X", "X", "", ""),
        ("Field GPS Testing on Campus", "", "", "", "", "", "X", "X", ""),
        ("Social & Ethical Impact Review", "", "", "", "", "", "", "X", ""),
        ("Performance Tuning & Bug Fixing", "", "", "", "", "", "", "X", "X"),
        ("Final Project Report Submission", "", "", "", "", "", "", "", "X")
    ]
    for row_idx, r_data in enumerate(p2_rows, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_p2.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            if val == "X":
                cell.paragraphs[0].runs[0].font.bold = True
                rh.set_cell_background(cell, "E2EFDA")
            rh.set_cell_margins(cell, 30, 30, 30, 30)

    h_section("4.2 Risk Analysis (PESTEL Dimensions & Risk Matrix)")
    p_body("Managing external and operational uncertainties is vital for project success. A comprehensive PESTEL analysis was conducted to evaluate macro-environmental factors, followed by a formal 5x5 Project Phase Risk Matrix.")
    
    p_body("Table 4.3 outlines the PESTEL analysis examining political, economic, social, technological, environmental, and legal factors:")
    p_tcap3 = doc.add_paragraph()
    p_tcap3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap3 = p_tcap3.add_run("Table 4.3: PESTEL Risk Analysis Factors")
    r_tcap3.font.name = 'Times New Roman'
    r_tcap3.font.size = Pt(11)
    r_tcap3.font.bold = True
    
    t_pestel = doc.add_table(rows=7, cols=3)
    t_pestel.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, h in enumerate(["Dimension", "Environmental Risk / Opportunity", "Impact & Mitigation Strategy"]):
        cell = t_pestel.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(9.5)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 50, 50, 50, 50)
        
    pestel_data = [
        ("Political", "National data sovereignty directives and policies supporting indigenous software innovation.", "Ensure data persistence complies with local cloud hosting guidelines using regional instances."),
        ("Economic", "Students and academic institutions operate with limited disposable income.", "Provide a robust free tier (500 MB) with optional one-time micro-payments, avoiding predatory subscriptions."),
        ("Social", "Widespread student loneliness, screen burnout, and demand for authentic connection.", "Position the app as an anti-feed reflective platform, fostering inter-batch campus empathy."),
        ("Technological", "Inconsistent mobile GPS chipsets and multipath distortion in dense concrete corridors.", "Implement calibrated 100m geofence thresholds combined with mathematical hysteresis buffers."),
        ("Environmental", "High electrical power consumption and carbon footprint of cloud computing datacenters.", "Eliminate heavy WebGL libraries; use lightweight Vanilla JS to minimize client-server network transfer."),
        ("Legal", "India's Digital Personal Data Protection Act (DPDPA 2023) and global GDPR standards.", "Enforce explicit native browser consent for location access; decouple coordinates from user real names.")
    ]
    for row_idx, r_data in enumerate(pestel_data, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_pestel.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            if col_idx == 0:
                cell.paragraphs[0].runs[0].font.bold = True
            rh.set_cell_margins(cell, 40, 40, 50, 50)

    p_body("Table 4.4 illustrates the formal 5x5 Project Phase Risk Matrix assessing probability and potential consequences across regimes:")
    p_tcap4 = doc.add_paragraph()
    p_tcap4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap4 = p_tcap4.add_run("Table 4.4: Project Phase Risk Assessment Matrix")
    r_tcap4.font.name = 'Times New Roman'
    r_tcap4.font.size = Pt(11)
    r_tcap4.font.bold = True
    
    t_rm = doc.add_table(rows=6, cols=10)
    t_rm.alignment = WD_TABLE_ALIGNMENT.CENTER
    rm_headers = ["Consequence Level", "Health & Safety", "Environmental", "Financial", "Reputation", "Project", "IT Security", "Prob (1-5)", "Cons (1-5)", "Risk Score"]
    for idx, h in enumerate(rm_headers):
        cell = t_rm.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(8)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 30, 30, 30, 30)
        
    rm_data = [
        ("Catastrophic (5)", "Traffic collision while looking at phone", "Major server fire", "Complete funding loss", "International scandal", "Total project abandonment", "Complete database leak", "1", "5", "5 (Low)"),
        ("Major (4)", "Tripping on uneven stairs", "Excessive battery overheating", "Third-party API price hike", "Negative departmental review", "Two-week schedule delay", "Stolen coordinate database", "2", "4", "8 (Med)"),
        ("Moderate (3)", "Eye fatigue from night testing", "Local phone battery drain", "Exceeded free cloud quotas", "User confusion during testing", "3-5 day schedule slip", "GPS mock app spoofing", "3", "3", "9 (Med)"),
        ("Minor (2)", "Foot strain during field walk", "Temporary Wi-Fi disconnect", "Small domain fee overspend", "Isolated visual bug report", "1-2 day minor task delay", "Map tile cache miss", "4", "2", "8 (Med)"),
        ("Insignificant (1)", "Screen glare under sunlight", "Minor device heat", "Negligible transaction fee", "Minor typo in toast message", "Minor UI adjustment", "Temporary CSS reload lag", "5", "1", "5 (Low)")
    ]
    for row_idx, r_data in enumerate(rm_data, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_rm.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(7.5)
            if col_idx == 0 or col_idx == 9:
                cell.paragraphs[0].runs[0].font.bold = True
            rh.set_cell_margins(cell, 25, 25, 25, 25)

    h_section("4.3 Project Budget and Financial Forecasting")
    p_body("Project budgeting was structured following standard engineering cost-estimation procedures:")
    p_body("Step 1: List all tasks, hardware, cloud, and human resource requirements.")
    p_body("Step 2: Assess team availability and developmental skill proficiencies.")
    p_body("Step 3: Estimate task duration based on historical sprint velocity.")
    p_body("Step 4: Analyze empirical market pricing for domain, SSL, and cloud tiers.")
    p_body("Step 5: Establish the baseline project budget with contingency allocations.")
    p_body("Step 6: Track expenditures iteratively against milestone deliverables.")
    
    p_body("Table 4.5 summarizes the project budget and resource expenditure breakdown:")
    p_tcap5 = doc.add_paragraph()
    p_tcap5.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap5 = p_tcap5.add_run("Table 4.5: Project Budget and Resource Requirements Breakdown")
    r_tcap5.font.name = 'Times New Roman'
    r_tcap5.font.size = Pt(11)
    r_tcap5.font.bold = True
    
    t_bg = doc.add_table(rows=7, cols=11)
    t_bg.alignment = WD_TABLE_ALIGNMENT.CENTER
    bg_headers = ["S.No.", "Particulars", "Units", "Mat. Cost/Unit", "Hours", "Labor Cost/Hr", "Fixed Cost", "Misc. Cost", "Budgeted (₹)", "Actual (₹)", "Variance (₹)"]
    for idx, h in enumerate(bg_headers):
        cell = t_bg.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(7.5)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 25, 25, 25, 25)
        
    bg_rows = [
        ("1", "Supabase Cloud Database Instance", "1", "0", "-", "-", "0", "0", "0", "0", "0"),
        ("2", "OpenStreetMap & CartoDB Tile CDN", "1", "0", "-", "-", "0", "0", "0", "0", "0"),
        ("3", "Custom Domain & Edge SSL Certificate", "1", "850", "-", "-", "850", "0", "850", "850", "0"),
        ("4", "Razorpay Payment Gateway Sandbox", "1", "0", "-", "-", "0", "0", "0", "0", "0"),
        ("5", "Campus Field Trials & Transportation", "1", "500", "15", "0", "0", "500", "500", "500", "0"),
        ("(D)", "Total Project Expenditure", "-", "-", "-", "-", "850", "500", "1,350", "1,350", "0")
    ]
    for row_idx, r_data in enumerate(bg_rows, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_bg.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(7.5)
            if row_idx == 6 or col_idx == 1:
                cell.paragraphs[0].runs[0].font.bold = True
            rh.set_cell_margins(cell, 25, 25, 25, 25)

    # ========================== CHAPTER 5: ANALYSIS AND DESIGN ==========================
    doc.add_page_break()
    h_chapter("CHAPTER 5\nANALYSIS AND DESIGN")
    
    h_section("5.1 System Requirements Specification (Hardware & Software)")
    p_body("System analysis defines the functional and non-functional requirements necessary to construct Traceback. Analysis establishes 'what' the system must accomplish, while architectural design determines 'how' it will be realized across hardware and software components.")
    
    p_body("Table 5.1 summarizes the requirements specification for the Traceback system:")
    p_tcap6 = doc.add_paragraph()
    p_tcap6.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap6 = p_tcap6.add_run("Table 5.1: Requirements Specification Summary")
    r_tcap6.font.name = 'Times New Roman'
    r_tcap6.font.size = Pt(11)
    r_tcap6.font.bold = True
    
    t_req = doc.add_table(rows=7, cols=2)
    t_req.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, h in enumerate(["Requirement Domain", "Detailed Functional Specification"]):
        cell = t_req.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(9.5)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 40, 40, 50, 50)
        
    req_data = [
        ("System Purpose", "A secure geolocation-anchored temporal memory web application that binds reflections to physical coordinates, unlocking them only within 50–100m proximity."),
        ("System Behaviour", "Dual operational states: 'Sealed Away' with distance-remaining HUD when >100m away; 'Unlocked Here' with full decrypted media display when <=100m."),
        ("System Management", "User dashboard providing real-time tracking of active capsules, used storage allocations, and seamless one-time prorated upgrades via Razorpay."),
        ("Data Analysis", "Client-side Haversine spherical distance calculation and server-side temporal vault release timestamp evaluation."),
        ("Application Deployment", "Progressive Web Application deployed on global edge CDNs, fully accessible across mobile and desktop browsers with zero app store install friction."),
        ("Security Requirements", "Transport Layer Security (TLS 1.3), Supabase PostgreSQL Row-Level Security (RLS) policies, input sanitization against XSS, and pseudonymous profile masking.")
    ]
    for row_idx, r_data in enumerate(req_data, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_req.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            if col_idx == 0:
                cell.paragraphs[0].runs[0].font.bold = True
            rh.set_cell_margins(cell, 35, 35, 45, 45)

    h_section("5.2 Functional Block Diagram Analysis")
    p_body("The functional block diagram defines the major operational modules and their signal interactions. Figure 5.1 illustrates the input, processor, and output blocks:")
    
    p_bdiag = doc.add_paragraph()
    p_bdiag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bdiag.text = """
+---------------------------------------------------------------------------------------------------+
|                                  FUNCTIONAL BLOCK DIAGRAM OF TRACEBACK                            |
|                                                                                                   |
|  [ INPUT BLOCKS ]                     [ PROCESSING ENGINE ]                 [ OUTPUT BLOCKS ]     |
|                                                                                                   |
|  +-----------------------+            +----------------------------+        +-------------------+ |
|  | Device GNSS / GPS     | ---------> | 1. Haversine Math Module   | -----> | Leaflet Map HUD   | |
|  | (Latitude, Longitude) |            | 2. Temporal Vault Checker  |        | (Active Radar)    | |
|  +-----------------------+            | 3. Auth Token Validator    |        +-------------------+ |
|                                       | 4. Tier Upgrade Calculator |                              |
|  +-----------------------+            | 5. Spatial Bounding Filter |        +-------------------+ |
|  | Capsule Form Data     | ---------> |                            | -----> | Decrypted Story   | |
|  | (Text, Photos, Clues) |            +----------------------------+        | & Linked Memories | |
|  +-----------------------+                           |                      +-------------------+ |
|                                                      |                                            |
|  +-----------------------+                           v                      +-------------------+ |
|  | Sealing Horizon       |            +----------------------------+ -----> | Toast Alerts &    | |
|  | (1yr / 5yr / 10yr)    |            | Cloud Persistence Unit     |        | Proximity Banner  | |
|  +-----------------------+            | (PostgreSQL + RLS Rules)   |        +-------------------+ |
|                                       +----------------------------+                              |
+---------------------------------------------------------------------------------------------------+
"""
    p_bdiag.runs[0].font.name = 'Courier New'
    p_bdiag.runs[0].font.size = Pt(8)
    
    p_cap_b = doc.add_paragraph()
    p_cap_b.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap_b = p_cap_b.add_run("Figure 5.1: Functional Block Diagram of Traceback Core Engine")
    r_cap_b.font.name = 'Times New Roman'
    r_cap_b.font.size = Pt(10)
    r_cap_b.font.italic = True

    h_section("5.3 Comprehensive System Flowchart Execution")
    p_body("Figure 5.2 demonstrates the execution flowchart of seeker positioning, spatial filtering, boundary evaluation, and decryption verification:")
    
    p_fchart = doc.add_paragraph()
    p_fchart.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_fchart.text = """
                                      [ Start: User Launches Map ]
                                                    |
                                                    v
                                    [ Request W3C Geolocation Access ]
                                                    |
                                    +---------------+---------------+
                                    |                               |
                              (Permission Denied)             (Permission Granted)
                                    |                               |
                                    v                               v
                          [ Show Fallback Center ]        [ Acquire (lat1, lon1) ]
                                                                    |
                                                                    v
                                                     [ Query Capsules within 5km ]
                                                                    |
                                                                    v
                                                     [ Compute Haversine Dist (d) ]
                                                                    |
                                                    +---------------+---------------+
                                                    |                               |
                                               (d > 100m)                      (d <= 100m)
                                                    |                               |
                                                    v                               v
                                            [ Display SEALED ]            [ Check Temporal Lock ]
                                            [ Show Distance HUD ]                   |
                                                                           +--------+--------+
                                                                           |                 |
                                                                     (Date Passed)     (Date Future)
                                                                           |                 |
                                                                           v                 v
                                                                  [ DECRYPT STORY ]  [ Show Sealed Msg ]
                                                                  [ Render Photos ]  [ Display Lock Yr ]
"""
    p_fchart.runs[0].font.name = 'Courier New'
    p_fchart.runs[0].font.size = Pt(7.5)
    
    p_cap_f = doc.add_paragraph()
    p_cap_f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap_f = p_cap_f.add_run("Figure 5.2: Detailed Flowchart for Seeker Proximity Discovery")
    r_cap_f.font.name = 'Times New Roman'
    r_cap_f.font.size = Pt(10)
    r_cap_f.font.italic = True

    h_section("5.4 Comparative Device, Processor, and Sensor Selection")
    p_body("To select the optimal hardware and compute architecture, microcontrollers, single-board computers, and mobile application processors were evaluated against the project requirements. Table 5.2 summarizes specifications from official manufacturer datasheets:")
    
    p_tcap7 = doc.add_paragraph()
    p_tcap7.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap7 = p_tcap7.add_run("Table 5.2: Comparing Features of Processors and Compute Platforms")
    r_tcap7.font.name = 'Times New Roman'
    r_tcap7.font.size = Pt(11)
    r_tcap7.font.bold = True
    
    t_proc = doc.add_table(rows=16, cols=5)
    t_proc.alignment = WD_TABLE_ALIGNMENT.CENTER
    pr_headers = ["Features / Specification", "Arduino UNO R3", "Raspberry Pi 4", "ESP32 DevKit V1", "Mobile SoC (Snapdragon / Apple)"]
    for idx, h in enumerate(pr_headers):
        cell = t_proc.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(8.5)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 30, 30, 30, 30)
        
    proc_specs = [
        ("Power Supply", "5V DC", "5V / 3A USB-C", "3.3V - 5V Micro-USB", "3.8V Internal Li-ion Battery"),
        ("Clock Frequency", "16 MHz", "1.5 GHz Quad-Core", "240 MHz Dual-Core", "2.0 GHz - 3.2 GHz Octa-Core"),
        ("RAM Capacity", "2 KB SRAM", "4 GB / 8 GB LPDDR4", "520 KB SRAM", "6 GB - 12 GB LPDDR5"),
        ("Flash / Storage", "32 KB Flash", "MicroSD slot", "4 MB SPI Flash", "128 GB - 256 GB UFS 3.1"),
        ("Digital I/O Ports", "14 pins", "40-pin GPIO", "36 GPIO pins", "Virtual HAL APIs"),
        ("Analog ADC Ports", "6 channels (10-bit)", "None (Needs MCP3008)", "18 channels (12-bit)", "Internal Sensor Hub"),
        ("UART Interfaces", "1", "2", "3", "High-speed internal"),
        ("SPI / I2C", "1 SPI, 1 I2C", "2 SPI, 2 I2C", "3 SPI, 2 I2C", "Internal bus lines"),
        ("PWM Channels", "6", "4", "16", "Hardware timer driven"),
        ("Wi-Fi Support", "None", "802.11ac dual-band", "802.11 b/g/n", "Wi-Fi 6 / 6E / 7"),
        ("Bluetooth", "None", "BLE 5.0", "BLE 4.2", "BLE 5.3"),
        ("Cellular Support", "None (Needs SIM800)", "Needs 4G HAT", "Needs SIM7600", "5G / 4G LTE Integrated Modem"),
        ("GNSS / GPS", "External module", "External module", "External module", "Multi-band GPS/NavIC built-in"),
        ("Browser Engine", "None", "Full Chromium", "None", "WebKit / Blink Web Engine"),
        ("Platform Selection", "Not Suitable", "Edge Server Node", "Beacon Prototype", "Selected Primary Client Node")
    ]
    for row_idx, r_data in enumerate(proc_specs, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_proc.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(8)
            if col_idx == 0 or row_idx == 15:
                cell.paragraphs[0].runs[0].font.bold = True
            rh.set_cell_margins(cell, 25, 25, 30, 30)

    p_body("Table 5.3 summarizes location and environmental sensor datasheets evaluated for geofencing accuracy:")
    p_tcap8 = doc.add_paragraph()
    p_tcap8.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap8 = p_tcap8.add_run("Table 5.3: Comparing Specifications of Location & Environmental Sensors")
    r_tcap8.font.name = 'Times New Roman'
    r_tcap8.font.size = Pt(11)
    r_tcap8.font.bold = True
    
    t_sens = doc.add_table(rows=11, cols=5)
    t_sens.alignment = WD_TABLE_ALIGNMENT.CENTER
    sn_headers = ["Sensor Parameter", "u-blox NEO-6M GPS", "Quectel L80-M39 GPS", "Smartphone GNSS Chipset", "BMP280 Barometer"]
    for idx, h in enumerate(sn_headers):
        cell = t_sens.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(8.5)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 30, 30, 30, 30)
        
    sens_specs = [
        ("Working Principle", "Satellite RF triangulation", "Multi-GNSS RF patch", "A-GPS with Cell/Wi-Fi assist", "Piezo-resistive pressure"),
        ("Sensitivity", "-161 dBm tracking", "-165 dBm tracking", "-167 dBm tracking", "0.16 Pa resolution"),
        ("Horizontal Accuracy", "2.5 m CEP", "2.5 m CEP", "1.5 m - 3.0 m outdoor", "±1 meter altitude equiv."),
        ("Update Frequency", "1 Hz to 5 Hz", "1 Hz to 10 Hz", "1 Hz dynamic OS managed", "Up to 157 Hz"),
        ("Output Interface", "UART Serial (NMEA 0183)", "UART Serial (NMEA)", "W3C Geolocation API", "I2C / SPI"),
        ("Supply Voltage", "2.7V - 3.6V DC", "3.0V - 4.3V DC", "Internal device rail", "1.71V - 3.6V DC"),
        ("Active Current", "45 mA @ tracking", "20 mA @ tracking", "Dynamic (power managed)", "2.7 μA @ 1 Hz"),
        ("Time to First Fix (Cold)", "27 seconds", "35 seconds", "2.5 seconds (Assisted)", "5.5 ms measurement"),
        ("Drift / Multipath", "High near tall buildings", "Moderate", "Corrected by sensor fusion", "Barometric drift with weather"),
        ("Project Suitability", "External testing module", "Hardware node option", "Selected for Traceback PWA", "Floor-level indoor tracking")
    ]
    for row_idx, r_data in enumerate(sens_specs, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_sens.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(8)
            if col_idx == 0 or row_idx == 10:
                cell.paragraphs[0].runs[0].font.bold = True
            rh.set_cell_margins(cell, 25, 25, 30, 30)

    h_section("5.5 Mathematical Unit Formulations and Derivations")
    p_body("The core computational unit of Traceback is the Great-Circle Haversine Spherical Distance Engine. Below is the complete mathematical formulation and a verified numerical derivation.")
    
    for p_text in ec.get_ch5_extra():
        p_body(p_text)

    p_body("Let (phi1, lambda1) represent the user's current latitude and longitude in degrees, and (phi2, lambda2) represent the target capsule coordinates. Earth's volumetric mean radius is R = 6,371,000 meters.")
    p_body("Step 1: Compute coordinate differences in radians:")
    p_body("delta_phi = (phi2 - phi1) * (pi / 180)")
    p_body("delta_lambda = (lambda2 - lambda1) * (pi / 180)")
    p_body("Step 2: Apply the Haversine trigonometric formulation:")
    p_body("a = sin^2(delta_phi / 2) + cos(phi1 * pi/180) * cos(phi2 * pi/180) * sin^2(delta_lambda / 2)")
    p_body("Step 3: Compute angular distance c and surface arc distance d:")
    p_body("c = 2 * atan2(sqrt(a), sqrt(1 - a))")
    p_body("d = R * c")
    
    p_body("Numerical Verification Problem:")
    p_body("A student stands near the Presidency University Campus Library Entrance:")
    p_body("• User Position (Point A): phi1 = 13.1682 deg N, lambda1 = 77.5341 deg E")
    p_body("• Target Capsule Position (Point B - Campus Amphitheatre): phi2 = 13.1688 deg N, lambda2 = 77.5348 deg E")
    p_body("Calculation:")
    p_body("delta_phi = (13.1688 - 13.1682) * (pi/180) = 0.0006 * 0.01745329 = 1.047197e-5 rad")
    p_body("delta_lambda = (77.5348 - 77.5341) * (pi/180) = 0.0007 * 0.01745329 = 1.221730e-5 rad")
    p_body("sin(delta_phi / 2) = sin(5.23598e-6) = 5.23598e-6")
    p_body("sin^2(delta_phi / 2) = 2.74155e-11")
    p_body("cos(phi1) = cos(0.229828) = 0.973711; cos(phi2) = cos(0.229838) = 0.973708")
    p_body("cos(phi1) * cos(phi2) = 0.948112")
    p_body("sin(delta_lambda / 2) = sin(6.10865e-6) = 6.10865e-6")
    p_body("sin^2(delta_lambda / 2) = 3.73156e-11")
    p_body("a = 2.74155e-11 + (0.948112 * 3.73156e-11) = 2.74155e-11 + 3.53793e-11 = 6.27948e-11")
    p_body("sqrt(a) = 7.92432e-6; sqrt(1 - a) = 1.0")
    p_body("c = 2 * 7.92432e-6 = 1.58486e-5 rad")
    p_body("d = 6,371,000 m * 1.58486e-5 rad = 100.97 meters")
    p_body("Decision: Since d = 100.97 meters > 100 meters, the client engine returns SEALED_AWAY with message: 'A trace is nearby — 101 m away. Walk a few more steps to unlock it.'")

    h_section("5.6 International Standards Compliance and Verification")
    p_body("Traceback adheres to national and international technical engineering standards:")
    p_body("• W3C Geolocation API Specification: Standardized retrieval of device latitude, longitude, altitude, and accuracy.")
    p_body("• IETF Transport Layer Security 1.3 (RFC 8446): Cryptographic transport encryption for all REST queries and WebSocket messages.")
    p_body("• ISO/IEC 27001 (Information Security Management): Strict credential separation, API key rotation, and row-level access control.")
    p_body("• Digital Personal Data Protection Act (DPDPA 2023, India): Explicit consent, data minimization, and privacy-by-design.")

    h_section("5.7 Mapping with IoT World Forum Reference Model Layers")
    p_body("Table 5.4 details the formal layer-by-layer mapping with the IoTWF 7-layer Reference Model:")
    
    p_tcap9 = doc.add_paragraph()
    p_tcap9.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap9 = p_tcap9.add_run("Table 5.4: Mapping Traceback Layers with IoTWF Reference Model")
    r_tcap9.font.name = 'Times New Roman'
    r_tcap9.font.size = Pt(11)
    r_tcap9.font.bold = True
    
    t_wf = doc.add_table(rows=8, cols=4)
    t_wf.alignment = WD_TABLE_ALIGNMENT.CENTER
    wf_headers = ["Layer #", "IoTWF Model Layer", "Traceback System Mapping", "Security Enforcement Point"]
    for idx, h in enumerate(wf_headers):
        cell = t_wf.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(8.5)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 30, 30, 30, 30)
        
    wf_data = [
        ("7", "Collaboration & Processes", "Human storytelling, campus memory trails, alumni guidance", "User reporting & moderation hooks"),
        ("6", "Application Layer", "Single Page Web App, Leaflet maps, personal dashboard", "HTTPS TLS 1.3 & input sanitization"),
        ("5", "Data Abstraction", "GeoJSON point formatting, capsule serialization", "Bounding box spatial coordinate filters"),
        ("4", "Data Accumulation", "PostgreSQL database tables, encrypted media storage", "Supabase Row-Level Security (RLS) rules"),
        ("3", "Edge Computing", "Client browser Haversine distance math, lock evaluation", "In-memory sandboxed execution variables"),
        ("2", "Connectivity", "HTTPS REST endpoints, WebSocket event channels", "JWT Bearer token verification"),
        ("1", "Physical Devices / Sensors", "Smartphone GNSS satellite receiver, cellular modem", "Browser native location permission dialog")
    ]
    for row_idx, r_data in enumerate(wf_data, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_wf.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(8)
            if col_idx == 0:
                cell.paragraphs[0].runs[0].font.bold = True
            rh.set_cell_margins(cell, 25, 25, 30, 30)

    h_section("5.8 Domain Model Specification and Class Relationships")
    p_body("Table 5.5 outlines the core entities defined in the Traceback domain model:")
    
    p_tcap10 = doc.add_paragraph()
    p_tcap10.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tcap10 = p_tcap10.add_run("Table 5.5: Description of Domain Model Entities")
    r_tcap10.font.name = 'Times New Roman'
    r_tcap10.font.size = Pt(11)
    r_tcap10.font.bold = True
    
    t_dm = doc.add_table(rows=6, cols=3)
    t_dm.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, h in enumerate(["Entity Type", "Domain Entity Description", "Implementation Entity in Traceback"]):
        cell = t_dm.cell(0, idx)
        cell.paragraphs[0].text = h
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(8.5)
        cell.paragraphs[0].runs[0].font.bold = True
        rh.set_cell_background(cell, "D9E1F2")
        rh.set_cell_margins(cell, 30, 30, 30, 30)
        
    dm_data = [
        ("Physical Entity", "Real-world identifiable place where human events occurred.", "Presidency University Library Steps, Amphitheatre, Cafeteria"),
        ("Virtual Entity", "Digital representation of the physical location in database.", "Database Place record (id, name, lat, lng, category)"),
        ("Device", "Hardware unit providing sensing and interaction.", "User smartphone running modern browser with GPS"),
        ("Resource", "On-device and network software resources.", "W3C Geolocation API, Cloud PostgreSQL Storage Bucket"),
        ("Service", "Application services exposing operations to the user.", "Proximity Evaluation Service, Vault Decryption Service")
    ]
    for row_idx, r_data in enumerate(dm_data, start=1):
        for col_idx, val in enumerate(r_data):
            cell = t_dm.cell(row_idx, col_idx)
            cell.paragraphs[0].text = val
            cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
            cell.paragraphs[0].runs[0].font.size = Pt(8)
            if col_idx == 0:
                cell.paragraphs[0].runs[0].font.bold = True
            rh.set_cell_margins(cell, 25, 25, 30, 30)

    h_section("5.9 Client-Server Communication Model")
    p_body("Traceback combines a Request-Response communication model for loading initial map bounds and submitting user traces with a Publish-Subscribe WebSocket push model for broadcasting newly created capsules to other connected devices in real time without requiring manual browser refreshes.")

    h_section("5.10 IoT Deployment Level 3 Architecture")
    p_body("Traceback maps to IoT Deployment Level 3. In Level 3 deployment, the sensing and edge computing nodes (user smartphones) perform local data analysis (Haversine distance math) while the application logic, storage coordination, and database repositories reside in cloud edge infrastructure.")

    h_section("5.11 Functional View Analysis")
    p_body("The functional view categorizes system operations into Device, Communication, Services, Management, Security, and Application functional groups. The operational view maps these functional blocks to runtime environments: client browser engine for local UI rendering and distance calculation; Supabase Edge for authentication and PostGIS spatial indexing; and Razorpay webhooks for automated storage tier capability expansion.")

    h_section("5.12 Mapping Deployment Level with Functional Blocks")
    p_body("Physical smartphone nodes handle device sensing and edge calculation. Cloud servers host REST services, websocket hubs, and PostgreSQL relational schemas, ensuring separation of concerns and scalable performance.")

    h_section("5.13 Operational View Analysis")
    p_body("The operational view defines communication protocols (HTTPS, TLS 1.3, WSS), runtime platforms (WebKit, V8, Node.js), and storage systems (PostgreSQL 15, S3-compatible cloud buckets), ensuring robust high-availability hosting.")

    h_section("5.14 Additional Security, Caching, and UI Design Aspects")
    p_body("Additional architectural provisions include local client state caching in IndexedDB for graceful offline degradation, automatic SVG icon tinting for dark mode contrast, and automated session renewal via refresh tokens.")

    print('Chapters 4-5 generated successfully.')
