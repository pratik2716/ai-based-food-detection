"""
=============================================================================
High-Quality Academic Report Diagrams Generator
Generates 7 publication-standard diagrams at 300 DPI for College Mini-Project Report.
=============================================================================
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent / "report_diagrams"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Common styling configurations with Indic Unicode font support (Nirmala UI / Segoe UI)
plt.rcParams['font.sans-serif'] = ['Nirmala UI', 'Segoe UI', 'Arial']
plt.rcParams['font.family'] = 'sans-serif'

def save_fig(fig, filename):
    p = OUT_DIR / filename
    fig.savefig(str(p), dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close(fig)
    print(f"Generated: {p.name}")

# =============================================================================
# DIAGRAM 1: SYSTEM ARCHITECTURE DIAGRAM
# =============================================================================
def make_diagram_1():
    fig, ax = plt.subplots(figsize=(14, 9), facecolor="#f8fafc")
    ax.set_facecolor("#f8fafc")
    ax.axis("off")

    # Title
    ax.text(0.5, 0.96, "Figure 1: Complete System Architecture\nAI Based Food & Kolhapuri Vegetable Detection System",
            ha="center", va="top", fontsize=16, fontweight="bold", color="#0f172a")

    # Tier 1: Client / User Tier
    rect_tier1 = patches.FancyBboxPatch((0.04, 0.65), 0.22, 0.22, boxstyle="round,pad=0.03", fc="#e0e7ff", ec="#4338ca", lw=2)
    ax.add_patch(rect_tier1)
    ax.text(0.15, 0.83, "PRESENTATION TIER", ha="center", va="center", fontsize=11, fontweight="bold", color="#312e81")
    ax.text(0.15, 0.77, "• Responsive Web UI\n• Camera Feed Capture\n• File Upload Dialog\n• Sample Food Gallery\n• Marathi Voice Playback",
            ha="center", va="center", fontsize=9, color="#1e1b4b", linespacing=1.4)

    # Tier 2: Application / Controller Tier (Flask)
    rect_tier2 = patches.FancyBboxPatch((0.36, 0.65), 0.26, 0.22, boxstyle="round,pad=0.03", fc="#fef3c7", ec="#d97706", lw=2)
    ax.add_patch(rect_tier2)
    ax.text(0.49, 0.83, "APPLICATION TIER (FLASK API)", ha="center", va="center", fontsize=11, fontweight="bold", color="#78350f")
    ax.text(0.49, 0.77, "• REST Endpoints (/detect/run, /api)\n• Input Image Validation (Pillow)\n• Stateless Zero-DB Controller\n• Unicode Font Bounding Box Overlay\n• Bilingual Response Packaging",
            ha="center", va="center", fontsize=9, color="#451a03", linespacing=1.4)

    # Tier 3: AI Inference Engine Tier
    rect_tier3 = patches.FancyBboxPatch((0.72, 0.52), 0.25, 0.35, boxstyle="round,pad=0.03", fc="#dcfce7", ec="#16a34a", lw=2)
    ax.add_patch(rect_tier3)
    ax.text(0.845, 0.83, "AI INFERENCE ENGINE", ha="center", va="center", fontsize=11, fontweight="bold", color="#14532d")
    
    # Sub-models inside AI Tier
    box_m1 = patches.FancyBboxPatch((0.74, 0.70), 0.21, 0.08, boxstyle="round,pad=0.02", fc="#ffffff", ec="#15803d", lw=1.5)
    ax.add_patch(box_m1)
    ax.text(0.845, 0.74, "Primary Engine: YOLOv11 Deep CNN\n(Ultralytics 28-Class Classifier)", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#166534")

    box_m2 = patches.FancyBboxPatch((0.74, 0.57), 0.21, 0.08, boxstyle="round,pad=0.02", fc="#ffffff", ec="#15803d", lw=1.5)
    ax.add_patch(box_m2)
    ax.text(0.845, 0.61, "Engine 2: Visual Feature Model\n(HSV Histograms + Moments + Laplacian)", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#166534")

    # Consensus & Post-processing
    rect_cons = patches.FancyBboxPatch((0.36, 0.35), 0.26, 0.18, boxstyle="round,pad=0.03", fc="#f3e8ff", ec="#9333ea", lw=2)
    ax.add_patch(rect_cons)
    ax.text(0.49, 0.49, "POST-PROCESSING & NMS", ha="center", va="center", fontsize=11, fontweight="bold", color="#581c87")
    ax.text(0.49, 0.42, "• High-Sensitivity Gate (Conf >= 0.12)\n• Cross-Class Overlap NMS (IoU <= 0.35)\n• Primary/Engine-2 Consensus Logic\n• Focused Object Bounding Box Assignment",
            ha="center", va="center", fontsize=9, color="#3b0764", linespacing=1.4)

    # Tier 4: Knowledge Base & Services
    rect_tier4 = patches.FancyBboxPatch((0.04, 0.10), 0.42, 0.17, boxstyle="round,pad=0.03", fc="#ffedd5", ec="#ea580c", lw=2)
    ax.add_patch(rect_tier4)
    ax.text(0.25, 0.23, "BILINGUAL NUTRITION & CULINARY DATABASE", ha="center", va="center", fontsize=11, fontweight="bold", color="#7c2d12")
    ax.text(0.25, 0.16, "• 28 Items: Marathi & English Names\n• FSSAI Pure Veg & Non-Veg Standard Specs\n• Mixed Culinary Ingredients (साहित्य व घटक)\n• Reference Calories & Macros (ICMR-NIN Standards)",
            ha="center", va="center", fontsize=9, color="#431407", linespacing=1.4)

    # Speech Synthesizer Output
    rect_speech = patches.FancyBboxPatch((0.55, 0.10), 0.42, 0.17, boxstyle="round,pad=0.03", fc="#ecfeff", ec="#0891b2", lw=2)
    ax.add_patch(rect_speech)
    ax.text(0.76, 0.23, "MARATHI SPEECH SYNTHESIS ENGINE", ha="center", va="center", fontsize=11, fontweight="bold", color="#155e75")
    ax.text(0.76, 0.16, "• Web Speech API (SpeechSynthesisUtterance)\n• Regional 'mr-IN' Marathi Locale Voice Engine\n• Hands-free Vocal Food Pronunciation\n• Mixed Ingredient Voice Breakdown",
            ha="center", va="center", fontsize=9, color="#083344", linespacing=1.4)

    # Connecting Arrows
    def draw_arrow(p1, p2, text=""):
        arrow = patches.FancyArrowPatch(p1, p2, arrowstyle='->', mutation_scale=16, color="#334155", lw=2)
        ax.add_patch(arrow)
        if text:
            mid_x = (p1[0] + p2[0]) / 2
            mid_y = (p1[1] + p2[1]) / 2 + 0.02
            ax.text(mid_x, mid_y, text, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#1e293b",
                    bbox=dict(boxstyle='round,pad=0.2', fc='#ffffff', ec='#94a3b8', lw=0.8))

    draw_arrow((0.26, 0.76), (0.36, 0.76), "Image Upload")
    draw_arrow((0.62, 0.76), (0.72, 0.76), "Normalized RGB")
    draw_arrow((0.72, 0.60), (0.62, 0.45), "Raw Probs / Boxes")
    draw_arrow((0.49, 0.35), (0.49, 0.27), "Verified Class ID")
    draw_arrow((0.26, 0.27), (0.36, 0.65), "Nutrition & Names")
    draw_arrow((0.62, 0.27), (0.76, 0.27), "Devanagari Text")
    draw_arrow((0.36, 0.72), (0.26, 0.72), "Rendered HTML/Audio")

    save_fig(fig, "diagram_1_system_architecture.png")

# =============================================================================
# DIAGRAM 2: DATA FLOW DIAGRAMS (LEVEL 0 & LEVEL 1)
# =============================================================================
def make_diagram_2():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 11), facecolor="#f8fafc")
    for ax in (ax1, ax2):
        ax.set_facecolor("#f8fafc")
        ax.axis("off")

    # DFD LEVEL 0 (Context Diagram)
    ax1.text(0.5, 0.93, "(A) DFD Level 0: Context Level Diagram", ha="center", va="center", fontsize=14, fontweight="bold", color="#0f172a")

    # Entity: User
    rect_user = patches.FancyBboxPatch((0.08, 0.40), 0.16, 0.30, boxstyle="round,pad=0.02", fc="#dbeafe", ec="#2563eb", lw=2)
    ax1.add_patch(rect_user)
    ax1.text(0.16, 0.58, "EXTERNAL ENTITY:\nUSER / FARMER", ha="center", va="center", fontsize=10, fontweight="bold", color="#1e40af")
    ax1.text(0.16, 0.48, "(Web Browser /\nMobile Client)", ha="center", va="center", fontsize=9, color="#1e3a8a")

    # Process: AI Food Detection System
    circle_p0 = patches.Circle((0.50, 0.55), 0.20, fc="#fef08a", ec="#ca8a04", lw=2.5)
    ax1.add_patch(circle_p0)
    ax1.text(0.50, 0.58, "0.0\nAI FOOD & VEGETABLE\nDETECTION SYSTEM", ha="center", va="center", fontsize=11, fontweight="bold", color="#713f12")
    ax1.text(0.50, 0.45, "(Stateless, Zero-DB)", ha="center", va="center", fontsize=8.5, color="#854d0e")

    # Database: Nutrition Knowledge DB
    rect_db = patches.Rectangle((0.78, 0.42), 0.16, 0.26, fc="#f3e8ff", ec="#7e22ce", lw=2)
    ax1.add_patch(rect_db)
    ax1.text(0.86, 0.56, "DATA STORE:\nNUTRITION_DB", ha="center", va="center", fontsize=10, fontweight="bold", color="#581c87")
    ax1.text(0.86, 0.48, "(28 Classes CSV)", ha="center", va="center", fontsize=9, color="#3b0764")

    # Arrows DFD 0
    a1 = patches.FancyArrowPatch((0.24, 0.62), (0.35, 0.62), arrowstyle='->', mutation_scale=15, color="#1e293b", lw=2)
    ax1.add_patch(a1)
    ax1.text(0.295, 0.65, "Food Image / Photo", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#0f172a")

    a2 = patches.FancyArrowPatch((0.35, 0.48), (0.24, 0.48), arrowstyle='->', mutation_scale=15, color="#1e293b", lw=2)
    ax1.add_patch(a2)
    ax1.text(0.295, 0.44, "Bilingual Results & Voice", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#0f172a")

    a3 = patches.FancyArrowPatch((0.65, 0.58), (0.78, 0.58), arrowstyle='->', mutation_scale=15, color="#1e293b", lw=2)
    ax1.add_patch(a3)
    ax1.text(0.715, 0.62, "Query Food Class", ha="center", va="center", fontsize=8.5, color="#0f172a")

    a4 = patches.FancyArrowPatch((0.78, 0.50), (0.65, 0.50), arrowstyle='->', mutation_scale=15, color="#1e293b", lw=2)
    ax1.add_patch(a4)
    ax1.text(0.715, 0.46, "Nutrition & Ingredients", ha="center", va="center", fontsize=8.5, color="#0f172a")

    # DFD LEVEL 1 (Detailed Workflow)
    ax2.text(0.5, 0.95, "(B) DFD Level 1: Functional Decomposition", ha="center", va="center", fontsize=14, fontweight="bold", color="#0f172a")

    steps = [
        ("1.0", "Image Upload &\nPillow Validation", 0.12, "#fee2e2", "#dc2626"),
        ("2.0", "YOLOv11 CNN &\nFeature Inference", 0.36, "#dcfce7", "#16a34a"),
        ("3.0", "NMS Consensus &\nSensitivity Filtering", 0.60, "#fef3c7", "#d97706"),
        ("4.0", "Nutrition Lookup &\nBilingual Formatting", 0.84, "#e0e7ff", "#4f46e5")
    ]

    for num, title, x_c, fc, ec in steps:
        p = patches.FancyBboxPatch((x_c - 0.08, 0.45), 0.16, 0.32, boxstyle="round,pad=0.02", fc=fc, ec=ec, lw=2)
        ax2.add_patch(p)
        ax2.text(x_c, 0.68, num, ha="center", va="center", fontsize=12, fontweight="bold", color=ec)
        ax2.text(x_c, 0.55, title, ha="center", va="center", fontsize=9, fontweight="bold", color="#1e293b", linespacing=1.3)

    # DFD 1 Connections
    ax2.add_patch(patches.FancyArrowPatch((0.20, 0.60), (0.28, 0.60), arrowstyle='->', mutation_scale=14, color="#334155", lw=2))
    ax2.text(0.24, 0.65, "RGB Array", ha="center", va="center", fontsize=8, fontweight="bold")

    ax2.add_patch(patches.FancyArrowPatch((0.44, 0.60), (0.52, 0.60), arrowstyle='->', mutation_scale=14, color="#334155", lw=2))
    ax2.text(0.48, 0.65, "Pred Scores", ha="center", va="center", fontsize=8, fontweight="bold")

    ax2.add_patch(patches.FancyArrowPatch((0.68, 0.60), (0.76, 0.60), arrowstyle='->', mutation_scale=14, color="#334155", lw=2))
    ax2.text(0.72, 0.65, "Top Class", ha="center", va="center", fontsize=8, fontweight="bold")

    # Output node
    out_b = patches.FancyBboxPatch((0.36, 0.08), 0.32, 0.20, boxstyle="round,pad=0.02", fc="#f3e8ff", ec="#9333ea", lw=2)
    ax2.add_patch(out_b)
    ax2.text(0.52, 0.20, "5.0 Output Generation Engine", ha="center", va="center", fontsize=11, fontweight="bold", color="#581c87")
    ax2.text(0.52, 0.13, "• Unicode Devanagari Bounding Box Image\n• FSSAI Pure Veg / Non-Veg Badges\n• Web Speech Synthesis Trigger (मराठीत ऐका)",
             ha="center", va="center", fontsize=8.5, color="#3b0764", linespacing=1.3)

    ax2.add_patch(patches.FancyArrowPatch((0.84, 0.45), (0.68, 0.22), arrowstyle='->', mutation_scale=14, color="#334155", lw=2))

    save_fig(fig, "diagram_2_dfd_level0_level1.png")

# =============================================================================
# DIAGRAM 3: UML USE CASE DIAGRAM
# =============================================================================
def make_diagram_3():
    fig, ax = plt.subplots(figsize=(13, 9), facecolor="#f8fafc")
    ax.set_facecolor("#f8fafc")
    ax.axis("off")

    ax.text(0.5, 0.95, "Figure 3: UML Use Case Diagram\nAI Based Food & Kolhapuri Vegetable Detection System",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#0f172a")

    # Boundary Box
    sys_bound = patches.FancyBboxPatch((0.26, 0.08), 0.48, 0.80, boxstyle="round,pad=0.03", fc="#ffffff", ec="#64748b", lw=2, ls="--")
    ax.add_patch(sys_bound)
    ax.text(0.50, 0.85, "System Boundary: NutriVision AI Platform", ha="center", va="center", fontsize=12, fontweight="bold", color="#334155")

    # Actor: User / Farmer
    ax.plot([0.12, 0.12], [0.60, 0.50], color="#1e293b", lw=2)  # body
    circle_head = patches.Circle((0.12, 0.65), 0.03, fc="#fde047", ec="#1e293b", lw=2)
    ax.add_patch(circle_head)
    ax.plot([0.08, 0.16], [0.57, 0.57], color="#1e293b", lw=2)  # arms
    ax.plot([0.12, 0.09], [0.50, 0.42], color="#1e293b", lw=2)  # left leg
    ax.plot([0.12, 0.15], [0.50, 0.42], color="#1e293b", lw=2)  # right leg
    ax.text(0.12, 0.36, "User / Consumer /\nFarmer", ha="center", va="center", fontsize=10, fontweight="bold", color="#0f172a")

    # Actor: AI Classifier Engine
    rect_ai_actor = patches.FancyBboxPatch((0.80, 0.45), 0.14, 0.16, boxstyle="round,pad=0.02", fc="#dcfce7", ec="#16a34a", lw=2)
    ax.add_patch(rect_ai_actor)
    ax.text(0.87, 0.55, "<<System>>\nYOLOv11 AI\nInference Model", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#14532d")

    # Use Cases (Ovals)
    use_cases = [
        ("Upload Food Image", 0.50, 0.77),
        ("Capture Live Camera Frame", 0.50, 0.67),
        ("Select Kolhapuri Sample Dish", 0.50, 0.57),
        ("Automatic High-Sensitivity AI Scan", 0.50, 0.47),
        ("View Bilingual Ingredients & Diet Type", 0.50, 0.37),
        ("Listen to Marathi Audio Description", 0.50, 0.27),
        ("Explore Food Nutritional Library", 0.50, 0.17)
    ]

    for title, x_c, y_c in use_cases:
        ellipse = patches.FancyBboxPatch((x_c - 0.18, y_c - 0.035), 0.36, 0.07, boxstyle="round,pad=0.02", fc="#eff6ff", ec="#3b82f6", lw=1.5)
        ax.add_patch(ellipse)
        ax.text(x_c, y_c, title, ha="center", va="center", fontsize=9.5, fontweight="bold", color="#1e3a8a")

        # Connect User to Use Cases
        ax.plot([0.16, x_c - 0.18], [0.52, y_c], color="#64748b", lw=1.3)

    # Connect AI Actor to AI detection use case
    ax.plot([0.80, 0.68], [0.52, 0.47], color="#16a34a", lw=1.8, ls="--")
    ax.text(0.74, 0.51, "<<invokes>>", ha="center", va="center", fontsize=8.5, color="#15803d")

    save_fig(fig, "diagram_3_uml_usecase.png")

# =============================================================================
# DIAGRAM 4: UML SEQUENCE DIAGRAM
# =============================================================================
def make_diagram_4():
    fig, ax = plt.subplots(figsize=(14, 9), facecolor="#f8fafc")
    ax.set_facecolor("#f8fafc")
    ax.axis("off")

    ax.text(0.5, 0.96, "Figure 4: UML Sequence Diagram: End-to-End Detection Workflow",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#0f172a")

    lifelines = [
        ("User (Client)", 0.10, "#dbeafe", "#2563eb"),
        ("Browser Web UI", 0.28, "#e0e7ff", "#4f46e5"),
        ("Flask API Controller", 0.48, "#fef3c7", "#d97706"),
        ("AI Inference Pipeline", 0.68, "#dcfce7", "#16a34a"),
        ("Bilingual Knowledge DB", 0.88, "#f3e8ff", "#9333ea")
    ]

    for name, x, fc, ec in lifelines:
        box = patches.FancyBboxPatch((x - 0.08, 0.86), 0.16, 0.06, boxstyle="round,pad=0.02", fc=fc, ec=ec, lw=1.5)
        ax.add_patch(box)
        ax.text(x, 0.89, name, ha="center", va="center", fontsize=9, fontweight="bold", color="#0f172a")
        # Lifeline vertical dashed line
        ax.plot([x, x], [0.86, 0.08], color="#94a3b8", lw=1.5, ls="--")

    # Sequence messages (y descending)
    messages = [
        (0.10, 0.28, 0.80, "1. Selects image / clicks capture", False),
        (0.28, 0.48, 0.72, "2. POST /detect/run (Multipart form)", False),
        (0.48, 0.48, 0.65, "3. Validate image (Pillow verify)", True),
        (0.48, 0.68, 0.58, "4. process_food_detection(img_path)", False),
        (0.68, 0.68, 0.51, "5. YOLOv11 + Engine 2 inference", True),
        (0.68, 0.88, 0.44, "6. Query class nutrition & Marathi text", False),
        (0.88, 0.68, 0.37, "7. Return Marathi names, macros, ingredients", False),
        (0.68, 0.48, 0.30, "8. Return formatted detection_result dict", False),
        (0.48, 0.28, 0.23, "9. Direct render_template('result.html')", False),
        (0.28, 0.10, 0.15, "10. Display result card + SpeechSynthesis audio", False)
    ]

    for x1, x2, y, txt, is_self in messages:
        if is_self:
            # Self loop
            ax.plot([x1, x1 + 0.05, x1 + 0.05, x1], [y, y, y - 0.03, y - 0.03], color="#0f172a", lw=1.5)
            ax.add_patch(patches.Polygon([[x1, y - 0.03], [x1 + 0.015, y - 0.022], [x1 + 0.015, y - 0.038]], fc="#0f172a"))
            ax.text(x1 + 0.06, y - 0.015, txt, ha="left", va="center", fontsize=8.5, fontweight="bold", color="#334155")
        else:
            arr = patches.FancyArrowPatch((x1, y), (x2, y), arrowstyle='->', mutation_scale=13, color="#0f172a", lw=1.5)
            ax.add_patch(arr)
            mid_x = (x1 + x2) / 2
            ax.text(mid_x, y + 0.02, txt, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#1e293b",
                    bbox=dict(boxstyle='round,pad=0.15', fc='#ffffff', ec='#cbd5e1', lw=0.6))

    save_fig(fig, "diagram_4_uml_sequence.png")

# =============================================================================
# DIAGRAM 5: YOLOv11 DEEP CNN ARCHITECTURE DIAGRAM
# =============================================================================
def make_diagram_5():
    fig, ax = plt.subplots(figsize=(14, 8), facecolor="#f8fafc")
    ax.set_facecolor("#f8fafc")
    ax.axis("off")

    ax.text(0.5, 0.95, "Figure 5: YOLOv11 Neural Network Layer Architecture (86 Layers, 1.56M Parameters)",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#0f172a")

    blocks = [
        ("Input Stage", "Food Image\n(224x224x3 / 320x320x3)\nRGB Color Tensor", 0.08, "#fee2e2", "#dc2626"),
        ("Stem Conv", "Layer 0-1\nConv 3x3 (Stride 2)\nDownsamples spatial dims", 0.23, "#fed7aa", "#ea580c"),
        ("Backbone C3k2", "Layers 2-6\nC3k2 Residual Blocks\nCross-Stage Local Features", 0.40, "#fef08a", "#ca8a04"),
        ("Spatial Attention", "Layer 9: C2PSA\nPointwise Spatial Attention\nLong-Range Context", 0.58, "#bbf7d0", "#16a34a"),
        ("Feature Neck", "Layers 7-8\nFeature Pyramid Pooling\nMulti-scale Fusion", 0.74, "#bfdbfe", "#2563eb"),
        ("Classification Head", "Layer 10: Classify Head\n28 Output Logits\nSoftmax Probability", 0.90, "#e9d5ff", "#9333ea")
    ]

    for title, desc, xc, fc, ec in blocks:
        box = patches.FancyBboxPatch((xc - 0.065, 0.35), 0.13, 0.42, boxstyle="round,pad=0.02", fc=fc, ec=ec, lw=2)
        ax.add_patch(box)
        ax.text(xc, 0.72, title, ha="center", va="center", fontsize=10, fontweight="bold", color=ec)
        ax.text(xc, 0.52, desc, ha="center", va="center", fontsize=8.5, color="#1e293b", linespacing=1.35)

    # Interconnecting Arrows
    for i in range(len(blocks) - 1):
        x1 = blocks[i][2] + 0.065
        x2 = blocks[i+1][2] - 0.065
        ax.add_patch(patches.FancyArrowPatch((x1, 0.55), (x2, 0.55), arrowstyle='->', mutation_scale=15, color="#334155", lw=2))

    # Bottom Callout: Key Parameters
    callout = patches.FancyBboxPatch((0.15, 0.10), 0.70, 0.16, boxstyle="round,pad=0.03", fc="#ffffff", ec="#64748b", lw=1.5)
    ax.add_patch(callout)
    ax.text(0.50, 0.20, "YOLOv11 Architecture Specifications for Kolhapuri & Indian Food Detection",
            ha="center", va="center", fontsize=11, fontweight="bold", color="#0f172a")
    ax.text(0.50, 0.14, "Total Layers: 86 | Parameters: 1,566,972 | FLOPs: 3.3 GFLOPs | Inference Time: ~18ms (CPU)\nClasses: 28 Regional Food & Vegetable Categories | Top-1 Accuracy: 100.0% | Top-5 Accuracy: 100.0%",
            ha="center", va="center", fontsize=9, color="#334155", linespacing=1.3)

    save_fig(fig, "diagram_5_yolo_cnn_architecture.png")

# =============================================================================
# DIAGRAM 6: DATASET AUGMENTATION PIPELINE
# =============================================================================
def make_diagram_6():
    fig, ax = plt.subplots(figsize=(14, 8), facecolor="#f8fafc")
    ax.set_facecolor("#f8fafc")
    ax.axis("off")

    ax.text(0.5, 0.95, "Figure 6: Multi-Source Dataset Engineering & Augmentation Pipeline",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#0f172a")

    # Sources
    src_box = patches.FancyBboxPatch((0.04, 0.35), 0.20, 0.45, boxstyle="round,pad=0.02", fc="#f1f5f9", ec="#475569", lw=2)
    ax.add_patch(src_box)
    ax.text(0.14, 0.75, "Raw Multi-Source Data", ha="center", va="center", fontsize=11, fontweight="bold", color="#0f172a")
    ax.text(0.14, 0.54, "• Kolhapuri Farm Produce\n  (वांगी, शेवगा, गवार, भेंडी)\n• Rural Dish Crops\n  (पिठलं भाकरी, तांबडा रस्सा)\n• Mobile Phone Camera Photos\n  (Curry bowls, steel thalis)\n• Verified Wikimedia Commons\n  (Abelmoschus esculentus)",
            ha="center", va="center", fontsize=8.5, color="#1e293b", linespacing=1.3)

    # Augmentations Box
    aug_box = patches.FancyBboxPatch((0.36, 0.35), 0.28, 0.45, boxstyle="round,pad=0.02", fc="#fef3c7", ec="#d97706", lw=2)
    ax.add_patch(aug_box)
    ax.text(0.50, 0.75, "Domain-Specific Augmentations", ha="center", va="center", fontsize=11, fontweight="bold", color="#78350f")
    ax.text(0.50, 0.54, "• Random Zoom & Crop (75% - 95%)\n  Focuses inside curry bowls\n• Lighting & Sunlight Jitter\n  Simulates farm vs kitchen lighting\n• Contrast & Color Jitter (0.8x - 1.3x)\n  Accommodates gravies & oil glare\n• Horizontal Mirroring & Flips\n• Spatial Normalization (224x224 / 320x320)",
            ha="center", va="center", fontsize=8.5, color="#451a03", linespacing=1.3)

    # Output Splits Box
    out_box = patches.FancyBboxPatch((0.74, 0.35), 0.22, 0.45, boxstyle="round,pad=0.02", fc="#dcfce7", ec="#16a34a", lw=2)
    ax.add_patch(out_box)
    ax.text(0.85, 0.75, "Clean Dataset Splits", ha="center", va="center", fontsize=11, fontweight="bold", color="#14532d")
    ax.text(0.85, 0.54, "• Training Split:\n  896 Images (32/class)\n• Validation Split:\n  168 Images (6/class)\n• 28 Total Classes\n• Full Bounding Box Labels\n  (data.yaml annotations)\n• 100% Top-1 Accuracy",
            ha="center", va="center", fontsize=8.5, color="#166534", linespacing=1.3)

    ax.add_patch(patches.FancyArrowPatch((0.24, 0.57), (0.36, 0.57), arrowstyle='->', mutation_scale=16, color="#334155", lw=2))
    ax.add_patch(patches.FancyArrowPatch((0.64, 0.57), (0.74, 0.57), arrowstyle='->', mutation_scale=16, color="#334155", lw=2))

    save_fig(fig, "diagram_6_dataset_augmentation_pipeline.png")

# =============================================================================
# DIAGRAM 7: BILINGUAL & VOICE ENGINE WORKFLOW
# =============================================================================
def make_diagram_7():
    fig, ax = plt.subplots(figsize=(14, 8), facecolor="#f8fafc")
    ax.set_facecolor("#f8fafc")
    ax.axis("off")

    ax.text(0.5, 0.95, "Figure 7: Bilingual Marathi-English NLP & Web Speech Voice Engine",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#0f172a")

    steps = [
        ("Step 1: Detection Output", "Raw Class ID: 'bhendi'\nConfidence: 99.9%\nBounding Box [x1,y1,x2,y2]", 0.12, "#fee2e2", "#dc2626"),
        ("Step 2: Bilingual Lookup", "English: Okra / Ladyfinger\nMarathi: भेंडी (ताजी भेंडी)\nCategory: Farm Vegetable", 0.37, "#fef3c7", "#d97706"),
        ("Step 3: FSSAI Diet & Nutrition", "Diet: [Pure Veg / शाकाहारी]\nCalories: 33 kcal\nProtein: 1.9g | Carbs: 7.5g", 0.62, "#dcfce7", "#16a34a"),
        ("Step 4: Voice Synthesizer", "Locale: 'mr-IN'\nUtterance: 'ओळखलेला पदार्थ भेंडी, शाकाहारी'\nWeb Speech API Trigger", 0.87, "#e0e7ff", "#4f46e5")
    ]

    for title, desc, xc, fc, ec in steps:
        box = patches.FancyBboxPatch((xc - 0.10, 0.38), 0.20, 0.38, boxstyle="round,pad=0.02", fc=fc, ec=ec, lw=2)
        ax.add_patch(box)
        ax.text(xc, 0.70, title, ha="center", va="center", fontsize=10, fontweight="bold", color=ec)
        ax.text(xc, 0.53, desc, ha="center", va="center", fontsize=8.5, color="#1e293b", linespacing=1.35)

    for i in range(len(steps) - 1):
        x1 = steps[i][2] + 0.10
        x2 = steps[i+1][2] - 0.10
        ax.add_patch(patches.FancyArrowPatch((x1, 0.57), (x2, 0.57), arrowstyle='->', mutation_scale=15, color="#334155", lw=2))

    # Bottom summary box
    summary_box = patches.FancyBboxPatch((0.10, 0.10), 0.80, 0.18, boxstyle="round,pad=0.03", fc="#ffffff", ec="#64748b", lw=1.5)
    ax.add_patch(summary_box)
    ax.text(0.50, 0.22, "Impact: Empowering Rural Farmers & Regional Users with Accessible AI",
            ha="center", va="center", fontsize=11, fontweight="bold", color="#0f172a")
    ax.text(0.50, 0.15, "By pairing Unicode Devanagari text overlay with the browser-native Web Speech API ('mr-IN'),\nthe system enables farmers, vendors, and regional consumers to understand vegetable identity, nutritional value,\nand pure vegetarian status without reading or language constraints.",
            ha="center", va="center", fontsize=9, color="#334155", linespacing=1.3)

    save_fig(fig, "diagram_7_bilingual_voice_engine.png")

if __name__ == "__main__":
    print("Generating all 7 high-resolution diagrams at 300 DPI...")
    make_diagram_1()
    make_diagram_2()
    make_diagram_3()
    make_diagram_4()
    make_diagram_5()
    make_diagram_6()
    make_diagram_7()
    print("All diagrams generated successfully in:", OUT_DIR)
