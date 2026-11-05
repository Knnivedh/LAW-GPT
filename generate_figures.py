import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Ensure output directory exists
os.makedirs("figures", exist_ok=True)

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']

def draw_system_architecture():
    fig, ax = plt.subplots(figsize=(12, 7), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8.5)
    ax.axis('off')

    # Color palette - Academic / Executive Tech
    c_client = "#E8F0FE"
    c_gateway = "#FEF7E0"
    c_clarif = "#E6F4EA"
    c_rag = "#FCE8E6"
    c_storage = "#F3E8FD"
    
    # 1. Title / Header
    ax.text(6, 8.1, "Figure 1: LAW-GPT Clarification-Augmented System Architecture", 
            ha='center', va='center', fontsize=14, fontweight='bold', color='#1A237E')

    # Box Helper
    def add_box(x, y, w, h, bg, border, title, items, subtitle=""):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.15",
                                      linewidth=1.5, edgecolor=border, facecolor=bg)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h - 0.25, title, ha='center', va='center', fontsize=10, fontweight='bold', color=border)
        if subtitle:
            ax.text(x + w/2, y + h - 0.48, subtitle, ha='center', va='center', fontsize=8, fontstyle='italic', color='#555555')
            start_y = y + h - 0.75
        else:
            start_y = y + h - 0.55
        for i, item in enumerate(items):
            ax.text(x + 0.2, start_y - i*0.28, item, ha='left', va='center', fontsize=8, color='#222222')

    # 1. Client Layer
    add_box(0.5, 5.8, 3.2, 1.8, c_client, "#1A73E8", "Client Interaction Layer", 
            ["• Citizen / Advocate Web UI", "• REST API: /api/query", "• SSE Streaming Channels", "• Session State Token"], 
            "User Entrypoint")

    # 2. Gateway & Gating Layer
    add_box(4.4, 5.8, 3.4, 1.8, c_gateway, "#EA8600", "Gateway & Routing Guardrails", 
            ["• Warmup & Safety Pre-check", "• Legal Scope Classifier", "• Intent & Ambiguity Classifier", "• Routing: Direct vs Clarification"], 
            "FastAPI Middleware")

    # 3. Session Store & Memory
    add_box(8.5, 5.8, 3.0, 1.8, c_storage, "#7B1FA2", "State & Persistence Layer", 
            ["• lawgpt_clarification_sessions", "• Multi-worker JSON Serialization", "• Dynamic Session Rebuilding", "• Groq/Dahl Client Rotation"], 
            "Persistence Engine")

    # 4. Clarification Subsystem (Core Focus)
    add_box(0.5, 1.6, 6.2, 3.6, c_clarif, "#137333", "Multi-Stage Clarification Engine (ClarificationSession)", 
            ["Stage 1: Intake & Scenario Gap Analysis (LLM Scenario Planner)",
             "   - Domain Categorization (Consumer, RERA, Criminal, Family, Contract)",
             "   - Extraction of Material Missing Facts & Ambiguity Scoring (1-10)",
             "Stage 2-5: Sequential Question Loop (Max 5 Turns)",
             "   - Generates 1 Targeted Advocate Follow-Up per Turn",
             "   - Prioritizes: Jurisdiction/Limitation -> Evidence -> Opposing Actions",
             "   - Evaluates User Input & Updates Remaining Missing Fact Matrix",
             "Stage 6: Context Synthesis & Case Brief Matrix Generation",
             "   - Consolidates Parties, Clarified Assumptions, Chronology & Issues",
             "   - Handover to RAG Pipeline with Zero Assumption Gaps"], 
            "Interactive Fact Acquisition Engine")

    # 5. Unified Advanced RAG Engine
    add_box(7.4, 1.6, 4.1, 3.6, c_rag, "#C5221F", "Unified Advanced RAG System", 
            ["• Hybrid Retrieval: Milvus + Statute Store",
             "• Law Currency Filter (BNS / BNSS / BSA 2024)",
             "• Hierarchical Thought & Ontology RAG",
             "• Judicial Reviewer & Hallucination Guard",
             "• Grounded Generation with Citations",
             "• Output: Actionable Legal Brief with Reliefs"], 
            "Domain-Specific Legal Reasoning")

    # Arrows connecting components
    def draw_arrow(x1, y1, x2, y2, label=""):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", lw=1.5, color="#37474F", shrinkA=2, shrinkB=2))
        if label:
            ax.text((x1+x2)/2, (y1+y2)/2 + 0.12, label, ha='center', va='bottom', fontsize=7.5, fontweight='bold', color="#37474F",
                    bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.8))

    # Connect Client to Gateway
    draw_arrow(3.7, 6.7, 4.4, 6.7, "Query")
    # Connect Gateway to Session Store
    draw_arrow(7.8, 6.7, 8.5, 6.7, "State Sync")
    # Connect Gateway to Clarification (if ambiguous)
    draw_arrow(5.5, 5.8, 4.5, 5.2, "Ambiguous / Incomplete")
    # Connect Gateway directly to RAG (if clear)
    draw_arrow(7.2, 5.8, 8.5, 5.2, "Clear / Direct Legal Query")
    # Connect Clarification Engine to Session Store
    draw_arrow(5.5, 5.2, 8.5, 5.9, "Save / Restore")
    # Connect Clarification Engine to RAG (Consolidated Case Brief)
    draw_arrow(6.7, 3.4, 7.4, 3.4, "Synthesized Matrix")
    # Feedback loop from Client to Clarification Engine
    draw_arrow(2.1, 5.8, 2.1, 5.2, "User Follow-Up Answers")

    # Output Arrow
    ax.annotate('', xy=(9.45, 0.5), xytext=(9.45, 1.6),
                arrowprops=dict(arrowstyle="-|>", lw=2, color="#1A237E"))
    ax.text(9.45, 0.3, "Final Verified & Cited Legal Advice", ha='center', va='center',
            fontsize=9, fontweight='bold', color="#1A237E",
            bbox=dict(boxstyle="round,pad=0.2", fc="#E8EAF6", ec="#1A237E", lw=1))

    plt.tight_layout()
    plt.savefig("figures/fig1_system_architecture.png", dpi=300)
    plt.close()

def draw_clarification_flowchart():
    fig, ax = plt.subplots(figsize=(11, 7.5), dpi=300)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 9)
    ax.axis('off')

    ax.text(5.5, 8.6, "Figure 2: LAW-GPT Clarification Loop State Machine & Data Flow", 
            ha='center', va='center', fontsize=13, fontweight='bold', color='#0D47A1')

    # Draw steps vertically and sequentially
    def draw_node(x, y, w, h, bg, border, title, desc=""):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.12",
                                      linewidth=1.2, edgecolor=border, facecolor=bg)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2 + (0.1 if desc else 0), title, ha='center', va='center', fontsize=8.5, fontweight='bold', color=border)
        if desc:
            ax.text(x + w/2, y + h/2 - 0.22, desc, ha='center', va='center', fontsize=7.2, color='#333333')

    # Nodes
    draw_node(4.2, 7.7, 2.6, 0.65, "#E3F2FD", "#1565C0", "1. User Legal Prompt", "Verbatim client situation / inquiry")
    draw_node(4.2, 6.7, 2.6, 0.65, "#FFF8E1", "#F57F17", "2. Legal Scope Check", "Filter non-legal or foreign law")
    draw_node(4.2, 5.65, 2.6, 0.75, "#EDE7F6", "#512DA8", "3. Ambiguity & Intake", "Intent classification & Ambiguity score (1-10)")

    # Decision diamond
    diamond = patches.Polygon([[5.5, 5.25], [6.5, 4.75], [5.5, 4.25], [4.5, 4.75]], closed=True,
                              linewidth=1.2, edgecolor="#C2185B", facecolor="#FCE4EC")
    ax.add_patch(diamond)
    ax.text(5.5, 4.75, "Needs\nClarification?", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#C2185B")

    # Direct Path
    draw_node(8.2, 4.4, 2.3, 0.7, "#FFEBEE", "#C62828", "Direct RAG Answer", "General statutory / legal concept")

    # Clarification Branch
    draw_node(0.5, 3.4, 3.2, 0.8, "#E8F5E9", "#2E7D32", "4. Scenario Gap Analysis", "LLM-first missing fact planner (data_gaps)")
    draw_node(4.1, 3.4, 2.8, 0.8, "#E0F2F1", "#00695C", "5. Interactive Turn (Q1-Q5)", "Ask 1 prioritized question per round")
    draw_node(7.7, 3.4, 2.8, 0.8, "#E1F5FE", "#0277BD", "6. Answer Ingestion", "Assess answers, decrement remaining gaps")

    # Synthesis & Execution
    draw_node(2.2, 1.8, 3.6, 0.8, "#FFF3E0", "#E65100", "7. Context Synthesis Matrix", "Build Case Brief (Parties, Facts, Issues, Laws)")
    draw_node(6.8, 1.8, 3.6, 0.8, "#F3E5F5", "#6A1B9A", "8. Grounded RAG Generation", "Retrieve precedents + BNS/BNSS statutory validation")
    draw_node(4.0, 0.6, 3.0, 0.6, "#E8EAF6", "#283593", "9. Final Client Legal Advice", "Multi-issue legal brief with citations")

    # Connectors
    def arrow(x1, y1, x2, y2, text=""):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", lw=1.3, color="#37474F"))
        if text:
            ax.text((x1+x2)/2, (y1+y2)/2, text, ha='center', va='center', fontsize=7.2, fontweight='bold',
                    color="#D32F2F" if "No" in text or "Yes" in text else "#37474F",
                    bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.9))

    arrow(5.5, 7.7, 5.5, 7.35)
    arrow(5.5, 6.7, 5.5, 6.4)
    arrow(5.5, 5.65, 5.5, 5.25)
    
    # Diamond splits
    arrow(6.5, 4.75, 8.2, 4.75, "No (Score <= 2)")
    arrow(5.5, 4.25, 2.1, 4.2, "Yes (Score > 2)")

    arrow(2.1, 4.2, 2.1, 3.4)
    arrow(3.7, 3.8, 4.1, 3.8)
    arrow(6.9, 3.8, 7.7, 3.8, "User responds")
    arrow(7.7, 3.4, 6.0, 3.0)  # loop back if gaps remain
    ax.text(6.8, 3.1, "More gaps?", fontsize=7, color="#00695C", fontweight='bold')

    # To synthesis
    arrow(5.5, 3.0, 4.0, 2.6, "Gaps filled / Max 5Q")
    arrow(5.8, 2.2, 6.8, 2.2)
    arrow(8.6, 1.8, 8.6, 1.1)
    arrow(8.6, 1.1, 7.0, 0.9)
    arrow(9.35, 4.4, 9.35, 0.9)
    arrow(9.35, 0.9, 7.0, 0.9)

    plt.tight_layout()
    plt.savefig("figures/fig2_clarification_flowchart.png", dpi=300)
    plt.close()

def draw_paper_comparison():
    fig, ax = plt.subplots(figsize=(11, 6), dpi=300)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 7)
    ax.axis('off')

    ax.text(5.5, 6.6, "Figure 3: Pipeline Comparison — LAW-GPT vs. Peer Research Models", 
            ha='center', va='center', fontsize=13, fontweight='bold', color='#1A237E')

    # Columns: LAW-GPT | LeCoDe (ACL 2026) | COLLT (2026) | ClariQ (SIGIR/CIKM)
    cols = [
        ("LAW-GPT (This Work)", "#1B5E20", "#E8F5E9", 0.5),
        ("LeCoDe (ACL 2026)", "#0D47A1", "#E3F2FD", 3.2),
        ("COLLT (MDPI 2026)", "#B71C1C", "#FFEBEE", 5.9),
        ("ClariQ (SIGIR 2019/20)", "#4A148C", "#F3E5F5", 8.6)
    ]

    stages = [
        "1. Ambiguity Detection",
        "2. Question Strategy",
        "3. Session & Memory",
        "4. Knowledge Linkage",
        "5. Final Execution"
    ]

    # Draw Stage Labels
    for i, stg in enumerate(stages):
        y = 5.2 - i*1.0
        ax.text(0.1, y + 0.25, stg, fontsize=7.5, fontweight='bold', color="#455A64")

    details = {
        0: [  # LAW-GPT
            "LLM Gap Analysis + Domain Score (1-10)",
            "Sequential 1Q/Turn (Max 5), Lawyer-style",
            "Persistent JSON State across Azure workers",
            "Unified RAG (Milvus + Indian BNS 2024)",
            "Case Brief Matrix -> Grounded Cited Advice"
        ],
        1: [  # LeCoDe
            "Multi-Turn Clarification Benchmark",
            "Annotation-guided multi-turn elicitation",
            "Turn transcript in-memory history",
            "Case facts + legal knowledge retrieval",
            "Evaluated on Advice Quality & Clarification"
        ],
        2: [  # COLLT
            "Budgeted Sequential Decision / MDP",
            "Clarification-Oriented Tool Invocation",
            "State-action trajectory in MDP policy",
            "Legal tool learning (Article/Term Pred.)",
            "Tool-augmented response generation"
        ],
        3: [  # ClariQ
            "Clarification Need Classifier (When to ask)",
            "Question Selection / Generation (How to ask)",
            "Single-turn clarification question pairs",
            "Open-domain web search documents",
            "Re-ranked search results to resolved query"
        ]
    }

    for col_idx, (name, border, bg, x) in enumerate(cols):
        rect = patches.FancyBboxPatch((x, 0.4), 2.4, 5.7, boxstyle="round,pad=0.08,rounding_size=0.15",
                                      linewidth=1.5, edgecolor=border, facecolor=bg)
        ax.add_patch(rect)
        ax.text(x + 1.2, 5.85, name, ha='center', va='center', fontsize=9, fontweight='bold', color=border)

        for s_idx in range(5):
            y = 5.2 - s_idx*1.0
            content = details[col_idx][s_idx]
            box_inner = patches.FancyBboxPatch((x+0.1, y-0.25), 2.2, 0.7, boxstyle="round,pad=0.04,rounding_size=0.08",
                                               linewidth=0.8, edgecolor=border, facecolor="white")
            ax.add_patch(box_inner)
            ax.text(x + 1.2, y + 0.1, content, ha='center', va='center', fontsize=6.8, color="#212121",
                    wrap=True)

    plt.tight_layout()
    plt.savefig("figures/fig3_paper_comparison.png", dpi=300)
    plt.close()

if __name__ == "__main__":
    draw_system_architecture()
    draw_clarification_flowchart()
    draw_paper_comparison()
    print("Figures successfully generated in 'figures/' directory.")
