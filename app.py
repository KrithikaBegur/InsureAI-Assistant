import streamlit as st
import chromadb
import os
from langchain_groq import ChatGroq
 
# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="InsureAI Assistant",
    page_icon="🏥",
    layout="centered"
)
 
# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=DM+Sans:wght@300;400;500&display=swap');
 
/* ── Root variables ── */
:root {
    --navy:   #0B1F3A;
    --teal:   #0E7C7B;
    --gold:   #C9A84C;
    --cream:  #F5F0E8;
    --white:  #FFFFFF;
    --mid:    #6B7A8D;
}
 
/* ── Global reset ── */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--navy) !important;
    font-family: 'DM Sans', sans-serif;
}
 
/* ── Hide streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
 
/* ── Main container ── */
[data-testid="stAppViewContainer"] > .main > div {
    padding: 2rem 1rem 6rem 1rem;
    max-width: 780px;
    margin: 0 auto;
}
 
/* ── Header ── */
.header-wrap {
    text-align: center;
    padding: 2.5rem 0 1.5rem 0;
    border-bottom: 1px solid rgba(201,168,76,0.25);
    margin-bottom: 2rem;
}
.header-wrap h1 {
    font-family: 'Playfair Display', serif;
    color: var(--white);
    font-size: 2.2rem;
    margin: 0 0 0.3rem 0;
    letter-spacing: -0.5px;
}
.header-wrap p {
    color: var(--gold);
    font-size: 0.9rem;
    font-weight: 300;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin: 0;
}
.pulse-dot {
    display: inline-block;
    width: 8px; height: 8px;
    background: #22c55e;
    border-radius: 50%;
    margin-right: 6px;
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50%       { opacity: 0.5; transform: scale(1.3); }
}
 
/* ── Chat messages ── */
.msg-user {
    display: flex;
    justify-content: flex-end;
    margin: 1rem 0;
}
.msg-user .bubble {
    background: var(--teal);
    color: var(--white);
    padding: 0.85rem 1.2rem;
    border-radius: 18px 18px 4px 18px;
    max-width: 75%;
    font-size: 0.95rem;
    line-height: 1.5;
    box-shadow: 0 4px 15px rgba(14,124,123,0.3);
}
 
.msg-bot {
    display: flex;
    justify-content: flex-start;
    margin: 1rem 0;
    gap: 0.75rem;
    align-items: flex-start;
}
.bot-avatar {
    width: 36px; height: 36px;
    background: linear-gradient(135deg, var(--gold), #a07830);
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 1rem;
    flex-shrink: 0;
    margin-top: 2px;
}
.msg-bot .bubble {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(201,168,76,0.2);
    color: var(--cream);
    padding: 0.85rem 1.2rem;
    border-radius: 4px 18px 18px 18px;
    max-width: 75%;
    font-size: 0.95rem;
    line-height: 1.6;
    backdrop-filter: blur(10px);
}
 
/* ── Suggestion chips ── */
.chips-wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin: 1.5rem 0 0.5rem 0;
}
.chip {
    background: rgba(201,168,76,0.1);
    border: 1px solid rgba(201,168,76,0.35);
    color: var(--gold);
    padding: 0.4rem 0.9rem;
    border-radius: 999px;
    font-size: 0.8rem;
    cursor: pointer;
    transition: all 0.2s;
    font-family: 'DM Sans', sans-serif;
    font-weight: 500;
}
.chip:hover {
    background: rgba(201,168,76,0.25);
    transform: translateY(-1px);
}
 
/* ── Input area ── */
[data-testid="stChatInput"] {
    position: fixed !important;
    bottom: 0; left: 0; right: 0;
    background: rgba(11,31,58,0.95) !important;
    backdrop-filter: blur(20px);
    border-top: 1px solid rgba(201,168,76,0.2) !important;
    padding: 1rem 2rem !important;
    z-index: 999;
}
[data-testid="stChatInput"] textarea {
    background: #FFFFFF !important;
    border: 1px solid rgba(201,168,76,0.3) !important;
    border-radius: 12px !important;
    color: #000000 !important;
    font-family: 'DM Sans', sans-serif !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #888888 !important;
}
 
/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.03) !important;
    border-right: 1px solid rgba(201,168,76,0.15) !important;
}
[data-testid="stSidebar"] * { color: var(--cream) !important; }
 
/* ── Spinner ── */
.stSpinner > div { border-top-color: var(--gold) !important; }
 
/* ── Welcome card ── */
.welcome-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(201,168,76,0.2);
    border-radius: 16px;
    padding: 2rem;
    text-align: center;
    margin: 2rem 0;
}
.welcome-card h3 {
    color: var(--white);
    font-family: 'Playfair Display', serif;
    font-size: 1.3rem;
    margin: 0 0 0.5rem 0;
}
.welcome-card p {
    color: var(--mid);
    font-size: 0.9rem;
    margin: 0;
    line-height: 1.6;
}
 
/* ── Stats bar ── */
.stats-bar {
    display: flex;
    gap: 1rem;
    margin: 1rem 0 2rem 0;
}
.stat {
    flex: 1;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 0.75rem;
    text-align: center;
}
.stat-num {
    color: var(--gold);
    font-size: 1.3rem;
    font-weight: 600;
    font-family: 'Playfair Display', serif;
}
.stat-label {
    color: var(--mid);
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 1px;
}
</style>
""", unsafe_allow_html=True)
 
# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-wrap">
    <h1>🏥 InsureAI Assistant</h1>
    <p><span class="pulse-dot"></span>Health Companion Policy · Powered by AI</p>
</div>
""", unsafe_allow_html=True)
 
# ── Sidebar ─────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    api_key = st.text_input("Groq API Key", type="password", placeholder="Paste your Groq key here...")
    st.markdown("---")
    st.markdown("### 📋 About")
    st.markdown("""
    This AI assistant answers questions about your **Health Companion Insurance Policy** using RAG technology.
    
    - 📄 25 pages analyzed
    - 🔍 127 searchable chunks
    - 🤖 Powered by Groq AI
    """)
    st.markdown("---")
    st.markdown("### 🗑️ Actions")
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
 
# ── Session state ───────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
 
# ── Load vectorstore ────────────────────────────────────────────────────────────
@st.cache_resource
def load_vectorstore():
    from langchain_community.document_loaders import PyPDFLoader
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    client = chromadb.PersistentClient(path="./vectorstore")
    try:
        collection = client.get_collection("insurance_policy")
    except:
        with st.spinner("Building database for first time... please wait!"):
            loader = PyPDFLoader("policy.pdf")
            pages = loader.load()
            splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
            chunks = splitter.split_documents(pages)
            collection = client.get_or_create_collection("insurance_policy")
            for i, chunk in enumerate(chunks):
                collection.add(
                    documents=[chunk.page_content],
                    metadatas=[chunk.metadata],
                    ids=[f"chunk_{i}"]
                )
    return collection
 
# ── RAG function ────────────────────────────────────────────────────────────────
def ask_insurance_bot(question, api_key):
    collection = load_vectorstore()
    results = collection.query(query_texts=[question], n_results=3)
    context = "\n\n".join(results['documents'][0])
 
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=api_key
    )
 
    prompt = f"""You are a helpful and friendly insurance assistant for Health Companion Insurance Policy.
Use ONLY the following policy excerpts to answer the customer's question.
If the answer is not found in the excerpts, say "I couldn't find that specific detail in the policy. Please contact your insurer directly."
Be clear, concise and use simple language. Use bullet points where helpful.
 
POLICY EXCERPTS:
{context}
 
CUSTOMER QUESTION:
{question}"""
 
    response = llm.invoke(prompt)
    return response.content
 
# ── Stats bar ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="stats-bar">
    <div class="stat"><div class="stat-num">25</div><div class="stat-label">Pages</div></div>
    <div class="stat"><div class="stat-num">127</div><div class="stat-label">Chunks</div></div>
    <div class="stat"><div class="stat-num">RAG</div><div class="stat-label">Powered</div></div>
    <div class="stat"><div class="stat-num">AI</div><div class="stat-label">Answers</div></div>
</div>
""", unsafe_allow_html=True)
 
# ── Welcome or chat history ──────────────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-card">
        <h3>Welcome! How can I help you today?</h3>
        <p>Ask me anything about your Health Companion Insurance Policy — coverage, claims, waiting periods, exclusions and more.</p>
    </div>
    """, unsafe_allow_html=True)
 
    # Suggestion chips
    st.markdown("""
    <div class="chips-wrap">
        <span class="chip">🤰 Maternity coverage?</span>
        <span class="chip">🦷 Dental treatment?</span>
        <span class="chip">⏳ Waiting period?</span>
        <span class="chip">📋 Claim documents?</span>
        <span class="chip">🏥 Room rent limit?</span>
        <span class="chip">❌ What's excluded?</span>
    </div>
    """, unsafe_allow_html=True)
else:
    # Render chat history
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f"""
            <div class="msg-user">
                <div class="bubble">{msg["content"]}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="msg-bot">
                <div class="bot-avatar">🏥</div>
                <div class="bubble">{msg["content"]}</div>
            </div>
            """, unsafe_allow_html=True)
 
# ── Chat input ───────────────────────────────────────────────────────────────────
if question := st.chat_input("Ask about your policy..."):
    if not api_key:
        st.error("⚠️ Please enter your Groq API key in the sidebar first!")
    else:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": question})
 
        # Get answer
        with st.spinner("Searching policy..."):
            try:
                answer = ask_insurance_bot(question, api_key)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                if "quota" in str(e).lower() or "429" in str(e):
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": "⏱️ Rate limit reached. Please wait 60 seconds and try again!"
                    })
                else:
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": f"❌ Error: {str(e)}"
                    })
        st.rerun()
