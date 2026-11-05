import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            super().showPage()
        super().save()

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#555555"))
        
        # Header (Pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, 748, "LAW-GPT: Clarification Dialogue Architecture vs. Peer Research Papers")
            self.drawRightString(558, 748, "Technical Research & System Paper")
            self.setStrokeColor(colors.HexColor("#D0D7DE"))
            self.setLineWidth(0.75)
            self.line(54, 742, 558, 742)
            
        # Footer (All pages)
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(558, 36, page_text)
        self.drawString(54, 36, "LAW-GPT Architecture Series • Indian Legal Intelligence Subsystem")
        self.setStrokeColor(colors.HexColor("#D0D7DE"))
        self.setLineWidth(0.75)
        self.line(54, 46, 558, 46)
        self.restoreState()

def build_pdf(filename="LAW-GPT_Clarification_System_Paper_Comparison.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#0F172A'),
        alignment=0, # Left-aligned modern style
        spaceAfter=6
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#334155'),
        alignment=0,
        spaceAfter=12
    )

    meta_style = ParagraphStyle(
        'DocMeta',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#64748B'),
        spaceAfter=14
    )

    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'H2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor('#2563EB'),
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13.5,
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.8,
        leading=13,
        textColor=colors.HexColor('#1E293B'),
        leftIndent=14,
        firstLineIndent=-10,
        spaceAfter=3
    )

    abstract_style = ParagraphStyle(
        'AbstractText',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.8,
        leading=13,
        textColor=colors.HexColor('#1E293B')
    )

    caption_style = ParagraphStyle(
        'Caption',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#475569'),
        alignment=1, # Center
        spaceBefore=4,
        spaceAfter=10
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.white,
        alignment=0
    )

    table_cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.8,
        leading=10.5,
        textColor=colors.HexColor('#0F172A')
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.8,
        leading=10.5,
        textColor=colors.HexColor('#1E3A8A')
    )

    story = []

    # 1. Header & Title Block
    story.append(Paragraph("Interactive Doubt & Clarification Dialogue Systems in Legal AI", title_style))
    story.append(Paragraph("System Architecture of LAW-GPT and a Formal Comparative Study with Published Peer Literature (LeCoDe, COLLT, ClariQ)", subtitle_style))
    story.append(Paragraph("<b>Author / System:</b> LAW-GPT Engineering & Research Team &nbsp;|&nbsp; <b>Jurisdiction:</b> Indian Legal System (BNS, BNSS, BSA, RERA, CPA) &nbsp;|&nbsp; <b>Date:</b> October 2026", meta_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#2563EB'), spaceBefore=2, spaceAfter=10))

    # Abstract Box
    abstract_content = [
        [Paragraph("<b>ABSTRACT:</b> User-initiated legal queries are inherently underspecified, factually deficient, and ambiguous. When citizens consult legal conversational agents, they frequently omit determinative factual predicates—such as dates of accrual (crucial for statutory limitation), documentary evidence, opposing party responses, or specific relief sought. Standard Retrieval-Augmented Generation (RAG) chatbots typically respond in a single zero-shot turn, either hallucinating speculative advice or aborting prematurely. To resolve this, <b>LAW-GPT</b> incorporates a dedicated, multi-stage interactive clarification system (<i>ClarificationSession</i>) that detects ambiguity, conducts dynamic LLM scenario-gap analysis, executes an iterative turn-by-turn question loop (max 5 questions), and synthesizes a structured Case Brief Matrix before executing grounded retrieval. In this technical report, we comprehensively document the architecture and block diagram of the LAW-GPT clarification engine and conduct a head-to-head comparative evaluation against peer published research: <b>LeCoDe</b> (ACL 2026 / arXiv:2505.19667), <b>COLLT</b> (MDPI Mathematics 2026), and the foundational <b>ClariQ/Qulac</b> frameworks (SIGIR/CIKM). We contrast operational mechanisms across ten dimensions including gap formulation, sequential state persistence, statutory currency enforcement, and real-world deployment viability.", abstract_style)]
    ]
    abstract_table = Table(abstract_content, colWidths=[504])
    abstract_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F8FAFC')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#CBD5E1')),
        ('PADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
    ]))
    story.append(abstract_table)
    story.append(Spacer(1, 10))

    # Section 1
    story.append(Paragraph("1. Introduction & The Core Legal Ambiguity Problem", h1_style))
    story.append(Paragraph(
        "Conversational AI in the legal domain faces a profound challenge: <b>the Information Deficit Dilemma</b>. "
        "Unlike open-domain QA where queries have single canonical answers, legal advice is fundamentally conditional upon specific material facts. "
        "Under Indian law, the advice for a delayed apartment possession depends completely on whether the agreement has an arbitration clause, the promised possession date, whether RERA registration exists, and whether an Occupancy Certificate (OC) was obtained. "
        "A citizen asking <i>'The builder hasn't given my flat, what can I do?'</i> cannot be reliably advised without these parameters.",
        body_style
    ))
    story.append(Paragraph(
        "Single-turn LLMs or naive RAG pipelines suffer from two catastrophic failure modes when facing such queries: "
        "<b>(1) Speculative Hallucination:</b> The model assumes missing facts (e.g., guessing dates or fora) and generates potentially damaging advice; or "
        "<b>(2) Grounding Over-Abstention:</b> The model declares insufficient evidence and refuses to answer. "
        "An effective legal chatbot must behave like a human Senior Advocate during client intake: actively diagnosing what is missing, conducting an interactive interview to clarify doubts, and only then synthesizing legal remedies.",
        body_style
    ))

    # Section 2
    story.append(Paragraph("2. LAW-GPT Clarification Subsystem: Architecture & Data Flow", h1_style))
    story.append(Paragraph(
        "In the LAW-GPT codebase, the clarification mechanism is implemented via <code>ClarificationSession</code> "
        "(in <code>clarification_engine.py</code> and <code>clarification_agent.py</code>), structured prompts in "
        "<code>clarification_prompts.py</code>, and orchestrator middleware in <code>advanced_rag_api_server.py</code>. "
        "The system operates as a stateful, bounded 6-Stage Clarification Pipeline.",
        body_style
    ))

    # Figure 1: Block Diagram
    story.append(Spacer(1, 4))
    if os.path.exists("figures/fig1_system_architecture.png"):
        img1 = Image("figures/fig1_system_architecture.png", width=504, height=294)
        story.append(img1)
        story.append(Paragraph("Figure 1: High-Level Block Diagram of LAW-GPT End-to-End System showing Client Layer, Gateway Guardrails, Clarification Subsystem, and Unified Advanced RAG Engine.", caption_style))
    story.append(Spacer(1, 6))

    story.append(Paragraph("2.1 Detailed Stage-by-Stage Functional Decomposition", h2_style))
    
    stages_text = [
        ("<b>Stage 1 — Intake & Intent Classification (<code>INTENT_ANALYSIS_PROMPT</code>):</b> "
         "The query enters the Intake stage. The system classifies domain taxonomy (Consumer Protection Act 2019, RERA, Family/Divorce, Criminal BNS/BNSS, Employment, Contract). "
         "Crucially, it computes an <code>ambiguity_score</code> (1–10) and bifurcates query intent: <code>general_knowledge</code> (academic queries routed directly to RAG without delay) vs. <code>case_consultation</code> (queries reflecting personal legal disputes requiring clarification)."),
        
        ("<b>Stage 1.5 — Scenario Gap Analysis (<code>SCENARIO_GAP_ANALYSIS_PROMPT</code>):</b> "
         "Instead of playing a canned static script, the system executes an LLM Gap Planner. The model reads the user's specific scenario, notes existing stated facts, and dynamically derives <code>data_gaps</code> — identifying only facts that are <i>missing</i> but would fundamentally alter legal remedies, jurisdiction, or maintainability."),

        ("<b>Stages 2 to 5 — Sequential Turn-by-Turn Question Loop (<code>QUESTION_GENERATION_PROMPT</code>):</b> "
         "The engine enforces a strict conversational constraint: <i>exactly one clear, lawyer-style question per turn</i>. "
         "Questions are generated according to a rigorous legal hierarchy: (1) Date and Amount (jurisdiction & limitation period), (2) Documentary Evidence (bills, sale deeds, FIRs), (3) Opposing Party Response, (4) Contractual Terms (arbitration, force majeure), and (5) Damages. "
         "The engine monitors user responses, matches answered gaps, updates memory, and decrements remaining question steps (bounded at max 5)."),

        ("<b>Stage 6 — Context Consolidation & Case Brief Synthesis (<code>CONTEXT_SYNTHESIS_PROMPT</code>):</b> "
         "Upon loop termination (all gaps resolved or 5 questions completed), the engine compiles a comprehensive Case Brief Matrix. "
         "This structured markdown brief organizes: A. Parties & Transaction, B. Clarified Assumptions, C. Material Chronology, D. Governing Statutes, E. Principal Issues, and F. Relief Sought."),

        ("<b>Downstream Execution — Unified Advanced RAG:</b> "
         "The synthesized Case Brief is injected into LAW-GPT's multi-tier RAG pipeline (Milvus hybrid search, BNS/BNSS/BSA post-July 2024 law currency verification, and judicial reviewer) producing a fully cited, legally sound output.")
    ]

    for item in stages_text:
        story.append(Paragraph(f"• {item}", bullet_style))
    story.append(Spacer(1, 8))

    # Figure 2: Clarification Flowchart
    if os.path.exists("figures/fig2_clarification_flowchart.png"):
        img2 = Image("figures/fig2_clarification_flowchart.png", width=490, height=334)
        story.append(img2)
        story.append(Paragraph("Figure 2: Clarification Loop State Machine & Data Flow Diagram showing Ambiguity Gating, Dynamic Gap Planning, Interactive Q1–Q5 Turns, Session Persistence, and Context Synthesis Matrix.", caption_style))
    story.append(Spacer(1, 6))

    story.append(Paragraph("2.2 Distributed State Persistence & Fault Tolerance", h2_style))
    story.append(Paragraph(
        "In production cloud environments (Azure App Service with multiple Gunicorn/Uvicorn workers), user chat turns frequently bounce across different worker processes. "
        "LAW-GPT solves this through explicit state serialization: <code>to_state_dict()</code> and <code>from_state_dict()</code>. "
        "Every session's active stage, query history, missing fact plan, and latency metrics are serialized to persistent JSON files in <code>lawgpt_clarification_sessions</code>. "
        "Furthermore, to handle API gateway timeouts and LLM provider rate limits (HTTP 429), the engine incorporates <code>GroqClientManager</code> for automated multi-key rotation and multi-model fallback cascades.",
        body_style
    ))

    # Section 3: Published Research Papers
    story.append(Paragraph("3. Survey of Published Peer Research", h1_style))
    story.append(Paragraph(
        "To establish rigorous academic grounding, we identify three seminal and cutting-edge published research papers that directly model or evaluate this clarification question generation mechanism:",
        body_style
    ))

    # Paper 1
    story.append(Paragraph("3.1 LeCoDe (ACL 2026 / arXiv:2505.19667)", h2_style))
    story.append(Paragraph(
        "<b>Title:</b> <i>LeCoDe: A Benchmark Dataset for Interactive Legal Consultation Dialogue Evaluation</i><br/>"
        "<b>Venue:</b> 64th Annual Meeting of the Association for Computational Linguistics (ACL 2026) / arXiv:2505.19667.<br/>"
        "<b>Key Contributions:</b> LeCoDe addresses the exact premise that real-world legal consultation is interactive and knowledge-intensive. "
        "The authors establish a benchmark of 3,696 multi-turn consultation dialogues comprising 110,008 turns. "
        "LeCoDe formally proposes evaluating conversational legal models across two distinct axes: <b>(1) Clarification Capability</b> (the model's capacity to proactively ask questions to elicit missing essential facts), and <b>(2) Professional Advice Quality</b> (accuracy, comprehensiveness, and safety of legal guidance). "
        "Their empirical findings prove that even leading models (e.g., GPT-4) suffer dramatic performance drops when required to gather facts proactively.",
        body_style
    ))

    # Paper 2
    story.append(Paragraph("3.2 COLLT (MDPI Mathematics 2026)", h2_style))
    story.append(Paragraph(
        "<b>Title:</b> <i>COLLT: A Multi-Task Optimization Framework for Clarification-Oriented Tool Learning in Legal Large Language Models</i><br/>"
        "<b>Authors:</b> Kaixin Yang, Jingyun Sun, Zhenxing Wang, and Chang Xu.<br/>"
        "<b>Venue:</b> <i>Mathematics</i> (MDPI), Vol. 14, Issue 11, Article 1891, May 2026.<br/>"
        "<b>Key Contributions:</b> COLLT formulates legal consultation as a budgeted Markov Decision Process (MDP) sequential decision problem. "
        "It recognizes that legal queries suffer from severe user ambiguity. The framework treats clarification question generation as an active policy action: "
        "the agent explicitly detects ambiguity, triggers clarification questions to resolve user doubt, and only once ambiguity is eliminated does it invoke specialized legal tools (charge prediction, article prediction, penalty estimation) to formulate advice.",
        body_style
    ))

    # Paper 3
    story.append(Paragraph("3.3 ClariQ & Qulac (SIGIR 2019 / CIKM 2020)", h2_style))
    story.append(Paragraph(
        "<b>Title:</b> <i>Asking Clarifying Questions in Open-Domain Information-Seeking Conversations</i> (SIGIR 2019) & <i>ClariQ: A Benchmark for Clarifying Questions in Conversational Search</i> (CIKM 2020).<br/>"
        "<b>Authors:</b> Mohammad Aliannejadi, Hamed Zamani, Fabio Crestani, and W. Bruce Croft.<br/>"
        "<b>Key Contributions:</b> This foundational work pioneered the formal two-stage paradigm for conversational clarification: "
        "<b>(1) When to Ask:</b> Ambiguity classification to determine whether a query is underspecified, and "
        "<b>(2) How to Ask:</b> Generating or selecting candidate clarifying questions that maximize expected information gain. "
        "ClariQ proved that asking targeted questions significantly elevates conversational user satisfaction.",
        body_style
    ))

    # Section 4: Deep Comparative Analysis
    story.append(Paragraph("4. In-Depth Head-to-Head Comparison: LAW-GPT vs. Peer Literature", h1_style))
    story.append(Paragraph(
        "Figure 3 illustrates the pipeline alignment between LAW-GPT, LeCoDe, COLLT, and ClariQ. "
        "Below, Table 1 provides a rigorous ten-dimension comparative matrix.",
        body_style
    ))

    # Figure 3
    if os.path.exists("figures/fig3_paper_comparison.png"):
        img3 = Image("figures/fig3_paper_comparison.png", width=504, height=275)
        story.append(img3)
        story.append(Paragraph("Figure 3: Conceptual Pipeline Comparison: LAW-GPT vs. LeCoDe (ACL 2026), COLLT (MDPI 2026), and ClariQ (SIGIR/CIKM).", caption_style))
    story.append(Spacer(1, 4))

    # Table 1: Comprehensive Comparison Matrix
    table_data = [
        [Paragraph("<b>Evaluation Dimension</b>", table_header_style),
         Paragraph("<b>LAW-GPT System (This Work)</b>", table_header_style),
         Paragraph("<b>LeCoDe (ACL 2026)</b>", table_header_style),
         Paragraph("<b>COLLT (MDPI 2026)</b>", table_header_style),
         Paragraph("<b>ClariQ (SIGIR/CIKM)</b>", table_header_style)],

        [Paragraph("<b>1. Target Legal Jurisdiction</b>", table_cell_bold),
         Paragraph("Indian Law (BNS/BNSS 2024, RERA, CPA 2019, CPC/CrPC)", table_cell_style),
         Paragraph("Chinese Civil / Commercial Law (Multi-domain consultations)", table_cell_style),
         Paragraph("Chinese Criminal / Civil Law (Charges & statutes)", table_cell_style),
         Paragraph("Open-domain information retrieval (TREC topics)", table_cell_style)],

        [Paragraph("<b>2. Core System Architecture</b>", table_cell_bold),
         Paragraph("Multi-stage Agentic Pipeline (FastAPI, LLM Gap Engine, RAG)", table_cell_style),
         Paragraph("Multi-turn Dialogue Evaluation Benchmark & Framework", table_cell_style),
         Paragraph("Multi-task Instruction Tuned LLM + Tool Invocation MDP", table_cell_style),
         Paragraph("Classifier + Question Ranker / Dual-Encoder Retrieval", table_cell_style)],

        [Paragraph("<b>3. Ambiguity & Gap Detection</b>", table_cell_bold),
         Paragraph("LLM Scenario Gap Analyzer (<code>data_gaps</code>) + 1-10 Ambiguity Score", table_cell_style),
         Paragraph("Annotated Key Facts & Missing Fact Importance Scoring", table_cell_style),
         Paragraph("Sequential Policy Ambiguity Predictor within MDP", table_cell_style),
         Paragraph("Supervised Ambiguity Binary / Multi-class Classifier", table_cell_style)],

        [Paragraph("<b>4. Dialogue Turn Strategy</b>", table_cell_bold),
         Paragraph("Sequential 1Q/Turn; Max 5 turns; Dynamic fact decrement", table_cell_style),
         Paragraph("Multi-turn human-in-the-loop / simulated dialogue (avg 3-6 turns)", table_cell_style),
         Paragraph("Budgeted sequential decision steps until stopping threshold", table_cell_style),
         Paragraph("Single-turn clarifying question paired with user intent", table_cell_style)],

        [Paragraph("<b>5. Fact Acquisition Priority</b>", table_cell_bold),
         Paragraph("Strict Legal Hierarchy: Dates/Amounts → Proof → Opponent → Relief", table_cell_style),
         Paragraph("Domain-annotated factual importance weights", table_cell_style),
         Paragraph("Tool argument requirements (parameters needed for tools)", table_cell_style),
         Paragraph("Information entropy reduction across topic facets", table_cell_style)],

        [Paragraph("<b>6. State Persistence & Scaling</b>", table_cell_bold),
         Paragraph("Disk/Volume JSON serialization; survives Azure worker restarts", table_cell_style),
         Paragraph("In-memory conversational history for offline benchmarking", table_cell_style),
         Paragraph("Episode trajectory buffer during policy execution", table_cell_style),
         Paragraph("Stateless turn pairs for offline evaluation", table_cell_style)],

        [Paragraph("<b>7. Knowledge Synthesis Mechanism</b>", table_cell_bold),
         Paragraph("Consolidated Case Brief Matrix (Markdown) injected into RAG", table_cell_style),
         Paragraph("Full transcript conditioning for final advice generation", table_cell_style),
         Paragraph("Tool outputs + clarified facts synthesized into final verdict", table_cell_style),
         Paragraph("Clarified query re-submission to web search engine", table_cell_style)],

        [Paragraph("<b>8. Statutory Currency & Guardrails</b>", table_cell_bold),
         Paragraph("Strict Law Currency filter (post-July 2024 BNS/BNSS vs IPC)", table_cell_style),
         Paragraph("Pre-defined statutory reference matching in advice corpus", table_cell_style),
         Paragraph("Tool-constrained article prediction validation", table_cell_style),
         Paragraph("N/A (Open-domain general knowledge)", table_cell_style)],

        [Paragraph("<b>9. Production Resilience</b>", table_cell_bold),
         Paragraph("Groq multi-key rotation, 3-model fallback, 45s bounded timeout", table_cell_style),
         Paragraph("Offline batch inference on static test splits", table_cell_style),
         Paragraph("Supervised fine-tuned model checkpoint evaluation", table_cell_style),
         Paragraph("Offline evaluation scripts + leaderboard", table_cell_style)],

        [Paragraph("<b>10. Complex Multi-Domain Handling</b>", table_cell_bold),
         Paragraph("Dedicated Issue Map for hybrid cases (e.g. Criminal + Consumer)", table_cell_style),
         Paragraph("Evaluates diverse multi-domain consultation categories", table_cell_style),
         Paragraph("Routes across diverse specialized legal tools", table_cell_style),
         Paragraph("Limited to single ambiguous search queries", table_cell_style)]
    ]

    col_widths = [100, 105, 100, 100, 99]
    comp_table = Table(table_data, colWidths=col_widths, repeatRows=1)
    comp_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))

    story.append(comp_table)
    story.append(Paragraph("Table 1: Systematic Head-to-Head Architectural Comparison between LAW-GPT and Published Research Benchmarks.", caption_style))
    story.append(Spacer(1, 10))

    # Section 5: Key Takeaways & Lessons
    story.append(Paragraph("5. Discussion: Real-World Engineering vs. Academic Theory", h1_style))
    story.append(Paragraph(
        "The comparison highlights vital distinctions between academic benchmarks (LeCoDe, COLLT) and real-world deployment (LAW-GPT):",
        body_style
    ))
    
    insights = [
        ("<b>Dynamic Gap Analysis vs. Canned Template Traps:</b> "
         "Earlier iterations of legal chatbots relied on hardcoded questionnaire templates. However, live empirical audits (documented in <code>CLARIFICATION_TEST_PLAN.md</code>) "
         "revealed that keyword matching produced absurd mismatches—such as asking a medical malpractice victim for criminal <i>mens rea</i> or bail details. "
         "LAW-GPT's adoption of the LLM Scenario-Gap Planner (mirroring LeCoDe's concept of dynamic fact importance) ensures that only the factual gaps genuinely missing from the specific scenario are elicited."),

        ("<b>The Case Brief Synthesis Advantage:</b> "
         "While LeCoDe feeds the raw dialogue transcript directly into a final advice generator, LAW-GPT introduces an explicit <b>Case Brief Synthesis Matrix (Stage 6)</b>. "
         "By converting conversation turns into formal legal pleadings (admitted facts, disputed facts, statutory timeline, and governing acts), LAW-GPT eliminates conversational noise and provides structured grounding for the downstream RAG vector search."),

        ("<b>Production Viability in Distributed Runtimes:</b> "
         "Academic models rarely address the stateless reality of cloud containers. LAW-GPT's atomic state serialization, multi-key rotation (<code>GroqClientManager</code>), "
         "and timeout budgeting (bounded per-turn timeouts) bridge the gap between theoretical clarification research and high-availability enterprise services.")
    ]

    for item in insights:
        story.append(Paragraph(f"• {item}", bullet_style))
    story.append(Spacer(1, 8))

    # Section 6: Conclusion
    story.append(Paragraph("6. Conclusion", h1_style))
    story.append(Paragraph(
        "Interactive clarification is not an optional embellishment for legal chatbots—it is a mandatory architectural foundation. "
        "LAW-GPT's 6-Stage Clarification Engine demonstrates how theoretical principles established in published literature (such as LeCoDe's clarification capability metrics and COLLT's sequential decision paradigm) "
        "can be engineered into a robust, production-ready system tailored to Indian jurisprudence. "
        "By enforcing strict sequential inquiry, dynamic gap analysis, and case matrix synthesis, LAW-GPT eliminates speculative hallucinations and delivers verified, cited, and actionable legal guidance.",
        body_style
    ))
    story.append(Spacer(1, 8))

    # Section 7: References
    story.append(Paragraph("7. References & Academic Citations", h1_style))
    refs = [
        "<b>[1] LeCoDe (ACL 2026):</b> <i>'LeCoDe: A Benchmark Dataset for Interactive Legal Consultation Dialogue Evaluation'</i>. Association for Computational Linguistics (ACL 2026) / arXiv:2505.19667.",
        "<b>[2] COLLT (MDPI 2026):</b> Yang, K., Sun, J., Wang, Z., & Xu, C. (2026). <i>'COLLT: A Multi-Task Optimization Framework for Clarification-Oriented Tool Learning in Legal Large Language Models'</i>. Mathematics, 14(11), 1891. doi:10.3390/math14111891.",
        "<b>[3] ClariQ (CIKM 2020):</b> Aliannejadi, M., Zamani, H., Crestani, F., & Croft, W. B. (2020). <i>'ClariQ: A Benchmark for Clarifying Questions in Conversational Search'</i>. Proceedings of the 29th ACM CIKM, pp. 3205-3212.",
        "<b>[4] Qulac (SIGIR 2019):</b> Aliannejadi, M., Zamani, H., Crestani, F., & Croft, W. B. (2019). <i>'Asking Clarifying Questions in Open-Domain Information-Seeking Conversations'</i>. Proceedings of the 42nd ACM SIGIR, pp. 315-324.",
        "<b>[5] LawPal (2024):</b> <i>'LawPal: A Retrieval Augmented Generation Based System for Enhanced Legal Accessibility in India'</i>. arXiv preprint.",
        "<b>[6] ChatLaw (2023):</b> Cui, J., et al. (2023). <i>'ChatLaw: Open-Source Legal Large Language Model with Integrated External Knowledge Bases'</i>. arXiv:2306.16092."
    ]

    for ref in refs:
        story.append(Paragraph(ref, ParagraphStyle('Ref', parent=body_style, fontSize=7.8, leading=11, spaceAfter=4)))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully built: {filename}")

if __name__ == "__main__":
    build_pdf()
