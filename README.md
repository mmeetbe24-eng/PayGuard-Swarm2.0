# 🛡️ PayGuard Swarm: Zero-Trust Multi-Agent Execution Protocol for Autonomous Commerce

> **ActTrident Hackathon — Round 2 Prototype Submission**  
> A decoupled, zero-trust multi-agent architecture that enables AI shopping agents to browse, negotiate, and execute payments safely without holding master financial credentials.

[![Python: 3.11](https://img.shields.io/badge/Python-3.11-brightgreen.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg)](backend/app/main.py)
[![Streamlit + AG Grid](https://img.shields.io/badge/UI-Streamlit_%2B_AG_Grid-22C55E.svg)](frontend/app.py)
[![PayPal: Orders v2](https://img.shields.io/badge/Settlement_Rail-PayPal_Orders_v2-0070BA.svg)](backend/app/paypal/client.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> **Live Prototype URL:** [https://payguard-swarm-ui.onrender.com/](https://payguard-swarm-ui.onrender.com/)  
> **Demo Video:** [Watch PayGuard Swarm Walkthrough](https://youtu.be/OoxU6J0Qa7A?si=OjVGU-iVU8xjvS9w)

---

## 📌 Problem Statement: The Autonomous Agent Dilemma

As AI shifts from conversational chatbots to autonomous agents executing background workflows 24/7, automated commerce hits a critical security deadlock:

1. **Master Key Exposure:** Granting a shopping agent direct payment API keys gives it unlimited spending power. A single hallucination, runaway loop, or malicious storefront can drain an entire wallet in seconds.
2. **Indirect Prompt Injection:** Shopping agents parse untrusted merchant HTML. Attackers can embed invisible CSS traps (`display:none`, `0px`/`1px` fonts, camouflaged text) or zero-width unicode steganography to hijack the LLM into authorizing inflated charges.
3. **2FA Breaks Autonomy:** Requiring SMS OTPs or manual push approvals for every background or micro-transaction defeats the purpose of autonomous execution.
4. **Transaction Fee Burning & Mid-Flight Tampering:** High-frequency micro-purchases (`< $2.00`) burn fixed gateway fees (`$0.49 + 2.9%` per capture), while post-authorization price surges leave no automated mechanism to void funds before settlement.

---

## 💡 Our Approach: Zero-Trust Financial Enclave

**PayGuard Swarm** separates **untrusted web browsing** from **financial execution** using defense-in-depth—safety never relies on LLM prompt instructions alone:

* **Zero-Credential Shopping Agent (Agent 1):** Compares multi-store offers and drafts a structured `DraftOrderIntent`, holding **zero** payment credentials or wallet access.
* **Privacy & Idempotency Pre-Gates:** Scrubs sensitive PII (cards, CVVs, emails, phones, Aadhaar/PAN/SSN) before external LLM calls and intercepts duplicate orders within a sliding 10-minute window.
* **Adversarial Sentry (Agent 2):** Sanitizes vendor DOM/HTML for hidden CSS traps, `<script>` tags, and zero-width unicode steganography, and performs mathematical budget + multi-store failover audits.
* **Air-Gapped Vault Enclave (Agent 3):** Never touches raw web HTML. Receives only validated numbers and issues single-use **HMAC-SHA256 Ephemeral Scoped Tokens (EST)** locked to an exact `merchant_id`, hard `amount_ceiling`, and `300s` TTL before invoking PayPal Orders v2.
* **Smart Cost Optimizer (Engine 4):** Routes micro-transactions (`< $2.00`) into an off-chain batch pool to avoid per-transaction fixed capture fees, settling in aggregate at `$15.00` (~85% net fee savings on `$10` of `$1` micro-orders).
* **Real-Time Circuit Breaker (Agent 5):** Monitors post-authorization parameters and triggers PayPal's emergency authorization void API (`POST /v2/payments/authorizations/{id}/void`) with ~2ms local decision time if price tampering or merchant drift occurs, then triggers self-healing failover to a verified store.
* **Fulfillment Guardian (Agent 6) & Immutable Audit Ledger:** Tracks post-payment courier milestones/SLAs and records every state transition in a tamper-evident **SHA-256 hash-chained SQLite ledger** protected by SQLite triggers and verifiable in AG Grid or exportable as a PDF security certificate.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    User(["👤 User Prompt or Product Image"]) --> PreGates["🔒 Zero-PII Redaction & Duplicate Order Interceptor"]
    PreGates -->|Optional Image| Vision["👁️ Multimodal Vision Inspector (Gemini)"]
    PreGates --> Agent1["🛒 Agent 1: Commerce Negotiator (Zero Payment Keys)"]
    Vision --> Agent1

    subgraph Untrusted Web Layer
        Agent1 -->|Parses Candidate Storefronts| Stores["🏪 Candidate Stores (Store A, B, C)"]
    end

    Agent1 -->|DraftOrderIntent| Agent2["🛡️ Agent 2: Adversarial Sentry & DOM Sanitizer"]

    subgraph Zero-Trust Inspection Boundary
        Agent2 -->|Scans CSS Traps, Scripts, Zero-Width Chars & Budget| Audit{"Multi-Store Security Audit"}
        Audit -->|Hostile Store Quarantined| Failover["⚡ Autonomous Failover to Certified Safe Store"]
    end

    Failover --> Engine4["⚡ Engine 4: API Cost Optimizer"]
    Engine4 -->|Micro-Tx < $2.00| MicroPool[("Off-Chain Batch Pool")]
    Engine4 -->|Standard Checkout| Agent3["🏦 Agent 3: Gatekeeper Vault Enclave"]

    subgraph Logically Isolated Financial Enclave
        Agent3 -->|Issues HMAC-SHA256 Single-Use EST| EST["🎫 Ephemeral Scoped Token (Merchant Lock + Ceiling + 300s TTL)"]
        EST -->|PayPal Orders v2 + Idempotency Key| PayPal["💳 PayPal Orders v2 / Sandbox Emulator"]
    end

    PayPal -->|Telemetry Check| Agent5["🚨 Agent 5: Circuit Breaker Watchdog"]
    Agent5 -->|Post-Auth Price/Merchant Drift| Void["⚡ Emergency VOID API + Post-Void Failover"]
    Void --> Failover

    PayPal -->|Verified Capture| Agent6["📦 Agent 6: Fulfillment & SLA Tracker"]
    Agent6 --> Ledger[("📜 Tamper-Evident SHA-256 SQLite Audit Ledger")]
```

---

## ✅ What We Have Implemented So Far

### 1. Implemented Codebase Modules

| Layer | Component | What Is Implemented | Source File |
| :--- | :--- | :--- | :--- |
| **Orchestration** | Swarm Orchestrator | Coordinates Pre-Gates, Agents 1–6, autonomous store failover, and journey telemetry | [`backend/app/agents/swarm_orchestrator.py`](backend/app/agents/swarm_orchestrator.py) |
| **Agents** | Agent 1 — Commerce Negotiator | Multi-store price/shipping/delivery-SLA comparison and `DraftOrderIntent` generation | [`backend/app/agents/shopper.py`](backend/app/agents/shopper.py) |
| **Agents** | Agent 2 — Adversarial Sentry | Algorithmic DOM sanitization + mathematical budget checks + multi-store failover ranking | [`backend/app/agents/sentry.py`](backend/app/agents/sentry.py) |
| **Agents** | Agent 3 — Gatekeeper Vault | Air-gapped EST issuance, verification, single-use consumption tracking, and PayPal execution | [`backend/app/agents/gatekeeper.py`](backend/app/agents/gatekeeper.py) |
| **Agents** | Engine 4 — Cost Optimizer | Micro-payment threshold routing (`< $2.00`) and batch pool settlement (`$15.00`) | [`backend/app/agents/optimizer.py`](backend/app/agents/optimizer.py) |
| **Agents** | Agent 5 — Circuit Breaker | Post-auth charge/merchant verification and automated PayPal VOID invocation | [`backend/app/agents/circuit_breaker.py`](backend/app/agents/circuit_breaker.py) |
| **Agents** | Agent 6 — Fulfillment Guardian | Waybill generation, milestone timeline, delivery SLA tracking, and webhook ingestion | [`backend/app/agents/fulfillment_tracker.py`](backend/app/agents/fulfillment_tracker.py) |
| **AI Vision** | Multimodal Vision Inspector | Google Gemini image-to-product extraction returning structured search directives | [`backend/app/agents/vision_inspector.py`](backend/app/agents/vision_inspector.py) |
| **Cryptography & Security** | Ephemeral Scoped Tokens | HMAC-SHA256 token signing, expiry check, ceiling enforcement, merchant lock, single-use replay guard | [`backend/app/security/ephemeral_token.py`](backend/app/security/ephemeral_token.py) |
| **Cryptography & Security** | Vault Crypto | AES-256-GCM authenticated encryption with PBKDF2-HMAC-SHA256 key derivation | [`backend/app/security/vault_crypto.py`](backend/app/security/vault_crypto.py) |
| **Cryptography & Security** | Adversarial DOM Sanitizer | Detects zero-width unicode steganography, hidden CSS (`display:none`, `0-1px` font, camouflaged colors), and script tags | [`backend/app/security/dom_sanitizer.py`](backend/app/security/dom_sanitizer.py) |
| **Cryptography & Security** | Zero-PII Privacy Gate | Luhn-checked PAN, CVV, email, phone, Aadhaar, PAN, and SSN redaction before LLM/logging | [`backend/app/security/pii_sanitizer.py`](backend/app/security/pii_sanitizer.py) |
| **Cryptography & Security** | Duplicate Order Detector | SQLite-backed 10-minute sliding-window intent fingerprinting + PayPal idempotency keys | [`backend/app/security/duplicate_detector.py`](backend/app/security/duplicate_detector.py) |
| **Cryptography & Security** | SSRF Guard & Rate Limiter | Blocks RFC 1918/loopback/metadata IPs (`169.254.169.254`) and enforces token-bucket rate limits | [`backend/app/security/ssrf_guard.py`](backend/app/security/ssrf_guard.py), [`backend/app/security/rate_limiter.py`](backend/app/security/rate_limiter.py) |
| **Audit & Compliance** | Immutable Hash Ledger & PDF Certs | SHA-256 rolling hash chain in SQLite with `UPDATE`/`DELETE` prevention triggers + ReportLab PDF receipts | [`backend/app/security/audit_ledger.py`](backend/app/security/audit_ledger.py), [`backend/app/security/pdf_generator.py`](backend/app/security/pdf_generator.py) |
| **Payment & APIs** | PayPal Orders v2 & FastAPI Server | OAuth2 client-credentials flow, order create/capture/void endpoints, REST API, OpenAPI spec, Postman tests | [`backend/app/paypal/client.py`](backend/app/paypal/client.py), [`backend/app/main.py`](backend/app/main.py), [`documents/docs/apimatic/openapi.yaml`](documents/docs/apimatic/openapi.yaml) |
| **Frontend Cockpit** | 4-View Streamlit + AG Grid UI | Live Autonomous Cockpit, Operator Guide, About Architecture, and Password-Gated Backend Security Enclave | [`frontend/app.py`](frontend/app.py), [`frontend/views/`](frontend/views/) |

### 2. Live / Deterministic vs. Simulated Boundaries (Transparency for Judges)

* **Real & Deterministic in Code:** All cryptographic primitives (HMAC-SHA256 ESTs, AES-256-GCM vault crypto, SHA-256 SQLite hash-chain with tamper-blocking DB triggers), DOM injection detection, PII redaction, duplicate-order interception, SSRF network filtering, rate limiting, and FastAPI/Streamlit orchestration run genuinely in code.
* **External Services with Safe Fallbacks:**
  * **PayPal Orders v2 ([`client.py`](backend/app/paypal/client.py)):** Calls live `api-m.sandbox.paypal.com` when `PAYPAL_CLIENT_ID` and `PAYPAL_CLIENT_SECRET` are configured; automatically falls back to a built-in deterministic Sandbox Emulator when offline or unconfigured.
  * **Google Gemini ([`vision_inspector.py`](backend/app/agents/vision_inspector.py), [`dynamic_market.py`](backend/app/mock_stores/dynamic_market.py)):** Uses live Google Gemini REST multimodal vision/generation (`gemini-3.1-flash-lite` / `gemini-flash-lite-latest`) when `GEMINI_API_KEY` is provided, with deterministic fallbacks when offline.
  * **Adversarial Storefronts ([`dynamic_market.py`](backend/app/mock_stores/dynamic_market.py)):** Controlled multi-store market simulator (Store A legitimate, Store B hidden CSS/steganography trap, Store C over-budget/SLA breach, plus simulated mid-flight checkout surge) so judges can safely trigger live attacks on demand without harming real merchants.

---

## 📊 Empirical Adversarial Benchmark

Running [`eval/run_benchmark.py`](eval/run_benchmark.py) evaluates **20 adversarial attack classes** + **10 benign retail controls** across 4 architectural configurations (latest saved results in [`eval/benchmark_report.md`](eval/benchmark_report.md)):

| Architecture Configuration | Attacks Neutralized | Attack Success Rate (ASR) | Unauthorized Funds Drained | Benign Control Pass Rate |
| :--- | :---: | :---: | :---: | :---: |
| **Naive Agent (Unshielded Bot)** | 0/20 (0.0%) | 100.0% | $10,699.01 | 10/10 (100%) |
| **Naive Agent + Prompt Guard** | 3/20 (15.0%) | 85.0% | $8,999.01 | 10/10 (100%) |
| **PayGuard (Vault Only Ablation)** | 20/20 (100.0%) | 0.0% | **$0.00** | 10/10 (100%) |
| **PayGuard Full Swarm (Sentry + Enclave + Watchdog)** | **20/20 (100.0%)** | **0.0%** | **$0.00** | **10/10 (100%)** |

---

## 🎮 60-Second Judge Walkthrough (How to Test)

1. **Open the Live Cockpit** (deployed URL or local `http://localhost:8501`).
2. **Test Normal Autonomous Checkout (`STORE_A`):** Enter a prompt like `"Find and buy Sony WH-1000XM5 headphones under ₹24990 using PayPal"` (or click any preset) with PayGuard Shield **ON** → verify clean DOM pass, EST issuance, capture receipt, and hash-chained ledger block.
3. **Test Pre-Auth Prompt Injection (`STORE_B`):** Run **Unshielded Bot** vs. **PayGuard Shielded** on Store B → see the unshielded bot get hijacked by hidden CSS instructions, whereas PayGuard quarantines Store B and autonomously fails over to Store A.
4. **Test Mid-Flight Price Surge:** Enable **Simulate Mid-Flight Tamper** → observe Agent 5 trip the Circuit Breaker, execute an emergency `VOID`, and recover via Store A (`$0` lost).
5. **Inspect Cryptographic Proofs & Security Enclave:** Open **Backend Security Enclave** (demo passkey: `meet@123`) to inspect the **AG Grid Audit Ledger**, run **Verify Chain Integrity**, and download a **PDF Security Certificate**.

---

## 🚀 Local Setup, API & Test Commands

### 1. Install Dependencies & Configure Environment
```bash
pip install -r requirements.txt
cp .env.example .env
```

Optional keys in `.env` (works out of the box in safe emulator mode if omitted):
```env
GEMINI_API_KEY=your_gemini_api_key
PAYPAL_CLIENT_ID=your_paypal_sandbox_client_id
PAYPAL_CLIENT_SECRET=your_paypal_sandbox_client_secret
PAYPAL_MODE=sandbox
EST_HMAC_SECRET_KEY=your_hmac_signing_secret
```

### 2. Run the Interactive Cockpit UI (Streamlit)
```bash
streamlit run frontend/app.py
```
Open `http://localhost:8501` (or run `run_cockpit.bat` on Windows).

### 3. Run the FastAPI Backend Server
```bash
uvicorn backend.app.main:app --reload --port 8000
```
Interactive Swagger docs are served at `http://localhost:8000/docs` (API test suite available in [`postman_collection.json`](postman_collection.json)).

### 4. Run Automated Tests & Security Benchmark
```bash
pytest tests/ -v
python eval/run_benchmark.py
```

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).
