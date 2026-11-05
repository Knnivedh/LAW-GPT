import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Set dark theme styling
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

def create_pipeline_diagram(filename='court_pipeline_architecture.png'):
    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=300)
    fig.patch.set_facecolor('#0f172a')
    ax.set_facecolor('#0f172a')
    ax.axis('off')

    # Color palette
    c_blue = '#3b82f6'
    c_sky = '#38bdf8'
    c_emerald = '#10b981'
    c_amber = '#f59e0b'
    c_purple = '#8b5cf6'
    c_rose = '#f43f5e'
    c_slate = '#334155'
    c_light_slate = '#1e293b'

    # Title
    ax.text(6.0, 6.1, 'LAW-GPT: END-TO-END COURT CLASH RAG & MULTI-AGENT PIPELINE', 
            fontsize=13, fontweight='bold', color='#f8fafc', ha='center')

    # Box 1: User Input
    box_user = patches.FancyBboxPatch((0.2, 3.8), 2.0, 1.6, boxstyle="round,pad=0.1", 
                                      ec=c_sky, fc=c_light_slate, lw=2)
    ax.add_patch(box_user)
    ax.text(1.2, 4.9, '1. USER CASE INPUT', fontsize=9, fontweight='bold', color=c_sky, ha='center')
    ax.text(1.2, 4.3, 'Facts, FIR, Charge Sheet,\nContracts, or Bail Petition', 
            fontsize=7.5, color='#cbd5e1', ha='center')

    # Box 2: LAYA System 1 Triage
    box_laya = patches.FancyBboxPatch((2.6, 3.8), 2.2, 1.6, boxstyle="round,pad=0.1", 
                                      ec=c_emerald, fc=c_light_slate, lw=2)
    ax.add_patch(box_laya)
    ax.text(3.7, 4.9, '2. LAYA S1 TRIAGE', fontsize=9, fontweight='bold', color=c_emerald, ha='center')
    ax.text(3.7, 4.3, '< 0.1ms Deterministic\nTrie & Regex Section Filter\n(BNS/IPC, CrPC, BSA)', 
            fontsize=7.5, color='#cbd5e1', ha='center')

    # Box 3: Hybrid Retrieval
    box_ret = patches.FancyBboxPatch((5.2, 3.8), 2.2, 1.6, boxstyle="round,pad=0.1", 
                                     ec=c_blue, fc=c_light_slate, lw=2)
    ax.add_patch(box_ret)
    ax.text(6.3, 4.9, '3. HYBRID RETRIEVAL', fontsize=9, fontweight='bold', color=c_blue, ha='center')
    ax.text(6.3, 4.3, 'Zilliz Cloud Milvus (Dense)\n97,411 Judgments +\nLocal BM25 (Sparse Statutes)', 
            fontsize=7.5, color='#cbd5e1', ha='center')

    # Box 4: Neural Cross-Encoder
    box_ce = patches.FancyBboxPatch((7.8, 3.8), 2.1, 1.6, boxstyle="round,pad=0.1", 
                                    ec=c_purple, fc=c_light_slate, lw=2)
    ax.add_patch(box_ce)
    ax.text(8.85, 4.9, '4. CROSS-ENCODER', fontsize=9, fontweight='bold', color=c_purple, ha='center')
    ax.text(8.85, 4.3, 'ms-marco-MiniLM-L-6-v2\n384-token pair rescoring\nGating: >6.0 / >5.0 / >4.0', 
            fontsize=7.5, color='#cbd5e1', ha='center')

    # Box 5: Judicial Authority Reranker
    box_auth = patches.FancyBboxPatch((10.3, 3.8), 2.1, 1.6, boxstyle="round,pad=0.1", 
                                      ec=c_amber, fc=c_light_slate, lw=2)
    ax.add_patch(box_auth)
    ax.text(11.35, 4.9, '5. AUTHORITY RERANK', fontsize=8.5, fontweight='bold', color=c_amber, ha='center')
    ax.text(11.35, 4.3, 'Supreme Court: +4.0\nStatute Provision: +3.0\nHigh Court: +2.0', 
            fontsize=7.5, color='#cbd5e1', ha='center')

    # Bottom Multi-Agent Debate Arena
    arena_box = patches.FancyBboxPatch((0.2, 0.4), 12.2, 2.7, boxstyle="round,pad=0.15", 
                                       ec=c_rose, fc='#111827', lw=2)
    ax.add_patch(arena_box)
    ax.text(6.3, 2.8, '6. THE 8-LAYER ADVERSARIAL COURTROOM DEBATE ARENA', 
            fontsize=10.5, fontweight='bold', color=c_rose, ha='center')

    # Sub-agents boxes
    agents = [
        ('L1: Issue Framer', 'Constitutional &\nStatutory Blueprint', c_sky),
        ('L2: Advocate A', 'Prosecution / Petitioner\nAffirmative Case', '#60a5fa'),
        ('L3: Advocate B', 'Defense / Enforcement\nProcedural Demurrer', '#f87171'),
        ('L4: Evidence Registrar', 'Verified Cloud Citations\n& Canonical Statutes', c_amber),
        ('L5: Cross-Examiner', 'Judicial Interrogation\nof Broken Evidence Links', c_purple),
        ('L6: Bench Deliberation', 'Stare Decisis Synthesis\nBench Strength Balancing', '#34d399'),
        ('L7: Operative Decree', 'Decisive Yes/No Ruling\n(Acquittal / Conviction / Bail)', c_emerald),
        ('L8: Risk Calibration', 'Statutory Limitation &\nAppellate Exposure', '#fbbf24'),
    ]

    for i, (name, desc, col) in enumerate(agents):
        x = 0.45 + (i * 1.48)
        y = 0.65
        abox = patches.FancyBboxPatch((x, y), 1.35, 1.8, boxstyle="round,pad=0.08", 
                                      ec=col, fc=c_light_slate, lw=1.2)
        ax.add_patch(abox)
        ax.text(x + 0.675, y + 1.45, name, fontsize=7.2, fontweight='bold', color=col, ha='center')
        ax.text(x + 0.675, y + 0.75, desc, fontsize=6.2, color='#e2e8f0', ha='center')

    # Draw Connecting Arrows (top pipeline)
    arrow_props = dict(arrowstyle="->,head_width=0.3,head_length=0.4", color='#64748b', lw=1.5)
    ax.annotate('', xy=(2.6, 4.6), xytext=(2.2, 4.6), arrowprops=arrow_props)
    ax.annotate('', xy=(5.2, 4.6), xytext=(4.8, 4.6), arrowprops=arrow_props)
    ax.annotate('', xy=(7.8, 4.6), xytext=(7.4, 4.6), arrowprops=arrow_props)
    ax.annotate('', xy=(10.3, 4.6), xytext=(9.9, 4.6), arrowprops=arrow_props)

    # Downward Arrow to Multi-Agent Arena
    ax.annotate('', xy=(6.3, 3.1), xytext=(6.3, 3.8), 
                arrowprops=dict(arrowstyle="->,head_width=0.4,head_length=0.5", color=c_emerald, lw=2))

    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 6.5)
    plt.tight_layout()
    plt.savefig(filename, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"Pipeline diagram created at: {filename}")

def create_laya_timing_diagram(filename='laya_timing_comparison.png'):
    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
    fig.patch.set_facecolor('#0f172a')
    ax.set_facecolor('#0f172a')

    stages = [
        'Domain & Section Triage',
        'Statutory Abbreviation Mapping',
        'Search Space Filtering',
        'Total Pre-Processing Latency'
    ]

    traditional_llm = [4500, 3200, 2800, 10500]  # in milliseconds
    laya_system_1 = [0.08, 0.05, 0.04, 0.17]     # in milliseconds

    y = np.arange(len(stages))
    height = 0.35

    rects1 = ax.barh(y + height/2, traditional_llm, height, label='Generic LLM Router (Prompt & Wait)', color='#ef4444')
    rects2 = ax.barh(y - height/2, laya_system_1, height, label='LAYA S1 Fast Triage (Trie & Regex)', color='#10b981')

    ax.set_xlabel('Latency in Milliseconds (Log Scale)', fontsize=10, color='#f8fafc', labelpad=8)
    ax.set_title('LATENCY BENCHMARK: LAYA System 1 (<0.1ms) vs Generic LLM Routing (~10s)', 
                 fontsize=11.5, fontweight='bold', color='#38bdf8', pad=12)
    ax.set_yticks(y)
    ax.set_yticklabels(stages, fontsize=9, color='#e2e8f0')
    ax.set_xscale('log')
    ax.tick_params(colors='#94a3b8')
    ax.grid(axis='x', linestyle='--', alpha=0.3, color='#475569')

    # Annotate speedup
    for i in range(len(stages)):
        speedup = traditional_llm[i] / max(laya_system_1[i], 0.01)
        ax.text(20, y[i] - height/2, f"  {speedup:,.0f}X FASTER ({laya_system_1[i]} ms)", 
                va='center', fontsize=8, fontweight='bold', color='#34d399')
        ax.text(traditional_llm[i] * 1.15, y[i] + height/2, f" {traditional_llm[i]/1000:.1f} s", 
                va='center', fontsize=8, color='#fca5a5')

    ax.legend(facecolor='#1e293b', edgecolor='#475569', labelcolor='#f8fafc', loc='lower right')
    ax.set_xlim(0.01, 50000)
    plt.tight_layout()
    plt.savefig(filename, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"LAYA timing diagram created at: {filename}")

if __name__ == '__main__':
    create_pipeline_diagram()
    create_laya_timing_diagram()
