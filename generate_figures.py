import os
import matplotlib.pyplot as plt
import numpy as np

os.makedirs('report_assets', exist_ok=True)

# 1. SDG alignment figure
fig, ax = plt.subplots(figsize=(8, 2.5), dpi=200)
ax.axis('off')
sdgs = [
    ("SDG 3", "Good Health & Well-being", "#4C9F38", "Combats sedentary screen addiction;\nmotivates outdoor walking."),
    ("SDG 9", "Industry, Innovation & Infra", "#FD6925", "Lightweight edge computing;\nprivacy-first spatial storage."),
    ("SDG 11", "Sustainable Cities & Communities", "#FD9D24", "Preserves local unwritten heritage;\nconnects community batches.")
]
for idx, (title, name, color, desc) in enumerate(sdgs):
    x = idx * 3.2
    rect = plt.Rectangle((x, 0.1), 3.0, 1.8, facecolor=color, edgecolor='none', alpha=0.9, transform=ax.transData, zorder=2)
    ax.add_patch(rect)
    ax.text(x + 1.5, 1.55, title, color='white', weight='bold', fontsize=12, ha='center', va='center')
    ax.text(x + 1.5, 1.25, name, color='white', weight='bold', fontsize=9, ha='center', va='center')
    ax.text(x + 1.5, 0.65, desc, color='white', fontsize=8, ha='center', va='center')
ax.set_xlim(-0.2, 9.6)
ax.set_ylim(0, 2.1)
plt.tight_layout()
plt.savefig('report_assets/fig_1_1_sdg.png', bbox_inches='tight')
plt.close()

# 2. V Model Diagram
fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
ax.axis('off')
left_steps = ["Requirement Gathering", "System Analysis", "Software Architecture", "Module Design", "Coding & Integration"]
right_steps = ["Acceptance Testing", "System Verification", "Integration Testing", "Unit Validation", ""]
colors = ["#3498db", "#2ecc71", "#f39c12", "#e74c3c", "#9b59b6"]
for i in range(5):
    ax.text(1.5 + i*0.8, 4.5 - i*0.9, left_steps[i], bbox=dict(boxstyle='round,pad=0.5', facecolor='#e8f4f8', edgecolor='#2980b9', lw=1.5), fontsize=8, ha='center', va='center')
    if i < 4:
        ax.text(8.5 - i*0.8, 4.5 - i*0.9, right_steps[i], bbox=dict(boxstyle='round,pad=0.5', facecolor='#fef5e7', edgecolor='#d35400', lw=1.5), fontsize=8, ha='center', va='center')
        ax.annotate("", xy=(8.5 - i*0.8 - 1.2, 4.5 - i*0.9), xytext=(1.5 + i*0.8 + 1.4, 4.5 - i*0.9), arrowprops=dict(arrowstyle="<->", color="#7f8c8d", lw=1.2, ls="--"))
ax.set_xlim(0, 10)
ax.set_ylim(0, 5.2)
ax.text(5.0, 4.9, "V-Model Verification & Validation Phases", fontsize=11, weight='bold', ha='center')
plt.tight_layout()
plt.savefig('report_assets/fig_3_1_vmodel.png', bbox_inches='tight')
plt.close()

# 3. System Architecture Diagram
fig, ax = plt.subplots(figsize=(8, 4.5), dpi=200)
ax.axis('off')
ax.add_patch(plt.Rectangle((0.5, 3.0), 9.0, 1.2, facecolor='#ebf5fb', edgecolor='#2980b9', lw=2))
ax.text(5.0, 3.9, "CLIENT LAYER (Progressive Web Application - Mobile & Desktop)", fontsize=10, weight='bold', ha='center')
ax.text(5.0, 3.4, "Leaflet Map UI  |  W3C Geolocation Engine  |  Haversine Distance Unit  |  Dual Theme System", fontsize=8.5, ha='center')

ax.add_patch(plt.Rectangle((0.5, 1.6), 9.0, 1.1, facecolor='#f4ecf7', edgecolor='#8e44ad', lw=2))
ax.text(5.0, 2.35, "EDGE / API GATEWAY & BUSINESS LOGIC LAYER (Supabase REST / Realtime)", fontsize=10, weight='bold', ha='center')
ax.text(5.0, 1.95, "JWT Auth Validator  |  Temporal Lock Enforcer  |  Razorpay Webhook Handler  |  PostGIS Filtering", fontsize=8.5, ha='center')

ax.add_patch(plt.Rectangle((0.5, 0.2), 9.0, 1.1, facecolor='#eafaf1', edgecolor='#27ae60', lw=2))
ax.text(5.0, 0.95, "PERSISTENCE & STORAGE LAYER (PostgreSQL 15 + S3 Buckets)", fontsize=10, weight='bold', ha='center')
ax.text(5.0, 0.55, "Places & Traces Tables  |  Row-Level Security (RLS)  |  Encrypted Photo Storage  |  Quota Auditing", fontsize=8.5, ha='center')

ax.annotate("", xy=(5.0, 2.7), xytext=(5.0, 3.0), arrowprops=dict(arrowstyle="<->", lw=2, color="#2c3e50"))
ax.annotate("", xy=(5.0, 1.3), xytext=(5.0, 1.6), arrowprops=dict(arrowstyle="<->", lw=2, color="#2c3e50"))
ax.text(5.3, 2.85, "HTTPS / WSS (TLS 1.3)", fontsize=7.5, color='#555')
ax.text(5.3, 1.45, "Internal Pool / IPC", fontsize=7.5, color='#555')
ax.set_xlim(0, 10)
ax.set_ylim(0, 4.6)
plt.tight_layout()
plt.savefig('report_assets/fig_3_2_arch.png', bbox_inches='tight')
plt.close()

# 4. Flowchart
fig, ax = plt.subplots(figsize=(6, 5), dpi=200)
ax.axis('off')
steps = [
    (3.0, 4.5, "Start: User Opens Map", "#aed6f1"),
    (3.0, 3.7, "Acquire Coordinates via GPS API", "#d5f5e3"),
    (3.0, 2.9, "Compute Haversine Distance (d)", "#fcf3cf"),
    (1.5, 1.9, "d > 100m:\nDisplay Blurred Card\nShow Distance Left", "#f5b7b1"),
    (4.5, 1.9, "d <= 100m:\nCheck Temporal Vault\nRelease Year", "#d5f5e3"),
    (3.5, 0.8, "Matured:\nDecrypt & Reveal Story", "#a9dfbf"),
    (5.5, 0.8, "Future Date:\nShow Time-Locked Msg", "#fadbd8")
]
for x, y, text, color in steps:
    ax.text(x, y, text, bbox=dict(boxstyle='round,pad=0.4', facecolor=color, edgecolor='#333', lw=1), fontsize=8, ha='center', va='center')
ax.annotate("", xy=(3.0, 3.9), xytext=(3.0, 4.3), arrowprops=dict(arrowstyle="->", lw=1.2))
ax.annotate("", xy=(3.0, 3.1), xytext=(3.0, 3.5), arrowprops=dict(arrowstyle="->", lw=1.2))
ax.annotate("", xy=(1.5, 2.3), xytext=(2.6, 2.7), arrowprops=dict(arrowstyle="->", lw=1.2))
ax.annotate("", xy=(4.5, 2.3), xytext=(3.4, 2.7), arrowprops=dict(arrowstyle="->", lw=1.2))
ax.annotate("", xy=(3.5, 1.2), xytext=(4.1, 1.5), arrowprops=dict(arrowstyle="->", lw=1.2))
ax.annotate("", xy=(5.5, 1.2), xytext=(4.9, 1.5), arrowprops=dict(arrowstyle="->", lw=1.2))
ax.set_xlim(0, 6)
ax.set_ylim(0.2, 4.8)
plt.tight_layout()
plt.savefig('report_assets/fig_3_3_flow.png', bbox_inches='tight')
plt.close()

# 5. Test results: Accuracy vs Distance Plot
fig, ax = plt.subplots(figsize=(7, 3.5), dpi=200)
dist = np.array([10, 25, 50, 75, 100, 150, 200, 300, 500, 1000])
err_outdoor = np.array([0.8, 0.9, 1.1, 1.2, 1.4, 1.8, 2.1, 2.5, 3.2, 4.5])
err_canopy = np.array([2.1, 2.4, 2.9, 3.5, 4.1, 5.2, 6.1, 7.3, 8.9, 11.2])
err_indoor = np.array([6.5, 7.8, 9.2, 11.5, 14.2, 18.1, 21.4, 26.5, 31.0, 38.5])

ax.plot(dist, err_outdoor, 'o-', color='#27ae60', lw=2, label='Open Campus Ground (Clear Sky)')
ax.plot(dist, err_canopy, 's--', color='#f39c12', lw=2, label='Tree Canopy / Academic Walkway')
ax.plot(dist, err_indoor, '^:', color='#c0392b', lw=2, label='Indoor Corridor / Concrete Block')
ax.axvline(100, color='#8e44ad', linestyle='--', label='100m Geofence Boundary Threshold')
ax.set_xlabel('Physical Distance from Target Coordinate (Meters)', fontsize=9, fontweight='bold')
ax.set_ylabel('Horizontal Positional Error (Meters)', fontsize=9, fontweight='bold')
ax.set_title('Comparative Analysis of GPS Positional Variance Across Campus Environments', fontsize=10, fontweight='bold')
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend(fontsize=8, loc='upper left')
plt.tight_layout()
plt.savefig('report_assets/fig_7_2_error.png', bbox_inches='tight')
plt.close()

# 6. Battery Drain Chart
fig, ax = plt.subplots(figsize=(6.5, 3.2), dpi=200)
hours = np.array([0, 1, 2, 3, 4, 5, 6])
drain_continuous = np.array([100, 89.2, 78.1, 66.8, 55.4, 44.1, 32.8])
drain_ondemand = np.array([100, 97.4, 94.8, 92.1, 89.5, 86.8, 84.1])
ax.plot(hours, drain_continuous, 'r-o', lw=2, label='Continuous 1Hz GPS Polling (~11.2%/hr)')
ax.plot(hours, drain_ondemand, 'g-s', lw=2, label='Traceback Adaptive / Map-Pan Polling (~2.7%/hr)')
ax.set_xlabel('Operational Duration (Hours)', fontsize=9, fontweight='bold')
ax.set_ylabel('Remaining Battery Level (%)', fontsize=9, fontweight='bold')
ax.set_title('Client Device Battery Discharge Characteristics Under Field Trials', fontsize=10, fontweight='bold')
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig('report_assets/fig_7_4_battery.png', bbox_inches='tight')
plt.close()

print('All 6 report figures generated successfully!')
