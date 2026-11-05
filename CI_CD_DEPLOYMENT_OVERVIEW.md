# 🚀 LAW-GPT AI: Complete CI/CD & Live Deployment Overview

A simple, short, and complete guide to how LAW-GPT is built, deployed, and where data lives.

---

## 📍 1. Where Everything is Deployed & Live

| Component | Platform / Host | Live URL / Location | Purpose | Cost |
| :--- | :--- | :--- | :--- | :--- |
| **Frontend UI** | **Cloudflare Pages** | **[https://lawgpt-ai.pages.dev](https://lawgpt-ai.pages.dev)** | Universal Conversational Chatbot (Next.js 16, React 19) | **Free** (Unlimited bandwidth) |
| **Backend API** | **Render.com** | **[https://lawgpt-ai-backend.onrender.com](https://lawgpt-ai-backend.onrender.com)** | FastAPI, LangGraph, Advanced Legal Engine (`v3.1.0`) | **Free** (Cloud Web Service) |
| **Cloud Vector DB** | **Zilliz Cloud (Milvus)** | **Configured via `MILVUS_URI`** | Cloud vector search for 3,000+ case precedents & InLegal-BERT embeddings | **Free tier available** |
| **Source Code** | **GitHub** | **[github.com/Knnivedh/lawgpt-backend-live](https://github.com/Knnivedh/lawgpt-backend-live.git)** | Source code, models, and deployment triggers (`main` branch) | **Free** |
| **Verification** | **Playwright** | Local / CI Chromium Runner | Automated multi-mode live testing suite | **Free** |

---

## 🔄 2. Complete CI/CD Pipeline (How Code Goes Live)

```mermaid
flowchart LR
    A["💻 Local Code Edit"] --> B["📤 Git Push to GitHub<br>(main branch)"]
    
    subgraph CD_Backend ["Backend Continuous Deployment (Render.com)"]
        B --> C["Render Auto-Trigger"]
        C --> D["Install Python Dependencies<br>(requirements.txt)"]
        D --> E["Start Uvicorn Server<br>(main:app --port 8001)"]
        E --> F["🟢 Live Backend API<br>lawgpt-ai-backend.onrender.com"]
    end
    
    subgraph Cloud_DB ["Cloud Vector Database (Zilliz Cloud)"]
        F <--> Z["☁️ Zilliz Cloud (Milvus)<br>3,000+ InLegal-BERT Embeddings"]
    end

    subgraph CD_Frontend ["Frontend Continuous Deployment (Cloudflare Pages)"]
        A --> G["Next.js Turbopack Build<br>(npm run build -> /out)"]
        G --> H["Wrangler CLI Deploy<br>(wrangler pages deploy)"]
        H --> I["300+ Global Edge Locations<br>(Zero Cache Staleness)"]
        I --> J["🟢 Live Web App<br>lawgpt-ai.pages.dev"]
    end

    subgraph Verification ["Automated Quality Assurance"]
        F -.-> K["🧪 Playwright E2E Test Suite"]
        J -.-> K
        K --> L["✅ 4-Mode Verified Live<br>(Ask, Judgment, Document, Family)"]
    end
```

---

## 💾 3. Where Data is Stored & Lives

1. **Frontend Assets & Static Cache**:
   * Stored on **Cloudflare's Global Anycast Edge Network** (300+ data centers worldwide).
   * Assets load in < 50ms from the closest geographic edge server to the citizen.

2. **Cloud Vector Database (Zilliz Cloud / Milvus)**:
   * **Zilliz Cloud Cluster**: The native vector database configured to store and index **3,000+ Indian Family Law Cases** with InLegal-BERT (768-dim) dense vector embeddings.
   * **Zero-Downtime Fallback**: If Zilliz credentials are not passed, the system falls back to its bundled in-memory BM25 sparse index so the API never fails.

3. **User Authentication & Session Data**:
   * **JWT Access Tokens**: Encrypted token generated via `/auth/signin` and stored in client browser `localStorage`.
   * **Demo Accounts**: Instant state hydration without waiting on network round-trips.

4. **Uploaded Documents (PDF / DOCX / Evidence)**:
   * **In-Memory Secure Processing**: Documents uploaded via `/judgment-file` are parsed in memory using PyMuPDF / pdfplumber.
   * **BSA Section 63 Evidence Certificate**: Digital hash and metadata generated on the fly for legal admissibility under the Bharatiya Sakshya Adhiniyam, 2023.

---

## ⚡ 4. How to Update & Deploy (Commands)

### To Update Backend:
```bash
cd c:\Users\LOQ\Downloads\Indian-Family-Law-Assistant-repo
git add .
git commit -m "Update legal engine features"
git push myrepo fix/clarification-engine:main
# Render detects push to main branch and redeploys automatically in ~1-2 minutes
```

### To Connect / Update Zilliz Cloud:
In Render Dashboard -> Environment Variables:
- `MILVUS_URI`: `https://in03-xxxx.serverless.gcp-us-west1.cloud.zilliz.com`
- `MILVUS_TOKEN`: Your Zilliz Cloud API token
- `MILVUS_COLLECTION_NAME`: `indian_family_law_cases`

### To Update Frontend:
```bash
cd c:\Users\LOQ\Downloads\ai-legal-assistance-system\vercel_frontend
npm run build
npx wrangler pages deploy out --project-name=lawgpt-ai --branch=main --commit-dirty=true
# Deploys instantly to https://lawgpt-ai.pages.dev in ~10 seconds
```

### To Run Live Verification:
```bash
python C:\Users\LOQ\.gemini\antigravity\brain\2b0f4dd3-40cd-4014-8a58-4053543a6260\scratch\verify_universal_chatbot.py
# Runs Playwright across all 4 modes on live production URL
```
