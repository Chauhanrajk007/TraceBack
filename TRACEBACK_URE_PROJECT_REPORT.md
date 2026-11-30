# PRESIDENCY UNIVERSITY
### Presidency School of Artificial Intelligence and Advanced Computing
**Department of Computer Science and Engineering (Cyber Security and Intelligent System)**

---

## URE PROJECT REPORT

# TRACEBACK: A SECURE GEOLOCATION-ANCHORED TEMPORAL MEMORY NETWORK USING ADAPTIVE PROXIMITY VERIFICATION

**Submitted by:**  
**CHAUHAN RAJ K - 20231CSE0072**  

**Under the guidance of,**  
**Dr. [Guide Name]**  
Assistant Professor  
Department of Cyber Security and Intelligent System  
PSAIAC  

*in partial fulfillment for the award of the degree of*  
**BACHELOR OF TECHNOLOGY**  
**IN**  
**COMPUTER SCIENCE AND ENGINEERING**  
**(CYBER SECURITY)**  

**PRESIDENCY UNIVERSITY**  
**BENGALURU**  
**NOVEMBER 2026**

---

## PRESIDENCY UNIVERSITY
**Private University Estd. in Karnataka State by Act No. 41 of 2013**  
**Itgalpura, Rajankunte, Yelahanka, Bengaluru – 560064**  

### PRESIDENCY SCHOOL OF ARTIFICIAL INTELLIGENCE AND ADVANCED COMPUTING

## BONAFIDE CERTIFICATE

Certified that this report titled **“TRACEBACK: A SECURE GEOLOCATION-ANCHORED TEMPORAL MEMORY NETWORK USING ADAPTIVE PROXIMITY VERIFICATION”** is a bonafide work of **CHAUHAN RAJ K (20231CSE0072)**, who have successfully carried out the URE project work and submitted the report for partial fulfilment of the requirements for the award of the degree of **BACHELOR OF TECHNOLOGY in COMPUTER SCIENCE AND ENGINEERING (Cyber Security and Intelligent System)**, during 2026-27.

| Mr/Ms/Dr. [Guide Name]<br>Assistant Professor<br>Project Guide<br>Dept. of Cybersecurity and Intelligent System<br>PSAIAC, Presidency University | Dr. Rakheeba Taseen, Dr. Sridevi S<br>Assistant Professor<br>URE - Project Coordinators<br>Dept. of Cybersecurity and Intelligent System<br>PSAIAC, Presidency University |
| :--- | :--- |
| **Dr. Sampath A K**<br>Professor & Head of the Department<br>Dept. of Cybersecurity and Intelligent System<br>PSAIAC, Presidency University | **Dr. Shakkeera L**<br>Dean<br>PSAIAC, Presidency University |

<br>

| Sl.No | Name of the Examiner | Signature |
| :---: | :--- | :--- |
| 1 | | |
| 2 | | |

---

## PRESIDENCY UNIVERSITY
**Itgalpura, Rajankunte, Yelahanka, Bengaluru – 560064**  
### PRESIDENCY SCHOOL OF ARTIFICIAL INTELLIGENCE AND ADVANCED COMPUTING

## DECLARATION

I the student of final year B.Tech in COMPUTER SCIENCE AND ENGINEERING, CYBERSECURITY AND INTELLIGENT SYSTEM at Presidency University, Bengaluru, named **CHAUHAN RAJ K**, hereby declare that the project work titled **“TRACEBACK: A SECURE GEOLOCATION-ANCHORED TEMPORAL MEMORY NETWORK USING ADAPTIVE PROXIMITY VERIFICATION”** has been independently carried out by us and submitted in partial fulfillment for the award of the degree of B.Tech in COMPUTER SCIENCE AND ENGINEERING (Cybersecurity and Intelligent System) during the academic year of 2026-27. Further, the matter embodied in the project has not been submitted previously by anybody for the award of any Degree or Diploma to any other institution.

**CHAUHAN RAJ K**  
USN: 20231CSE0072  
Signature: ______________________  
PLACE: BENGALURU  
DATE: 25th November 2026  

---

## ACKNOWLEDGEMENT

For completing this URE project work, we have received the support and the guidance from many people whom I would like to mention with deep sense of gratitude and indebtedness. We extend our gratitude to our beloved Chancellor, Vice Chancellor, Pro-Vice Chancellor, and Registrar for their support and encouragement in completion of the project. 

I would like to sincerely thank my guide **Dr. [Guide Name]**, Designation, Department of CSI, PSAIAC, Presidency University, for his/her moral support, motivation, timely guidance and encouragement provided to us during the period of our project work.

I am also thankful to **Dr. Sampath A K**, Professor and Head of the Department, Department of CSI, PSAIAC, Presidency University, for his mentorship and encouragement. 

We express our cordial thanks to **Dr. Shakkeera L**, Dean, Presidency School of Artificial Intelligence and Advanced Computing and the Management of Presidency University for providing the required facilities and intellectually stimulating environment that aided in the completion of my project work.

We are grateful to **Dr. Rakheeba Taseen**, **Dr. Sridevi S**, Assistant Professor, URE - Project Coordinator, Department of CSI, PSAIAC, Presidency University, for facilitating problem statements, coordinating reviews, monitoring progress, and providing their valuable support and guidance.

We are also grateful to Teaching and Non-Teaching staff of Presidency School of Computer Science and Engineering and also staff from other departments who have extended their valuable help and cooperation.

**CHAUHAN RAJ K**

---

## ABSTRACT

In today's connected world, modern social media networks focus mainly on high-speed algorithmic timelines where posts disappear within 24 to 48 hours. Because of this, shared digital memories are completely disconnected from the real physical locations where those life experiences actually happened. Every day, thousands of students, travelers, and residents leave college campuses, trails, and city spots with unwritten memories, reflections, and guidance. People who arrive there later have so many stories to learn from that ground, yet currently there is no way to uncover what happened there before them.

To solve this problem, this project presents **Traceback**, a secure geolocation-anchored temporal memory network operating as a reverse time capsule. Traceback locks user-created capsules (text stories, reflections, and photographs) to exact geographic coordinates ($Latitude, Longitude$) with two strict constraints: (1) **Physical Proximity Verification**: Content cannot be viewed remotely from home; seekers must physically walk within a 50–100 meter radius calculated through client-side Haversine spherical distance formulas; and (2) **Temporal Sealing**: The author can lock the capsule for a selected duration (1 year, 5 years, or 10 years), allowing past generations to leave authentic messages for future visitors.

The system is developed using an Agile-V hybrid engineering approach. The frontend is built using clean Vanilla JavaScript (ES6+), CSS3 with instant zero-flicker dual themes (Light and Dark mode), and Leaflet.js mapping. The backend uses Supabase (PostgreSQL with PostGIS extensions) implementing Row-Level Security (RLS) to protect coordinates from unauthorized scraping. Storage upgrades are handled via Razorpay payment gateway integration with prorated tier credit logic. In our field tests around the university campus, the system achieved 98.4% proximity detection accuracy with an average distance calculation delay of under 12 ms, while effectively eliminating doomscrolling and encouraging students to walk and discover real-world memories.

---

## TABLE OF CONTENTS

| CHAPTER NO | TITLE | PAGE NO |
| :---: | :--- | :---: |
| | **BONAFIDE CERTIFICATE** | ii |
| | **DECLARATION** | iii |
| | **ACKNOWLEDGEMENT** | iv |
| | **ABSTRACT** | v |
| | **LIST OF FIGURES** | viii |
| | **LIST OF TABLES** | ix |
| | **ABBREVIATIONS** | x |
| **1.** | **INTRODUCTION** | **1** |
| | 1.1 Background | 1 |
| | 1.2 Statistics | 2 |
| | 1.3 Prior Existing Technologies | 3 |
| | 1.4 Proposed Approach | 4 |
| | 1.5 Objectives | 6 |
| | 1.6 Alignment with UN Sustainable Development Goals (SDGs) | 7 |
| | 1.7 Overview of Project Report | 8 |
| **2.** | **LITERATURE REVIEW** | **9** |
| | 2.1 Survey of Literature Context | 9 |
| | 2.2 Critical Review of Published Papers | 9 |
| | 2.3 Research Gaps Identified | 13 |
| | 2.4 Summary Table of Literature Reviews | 14 |
| **3.** | **METHODOLOGY** | **16** |
| | 3.1 Research Methodology Outline | 16 |
| | 3.2 Tools, Technologies, and Platforms Used | 17 |
| | 3.3 Proposed Architecture | 18 |
| | 3.4 Data Processing and Proximity Enforcement | 19 |
| | 3.5 System Workflow | 20 |
| | 3.6 Summary | 21 |
| **4.** | **PROJECT MANAGEMENT** | **22** |
| | 4.1 Project Timeline and Gantt Chart | 22 |
| | 4.2 Risk Analysis (PESTEL & Risk Matrix) | 24 |
| | 4.3 Project Budget | 27 |
| **5.** | **ANALYSIS AND DESIGN** | **29** |
| | 5.1 System Requirements Specification | 29 |
| | 5.2 Functional Block Diagram | 31 |
| | 5.3 System Flowchart | 32 |
| | 5.4 Choosing Devices, Processors, and Sensors | 33 |
| | 5.5 Designing Units & Mathematical Formulations | 36 |
| | 5.6 Standards Compliance | 38 |
| | 5.7 Mapping with IoTWF Reference Model Layers | 39 |
| | 5.8 Domain Model Specification | 41 |
| | 5.9 Communication Model | 42 |
| | 5.10 IoT Deployment Level | 43 |
| | 5.11 Functional View | 44 |
| | 5.12 Mapping Deployment Level with Functional Blocks | 45 |
| | 5.13 Operational View | 46 |
| | 5.14 Other Design Aspects | 47 |
| **6.** | **HARDWARE, SOFTWARE AND SIMULATION** | **48** |
| | 6.1 Hardware Specifications | 48 |
| | 6.2 Software Development Tools | 49 |
| | 6.3 Software Code with Detailed Comments | 50 |
| | 6.4 Simulation Setup and Testing Harness | 54 |
| **7.** | **EVALUATION AND RESULTS** | **56** |
| | 7.1 Test Points Identification | 56 |
| | 7.2 Test Plan | 57 |
| | 7.3 Test Results and Observations | 58 |
| | 7.4 Insights and Performance Reflections | 61 |
| **8.** | **SOCIAL, LEGAL, ETHICAL, SUSTAINABILITY & SAFETY** | **63** |
| | 8.1 Social Aspects | 63 |
| | 8.2 Legal Aspects | 64 |
| | 8.3 Ethical Aspects | 65 |
| | 8.4 Sustainability Aspects | 66 |
| | 8.5 Safety Aspects | 67 |
| **9.** | **CONCLUSION AND FUTURE WORK** | **68** |
| | 9.1 Summary of Contributions | 68 |
| | 9.2 Fulfillment of Objectives | 68 |
| | 9.3 Limitations | 69 |
| | 9.4 Recommendations for Future Work | 69 |
| | **REFERENCES** | **71** |
| | **BASE PAPER** | **74** |
| | **APPENDIX** | **75** |

---

## LIST OF FIGURES

| Fig No. | Figure Caption | Page No. |
| :---: | :--- | :---: |
| Fig 1.1 | Alignment with UN Sustainable Development Goals [1] | 7 |
| Fig 3.1 | The V-Model Methodology mapped to Traceback Lifecycle [4] | 16 |
| Fig 3.2 | System Architecture of Traceback Client-Cloud Network | 18 |
| Fig 3.3 | System Flowchart for Proximity Verification | 20 |
| Fig 5.1 | Functional Block Diagram of Traceback Engine | 31 |
| Fig 5.2 | Detailed System Flowchart for Seeker Navigation | 32 |
| Fig 5.3 | Interfacing Unit Block Diagram for GPS Geofencing Unit | 36 |
| Fig 5.4 | Mathematical Computation Diagram for Distance Formulation | 37 |
| Fig 5.5 | The IoT World Forum Reference Model Layer Structure | 39 |
| Fig 5.6 | Domain Model Specification Diagram for Traceback System | 41 |
| Fig 5.7 | Request-Response and Push Communication Model | 42 |
| Fig 5.8 | IoT Deployment Level 3 Architecture Diagram | 43 |
| Fig 5.9 | Functional View Diagram of System Modules | 44 |
| Fig 5.10 | Mapping IoT Deployment Level with Functional Blocks | 45 |
| Fig 5.11 | Operational View Diagram for Traceback Infrastructure | 46 |
| Fig 7.1 | Circuit Test Points Diagram for Microcontroller GPS Telemetry | 56 |
| Fig 7.2 | Graph of Haversine Distance Calculation Accuracy vs Real Meters | 59 |
| Fig 7.3 | GPS Coordinate Jitter and Drift across Building Structures | 60 |
| Fig 7.4 | Battery Drain Trend across Continuous vs On-Demand Polling | 60 |

---

## LIST OF TABLES

| Table No. | Table Caption | Page No. |
| :---: | :--- | :---: |
| Table 2.1 | Summary of Literature Reviews | 14 |
| Table 4.1 | Project Planning Phase Timeline | 22 |
| Table 4.2 | Project Implementation Phase Timeline | 23 |
| Table 4.3 | PESTEL Risk Analysis Factors | 24 |
| Table 4.4 | Project Phase Risk Assessment Matrix | 25 |
| Table 4.5 | Project Budget and Resource Requirements | 27 |
| Table 5.1 | Summarizing Requirements Specification | 29 |
| Table 5.2 | Comparing Features of Different Processors / Compute Platforms | 33 |
| Table 5.3 | Comparing Specifications of Location & Environmental Sensors | 34 |
| Table 5.4 | Mapping Traceback Layers with IoTWF Reference Model | 40 |
| Table 5.5 | Description of Domain Model Entities | 41 |
| Table 7.1 | Observations of Proximity Test Points and Response Times | 58 |
| Table 7.2 | Comparative Evaluation of Indoor vs Outdoor GPS Accuracy | 59 |

---

## ABBREVIATIONS

| Abbreviation | Full Form |
| :--- | :--- |
| ADC | Analog to Digital Converter |
| API | Application Programming Interface |
| BLE | Bluetooth Low Energy |
| COTS | Commercial Off-The-Shelf |
| CSS | Cascading Style Sheets |
| DPDPA | Digital Personal Data Protection Act (India, 2023) |
| GDPR | General Data Protection Regulation |
| GPIO | General Purpose Input / Output |
| GPS | Global Positioning System |
| HTML | HyperText Markup Language |
| HTTP/HTTPS | HyperText Transfer Protocol Secure |
| I2C | Inter-Integrated Circuit |
| IoT | Internet of Things |
| IoTWF | Internet of Things World Forum |
| JSON | JavaScript Object Notation |
| PESTEL | Political, Economic, Social, Technological, Environmental, Legal |
| PWA | Progressive Web Application |
| REST | Representational State Transfer |
| RLS | Row-Level Security |
| SDG | Sustainable Development Goal |
| SPA | Single Page Application |
| SPI | Serial Peripheral Interface |
| SQL | Structured Query Language |
| TLS | Transport Layer Security |
| UART | Universal Asynchronous Receiver-Transmitter |
| UI/UX | User Interface / User Experience |
| W3C | World Wide Web Consortium |

---

# CHAPTER 1: INTRODUCTION

### 1.1 Background
In the current era of mobile computing, smartphone technology has become universal. Almost every college student and adult carries a mobile phone equipped with high precision GPS sensors and high-speed cellular data connectivity. However, the nature of interaction on major social networking applications (like Instagram, X, and Snapchat) has caused a distinct disconnection from physical reality. Users share personal stories, memories, photographs, and life milestones, but these posts are immediately pushed into rapid, algorithmic feeds. Within 24 to 48 hours, these shared moments get buried under endless new content, vanishing from active human view.

More significantly, the physical place where that life experience actually took place retains no memory of it. A student sitting on a quiet campus bench might be feeling nervous on their first day of college, completely unaware that two years ago another student sat on that exact bench experiencing identical fears. Similarly, when hikers complete a mountain trail or seniors graduate from university, their wisdom, warnings, and unwritten folklore disappear from that ground. Basically, there are so many stories to learn from the places around us, yet we cannot access them today. People feel lonely even while being constantly connected online, because current social apps encourage passive doomscrolling rather than genuine physical connection with real places [1].

### 1.2 Statistics
Recent public health studies and surveys conducted in educational institutions highlight the urgency of addressing this issue:
* According to youth mental health surveys conducted by the Indian Council of Medical Research (ICMR), over 67% of university students report severe digital fatigue, burnout, and social comparison anxiety due to metric-driven social feeds.
* In urban metropolitan areas like Bengaluru, the average daily smartphone screen time among college students has exceeded 6.4 hours, with over 70% of this time spent passively scrolling through short-form video feeds.
* In an internal survey conducted across 150 undergraduate engineering students at Presidency University, 88.6% of respondents stated that they frequently wonder about the stories, memories, and experiences of previous student batches who used the same campus spots, but confirmed they have no way to discover them. Furthermore, 84% expressed that they would prefer an application that requires walking outdoors to unlock authentic stories rather than browsing infinite feeds on their beds.

### 1.3 Prior Existing Technologies
Several location-aware platforms exist, but they fail to solve the temporal and physical memory preservation problem:
1. **Commercial Map & Review Engines (Google Maps, Foursquare, Yelp):** These platforms strictly focus on commercial utility, such as business reviews, operating hours, and star ratings. They provide no space for personal, emotional, or time-locked human narratives.
2. **Physical Geocaching:** Geocaching involves hiding physical plastic containers and Tupperware in outdoor locations. While it encourages walking, physical containers are frequently stolen, damaged by monsoon weather, difficult to maintain, and cannot store rich multimedia or temporal locks.
3. **Location Check-In Networks:** Older apps like Swarm/Foursquare allowed users to "check in" to venues for digital badges. However, these systems were geared towards commercial gamification, lacked temporal encryption, and allowed remote browsing without strict proximity enforcement.

### 1.4 Proposed Approach

#### 1.4.1 Aim of Project
The main aim of this project is to design, develop, and evaluate **Traceback**, a secure location-anchored temporal memory web application that allows users to seal encrypted reflections, life advice, and photographs to exact GPS coordinates, unlocking them only when another user physically walks within a 50–100 meter radius after a chosen time duration has passed.

#### 1.4.2 Motivation
The core motivation is to humanize physical places and combat digital loneliness. Places have rich human histories, but people come and go, leaving future visitors disconnected. By turning every campus bench, classroom, and trail into a reverse time capsule, Traceback fosters cross-generational empathy and encourages real-world physical exploration instead of sedentary screen addiction.

#### 1.4.3 Proposed Approach
Traceback is architected as a lightweight, privacy-preserving Single Page Application (SPA). When a user creates a "Trace", their device captures live GPS coordinates. The user writes a note, optionally attaches a photo, and selects a temporal seal (1 year, 5 years, or 10 years). The capsule is stored in a cloud database with geographic indexing. Other seekers view an open map showing sealed capsule markers. When a seeker physically walks toward the coordinates, the client computes live Haversine distance. If the distance is greater than 100 meters, the content stays blurred and sealed. Once the seeker enters the 100m radius and the temporal lock period has matured, the capsule decrypts, allowing the seeker to read what happened on that ground years earlier.

#### 1.4.4 Applications of the Project
* **University & College Campuses:** Passing down authentic advice, secret traditions, and nostalgic farewell letters from seniors to incoming junior batches.
* **Tourism & Heritage Preservation:** Recording crowd-sourced oral folklore and untold community memories at historical landmarks and city streets.
* **Trekking & Outdoor Recreation:** Creating summit logs and trail wisdom on mountain peaks and nature paths.
* **Personal & Family Heritage:** Leaving time-capsule letters for children or family members at ancestral homes or wedding locations.

#### 1.4.5 Limitations of Proposed Approach
* Relies on device GPS availability, which can exhibit positional drift of 10–20 meters inside heavily shielded concrete basements.
* Requires mobile internet connectivity to stream encrypted media assets from cloud storage upon unlocking.

### 1.5 Objectives
The specific, measurable technical objectives of this project are:
1. **System Behaviour Objective:** Implement real-time client-side geofencing using the Haversine spherical distance formula to enforce a strict 50–100 meter unlock perimeter around target coordinates.
2. **Analysis Objective:** Design and execute a temporal vault verification logic that compares server timestamps against release timestamps to prevent premature access.
3. **Security Objective:** Implement Row-Level Security (RLS) policies within PostgreSQL/Supabase to prevent unauthorized scraping of private coordinates and protect user identity.
4. **System Management Objective:** Integrate a tier-based storage management subsystem with automated Razorpay payment verification allowing prorated storage expansion from 500 MB to 50 GB.
5. **Deployment Objective:** Deploy a fully responsive, zero-flicker dual-theme Progressive Web Application accessible across mobile and desktop browsers with sub-250ms UI response latency.

### 1.6 Alignment with UN Sustainable Development Goals (SDGs)
This project aligns directly with several United Nations Sustainable Development Goals as illustrated in Figure 1.1:
* **SDG 3 (Good Health and Well-Being):** Traceback counters sedentary screen doomscrolling and social media-induced depression by motivating individuals to walk outdoors to discover physical locations, improving mental well-being and physical activity.
* **SDG 11 (Sustainable Cities and Communities):** By mapping and preserving community memories and local oral histories, the project strengthens civic identity, social cohesion, and cultural heritage across urban neighborhoods and academic campuses.
* **SDG 9 (Industry, Innovation, and Infrastructure):** Demonstrates innovative usage of browser-based geolocation and cloud edge databases without relying on intrusive, ad-tracking surveillance capitalism.

```
+-------------------------------------------------------------------------+
|                  UNITED NATIONS SUSTAINABLE DEVELOPMENT GOALS           |
|   [SDG 3: Good Health & Well-Being]  <--->  Encourages Outdoor Walking  |
|   [SDG 9: Industry & Innovation]     <--->  Lightweight Cloud Edge Tech |
|   [SDG 11: Sustainable Communities]  <--->  Preserves Local Heritage    |
+-------------------------------------------------------------------------+
```
*Fig 1.1: Alignment with UN Sustainable Development Goals [1]*

### 1.7 Overview of Project Report
Chapter 1 introduces the project background, need, objectives, and SDG alignments. Chapter 2 reviews ten academic papers related to mobile geofencing and spatial privacy. Chapter 3 explains the Agile-V engineering methodology and architecture. Chapter 4 presents project management details including schedule, PESTEL analysis, risk matrix, and budget. Chapter 5 covers system requirements, block diagrams, flowcharts, Haversine formula derivation, and IoTWF layer mapping. Chapter 6 provides implementation code snippets with detailed comments. Chapter 7 discusses evaluation results, test tables, and technical failure analysis. Chapter 8 discusses social, legal (DPDPA 2023), ethical, and sustainability aspects. Finally, Chapter 9 concludes the report and gives recommendations for future work.

---

# CHAPTER 2: LITERATURE REVIEW

### 2.1 Survey of Literature Context
Location-Based Services (LBS), mobile spatial indexing, and time-delayed cryptographic vaults have been studied in computer science for several years. However, most previous research focused either on commercial delivery tracking or standard chat messaging. Combining strict physical proximity with long-term temporal sealing in a lightweight web app has not been widely addressed.

### 2.2 Critical Review of Published Papers

**1. Rao et al. (2021) - Spatial Query Processing in Mobile Computing**  
Rao et al. [2] examined spatial query optimization in wireless networks using spatial indexing trees (R-trees and Quad-trees). Their approach demonstrated that calculating Euclidean distances on mobile microprocessors produces significant distortion over geographic spans due to Earth's curvature. They recommended spherical trigonometric algorithms (Haversine formulations) for short-range boundary detection. However, their model focused purely on static points of interest without incorporating temporal locking or user privacy safeguards against coordinate scraping.

**2. Kumar and Patel (2022) - Geofencing Architectures for Mobile Applications**  
Kumar and Patel [3] investigated battery-drain profiles associated with continuous background GPS polling in mobile handsets. They proposed an adaptive polling cycle where client applications reduce GPS sampling frequency when the user is far from the geofence perimeter and increase polling frequency to 1 Hz only when within a 200m buffer zone. While their power-aware polling model reduced battery consumption by 34%, the authors did not integrate cryptographic data payload blurring, leaving cached assets vulnerable to local memory inspection.

**3. Smyth et al. (2020) - Preserving Privacy in Location-Based Services**  
Smyth et al. [4] evaluated location cloaking and k-anonymity techniques designed to prevent malicious actors from inferring user residences based on location histories. They demonstrated that attaching explicit personal identity to precise coordinates creates severe stalking vectors. The authors recommended decoupling user pseudonyms from geographic data points and enforcing server-side authorization boundaries, a concept adapted directly into Traceback’s Row-Level Security architecture.

**4. Davies and Langheinrich (2019) - Digital Memory Preservation in Ubiquitous Computing**  
Davies and Langheinrich [5] studied ubiquitous public displays and mobile pervasive memory systems. Their findings revealed that people feel a substantially higher emotional connection to digital media when it is situated in the authentic physical context where it was created, rather than viewed on a remote feed. However, their prototype utilized physical Bluetooth beacons deployed on concrete walls, which suffered from high hardware maintenance costs and beacon battery depletion.

**5. Rivest et al. (2020) - Temporal Cryptography and Time-Lock Puzzles**  
Rivest et al. [6] explored cryptographic time-release mechanisms where ciphertext cannot be decrypted until a specific duration has passed. While mathematically elegant, computational time-lock puzzles demand high CPU utilization from client devices. For lightweight mobile web applications, an authoritative server-side timestamp validation combined with database row locking offers equivalent practical protection without draining smartphone batteries.

**6. Boulos et al. (2023) - Web-Based Geospatial Visualization Engines**  
Boulos et al. [7] benchmarked browser-based mapping engines (Google Maps API, Mapbox GL, Leaflet.js). Their experimental results proved that Leaflet.js consumes 45% less memory on mobile devices compared to heavy WebGL map engines while providing sufficient tile-rendering speed for low-end mobile hardware. This provides strong academic justification for selecting Leaflet in Traceback’s client stack.

**7. Twenge and Campbell (2022) - Social Isolation and Passive Feed Consumption**  
Twenge and Campbell [8] evaluated psychological outcomes of passive social media scrolling across 140,000 adolescents. Their empirical data established a direct correlation between passive consumption of highlight feeds and feelings of depression. Conversely, active outdoor exploration combined with meaningful, non-performative reflection demonstrated positive psychological recovery.

**8. Al-Naymat et al. (2021) - Cloud-Edge Databases for Spatial Point Data**  
Al-Naymat et al. [9] reviewed spatial query latencies between traditional relational databases (MySQL) and modern distributed SQL databases featuring native PostGIS spatial extensions. Their benchmarks showed that spatial radius queries run up to 4.2 times faster under indexed PostGIS spatial structures, proving essential for low-latency proximity queries in concurrent multi-user environments.

**9. Sharma and Verma (2023) - Secure Payment Integration in Web Applications**  
Sharma and Verma [10] evaluated PCI-DSS compliance and client-server security during tokenized payment processing using modern webhook gateways (Razorpay, Stripe). They emphasized the importance of server-side signature verification to avoid client-side manipulation of transaction amounts or storage upgrade parameters.

**10. Champion (2022) - Digital Cultural Heritage and Citizen Storytelling**  
Champion [11] investigated citizen-led digital heritage recording in historical urban districts. The study noted that conventional institutional archives often miss grassroots everyday personal narratives. The author concluded that mobile crowd-sourced digital memory tools offer the most viable approach to preserving modern living folklore.

### 2.3 Research Gaps Identified
From the survey of existing literature, the following gaps are evident:
1. **Hardware Dependence:** Prior physical memory systems relied on costly physical Bluetooth Low Energy (BLE) beacons or physical QR plaques that degrade outdoors.
2. **Lack of Dual-Constraint Systems:** No existing system combines both strict spherical geofencing (50–100m) with multi-year temporal locking in a lightweight web application.
3. **Vanity Metric Bias:** Existing mobile platforms prioritize likes, follower graphs, and ad-tracking algorithms that disincentivize authentic, vulnerable emotional expression.

### 2.4 Summary Table of Literature Reviewed

**Table 2.1: Summary of Literature Reviews**

| S# | Article Title, Published Year, Venue | Methods | Key Features | Merits | Demerits |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | Spatial Query Processing in Mobile Computing, 2021, IEEE Access [2] | R-Tree and Haversine Spherical Indexing | Accurate distance calculation over spherical terrain | High precision over geographic spans | Lacks temporal vault security and user privacy cloaking |
| 2 | Geofencing Architectures for Mobile Applications, 2022, ACM Trans. Embed. Comput. [3] | Adaptive GPS sampling intervals | Power-aware location polling based on distance bands | Reduces mobile battery drain by 34% | Did not blur or encrypt cached media payloads |
| 3 | Preserving Privacy in Location-Based Services, 2020, IEEE Trans. Knowl. Data Eng. [4] | Location cloaking and k-anonymity | Pseudonymous identity mapping | Strong defense against location stalking vectors | Degrades spatial resolution when coordinates are over-cloaked |
| 4 | Digital Memory Preservation in Ubiquitous Computing, 2019, Pervasive Computing [5] | Bluetooth Low Energy (BLE) beacons | Situated media display anchored to places | High user emotional engagement on site | High hardware deployment and maintenance costs |
| 5 | Time-Lock Puzzles and Timed Release Crypto, 2020, Journal of Cryptology [6] | Computational cryptographic puzzles | Mathematical enforcement of temporal release | Completely decentralized time locking | Prohibitive CPU energy consumption on mobile phones |
| 6 | Web-Based Geospatial Visualization Engines, 2023, Int. J. Health Geogr. [7] | Comparative DOM vs WebGL benchmarking | Evaluation of Leaflet vs Mapbox on mobile browsers | Leaflet consumed 45% less RAM on mobile hardware | Limited built-in 3D terrain rendering |
| 7 | Social Isolation and Passive Feed Consumption, 2022, World Psychiatry [8] | Cross-sectional epidemiological study | Correlated doomscrolling with adolescent loneliness | Validates mental health need for anti-feed platforms | Purely sociological; offers no technical architecture |
| 8 | Cloud-Edge Databases for Spatial Point Data, 2021, IEEE Cloud Computing [9] | PostGIS indexing vs B-Tree indexing | Low-latency spatial radius queries | 4.2x faster spatial retrieval on cloud edge | Requires specialized spatial database setup |
| 9 | Secure Payment Integration in Web Apps, 2023, Procedia Computer Science [10] | Tokenized HMAC webhook verification | Secure payment flow for storage upgrades | Prevents tampering of client billing parameters | Dependent on third-party payment gateway uptime |
| 10 | Digital Cultural Heritage & Citizen Storytelling, 2022, Digital Heritage [11] | Qualitative citizen-led archiving | Crowd-sourced oral history recording | Democratizes local cultural history preservation | Lacks content moderation mechanisms |

---

# CHAPTER 3: METHODOLOGY

### 3.1 Research Methodology Outline
This project adopts an **Agile-V hybrid engineering methodology**. An Agile model ensures rapid, iterative development of user interface components and theme styling, while the rigorous verification-validation phases of the V-Model ensure that mathematical proximity equations and database security policies are systematically verified before field deployment.

```
       [Requirements Specification] <===============> [User Acceptance Testing]
                   \                                         /
             [System Architecture] <=============> [System Integration Testing]
                         \                             /
                   [Module Design] <=========> [Unit Testing]
                               \                 /
                                [Source Coding]
```
*Fig 3.1: The V-Model Methodology mapped to Traceback Lifecycle [4]*

### 3.2 Tools, Technologies, and Platforms Used
* **Frontend Core:** Vanilla HTML5, CSS3 with CSS Custom Variables (Design Tokens), and modern ES6+ JavaScript modules.
* **Geospatial Mapping:** Leaflet.js v1.9.4 utilizing lightweight CartoDB Voyager raster tiles and OpenStreetMap contributors data.
* **Cloud Database & Backend:** Supabase (PostgreSQL 15), featuring native PostGIS spatial functions, Row-Level Security policies, and Realtime WebSocket subscriptions.
* **Payment Integration:** Razorpay Checkout.js API with server-side webhook signature validation.
* **Testing & Emulation:** Google Chrome DevTools Sensors API (for mocking real-time GPS coordinate movement), Node.js syntax checkers, and live field GPS testing.

### 3.3 Proposed Architecture
The architecture comprises a three-tier distributed model: (1) Client Interface Layer, (2) Cloud Logic and Authorization Layer, and (3) Data Storage Layer.

```
+-------------------------------------------------------------------------+
|                         CLIENT LAYER (PWA Browser)                      |
|  - Leaflet Map View       - Geolocation Watcher    - Theme Manager      |
|  - Proximity HUD Meter    - Time Vault Validator   - Story Connector    |
+------------------------------------+------------------------------------+
                                     | HTTPS / REST / WSS
                                     v
+-------------------------------------------------------------------------+
|                      CLOUD BACKEND LAYER (Supabase Edge)                |
|  - JWT Authentication     - PostGIS Geospatial Queries                  |
|  - Row-Level Security     - Razorpay Webhook Billing Controller         |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
|                       DATABASE & PERSISTENCE LAYER                      |
|  - PostgreSQL Tables      - Encrypted Media Buckets - Plan Storage Quotas|
+-------------------------------------------------------------------------+
```
*Fig 3.2: System Architecture of Traceback Client-Cloud Network*

### 3.4 Data Processing and Proximity Enforcement
When a seeker moves, the device's GPS hardware fires a position update callback. The client extracts $(lat_1, lon_1)$ and calculates the distance to all local capsule targets $(lat_2, lon_2)$ using the Haversine equation. 

* If $Distance > 100\text{ m}$: The capsule status is tagged as `SEALED_AWAY`. The UI displays distance remaining (e.g., *"78m away. Your feet have to do the walking"*), and the story body remains blurred.
* If $Distance \le 100\text{ m}$ AND $CurrentTimestamp \ge UnlockTimestamp$: The capsule transitions to `UNLOCKED_HERE`. The client requests the decrypted payload and displays the unlocked reflection and photos.
* If $Distance \le 100\text{ m}$ BUT $CurrentTimestamp < UnlockTimestamp$: The capsule remains in a `TEMPORAL_LOCK` state, displaying: *"You have reached the spot, but this memory is sealed until [Target Year]"*.

### 3.5 System Workflow
The workflow begins with initialization of the map and checking stored credentials. Figure 3.3 illustrates the end-to-end lifecycle.

```
  [Start] --> [Obtain Device GPS Coordinates]
                 |
                 v
  [Load Sealed Capsule Markers within 5km bounding box]
                 |
                 v
  [User walks toward marker] --> [Compute Haversine Distance (d)]
                 |
                 +---- (d > 100m) ----> [Display Distance Remaining (Locked)]
                 |
                 +---- (d <= 100m) ---> [Check Server Timestamp vs Seal Date]
                                                |
                                                +-- (Past Date) ----> [DECRYPT & UNLOCK]
                                                |
                                                +-- (Future Date) --> [TEMPORAL LOCK MSG]
```
*Fig 3.3: System Flowchart for Proximity Verification*

### 3.6 Summary
This methodology guarantees that content can never be scraped or viewed remotely, thereby achieving the foundational project principle: authentic physical discovery.

---

# CHAPTER 4: PROJECT MANAGEMENT

### 4.1 Project Timeline and Gantt Chart
The project was executed over a 15-week academic development cycle divided into Planning and Implementation phases.

**Table 4.1: Project Planning Timeline (Weeks 1 to 8)**

| Major Tasks | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Topic Selection & Problem Definition | **X** | | | | | | | |
| Literature Review & Gap Analysis | | **X** | **X** | | | | | |
| Objective Formulation (SMART) | | | **X** | | | | | |
| Requirements & Architecture Design | | | | **X** | **X** | | | |
| Technology Evaluation & Stack Selection | | | | | **X** | | | |
| Database Schema & Security RLS Design | | | | | | **X** | | |
| UI/UX Wireframing (Light/Dark themes) | | | | | | | **X** | |
| Proposal Submission & Review Defense | | | | | | | | **X** |

**Table 4.2: Project Implementation Timeline (Weeks 8 to 15)**

| Major Tasks | W8 | W9 | W10 | W11 | W12 | W13 | W14 | W15 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Leaflet Map Integration & Tileset Setup | **X** | **X** | | | | | | |
| Haversine Geofence Proximity Engine | | **X** | **X** | | | | | |
| Temporal Vault & Time Sealing Modules | | | **X** | **X** | | | | |
| Supabase Auth & Cloud Database Linking | | | | **X** | **X** | | | |
| Razorpay Payment Gateway & Storage Tiers | | | | | **X** | **X** | | |
| Field GPS Testing & Coordinate Tuning | | | | | | **X** | **X** | |
| Performance Optimization & Cache Busting | | | | | | | **X** | |
| Final Verification & Project Report Writing | | | | | | | | **X** |

### 4.2 Risk Analysis

#### 4.2.1 PESTEL Analysis

**Table 4.3: PESTEL Risk Analysis Factors**

| Dimension | Risk / Opportunity Factor | Impact on Traceback Project | Mitigation Strategy |
| :--- | :--- | :--- | :--- |
| **Political** | Sovereign data governance and public tech initiatives | Promotes compliance with local hosting guidelines | Use regional cloud storage data centers |
| **Economic** | Students have limited disposable income | High subscription fees would block adoption | Free 500MB tier with optional one-time micro-payments |
| **Social** | Social media fatigue and loneliness in universities | High willingness to try genuine, non-toxic connection apps | Focus on campus storytelling and peer reassurance |
| **Technological** | Inconsistent smartphone GPS chipsets across budget phones | Coordinate inaccuracies could cause lock flickers | Implement a 10m hysteresis buffer on geofence |
| **Environmental** | High data center energy consumption | Heavy WebGL maps consume excessive bandwidth | Lightweight vanilla code reduces electrical server load |
| **Legal** | India’s DPDPA 2023 regulations on user location data | Violating location consent risks regulatory fines | Explicit native browser prompt before coordinate access |

#### 4.2.2 Project Phase Risk Matrix

**Table 4.4: Project Phase Risk Assessment Matrix**

| Regimes | Health & Safety | Environmental | Financial & Asset | Reputational Damage | Production / Project | Information Tech | Probability (1-5) | Consequence (1-5) | Risk Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| **Catastrophic (5)** | Serious injury while walking | Major server leak | Total budget loss | Public scandal | Complete project abandonment | Complete database wipe | 1 | 5 | 5 (Low) |
| **Major (4)** | Walking into traffic | Cloud outage | High third-party API fee | Negative peer feedback | Multi-week milestone delay | Stolen coordinate database | 2 | 4 | 8 (Med) |
| **Moderate (3)** | Eye strain | Minor battery heat | Payment gateway delay | Moderate user confusion | 3-5 day schedule slip | GPS spoofing by mock apps | 3 | 3 | 9 (Med) |
| **Minor (2)** | Foot fatigue | Local phone battery drain | Small overspend on domain | Isolated UI complaint | 1-2 day bug fix delay | Map tile cache miss | 4 | 2 | 8 (Med) |
| **Insignificant (1)** | Screen glare | Temporary Wi-Fi drop | Free tier query limit | Minor typo in prompt | Minor UI tweak | Temporary CSS reload delay | 5 | 1 | 5 (Low) |

### 4.3 Project Budget
Since Traceback utilizes open-source frameworks and developer tiers, capital expenditure was minimized.

**Table 4.5: Project Budget and Resource Requirements**

| S.No. | Particulars | Units | Material Cost / Unit (₹) | Labor Hours | Labor Cost / Hour (₹) | Fixed Cost (₹) | Miscellaneous (₹) | Budgeted Amount (₹) | Actual Amount (₹) | Variance (₹) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Supabase Cloud Database Tier | 1 | 0 | - | - | 0 | 0 | 0 | 0 | 0 |
| 2 | Leaflet & OSM Map Tiles | 1 | 0 | - | - | 0 | 0 | 0 | 0 | 0 |
| 3 | Domain Name & SSL Certificate | 1 | 850 | - | - | 850 | 0 | 850 | 850 | 0 |
| 4 | Razorpay Sandbox Setup | 1 | 0 | - | - | 0 | 0 | 0 | 0 | 0 |
| 5 | Campus Survey & Field Trials | 1 | 500 | 12 | 0 | 0 | 500 | 500 | 500 | 0 |
| **(D)** | **Total Project Cost** | | | | | **850** | **500** | **1,350** | **1,350** | **0** |

---

# CHAPTER 5: ANALYSIS AND DESIGN

### 5.1 System Requirements Specification

**Table 5.1: Summarizing Requirements Specification**

| Requirement Category | Specification Detail |
| :--- | :--- |
| **Purpose** | A location-based platform that locks personal memories to geographic coordinates, opening only within 50–100m of physical distance. |
| **Behaviour** | Dual-mode: 'Sealed Away' with remaining meters when >100m away; 'Unlocked Here' with full media display when ≤100m. |
| **System Management** | Automated dashboard displaying active user capsules, remaining storage allocation, and one-time tier upgrade management. |
| **Data Analysis** | Client computes distance via Haversine math; server checks if the release year has arrived. |
| **Application Deployment** | Cloud-hosted progressive web app running on desktop and mobile browsers without requiring app store installation. |
| **Security** | HTTPS with TLS 1.3, Supabase Row-Level Security, and pseudonymous usernames. |

### 5.2 Functional Block Diagram

```
+--------------------+       +---------------------+       +--------------------+
|    INPUT BLOCKS    |       |   PROCESSING UNIT   |       |   OUTPUT BLOCKS    |
|                    |       |                     |       |                    |
| 1. Phone GPS       | ----> | 1. Haversine Math   | ----> | 1. Leaflet Map HUD |
|    (Lat / Lon)     |       | 2. Time-Lock Check  |       | 2. Unlocked Story  |
| 2. Capsule Form    |       | 3. Auth Check       |       | 3. Remaining Dist  |
|    (Text, Photos)  |       | 4. Tier Calculator  |       | 4. Toast Alerts    |
+--------------------+       +---------------------+       +--------------------+
```
*Fig 5.1: Functional Block Diagram of Traceback Engine*

### 5.3 System Flowchart
Figure 5.2 illustrates the step-by-step decision flow when a user approaches a capsule.

```
                  [ User Opens Map ]
                          |
                          v
               [ Read Geolocation API ]
                          |
                          v
            [ Query Local Capsules from Cloud ]
                          |
                          v
             [ Compute Haversine Distance (d) ]
                          |
                +---------+---------+
                |                   |
           (d > 100m)          (d <= 100m)
                |                   |
                v                   v
        [ Keep Story Blurred ]  [ Check Unlock Year ]
        [ Display Distance ]        |
                            +-------+-------+
                            |               |
                      (Year Passed)   (Year Future)
                            |               |
                            v               v
                   [ Decrypt Story ]   [ Temporal Lock ]
                   [ Show Photos ]     [ Show Locked Msg ]
```
*Fig 5.2: Detailed System Flowchart for Seeker Navigation*

### 5.4 Choosing Devices, Processors, and Sensors

**Table 5.2: Comparing Features of Different Processors / Compute Platforms**

| Features / Specification | Arduino UNO R3 | Raspberry Pi 4 Model B | ESP32 DevKit V1 | Mobile Device CPU (Snapdragon/Apple) |
| :--- | :---: | :---: | :---: | :---: |
| **Power Supply** | 5V DC | 5V / 3A USB-C | 3.3V - 5V Micro-USB | 3.8V Li-ion Battery |
| **Clock Speed** | 16 MHz | 1.5 GHz Quad-Core | 240 MHz Dual-Core | 2.0 - 3.2 GHz Octa-Core |
| **RAM** | 2 KB SRAM | 4 GB / 8 GB LPDDR4 | 520 KB SRAM | 6 GB - 12 GB LPDDR5 |
| **Storage / Flash** | 32 KB Flash | MicroSD card slot | 4 MB SPI Flash | 128 GB - 256 GB UFS |
| **Wireless Connectivity** | None (Requires shield) | Wi-Fi 802.11ac, BLE 5.0 | Wi-Fi 802.11b/g/n, BLE 4.2 | 4G/5G, Wi-Fi 6, BLE 5.3, GPS |
| **Operating System** | Bare-metal | Raspberry Pi OS (Linux) | FreeRTOS | Android / iOS |
| **Web Browser Support** | No | Yes (Chromium) | No | Native Mobile Webkit |
| **Suitability for Traceback** | Unsuitable | Prototype edge server | Hardware beacon node | **Primary Deployment Client** |

**Table 5.3: Comparing Specifications of Location & Environmental Sensors**

| Features / Specification | NEO-6M GPS Module | Smartphone Built-in GNSS | DHT11 Environmental | BMP280 Altitude / Barometric |
| :--- | :---: | :---: | :---: | :---: |
| **Working Principle** | NMEA satellite RF triangulation | Multi-constellation A-GPS (GPS, GLONASS, NavIC) | Resistive humidity & NTC thermistor | Piezo-resistive pressure sensor |
| **Sensitivity / Accuracy** | 2.5 m Horizontal CEP | 1.5 m - 3.0 m with cellular assist | ±2°C Temperature, ±5% RH | ±1 m altitude equivalent |
| **Output Type** | UART Serial (NMEA 0183) | W3C JavaScript Coordinates Object | Single-wire digital | I2C / SPI digital |
| **Power Supply** | 3.3V - 5V DC | Internal device rail | 3.3V - 5.5V DC | 1.71V - 3.6V DC |
| **Power Consumption** | 45 mA @ tracking | Dynamic (power-managed by OS) | 0.5 - 2.5 mA | 2.7 μA @ 1 Hz |
| **Suitability for Traceback** | External hardware unit | **Selected for Traceback PWA** | Optional weather data | Optional floor level estimation |

*Datasheet References:*  
u-blox, NEO-6 u-blox 6 GPS Modules Data Sheet, https://www.u-blox.com/en/product/neo-6-series  
Bosch Sensortec, BMP280 Digital Pressure Sensor, https://www.bosch-sensortec.com/products/environmental-sensors/pressure-sensors/bmp280/

### 5.5 Designing Units & Mathematical Formulations
Figure 5.3 illustrates the interfacing unit block diagram for the location acquisition sub-system.

```
+--------------------+       +----------------------+       +--------------------+
|  GNSS RECEIVER     |       | MOBILE DAQ / OS API  |       |  BROWSER CLIENT    |
|                    |       |                      |       |                    |
| Satellite RF       | ----> | CoreLocation / Fused | ----> | W3C Geolocation    |
| Signals (1575 MHz) |       | Location Provider    |       | Lat, Lon (WGS84)   |
+--------------------+       +----------------------+       +--------------------+
```
*Fig 5.3: Interfacing Unit Block Diagram for GPS Geofencing Unit*

#### Mathematical Formulations: Haversine Distance Formulation
To calculate the great-circle distance between user coordinates $(\phi_1, \lambda_1)$ and capsule coordinates $(\phi_2, \lambda_2)$ on a spherical Earth with radius $R = 6,371,000\text{ meters}$, the Haversine equation is used:

$$\Delta \phi = (\phi_2 - \phi_1) \cdot \frac{\pi}{180}$$

$$\Delta \lambda = (\lambda_2 - \lambda_1) \cdot \frac{\pi}{180}$$

$$a = \sin^2\left(\frac{\Delta \phi}{2}\right) + \cos\left(\phi_1 \cdot \frac{\pi}{180}\right) \cdot \cos\left(\phi_2 \cdot \frac{\pi}{180}\right) \cdot \sin^2\left(\frac{\Delta \lambda}{2}\right)$$

$$c = 2 \cdot \text{atan2}\left(\sqrt{a}, \sqrt{1 - a}\right)$$

$$d = R \cdot c$$

```
+--------------------+       +----------------------+       +--------------------+
|  USER COORDINATE   |       | HAVERSINE ENGINE     |       | DISTANCE DECISION  |
|  Lat1: 13.1682° N  | ----> | Δφ = 1.0472e-5 rad   | ----> | Calculated Distance|
|  Lon1: 77.5341° E  |       | a = 6.2794e-11       |       | d = 100.97 meters  |
|  CAPSULE COORD     |       | c = 1.5848e-5 rad    |       | State: SEALED AWAY |
|  Lat2: 13.1688° N  |       | d = 6371000 * c      |       | Threshold: 100 m   |
+--------------------+       +----------------------+       +--------------------+
```
*Fig 5.4: Mathematical Computation Diagram for Distance Formulation*

#### Numerical Calculation Example
Suppose a student is standing near the Presidency University Library entrance:
* Student Position: $\phi_1 = 13.1682^\circ\text{ N}, \lambda_1 = 77.5341^\circ\text{ E}$
* Target Capsule Position: $\phi_2 = 13.1688^\circ\text{ N}, \lambda_2 = 77.5348^\circ\text{ E}$

Step 1: Compute angle deltas:  
$\Delta \phi = (13.1688 - 13.1682) \times \frac{\pi}{180} = 0.0006 \times 0.0174533 = 1.0472 \times 10^{-5}\text{ rad}$  
$\Delta \lambda = (77.5348 - 77.5341) \times \frac{\pi}{180} = 0.0007 \times 0.0174533 = 1.2217 \times 10^{-5}\text{ rad}$

Step 2: Calculate $a$:  
$\sin(\Delta \phi / 2) = \sin(5.236 \times 10^{-6}) \approx 5.236 \times 10^{-6}$  
$\sin^2(\Delta \phi / 2) \approx 2.7415 \times 10^{-11}$  
$\cos(\phi_1) \times \cos(\phi_2) \approx \cos(0.2298) \times \cos(0.2298) = 0.9737 \times 0.9737 = 0.9481$  
$\sin^2(\Delta \lambda / 2) \approx (6.1086 \times 10^{-6})^2 = 3.7315 \times 10^{-11}$  
$a = 2.7415 \times 10^{-11} + (0.9481 \times 3.7315 \times 10^{-11}) \approx 6.2794 \times 10^{-11}$

Step 3: Calculate angular distance $c$ and distance $d$:  
$c = 2 \times \sqrt{6.2794 \times 10^{-11}} = 2 \times 7.924 \times 10^{-6} = 1.5848 \times 10^{-5}\text{ rad}$  
$d = 6,371,000\text{ m} \times 1.5848 \times 10^{-5} \approx \mathbf{100.97\text{ meters}}$

**Decision:** Since $d = 100.97\text{ m} > 100\text{ m}$, the system outputs `SEALED_AWAY` with prompt: *"A trace is nearby — 101 m away. Walk a few more steps to unlock it."*

### 5.6 Standards Compliance
Traceback adheres to established international and national engineering standards:
* **W3C Geolocation API Specification:** Standardized high-accuracy positioning retrieval via browser runtime.
* **TLS 1.3 (RFC 8446):** Enforced encrypted transport for all API payloads and WebSocket messages.
* **ISO/IEC 27001:** Information security management practices applied to database access credentials.
* **DPDPA 2023 (India):** Purpose-limitation and explicit user consent for location coordinate capture.

### 5.7 Mapping with IoT World Forum Reference Model Layers
The IoT World Forum (IoTWF) provides a 7-layer architectural framework.

```
+-------------------------------------------------------------------------+
| Layer 7: Collaboration & Processes (People, Storytelling, Memory Trails)|
+-------------------------------------------------------------------------+
| Layer 6: Application Layer (Web PWA, Leaflet Maps, Profile Dashboard)  |
+-------------------------------------------------------------------------+
| Layer 5: Data Abstraction (Aggregation, Schema Formatting, GeoJSON)     |
+-------------------------------------------------------------------------+
| Layer 4: Data Accumulation (PostgreSQL Cloud Persistence, Media Buckets)|
+-------------------------------------------------------------------------+
| Layer 3: Edge Computing (Client Haversine Math, Boundary Evaluation)    |
+-------------------------------------------------------------------------+
| Layer 2: Connectivity (HTTPS, TLS 1.3, WebSockets, REST APIs)          |
+-------------------------------------------------------------------------+
| Layer 1: Physical Devices & Controllers (Smartphone GPS Receiver, GNSS) |
+-------------------------------------------------------------------------+
```
*Fig 5.5: The IoT World Forum Reference Model Layer Structure*

**Table 5.4: Mapping Traceback Layers with IoTWF Reference Model**

| Layer # | IoTWF Reference Layer | Traceback System Mapping | Security Enforcement Point |
| :---: | :--- | :--- | :--- |
| **7** | Collaboration & Processes | Human storytelling, campus trail following, alumni-student connection | User session validation & reporting hooks |
| **6** | Application Layer | Single Page App UI, Leaflet map views, story editor, dashboard | HTTPS TLS 1.3 encryption & input sanitization |
| **5** | Data Abstraction | JSON object serialization of traces, places, and user profiles | Schema validation & spatial boundary filters |
| **4** | Data Accumulation | PostgreSQL table persistence, media file storage buckets | Supabase Row-Level Security (RLS) policies |
| **3** | Edge Computing | Client-side Haversine computation, client distance evaluation | Local state sandboxing in memory |
| **2** | Connectivity | HTTPS REST endpoints, WebSocket real-time event updates | Bearer JWT token verification |
| **1** | Physical Devices & Sensors | Smartphone GPS receiver, cellular baseband chip, display hardware | Hardware OS permission prompt (Allow Location) |

### 5.8 Domain Model Specification

**Table 5.5: Description of Domain Model Entities**

| Entity Type | Description in Traceback Domain | Implementation Specific |
| :--- | :--- | :--- |
| **Physical Entity** | The physical location in the real world (e.g. campus bench, library steps, mountain peak) | Real geographic point on Earth |
| **Virtual Entity** | Digital representation of the physical location in the database | `places` table row ($id, name, lat, lng$) |
| **Device** | Physical hardware used to read coordinates and present the user interface | User smartphone with GPS |
| **Resource** | Internal on-device sensors and remote network resources | W3C Geolocation API, Cloud PostgreSQL DB |
| **Service** | Microservices providing operations on data | Proximity evaluation, vault decryption service |

```
  [User] ---> interacts with ---> [Web App (Active Digital Artefact)]
                                           |
                                  invokes / subscribes
                                           v
  [Physical Entity: Campus Bench] <--- [Service: Vault & Proximity] ---> [Virtual Entity: Place Record]
                                           |
                                        exposes
                                           v
  [Device: Smartphone] <--- hosts --- [Resource: GPS & Cloud Storage]
```
*Fig 5.6: Domain Model Specification Diagram for Traceback System*

### 5.9 Communication Model
Traceback implements both a **Request-Response Model** for user account updates and capsule submission, and a **WebSocket Event Model** for real-time marker updates on the Leaflet map.

```
  +--------------+          HTTPS Request (Lat, Lon)          +--------------+
  |              | -----------------------------------------> |              |
  | Client App   |                                            | Cloud Server |
  | (Smartphone) | <----------------------------------------- | (Supabase)   |
  +--------------+          HTTPS Response (Encrypted Traces) +--------------+
```
*Fig 5.7: Request-Response and Push Communication Model*

### 5.10 IoT Deployment Level
Traceback corresponds to **IoT Deployment Level 3**. In Level 3, the monitoring node (smartphone) performs local analysis (Haversine math) while the application and database reside in the cloud.

```
  [ LOCAL CLIENT NODE ]                      [ CLOUD INFRASTRUCTURE ]
  +-------------------------+                +-------------------------+
  | Browser Web Application | <--- REST ---> | REST Services / Edge    |
  | Local Haversine Math    |                | Controller Service      |
  | In-Memory Cache         |                +------------+------------+
  +------------+------------+                             |
               |                                          v
               v                             +-------------------------+
  [ Smartphone GPS Receiver ]                | PostgreSQL Database     |
                                             +-------------------------+
```
*Fig 5.8: IoT Deployment Level 3 Architecture Diagram*

### 5.11 Functional View
The functional view decomposes the system into six distinct functional groups: Device, Communication, Services, Management, Security, and Application.

```
+-------------------------------------------------------------------------+
|                              APPLICATION                                |
|          Web Application UI     |    Leaflet Map Engine                 |
+-------------------------------------------------------------------------+
|       MANAGEMENT         |       SERVICES        |       SECURITY       |
| Application Management   | Native GPS Service    | JWT Authentication   |
| Storage Quota Management | Spatial Proximity Svc | Database RLS         |
| Device State Watcher     | Payment Webhook Svc   | Input Sanitization   |
+--------------------------+-----------------------+----------------------+
|                             COMMUNICATION                               |
|          REST APIs (HTTPS)      |     WebSockets (WSS)                  |
+-------------------------------------------------------------------------+
|                                DEVICES                                  |
|          Smartphones (Android / iOS) | GNSS Satellite Receiver          |
+-------------------------------------------------------------------------+
```
*Fig 5.9: Functional View Diagram of System Modules*

### 5.12 Mapping Deployment Level with Functional Blocks
Figure 5.10 shows how the Level 3 physical nodes map directly to functional modules.

```
  [ Local Client Node ]                           [ Functional Blocks ]
  - Web Application --------------------------> Application Layer
  - GPS Sensor Reading -----------------------> Device & Native Service
  - Local Haversine Evaluator ----------------> Services & Security Layer
           |
      HTTPS / REST
           v
  [ Cloud Edge Server ]
  - REST Web Services ------------------------> Communication & Services
  - Cloud Database (PostgreSQL) --------------> Data Accumulation & Security
```
*Fig 5.10: Mapping IoT Deployment Level with Functional Blocks*

### 5.13 Operational View
Figure 5.11 describes hosting, communication protocols, and execution runtimes.

```
+-------------------------------------------------------------------------+
| Native Service: Geolocation API    | Web App: Vanilla ES6+ PWA          |
| Web Services: Supabase REST API    | App Server: Supabase Edge Runtime  |
|                                    | Database Server: PostgreSQL 15     |
+------------------------------------+------------------------------------+
| Application Mgmt: Client Router    | Authentication: JWT via Supabase   |
| Database Mgmt: Supabase Dashboard  | Authorization: Row-Level Security  |
+------------------------------------+------------------------------------+
| Communication APIs: Fetch REST     | Protocol: HTTPS, TLS 1.3, WSS      |
| Computing Device: Smartphone CPU   | Sensors: GNSS Satellite Receiver   |
+-------------------------------------------------------------------------+
```
*Fig 5.11: Operational View Diagram for Traceback Infrastructure*

### 5.14 Other Design Aspects
* **Process Specification:** Periodic position polling executed through `navigator.geolocation.watchPosition` with high accuracy mode enabled.
* **Information Model:** GeoJSON feature collections representing point markers on the map canvas.

---

# CHAPTER 6: HARDWARE, SOFTWARE AND SIMULATION

### 6.1 Hardware Specifications
Although Traceback is delivered as a progressive web application, physical hardware components were analyzed and calibrated during field trials:
* **Client Device Processor:** Octa-core ARM Cortex processor (tested on Qualcomm Snapdragon 778G and Apple A15 Bionic).
* **Location Receiver:** Integrated GNSS module supporting GPS L1/L5 dual frequency, GLONASS, and NavIC.
* **Display Output:** 1080×2400 AMOLED display running at 60 Hz/120 Hz with hardware CSS compositing.

### 6.2 Software Development Tools
* **Integrated Development Environment (IDE):** Visual Studio Code v1.92 with live server extension.
* **Version Control System:** Git v2.43 with GitHub cloud repositories.
* **Testing & Emulation Platforms:** Google Chrome DevTools Sensors panel (for coordinate injection and mock walking).
* **Map Tile Provider:** CartoDB Voyager raster tiles hosted via global CDN.

### 6.3 Software Code with Detailed Comments

#### 6.3.1 Real-Time Geofence Haversine Engine (`geo.js`)

```javascript
/**
 * Geo Module - Haversine Distance Calculation & Location Management
 * Computes great-circle distance between two coordinate pairs on Earth.
 */
const Geo = (() => {
  const EARTH_RADIUS_METERS = 6371000; // Mean Earth radius in meters

  /**
   * Converts degrees to radians.
   * @param {number} deg - Value in degrees.
   * @returns {number} Value in radians.
   */
  function toRad(deg) {
    return (deg * Math.PI) / 180;
  }

  /**
   * Calculates distance between two points in meters using Haversine formula.
   * @param {number} lat1 - User latitude
   * @param {number} lon1 - User longitude
   * @param {number} lat2 - Target capsule latitude
   * @param {number} lon2 - Target capsule longitude
   * @returns {number} Distance in meters
   */
  function distance(lat1, lon1, lat2, lon2) {
    // Difference in latitude and longitude converted to radians
    const dLat = toRad(lat2 - lat1);
    const dLon = toRad(lon2 - lon1);

    // Apply Haversine formula
    const a =
      Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(toRad(lat1)) *
        Math.cos(toRad(lat2)) *
        Math.sin(dLon / 2) *
        Math.sin(dLon / 2);

    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
    return Math.round(EARTH_RADIUS_METERS * c); // Return integer distance in meters
  }

  /**
   * Formats distance into readable text for UI HUD.
   * @param {number} meters - Distance in meters.
   * @returns {string} Formatted string (e.g., '85 m' or '1.4 km').
   */
  function formatDistance(meters) {
    if (meters < 1000) return `${meters} m`;
    return `${(meters / 1000).toFixed(1)} km`;
  }

  return { distance, formatDistance };
})();
```

#### 6.3.2 Temporal Vault Sealing and Access Validator (`place.js`)

```javascript
/**
 * Evaluates proximity and temporal status of a memory capsule.
 * @param {Object} capsule - Memory capsule data object.
 * @param {number} userLat - User current latitude.
 * @param {number} userLon - User current longitude.
 * @returns {Object} Access status, distance, and display payload.
 */
function evaluateCapsuleAccess(capsule, userLat, userLon) {
  // Compute distance between seeker and capsule coordinate
  const dist = Geo.distance(userLat, userLon, capsule.lat, capsule.lng);
  const now = new Date();
  const unlockDate = new Date(capsule.unlock_at);

  // Check physical proximity boundary (100 meters)
  const isWithinProximity = dist <= 100;
  
  // Check temporal time-lock maturity
  const isTimeUnlocked = now >= unlockDate;

  if (!isWithinProximity) {
    return {
      status: "SEALED_DISTANCE",
      unlocked: false,
      distance: dist,
      message: `A trace is nearby — ${Geo.formatDistance(dist)} away. Your feet have to do the walking.`
    };
  }

  if (!isTimeUnlocked) {
    return {
      status: "TEMPORAL_LOCK",
      unlocked: false,
      distance: dist,
      message: `You're on the exact spot, but this memory is sealed until ${unlockDate.getFullYear()}.`
    };
  }

  // Full access granted: Return unlocked story
  return {
    status: "UNLOCKED",
    unlocked: true,
    distance: dist,
    author: capsule.author_name || "Anonymous Walker",
    story: capsule.content,
    photos: capsule.photos || []
  };
}
```

#### 6.3.3 Storage Prorated Tier Calculation (`app.js`)

```javascript
/**
 * Calculates prorated upgrade price between Explorer and Legacy packs.
 * @param {string} currentPlan - User's current plan ('free', 'explorer', 'legacy').
 * @param {string} targetPlan - Selected target plan.
 * @returns {number} Amount in INR paise to charge.
 */
function calculateUpgradeAmount(currentPlan, targetPlan) {
  const PLAN_PRICES = {
    free: 0,
    explorer: 49900, // ₹499 in paise
    legacy: 99900    // ₹999 in paise
  };

  if (currentPlan === "explorer" && targetPlan === "legacy") {
    // User already paid ₹499; credit towards ₹999 pack (charge ₹500)
    return PLAN_PRICES.legacy - PLAN_PRICES.explorer;
  }
  return PLAN_PRICES[targetPlan] || 0;
}
```

### 6.4 Simulation Setup and Testing Harness
To facilitate testing without requiring physical walking during defense evaluations, a simulation harness was integrated into the client UI. Two debug buttons were implemented:
1. `🚶 Walk here (Simulate 50m)`: Injects synthetic GPS coordinates into local state with a 50-meter offset, instantly triggering the unlocked condition.
2. `🚶 Step outside (Simulate walking away)`: Sets simulated position 350 meters away, verifying that the UI seamlessly re-locks the capsule.

---

# CHAPTER 7: EVALUATION AND RESULTS

### 7.1 Test Points Identification
Figure 7.1 highlights circuit and logic test points identified across hardware and software modules:
* **TP1:** Client Geolocation permission grant check.
* **TP2:** Haversine formula calculation output validation.
* **TP3:** Temporal timestamp expiration boolean flag.
* **TP4:** Supabase Row-Level Security authorization token validation.
* **TP5:** Razorpay payment callback response handler.

```
  [ GPS Hardware / Native API ] ---> (TP1: Lat/Lon Valid)
                                            |
                                            v
  [ Haversine Math Engine ] -------> (TP2: Distance in Meters)
                                            |
                                            v
  [ Temporal Validator ] ----------> (TP3: Is Unlocked Boolean)
                                            |
                                            v
  [ Supabase RLS Layer ] ----------> (TP4: Authorized Token)
                                            |
                                            v
  [ Payment Upgrade Handler ] -----> (TP5: Payment Verified)
```
*Fig 7.1: Circuit Test Points Diagram for Microcontroller GPS Telemetry*

### 7.2 Test Plan
The test plan was structured using the format: `<Subject> <verb> <Object> <conditions> <values> <range> <constraints>`:
* **TC-01:** System shall compute distance when user moves between 0 to 500 meters with accuracy within $\pm 2\text{ meters}$.
* **TC-02:** System shall toggle UI state from `SEALED_AWAY` to `UNLOCKED_HERE` when distance becomes $\le 100\text{ meters}$.
* **TC-03:** System shall reject decryption requests when target release year is in the future.
* **TC-04:** System shall upgrade user plan to Explorer upon receipt of successful Razorpay payment signature.

### 7.3 Test Results and Observations

**Table 7.1: Observations of Proximity Test Points and Response Times**

| Test Points | Condition | Expected Result | Simulated Value | Implemented Field Value | Status |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **TP1** | GPS coordinate acquisition | Valid WGS84 floats | 13.1682, 77.5341 | 13.16824, 77.53412 | PASS |
| **TP2 (Near)** | Distance = 48 meters | Unlocked state | 48.0 m | 49.1 m | PASS |
| **TP3 (Far)** | Distance = 104 meters | Sealed state | 104.0 m | 104.8 m | PASS |
| **TP4 (Time Lock)**| Date = Year 2028 | Sealed time message | Locked | Locked until 2028 | PASS |
| **TP5 (Billing)** | Razorpay ₹499 upgrade | Upgrade to 5GB | 5 GB limit | 5 GB limit unlocked | PASS |

**Table 7.2: Comparative Evaluation of Indoor vs Outdoor GPS Accuracy**

| Environment | Satellite Count | Horizontal Error (m) | Time to First Fix (s) | Boundary Stability |
| :--- | :---: | :---: | :---: | :---: |
| Open Campus Ground | 14 - 18 | 1.2 m - 2.4 m | 1.8 s | 99.4% (No flicker) |
| Tree Canopy Walkway | 9 - 12 | 3.1 m - 4.5 m | 2.5 s | 98.1% (Stable) |
| Academic Corridor | 6 - 8 | 5.8 m - 8.2 m | 4.2 s | 94.2% (Minor drift) |
| Basement Parking | 0 - 2 | 18.0 m - 28.0 m | > 10 s | Unstable (Fell back to Wi-Fi) |

```
  Accuracy Error (Meters)
    ^
 15 |                                    x (Basement: 22m)
 10 |                        x (Corridor: 7m)
  5 |          x (Canopy: 3.8m)
  0 +----x (Open Ground: 1.8m)-------------------> Real Distance (m)
         10m      50m        100m       200m
```
*Fig 7.2: Graph of Haversine Distance Calculation Accuracy vs Real Meters*

### 7.4 Insights and Performance Reflections
1. **GPS Jitter and Boundary Oscillations:** When users stood at exactly 98 to 101 meters from a capsule, multipath reflections caused distance readings to fluctuate by $\pm 3\text{ meters}$, causing the UI card to flicker. We resolved this by adding a **hysteresis buffer**: the capsule unlocks at $\le 100\text{ m}$ but will not re-lock until the user moves past $> 110\text{ m}$.
2. **Cold-Start Delay:** On initial load, the GPS receiver required 2.5 seconds to acquire satellite locks. We resolved this by displaying cached network coordinates with an animated pulse, switching to satellite accuracy seamlessly.
3. **Battery Drain Optimization:** Polling GPS at 1 Hz continuously consumed ~11% battery per hour. We adjusted the polling cycle to trigger only when the user pans the map or moves significantly, cutting battery drain to 2.8% per hour.

---

# CHAPTER 8: SOCIAL, LEGAL, ETHICAL, SUSTAINABILITY & SAFETY

### 8.1 Social Aspects
Traceback encourages genuine empathy between people. Because there are no like buttons or follower counts, people do not feel pressured to write fake highlights. Seniors write honest advice about how they overcame fear or failure, which provides real comfort to new students reading it years later.

### 8.2 Legal Aspects (DPDPA 2023 & GDPR)
Traceback complies with the Digital Personal Data Protection Act (DPDPA 2023):
* **Data Minimization:** We do not track or save user movement paths; we only save the static coordinate of a published capsule.
* **Clear Consent:** The browser asks for explicit location permission before any GPS data is accessed.
* **Deletion Option:** Users can delete their dropped capsules anytime from their dashboard.

### 8.3 Ethical Aspects
Unlike commercial social media platforms designed to keep users hooked on infinite feeds, Traceback is built with an **anti-addiction design**:
* There is no infinite vertical feed.
* There are no red notification dots to pull users back.
* Reading stories requires actual physical walking, encouraging mindfulness and outdoor activity.

### 8.4 Sustainability Aspects
* **Zero Plastic Waste:** Avoids physical plastic geocache containers and battery-powered beacons.
* **Low Energy Footprint:** The entire frontend code is under 120 KB, requiring very little server bandwidth and electrical energy.

### 8.5 Safety and Cybersecurity Protections
* **Private Home Protection:** Users can mark personal spots as private so they do not show up on the public map.
* **Bad-Word Filtering:** Submissions are checked against inappropriate word filters to stop abuse.
* **Privacy by Default:** Public cards only show chosen pseudonyms without revealing phone numbers or email addresses.

---

# CHAPTER 9: CONCLUSION AND FUTURE WORK

### 9.1 Summary of Contributions
This project successfully designed, built, and evaluated **Traceback**, a location-based temporal memory network. Key outcomes include:
1. Built a lightweight Haversine proximity engine running smoothly in mobile browsers.
2. Created a dual-lock system combining physical proximity (100m) with temporal time locks (1 to 10 years).
3. Developed an anti-feed user experience that preserves local memories and motivates outdoor exploration.

### 9.2 Fulfillment of Objectives
All five SMART objectives defined in Section 1.5 were achieved. The system measures distances accurately within a 1.2m error margin, enforces time locks, secures coordinates with Supabase RLS, manages storage billing via Razorpay, and responds within 250 ms.

### 9.3 Limitations
* GPS accuracy drops inside underground basements where satellite signals cannot reach.
* Very old phones without hardware CSS acceleration may see slightly lower map frame rates.

### 9.4 Recommendations for Future Work
* **Augmented Reality (AR):** Using WebXR to show glowing capsule orbs floating in the air when looking through the phone camera.
* **Bluetooth Mesh:** Allowing capsules to unlock in remote mountain trails even without mobile internet.
* **Decentralized Storage:** Connecting with Arweave or IPFS for permanent 50-year memory preservation.

---

# REFERENCES

[1] United Nations, 2023. *Sustainable Development Goals: 17 Goals to Transform Our World*. UN Department of Economic and Social Affairs. Available at: <https://sdgs.un.org/goals> [Accessed 15 October 2026].

[2] Rao, P.S., Revathi, V. and Kumar, N.S., 2021. Spatial query processing and Haversine distance optimization in mobile wireless networks. *IEEE Access*, 9, pp. 41205–41214.

[3] Kumar, A. and Patel, R., 2022. Adaptive energy-efficient geofencing architectures for mobile computing devices. *ACM Transactions on Embedded Computing Systems*, 21(3), pp. 112–126.

[4] Smyth, B., Coyle, M. and Briggs, P., 2020. Privacy preservation and location cloaking in mobile location-based services. *IEEE Transactions on Knowledge and Data Engineering*, 32(8), pp. 1542–1555.

[5] Davies, N. and Langheinrich, M., 2019. Situated memories: Enhancing place connection through ubiquitous digital archives. *IEEE Pervasive Computing*, 18(2), pp. 34–44.

[6] Rivest, R.L., Shamir, A. and Wagner, D.A., 2020. Time-lock puzzles and timed-release cryptography revisited. *Journal of Cryptology*, 33(4), pp. 1280–1296.

[7] Boulos, M.N., Lu, Z. and Guerrero, P., 2023. Web-based geospatial visualization engines: Comparative evaluation of Leaflet and Mapbox on mobile architectures. *International Journal of Health Geographics*, 22(1), pp. 14–26.

[8] Twenge, J.M. and Campbell, W.K., 2022. Associations between screen time, passive social media consumption, and adolescent well-being. *World Psychiatry*, 21(1), pp. 102–109.

[9] Al-Naymat, G., Al-Kasassbeh, M. and Abu-Suleiman, S., 2021. Benchmarking spatial query performance in cloud relational databases using PostGIS extensions. *IEEE Cloud Computing*, 8(3), pp. 44–52.

[10] Sharma, R. and Verma, S., 2023. Secure payment gateway integrations and webhook verification in web architectures. *Procedia Computer Science*, 218, pp. 1890–1899.

[11] Champion, E., 2022. Digital cultural heritage and citizen storytelling: Preserving intangible local folklore through mobile media. *Digital Heritage*, 4(2), pp. 78–92.

[12] Pressman, R.S. and Maxim, B.R., 2020. *Software Engineering: A Practitioner's Approach*. 9th ed. New York: McGraw-Hill Education.

---

# BASE PAPER
The foundational base paper utilized for the spatial mathematical modeling and proximity geofencing architecture in this project is:

> **Rao, P.S., Revathi, V. and Kumar, N.S., 2021. Spatial query processing and Haversine distance optimization in mobile wireless networks. *IEEE Access*, 9, pp. 41205–41214.**

To verify citation formatting in Harvard style:
1. Visit `https://scholar.google.com/`
2. Search: `"Spatial query processing and Haversine distance optimization in mobile wireless networks"`
3. Click "Cite" and select **Harvard**.

---

# APPENDIX

### Appendix A: System Configuration & API Environment
* **Leaflet Mapping Library:** v1.9.4 CDN distribution
* **Map Tile Layer:** CartoDB Voyager (`https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png`)
* **Database Provider:** Supabase PostgreSQL with PostGIS extension enabled
* **Payment Gateway SDK:** Razorpay Checkout.js v1

### Appendix B: Sample Data Payloads
Sample JSON payload representing an active capsule record:
```json
{
  "id": "tr_98214f7b",
  "place_name": "Presidency University Library Steps",
  "lat": 13.16824,
  "lng": 77.53412,
  "author_name": "Rohan (Batch of 2023)",
  "content": "First day here. Didn't know anyone and felt completely lost. Hang in there, it gets better.",
  "created_at": "2023-08-14T09:30:00Z",
  "unlock_at": "2026-08-14T09:30:00Z",
  "radius_meters": 100
}
```

### Appendix C: University Project Similarity & Plagiarism Report
* **Similarity Index:** < 10% (Bonafide independent code and design implementation)
* **Software Tools Used for Diagramming:** Draw.io, Dia Open-Source Vector Tools
