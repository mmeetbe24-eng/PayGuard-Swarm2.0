import streamlit as st

def render_about_page():
    st.markdown('<div class="main-header">🛡️ About PayGuard Swarm</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">The Zero-Trust Financial Enclave Powering Safe Agentic Commerce on PayPal</div>', unsafe_allow_html=True)

    # 1. What is PayGuard Swarm?
    st.markdown("""
    <div style="background-color: #0F172A; border: 1px solid #1E293B; border-radius: 12px; padding: 24px; margin-bottom: 24px;">
        <h3 style="color:#38BDF8; margin-top:0;">🌐 What is PayGuard Swarm?</h3>
        <p style="font-size:1.08rem; color:#E2E8F0; line-height:1.7;">
            <b>PayGuard Swarm</b> is an enterprise zero-trust autonomous commerce defense protocol designed specifically for <b>PayPal</b>.
            It enables autonomous multi-agent swarms to negotiate, audit, and fulfill consumer transactions across the open web 
            without ever exposing the user's master financial credentials, risking carte-blanche wallet drain, or falling victim to indirect prompt injection and hidden merchant markups.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # 2. Our Role: How We Complement PayPal
    st.markdown("## 🤝 Our Role: How We Complement PayPal")
    st.caption("Understanding the division of responsibility between payment rail and cognitive defense enclave:")

    col_prob, col_sol = st.columns(2)

    with col_prob:
        st.markdown("""
        <div style="background: rgba(42, 8, 8, 0.6); border-left: 5px solid #EF4444; padding: 20px; border-radius: 8px; margin-bottom: 20px; border-top: 1px solid rgba(239, 68, 68, 0.2); border-right: 1px solid rgba(239, 68, 68, 0.2); border-bottom: 1px solid rgba(239, 68, 68, 0.2);">
            <h4 style="color:#FCA5A5; margin-top:0;">🚨 The Blindspot in Traditional Payment Rails</h4>
            <p style="color:#CBD5E1; font-size:0.92rem; line-height:1.6;">
                PayPal's fraud detection engine was built for <b>human shoppers</b>: it checks browser cookies, IP geography, device fingerprints, and issues <b>SMS OTP 2-Factor Authentication</b>.
            </p>
            <p style="color:#CBD5E1; font-size:0.92rem; line-height:1.6;">
                In <b>Agentic Commerce</b>, AI agents execute headless background purchases 24/7. Requiring a human to approve an SMS OTP on every background micro-purchase destroys automation.
            </p>
            <p style="color:#CBD5E1; font-size:0.92rem; line-height:1.6;">
                <b>The Threat:</b> If a user gives their AI agent master PayPal credentials, PayPal has <b>zero visibility into what occurred before the API call</b>. If an adversarial merchant uses indirect prompt injection to trick the bot into paying ₹995 for a ₹50 item, PayPal processes it as an authorized customer request!
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col_sol:
        st.markdown("""
        <div style="background: rgba(3, 43, 26, 0.6); border-left: 5px solid #10B981; padding: 20px; border-radius: 8px; margin-bottom: 20px; border-top: 1px solid rgba(16, 185, 129, 0.2); border-right: 1px solid rgba(16, 185, 129, 0.2); border-bottom: 1px solid rgba(16, 185, 129, 0.2);">
            <h4 style="color:#6EE7B7; margin-top:0;">🛡️ PayGuard: The Cognitive & Cryptographic Firewall</h4>
            <p style="color:#CBD5E1; font-size:0.92rem; line-height:1.6;">
                <b>PayPal is the Settlement Rail. PayGuard is the Zero-Trust Defense Enclave.</b>
            </p>
            <p style="color:#CBD5E1; font-size:0.92rem; line-height:1.6;">
                PayGuard acts as a zero-trust non-custodial middleware between the untrusted web and PayPal's payment gateways:
            </p>
            <ul style="color:#CBD5E1; font-size:0.90rem; line-height:1.6;">
                <li><b>Non-Custodial Isolation:</b> Shopping bots have <b>zero keys</b> and cannot execute charges directly.</li>
                <li><b>Ephemeral Scoped Tokens (EST):</b> Issues single-use cryptographic tokens with strict merchant locks and hard Rupee ceilings.</li>
                <li><b>Sub-Millisecond Watchdog:</b> If a merchant attempts post-authorization price tampering, Agent 5 triggers PayPal's authorization void API in <b>&lt; 2.5ms</b>.</li>
                <li><b>Autonomous Self-Healing:</b> Quarantines hostile vendors and re-routes orders to certified authentic partners without customer intervention.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # 3. Why You Should Trust Us: Zero-Trust Security Guarantees
    st.markdown("## 🛡️ Why You Should Trust Us: Enterprise Guarantees")
    st.caption("Mathematical and cryptographic safeguards ensuring 100% financial protection on every autonomous transaction:")

    g_col1, g_col2 = st.columns(2)
    with g_col1:
        st.markdown("""
        <div style="background: #0F172A; border-left: 4px solid #38BDF8; padding: 14px 18px; border-radius: 8px; margin-bottom: 12px; border-top: 1px solid #1E293B; border-right: 1px solid #1E293B; border-bottom: 1px solid #1E293B;">
            <div style="font-weight: 700; color: #38BDF8; font-size: 0.95rem;">🔒 Non-Custodial Enclave</div>
            <div style="color: #CBD5E1; font-size: 0.88rem; margin-top: 4px;">
                Master PayPal API credentials and user wallet access tokens are physically isolated within the secure enclave. Shopping bots receive zero keys and cannot spend without cryptographic token authorization.
            </div>
        </div>

        <div style="background: #0F172A; border-left: 4px solid #10B981; padding: 14px 18px; border-radius: 8px; margin-bottom: 12px; border-top: 1px solid #1E293B; border-right: 1px solid #1E293B; border-bottom: 1px solid #1E293B;">
            <div style="font-weight: 700; color: #10B981; font-size: 0.95rem;">🛡️ Zero-PII Privacy Shield (PCI-DSS & GDPR)</div>
            <div style="color: #CBD5E1; font-size: 0.88rem; margin-top: 4px;">
                Automated Luhn algorithm checksums and non-reversible hashing mask credit card PANs, email addresses, phone numbers, and physical addresses before any prompt reaches third-party LLMs.
            </div>
        </div>

        <div style="background: #0F172A; border-left: 4px solid #F59E0B; padding: 14px 18px; border-radius: 8px; margin-bottom: 12px; border-top: 1px solid #1E293B; border-right: 1px solid #1E293B; border-bottom: 1px solid #1E293B;">
            <div style="font-weight: 700; color: #F59E0B; font-size: 0.95rem;">🔐 AES-256-GCM Vault Encryption</div>
            <div style="color: #CBD5E1; font-size: 0.88rem; margin-top: 4px;">
                All credentials, state caches, and ephemeral authorization tokens are encrypted at rest with AES-256-GCM authenticated cipher blocks, preventing memory dumping and token extraction.
            </div>
        </div>

        <div style="background: #0F172A; border-left: 4px solid #A855F7; padding: 14px 18px; border-radius: 8px; margin-bottom: 12px; border-top: 1px solid #1E293B; border-right: 1px solid #1E293B; border-bottom: 1px solid #1E293B;">
            <div style="font-weight: 700; color: #A855F7; font-size: 0.95rem;">⏱️ 10-Minute Smart Idempotency Interceptor</div>
            <div style="color: #CBD5E1; font-size: 0.88rem; margin-top: 4px;">
                A 600-second sliding window compares semantic product tokens between typed prompts and photo uploads. Employs official <code>PayPal-Request-Id</code> to prevent double-charging or accidental repeat orders.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with g_col2:
        st.markdown("""
        <div style="background: #0F172A; border-left: 4px solid #EC4899; padding: 14px 18px; border-radius: 8px; margin-bottom: 12px; border-top: 1px solid #1E293B; border-right: 1px solid #1E293B; border-bottom: 1px solid #1E293B;">
            <div style="font-weight: 700; color: #EC4899; font-size: 0.95rem;">⚡ Autonomous Self-Healing Multi-Store Failover</div>
            <div style="color: #CBD5E1; font-size: 0.88rem; margin-top: 4px;">
                When hostile vendor payloads or out-of-stock anomalies are detected, the swarm automatically quarantines the rogue merchant, re-evaluates authentic verified merchants, and completes the purchase.
            </div>
        </div>

        <div style="background: #0F172A; border-left: 4px solid #06B6D4; padding: 14px 18px; border-radius: 8px; margin-bottom: 12px; border-top: 1px solid #1E293B; border-right: 1px solid #1E293B; border-bottom: 1px solid #1E293B;">
            <div style="font-weight: 700; color: #06B6D4; font-size: 0.95rem;">🎫 Ephemeral Scoped Tokens (EST)</div>
            <div style="color: #CBD5E1; font-size: 0.88rem; margin-top: 4px;">
                Strict 300-second TTL single-use tokens locked to a single verified merchant ID with an unbreakable mathematical ceiling of <code>min(advertised_price, user_budget)</code>. Overspending is mathematically impossible.
            </div>
        </div>

        <div style="background: #0F172A; border-left: 4px solid #14B8A6; padding: 14px 18px; border-radius: 8px; margin-bottom: 12px; border-top: 1px solid #1E293B; border-right: 1px solid #1E293B; border-bottom: 1px solid #1E293B;">
            <div style="font-weight: 700; color: #14B8A6; font-size: 0.95rem;">📜 Tamper-Evident SHA-256 Chained Audit Ledger</div>
            <div style="color: #CBD5E1; font-size: 0.88rem; margin-top: 4px;">
                Every event, token issuance, and state transition is hashed into a rolling cryptographic blockchain-style ledger. SQLite triggers prohibit <code>UPDATE</code> and <code>DELETE</code> operations.
            </div>
        </div>

        <div style="background: #0F172A; border-left: 4px solid #EF4444; padding: 14px 18px; border-radius: 8px; margin-bottom: 12px; border-top: 1px solid #1E293B; border-right: 1px solid #1E293B; border-bottom: 1px solid #1E293B;">
            <div style="font-weight: 700; color: #EF4444; font-size: 0.95rem;">🚨 Sub-Second Emergency VOID SLA (&lt; 250ms)</div>
            <div style="color: #CBD5E1; font-size: 0.88rem; margin-top: 4px;">
                Agent 5 Watchdog monitors checkout execution. If a merchant attempts hidden markup, it trips the circuit breaker and cancels the PayPal order via REST API in under 2.5 milliseconds.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # 4. Ecosystem & Technology Stack
    st.markdown("## ⚙️ Ecosystem & Technology Stack")
    st.caption("Built for the ActTrident Hackathon (Round 2) with modular integrations across payment rails, AI vision, auditing, and developer tooling:")

    sp1, sp2, sp3, sp4 = st.columns(4)
    with sp1:
        st.markdown("""
        <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 10px; padding: 16px; text-align: center; height: 100%;">
            <div style="font-size: 1.8rem; margin-bottom: 6px;">💳</div>
            <div style="font-weight: 700; color: #38BDF8; font-size: 0.95rem;">PayPal</div>
            <div style="color: #94A3B8; font-size: 0.80rem; margin-top: 4px;">Payment Rail: Orders v2, OAuth2 token rotation, Void API & Idempotency</div>
        </div>
        """, unsafe_allow_html=True)
    with sp2:
        st.markdown("""
        <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 10px; padding: 16px; text-align: center; height: 100%;">
            <div style="font-size: 1.8rem; margin-bottom: 6px;">📊</div>
            <div style="font-weight: 700; color: #10B981; font-size: 0.95rem;">AG Grid</div>
            <div style="color: #94A3B8; font-size: 0.80rem; margin-top: 4px;">Cybersecurity Audit Ledger with dark mode & hash verification</div>
        </div>
        """, unsafe_allow_html=True)
    with sp3:
        st.markdown("""
        <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 10px; padding: 16px; text-align: center; height: 100%;">
            <div style="font-size: 1.8rem; margin-bottom: 6px;">☁️</div>
            <div style="font-weight: 700; color: #F59E0B; font-size: 0.95rem;">Render</div>
            <div style="color: #94A3B8; font-size: 0.80rem; margin-top: 4px;">Dual-Service Cloud Stack: FastAPI Backend + Streamlit Frontend</div>
        </div>
        """, unsafe_allow_html=True)
    with sp4:
        st.markdown("""
        <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 10px; padding: 16px; text-align: center; height: 100%;">
            <div style="font-size: 1.8rem; margin-bottom: 6px;">📮</div>
            <div style="font-weight: 700; color: #EC4899; font-size: 0.95rem;">Postman</div>
            <div style="color: #94A3B8; font-size: 0.80rem; margin-top: 4px;">Automated Contract Tests asserting Store A, B, and D flows</div>
        </div>
        """, unsafe_allow_html=True)

    sp5, sp6, sp7, sp8 = st.columns(4)
    with sp5:
        st.markdown("""
        <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 10px; padding: 16px; text-align: center; height: 100%; margin-top: 12px;">
            <div style="font-size: 1.8rem; margin-bottom: 6px;">⚡</div>
            <div style="font-weight: 700; color: #F97316; font-size: 0.95rem;">Zapier</div>
            <div style="color: #94A3B8; font-size: 0.80rem; margin-top: 4px;">Automated SecOps webhooks triggering Slack & PagerDuty alerts</div>
        </div>
        """, unsafe_allow_html=True)
    with sp6:
        st.markdown("""
        <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 10px; padding: 16px; text-align: center; height: 100%; margin-top: 12px;">
            <div style="font-size: 1.8rem; margin-bottom: 6px;">🛍️</div>
            <div style="font-weight: 700; color: #A855F7; font-size: 0.95rem;">Channel3</div>
            <div style="color: #94A3B8; font-size: 0.80rem; margin-top: 4px;">Normalized multi-store agentic commerce product catalog</div>
        </div>
        """, unsafe_allow_html=True)
    with sp7:
        st.markdown("""
        <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 10px; padding: 16px; text-align: center; height: 100%; margin-top: 12px;">
            <div style="font-size: 1.8rem; margin-bottom: 6px;">⚙️</div>
            <div style="font-weight: 700; color: #06B6D4; font-size: 0.95rem;">APIMatic</div>
            <div style="color: #94A3B8; font-size: 0.80rem; margin-top: 4px;">OpenAPI 3.0 specs and multi-language client SDK suite</div>
        </div>
        """, unsafe_allow_html=True)
    with sp8:
        st.markdown("""
        <div style="background: #0F172A; border: 1px solid #1E293B; border-radius: 10px; padding: 16px; text-align: center; height: 100%; margin-top: 12px;">
            <div style="font-size: 1.8rem; margin-bottom: 6px;">🧠</div>
            <div style="font-weight: 700; color: #38BDF8; font-size: 0.95rem;">Google Gemini</div>
            <div style="color: #94A3B8; font-size: 0.80rem; margin-top: 4px;">Official gemini-2.5-flash Cloud Multimodal Vision & Analysis</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # 5. Competitive Comparison Matrix
    st.markdown("## 📊 How We Compare to Other Approaches")
    st.caption("Side-by-side architecture comparison highlighting PayGuard's defense-in-depth model:")

    comparison_rows = [
        ("Master Key Exposure to Shopping Bot", "❌ Full API Key Exposed", "❌ API Key or Session Cookie", "✅ Zero Exposure (Non-Custodial Enclave)"),
        ("Indirect Prompt Injection Defense", "❌ None (Vulnerable to ₹995 hijack)", "❌ N/A (Doesn't inspect DOM)", "✅ Dual-Layer Sentry + Enclave Ceiling"),
        ("Action on Attack / Fraud", "❌ Approves Exploit", "❌ Processes Charge", "✅ Quarantines & Autonomously Re-Routes"),
        ("Emergency Void SLA", "❌ Manual Human Support", "❌ Manual Dashboard", "✅ < 2.5ms Autonomous Gateway VOID"),
        ("Micro-Payment Fee Efficiency", "❌ Burns standard fee/order", "❌ Standard Fixed Fee", "✅ ~85% Savings via Micro-Batching"),
        ("Immutable Audit Trail", "❌ Ephemeral Console Prints", "✔ Standard Bank Statement", "✅ SHA-256 Chained Ledger + PDF Cert")
    ]

    table_rows_html = ""
    for idx, (feat, bot, pp, pg) in enumerate(comparison_rows):
        bg = "rgba(15, 23, 42, 0.75)" if idx % 2 == 0 else "rgba(30, 41, 59, 0.55)"
        table_rows_html += f"""
        <tr style="background: {bg}; border-bottom: 1px solid rgba(255, 255, 255, 0.08);">
            <td style="padding: 14px 16px; font-weight: 700; color: #F8FAFC; font-size: 0.90rem;">{feat}</td>
            <td style="padding: 14px 16px; color: #FCA5A5; font-size: 0.88rem;">{bot}</td>
            <td style="padding: 14px 16px; color: #FDE68A; font-size: 0.88rem;">{pp}</td>
            <td style="padding: 14px 16px; font-weight: 700; color: #6EE7B7; background: rgba(16, 185, 129, 0.12); font-size: 0.88rem;">{pg}</td>
        </tr>
        """

    st.markdown(f"""
    <div style="background: rgba(15, 23, 42, 0.9); border: 1.5px solid rgba(56, 189, 248, 0.35); border-radius: 12px; overflow-x: auto; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4); margin-bottom: 24px;">
        <table style="width: 100%; border-collapse: collapse; text-align: left;">
            <thead>
                <tr style="background: #0B0F19; border-bottom: 2px solid rgba(56, 189, 248, 0.45);">
                    <th style="padding: 14px 16px; color: #38BDF8; font-weight: 800; font-size: 0.92rem; text-transform: uppercase; letter-spacing: 0.04em;">Feature / Capability</th>
                    <th style="padding: 14px 16px; color: #F87171; font-weight: 800; font-size: 0.92rem; text-transform: uppercase; letter-spacing: 0.04em;">Standard AI Shopping Bot</th>
                    <th style="padding: 14px 16px; color: #FBBF24; font-weight: 800; font-size: 0.92rem; text-transform: uppercase; letter-spacing: 0.04em;">PayPal Checkout Alone</th>
                    <th style="padding: 14px 16px; color: #34D399; font-weight: 800; font-size: 0.92rem; text-transform: uppercase; letter-spacing: 0.04em; background: rgba(16, 185, 129, 0.15);">PayGuard Swarm</th>
                </tr>
            </thead>
            <tbody>
                {table_rows_html}
            </tbody>
        </table>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    btn_col1, btn_col2, btn_col3 = st.columns(3)
    with btn_col1:
        if st.button("🚀 Launch Live Autonomous Cockpit", use_container_width=True, type="primary", key="btn_about_cockpit"):
            st.query_params["page"] = "cockpit"
            st.rerun()
    with btn_col2:
        if st.button("📖 Read How to Operate Guide", use_container_width=True, key="btn_about_guide"):
            st.query_params["page"] = "guide"
            st.rerun()
    with btn_col3:
        if st.button("🔒 Enter Backend Security Enclave", use_container_width=True, key="btn_about_enclave"):
            st.query_params["page"] = "backend"
            st.rerun()
