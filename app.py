import html
import json
from datetime import datetime
from pathlib import Path

import streamlit as st
import streamlit.components.v2 as components
from web3 import Web3

# =========================================================
# KONFIGURASI SEPOLIA
# =========================================================

SEPOLIA_CHAIN_ID = 11155111
PROJECT_DIR = Path(__file__).parent
ARTIFACT_PATH = (
    PROJECT_DIR
    / "artifacts"
    / "contracts"
    / "crowdfunding.sol"
    / "AmalTransparan.json"
)
FALLBACK_ABI_PATH = PROJECT_DIR / "contracts" / "AmalTransparan.json"

st.set_page_config(
    page_title="Amal Transparan",
    page_icon=":material/volunteer_activism:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# TAMPILAN (CSS) — tema amal jariyah
# =========================================================

BLUE = "#2563eb"
TEAL = "#0f9d8a"
GOLD = "#d4a017"

STAR = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E"
    "%3Cg fill='none' stroke='white' stroke-opacity='.13' stroke-width='1.2'%3E"
    "%3Crect x='16' y='16' width='32' height='32'/%3E"
    "%3Crect x='16' y='16' width='32' height='32' transform='rotate(45 32 32)'/%3E"
    "%3C/g%3E%3C/svg%3E"
)

STYLE = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

.stApp, .stApp p, .stApp label, .stApp input, .stApp textarea,
.stApp button, .stApp li, .stApp td, .stApp th {{
    font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
}}
[data-testid="stIconMaterial"] {{
    font-family: "Material Symbols Rounded" !important;
}}

.block-container {{ padding-top: 2rem; padding-bottom: 3rem; max-width: 1100px; }}
#MainMenu, footer, .stAppDeployButton {{ visibility: hidden; }}
header[data-testid="stHeader"] {{ background: transparent; }}

.st-key-hero {{
    background: url("{STAR}"),
                linear-gradient(120deg, #1e40af 0%, {BLUE} 48%, {TEAL} 100%) !important;
    border-radius: 18px;
    padding: 1.6rem 1.9rem;
    margin-bottom: 2.2rem;
    box-shadow: 0 12px 32px rgba(37,99,235,.28);
}}
.hero-pill {{
    display: inline-block; font-size: .85rem; font-weight: 600;
    padding: .15rem .8rem; border-radius: 999px; margin-bottom: .55rem;
    background: {GOLD}33; color: #fde68a !important; border: 1px solid {GOLD}88;
}}
.hero-title {{
    font-family: 'Amiri', Georgia, serif;
    font-size: 2.4rem; font-weight: 700; line-height: 1.2;
    color: #ffffff !important;
}}
.hero-sub {{ font-size: .95rem; margin-top: .3rem; color: rgba(255,255,255,.88) !important; }}

section[data-testid="stSidebar"] {{ border-right: 1px solid rgba(128,128,128,.18); }}
.brand {{
    display: flex; align-items: center; gap: .75rem;
    padding: .9rem 1rem; margin-bottom: 1.1rem; border-radius: 14px;
    background: linear-gradient(120deg, #1e40af, {BLUE});
    color: #fff;
}}
.brand-logo {{
    width: 40px; height: 40px; border-radius: 12px;
    background: rgba(255,255,255,.2);
    display: flex; align-items: center; justify-content: center;
    font-family: 'Amiri', Georgia, serif; font-size: 1.6rem; font-weight: 700; color: #fff;
}}
.brand-name {{ font-family: 'Amiri', Georgia, serif; font-weight: 700; font-size: 1.3rem; line-height: 1.1; color: #fff; }}
.brand-sub {{ font-size: .74rem; color: rgba(255,255,255,.85); }}

section[data-testid="stSidebar"] .stButton > button {{
    justify-content: flex-start; width: 100%;
    padding: .55rem .85rem; border: none; border-radius: 10px;
    font-weight: 500; text-align: left;
}}
section[data-testid="stSidebar"] .stButton > button > div {{ justify-content: flex-start; gap: .55rem; }}
section[data-testid="stSidebar"] .stButton > button[kind="tertiary"] {{ background: transparent; }}
section[data-testid="stSidebar"] .stButton > button[kind="tertiary"]:hover {{ background: rgba(128,128,128,.14); }}
section[data-testid="stSidebar"] .stButton > button[kind="primary"] {{
    background: {BLUE}26; box-shadow: inset 3px 0 0 {BLUE};
}}
section[data-testid="stSidebar"] .stButton > button[kind="primary"] p,
section[data-testid="stSidebar"] .stButton > button[kind="primary"] span {{
    color: #60a5fa !important; font-weight: 700;
}}
section[data-testid="stSidebar"] .stButton {{ margin-bottom: -.35rem; }}

.node-status {{
    display: flex; align-items: center; gap: .5rem;
    padding: .6rem .8rem; border-radius: 10px;
    border: 1px solid rgba(128,128,128,.22); font-size: .82rem;
}}
.dot {{ width: 9px; height: 9px; border-radius: 50%; display: inline-block; }}
.dot.on {{ background: #22c55e; }}
.dot.off {{ background: #ef4444; }}
.net {{ font-size: .76rem; opacity: .7; margin-top: .6rem; line-height: 1.6; }}
.net code {{ font-size: .72rem; }}

.hadith {{
    margin-top: 1.2rem; padding: .9rem 1rem; border-radius: 12px;
    border: 1px solid {GOLD}66; background: {GOLD}14;
    font-family: 'Amiri', Georgia, serif; font-size: 1rem; line-height: 1.55;
}}
.hadith span {{
    display: block; margin-top: .4rem; font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: .72rem; opacity: .65;
}}

.page-title {{
    font-family: 'Amiri', Georgia, serif;
    font-size: 2.3rem; font-weight: 700; margin: 0; line-height: 1.2;
}}
.page-sub {{ opacity: .65; margin: .2rem 0 1.5rem 0; font-size: .95rem; }}
.stApp h2, .stApp h3 {{ font-family: 'Amiri', Georgia, serif; font-weight: 700; }}

.stat {{
    border: 1px solid rgba(128,128,128,.22); border-radius: 14px;
    padding: 1rem 1.1rem; background: rgba(128,128,128,.05); height: 100%;
    border-top: 3px solid {BLUE};
}}
.stat.teal {{ border-top-color: {TEAL}; }}
.stat.gold {{ border-top-color: {GOLD}; }}
.stat-label {{ font-size: .8rem; opacity: .65; }}
.stat-value {{ font-size: 1.5rem; font-weight: 700; margin-top: .15rem; }}

.flow {{
    border: 1px solid rgba(128,128,128,.22); border-radius: 14px;
    padding: 1.1rem 1.3rem; margin-top: 1rem;
    background: linear-gradient(120deg, {BLUE}12, {TEAL}12);
}}
.flow-title {{ font-family: 'Amiri', Georgia, serif; font-size: 1.2rem; font-weight: 700; }}

.camp {{
    border: 1px solid rgba(128,128,128,.22); border-radius: 14px;
    padding: 1.1rem 1.2rem; margin-bottom: .9rem; background: rgba(128,128,128,.04);
}}
.camp-top {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 1rem; }}
.camp-title {{ font-size: 1.05rem; font-weight: 600; }}
.camp-id {{ opacity: .5; font-weight: 500; margin-right: .35rem; }}
.camp-desc {{ opacity: .65; font-size: .88rem; margin: .3rem 0 .9rem 0; }}
.badge {{ font-size: .74rem; font-weight: 600; padding: .2rem .65rem; border-radius: 999px; white-space: nowrap; }}
.b-DIBUAT {{ background: {GOLD}26; color: #eab308; }}
.b-TERKUMPUL {{ background: {TEAL}26; color: #2dd4bf; }}
.b-DISALURKAN {{ background: {BLUE}26; color: #60a5fa; }}
.b-SELESAI, .b-UNKNOWN {{ background: rgba(128,128,128,.2); }}

.bar {{ height: 9px; border-radius: 999px; background: rgba(128,128,128,.2); overflow: hidden; }}
.bar > div {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg, {BLUE}, {TEAL}); }}
.camp-meta {{
    display: flex; justify-content: space-between; flex-wrap: wrap; gap: .5rem;
    margin-top: .55rem; font-size: .82rem; opacity: .75;
}}

.steps {{ display: flex; margin: 1.2rem 0 .5rem 0; }}
.step {{ flex: 1; text-align: center; position: relative; }}
.step:not(:first-child)::before {{
    content: ""; position: absolute; top: 21px; left: -50%; width: 100%; height: 3px;
    background: rgba(128,128,128,.28); z-index: 0;
}}
.step.done:not(:first-child)::before, .step.now:not(:first-child)::before {{
    background: linear-gradient(90deg, {BLUE}, {TEAL});
}}
.step-dot {{
    position: relative; z-index: 1; width: 44px; height: 44px; margin: 0 auto;
    border-radius: 50%; display: flex; align-items: center; justify-content: center;
    font-size: 1.05rem; font-weight: 700; background: rgba(128,128,128,.2); opacity: .6;
}}
.step.done .step-dot {{ background: linear-gradient(120deg, {BLUE}, {TEAL}); color: #fff; opacity: 1; }}
.step.now .step-dot {{
    background: rgba(128,128,128,.12); opacity: 1;
    border: 2px solid {BLUE}; box-shadow: 0 0 0 4px {BLUE}33;
}}
.step-lb {{ font-size: .8rem; margin-top: .4rem; opacity: .6; }}
.step.done .step-lb, .step.now .step-lb {{ opacity: 1; font-weight: 600; }}

.tl {{ margin: .8rem 0 1rem 1.2rem; border-left: 2px solid rgba(128,128,128,.3); }}
.tl-item {{ position: relative; padding: 0 0 1.2rem 1.6rem; }}
.tl-dot {{
    position: absolute; left: -9px; top: 3px; width: 16px; height: 16px; border-radius: 50%;
    box-shadow: 0 0 0 4px rgba(128,128,128,.15);
}}
.tl-head {{ font-weight: 600; }}
.tl-meta {{ font-size: .8rem; opacity: .65; margin-top: .1rem; }}
.tl-note {{
    margin-top: .35rem; font-size: .86rem; padding: .45rem .75rem; border-radius: 8px;
    border-left: 3px solid {GOLD}; background: {GOLD}14;
}}

.note {{
    border-left: 3px solid {GOLD}; background: {GOLD}14;
    padding: .8rem 1rem; border-radius: 0 10px 10px 0; font-size: .88rem;
}}

div[data-testid="stForm"] {{ border-radius: 14px; border: 1px solid rgba(128,128,128,.22); padding: 1.2rem; }}
</style>
"""
st.markdown(STYLE, unsafe_allow_html=True)

# =========================================================
# KONEKSI BLOCKCHAIN SEPOLIA & KONTRAK
# =========================================================

try:
    SEPOLIA_RPC_URL = st.secrets["SEPOLIA_RPC_URL"]
    RAW_CONTRACT_ADDRESS = st.secrets.get(
        "CONTRACT_ADDRESS", "0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5"
    )
except Exception:
    st.error(
        "Secrets belum diatur. Buat file `.streamlit/secrets.toml` berisi "
        "`SEPOLIA_RPC_URL` dan `CONTRACT_ADDRESS`."
    )
    st.stop()

w3 = Web3(Web3.HTTPProvider(SEPOLIA_RPC_URL, request_kwargs={"timeout": 15}))

if not w3.is_connected():
    st.error("RPC Sepolia tidak terhubung. Periksa `SEPOLIA_RPC_URL` di `.streamlit/secrets.toml`.")
    st.stop()

if w3.eth.chain_id != SEPOLIA_CHAIN_ID:
    st.error(f"RPC bukan jaringan Sepolia (Chain ID terbaca: {w3.eth.chain_id}, seharusnya 11155111).")
    st.stop()

CONTRACT_ADDRESS = Web3.to_checksum_address(RAW_CONTRACT_ADDRESS)

abi_file = ARTIFACT_PATH if ARTIFACT_PATH.exists() else FALLBACK_ABI_PATH
if not abi_file.exists():
    st.error("File ABI contract tidak ditemukan. Pastikan folder `artifacts` atau `contracts/AmalTransparan.json` tersedia.")
    st.stop()

with open(abi_file, "r", encoding="utf-8") as f:
    contract_artifact = json.load(f)

CONTRACT_ABI = contract_artifact["abi"]
amal_contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=CONTRACT_ABI)

STATUS_LIST = ["DIBUAT", "TERKUMPUL", "DISALURKAN", "SELESAI"]
STATUS_LABEL = {
    "DIBUAT": "Dibuat",
    "TERKUMPUL": "Terkumpul",
    "DISALURKAN": "Disalurkan",
    "SELESAI": "Selesai",
    "UNKNOWN": "Tidak diketahui",
}


def eth(wei_value):
    return w3.from_wei(wei_value, "ether")


def fmt_eth(wei_value):
    return f"{float(eth(wei_value)):.4f} ETH"


def status_name(status_enum):
    return STATUS_LIST[status_enum] if status_enum < len(STATUS_LIST) else "UNKNOWN"


def get_all_programs():
    """Membaca daftar program dari smart contract di Sepolia."""
    programs = []
    token_id = 1
    while token_id <= 200:
        try:
            data = amal_contract.functions.daftarProgram(token_id).call()
        except Exception:
            break
        if data[0] == 0:
            break
        programs.append(
            {
                "token_id": data[0],
                "nama": data[1],
                "deskripsi": data[2],
                "target": data[3],
                "terkumpul": data[4],
                "status_enum": data[5],
                "created_at": data[6],
            }
        )
        token_id += 1
    return programs


# =========================================================
# KOMPONEN METAMASK (KONEKSI + TRANSAKSI TULIS VIA BROWSER)
# =========================================================

METAMASK_HTML = """
<div class="mm-box">
  <div class="mm-row">
    <button id="connect-wallet" type="button">Connect MetaMask</button>
    <button id="switch-sepolia" type="button" style="display:none; background:#d97706;">Pindah ke Sepolia</button>
    <button id="disconnect-wallet" type="button" style="display:none; background:#dc2626;">Putuskan</button>
  </div>
  <p id="wallet-status" class="mm-status">Wallet belum terhubung.</p>
  <div id="action-area" style="display:none; margin-top:0.75rem;">
    <button id="send-tx" type="button" class="mm-primary">Kirim Transaksi via MetaMask</button>
  </div>
  <div id="tx-feedback" class="mm-feedback"></div>
</div>
"""

METAMASK_CSS = """
.mm-box { font-family: 'Plus Jakarta Sans', system-ui, sans-serif; }
.mm-row { display: flex; flex-wrap: wrap; gap: 0.5rem; }
button {
    padding: 0.6rem 1rem;
    border: none;
    border-radius: 10px;
    background: #2563eb;
    color: white;
    font-weight: 600;
    cursor: pointer;
    font-size: 0.9rem;
}
button.mm-primary {
    width: 100%;
    background: linear-gradient(120deg, #2563eb, #0f9d8a);
    padding: 0.72rem 1rem;
}
button:disabled { opacity: 0.55; cursor: not-allowed; }
.mm-status { color: var(--st-text-color); font-size: 0.85rem; margin: 0.5rem 0 0 0; overflow-wrap: anywhere; }
.mm-feedback { margin-top: 0.75rem; font-size: 0.86rem; overflow-wrap: anywhere; color: var(--st-text-color); }
.mm-feedback a { color: #3b82f6; font-weight: 600; }
"""

METAMASK_JS = """
export default function(component) {
    const { parentElement, setStateValue, data } = component;
    const connectBtn = parentElement.querySelector("#connect-wallet");
    const switchBtn = parentElement.querySelector("#switch-sepolia");
    const disconnectBtn = parentElement.querySelector("#disconnect-wallet");
    const statusEl = parentElement.querySelector("#wallet-status");
    const actionArea = parentElement.querySelector("#action-area");
    const sendTxBtn = parentElement.querySelector("#send-tx");
    const feedbackEl = parentElement.querySelector("#tx-feedback");

    const SEPOLIA_HEX = "0xaa36a7"; // 11155111
    let mounted = true;
    let currentAccount = "";
    let currentChain = "";

    function ensureEthers() {
        if (window.ethers) return Promise.resolve(window.ethers);
        return new Promise((resolve, reject) => {
            const existing = document.querySelector('script[data-ethers-cdn="1"]');
            if (existing) {
                existing.addEventListener("load", () => resolve(window.ethers));
                existing.addEventListener("error", reject);
                return;
            }
            const s = document.createElement("script");
            s.src = "https://cdnjs.cloudflare.com/ajax/libs/ethers/6.13.4/ethers.umd.min.js";
            s.dataset.ethersCdn = "1";
            s.onload = () => resolve(window.ethers);
            s.onerror = () => reject(new Error("Gagal memuat library ethers.js"));
            document.head.appendChild(s);
        });
    }

    function updateUI() {
        if (!mounted) return;
        const connected = Boolean(currentAccount);
        const isSepolia = currentChain && currentChain.toLowerCase() === SEPOLIA_HEX;
        const hasTxAction = Boolean(data && data.tx_config && data.tx_config.fn_name);

        connectBtn.style.display = connected ? "none" : "inline-block";
        disconnectBtn.style.display = connected ? "inline-block" : "none";
        switchBtn.style.display = (connected && !isSepolia) ? "inline-block" : "none";

        if (!connected) {
            statusEl.textContent = "Wallet belum terhubung. Hubungkan MetaMask untuk lanjut.";
            actionArea.style.display = "none";
        } else if (!isSepolia) {
            statusEl.textContent = "Terhubung: " + currentAccount + " (Bukan Sepolia! Klik Pindah ke Sepolia)";
            actionArea.style.display = "none";
        } else {
            statusEl.textContent = "Sepolia aktif: " + currentAccount;
            actionArea.style.display = hasTxAction ? "block" : "none";
            if (hasTxAction && data.tx_config.button_label) {
                sendTxBtn.textContent = data.tx_config.button_label;
            }
        }
    }

    async function readWallet() {
        if (!window.ethereum) return;
        const accounts = await window.ethereum.request({ method: "eth_accounts" });
        const chainId = await window.ethereum.request({ method: "eth_chainId" });
        if (!mounted) return;
        currentAccount = (accounts && accounts.length > 0) ? accounts[0] : "";
        currentChain = chainId || "";
        setStateValue("wallet", {
            address: currentAccount,
            chainId: currentChain,
            connected: Boolean(currentAccount),
            isSepolia: currentChain.toLowerCase() === SEPOLIA_HEX
        });
        updateUI();
    }

    async function connectWallet() {
        if (!window.ethereum) {
            statusEl.textContent = "Extension MetaMask tidak ditemukan di browser ini.";
            return;
        }
        try {
            statusEl.textContent = "Meminta izin akses MetaMask...";
            await window.ethereum.request({ method: "eth_requestAccounts" });
            await readWallet();
        } catch (err) {
            statusEl.textContent = "Koneksi dibatalkan: " + (err.message || "error");
        }
    }

    async function switchToSepolia() {
        if (!window.ethereum) return;
        try {
            await window.ethereum.request({
                method: "wallet_switchEthereumChain",
                params: [{ chainId: SEPOLIA_HEX }]
            });
            await readWallet();
        } catch (err) {
            statusEl.textContent = "Gagal pindah ke Sepolia: " + (err.message || "error");
        }
    }

    function disconnectWallet() {
        currentAccount = "";
        setStateValue("wallet", { address: "", chainId: "", connected: false, isSepolia: false });
        updateUI();
        statusEl.textContent = "Wallet diputus dari tampilan aplikasi.";
    }

    async function sendTransaction() {
        if (!window.ethereum || !data || !data.tx_config) return;
        const cfg = data.tx_config;
        sendTxBtn.disabled = true;
        feedbackEl.innerHTML = "Menyiapkan transaksi di MetaMask...";

        try {
            const ethers = await ensureEthers();
            const provider = new ethers.BrowserProvider(window.ethereum);
            const signer = await provider.getSigner();
            const contract = new ethers.Contract(cfg.contract_address, cfg.abi, signer);

            const overrides = {};
            if (cfg.value_eth && Number(cfg.value_eth) > 0) {
                overrides.value = ethers.parseEther(String(cfg.value_eth));
            }

            feedbackEl.innerHTML = "Silakan konfirmasi transaksi pada pop-up MetaMask...";
            const args = cfg.args || [];
            const tx = await contract[cfg.fn_name](...args, overrides);

            feedbackEl.innerHTML =
                "Transaksi dikirim! Menunggu konfirmasi block Sepolia...<br>" +
                'Hash: <code>' + tx.hash + '</code> · ' +
                '<a href="https://sepolia.etherscan.io/tx/' + tx.hash + '" target="_blank">Lihat di Etherscan</a>';

            const receipt = await tx.wait();
            if (receipt && receipt.status === 1) {
                feedbackEl.innerHTML =
                    "✅ <b>Alhamdulillah, transaksi berhasil!</b> (Block #" + receipt.blockNumber + ")<br>" +
                    'Tx Hash: <code>' + tx.hash + '</code><br>' +
                    '<a href="https://sepolia.etherscan.io/tx/' + tx.hash + '" target="_blank">Buka bukti di Sepolia Etherscan</a><br>' +
                    "<small>Klik tombol <b>Muat ulang data</b> di bawah untuk memperbarui tampilan.</small>";
                setStateValue("last_tx", { ok: true, tx_hash: tx.hash, block: receipt.blockNumber });
            } else {
                feedbackEl.innerHTML = "❌ Transaksi gagal dikonfirmasi.";
            }
        } catch (err) {
            const msg = (err && (err.shortMessage || err.reason || err.message)) || "Transaksi dibatalkan/gagal";
            feedbackEl.innerHTML = "❌ Error: " + msg;
        } finally {
            sendTxBtn.disabled = false;
        }
    }

    connectBtn.addEventListener("click", connectWallet);
    switchBtn.addEventListener("click", switchToSepolia);
    disconnectBtn.addEventListener("click", disconnectWallet);
    sendTxBtn.addEventListener("click", sendTransaction);

    if (window.ethereum) {
        window.ethereum.on("accountsChanged", readWallet);
        window.ethereum.on("chainChanged", readWallet);
        readWallet().catch(() => {});
    }

    updateUI();

    return () => {
        mounted = false;
        connectBtn.removeEventListener("click", connectWallet);
        switchBtn.removeEventListener("click", switchToSepolia);
        disconnectBtn.removeEventListener("click", disconnectWallet);
        sendTxBtn.removeEventListener("click", sendTransaction);
    };
}
"""

metamask_component = components.component(
    name="amal_sepolia_metamask_tx",
    html=METAMASK_HTML,
    css=METAMASK_CSS,
    js=METAMASK_JS,
)


def render_metamask_action(key, fn_name=None, args=None, value_eth=0, button_label="Kirim Transaksi"):
    payload = {}
    if fn_name:
        payload["tx_config"] = {
            "contract_address": CONTRACT_ADDRESS,
            "abi": CONTRACT_ABI,
            "fn_name": fn_name,
            "args": args or [],
            "value_eth": value_eth,
            "button_label": button_label,
        }
    res = metamask_component(
        key=key,
        data=payload,
        default={"wallet": {"address": "", "chainId": "", "connected": False, "isSepolia": False}, "last_tx": None},
        on_wallet_change=lambda: None,
        on_last_tx_change=lambda: None,
    )
    if st.button("Muat ulang data dari Sepolia", key=f"refresh_{key}", icon=":material/refresh:"):
        st.rerun()
    return res if isinstance(res, dict) else {}


# =========================================================
# KOMPONEN UI
# =========================================================


def page_header(title, subtitle=""):
    st.markdown(
        f'<h1 class="page-title">{html.escape(title)}</h1>'
        f'<p class="page-sub">{html.escape(subtitle)}</p>',
        unsafe_allow_html=True,
    )


def stat_card(label, value, tone=""):
    return (
        f'<div class="stat {tone}"><div class="stat-label">{html.escape(label)}</div>'
        f'<div class="stat-value">{html.escape(str(value))}</div></div>'
    )


def campaign_card(p, full_desc=False):
    pct = (p["terkumpul"] / p["target"] * 100) if p["target"] else 0
    status = status_name(p["status_enum"])
    desc = p["deskripsi"]
    if not full_desc and len(desc) > 140:
        desc = desc[:140] + "..."
    created = datetime.fromtimestamp(p["created_at"]).strftime("%d %b %Y")
    return "".join(
        [
            '<div class="camp"><div class="camp-top">',
            f'<div class="camp-title"><span class="camp-id">#{p["token_id"]}</span>{html.escape(p["nama"])}</div>',
            f'<span class="badge b-{status}">{STATUS_LABEL[status]}</span></div>',
            f'<div class="camp-desc">{html.escape(desc) if desc else "Tidak ada deskripsi."}</div>',
            f'<div class="bar"><div style="width:{min(pct, 100):.1f}%"></div></div>',
            '<div class="camp-meta">',
            f'<span><b>{fmt_eth(p["terkumpul"])}</b> dari {fmt_eth(p["target"])} ({pct:.1f}%)</span>',
            f"<span>Dibuat {created}</span></div></div>",
        ]
    )


def campaign_select(label, key=None):
    programs = get_all_programs()
    if not programs:
        return None, None
    options = {f"#{p['token_id']} — {p['nama']}": p for p in programs}
    selected = st.selectbox(label, list(options.keys()), key=key)
    return options[selected], programs


ALUR_STATUS = [("1", "Dibuat"), ("2", "Terkumpul"), ("3", "Disalurkan"), ("4", "Selesai")]


def stepper(status_enum):
    parts = []
    for i, langkah in enumerate(ALUR_STATUS):
        icon, label = langkah[0], langkah[1]
        if status_enum >= 3 or i < status_enum:
            cls = "done"
        elif i == status_enum:
            cls = "now"
        else:
            cls = ""
        parts.append(
            f'<div class="step {cls}"><div class="step-dot">{icon}</div>'
            f'<div class="step-lb">{label}</div></div>'
        )
    return '<div class="steps">' + "".join(parts) + "</div>"


AKSI_META = {
    "PROGRAM_DIBUAT": ("#2563eb", "Program dibuat", "Pengelola"),
    "DONASI_DITERIMA": ("#0f9d8a", "Donasi diterima", "Donatur"),
    "DANA_DISALURKAN": ("#d4a017", "Dana disalurkan", "Penerima"),
    "PROGRAM_SELESAI": ("#22c55e", "Program selesai", "Pengelola"),
}


def short_addr(a):
    return f"{a[:8]}…{a[-6:]}"


def timeline(riwayat):
    items = []
    for r in riwayat:
        warna, label, peran = AKSI_META.get(r[0], ("#888888", r[0], "Aktor"))
        jumlah = f" · <b>{fmt_eth(r[2])}</b>" if r[2] else ""
        note = f'<div class="tl-note">{html.escape(r[4])}</div>' if len(r) > 4 and r[4] else ""
        waktu = datetime.fromtimestamp(r[3]).strftime("%d %b %Y, %H:%M")
        items.append(
            f'<div class="tl-item"><div class="tl-dot" style="background:{warna}"></div><div>'
            f'<div class="tl-head">{label}{jumlah}</div>'
            f'<div class="tl-meta">{peran}: <code>{short_addr(r[1])}</code> · {waktu}</div>'
            f"{note}</div></div>"
        )
    return '<div class="tl">' + "".join(items) + "</div>"


# =========================================================
# SIDEBAR
# =========================================================

NAV_ITEMS = [
    ("Beranda", ":material/dashboard:"),
    ("Program Amal", ":material/format_list_bulleted:"),
    ("Buat Program", ":material/add_circle:"),
    ("Detail & Riwayat", ":material/manage_search:"),
    ("Sedekah", ":material/volunteer_activism:"),
    ("Penyaluran", ":material/send:"),
    ("Dompet", ":material/account_balance_wallet:"),
]
NAV_LABELS = [n[0] for n in NAV_ITEMS]

if "menu" not in st.session_state:
    st.session_state["menu"] = NAV_LABELS[0]

with st.sidebar:
    st.markdown(
        "".join(
            [
                '<div class="brand"><div class="brand-logo">A</div><div>',
                '<div class="brand-name">Amal Transparan</div>',
                '<div class="brand-sub">Sedekah jariyah, tercatat jelas</div>',
                "</div></div>",
            ]
        ),
        unsafe_allow_html=True,
    )

    for i, (label, icon) in enumerate(NAV_ITEMS):
        active = st.session_state["menu"] == label
        if st.button(
            label,
            icon=icon,
            key=f"nav_{i}",
            type="primary" if active else "tertiary",
            use_container_width=True,
        ):
            st.session_state["menu"] = label
            st.rerun()

    st.divider()

    st.markdown(
        f'<div class="node-status"><span class="dot on"></span>'
        f"Sepolia terhubung · Block {w3.eth.block_number}</div>"
        f'<div class="net">Kontrak: <code>{CONTRACT_ADDRESS[:8]}…{CONTRACT_ADDRESS[-6:]}</code><br>'
        f"Chain ID: {w3.eth.chain_id} (Sepolia)</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="hadith">“Apabila manusia meninggal, terputuslah amalnya kecuali tiga: '
        "sedekah jariyah, ilmu yang bermanfaat, dan doa anak saleh.”"
        "<span>HR. Muslim</span></div>",
        unsafe_allow_html=True,
    )

menu = st.session_state["menu"]

# =========================================================
# BANNER UTAMA
# =========================================================

with st.container(key="hero"):
    st.markdown(
        '<span class="hero-pill">صدقة جارية</span>'
        '<div class="hero-title">Amal Transparan</div>'
        '<div class="hero-sub">Platform penggalangan dana transparan berbasis '
        "blockchain (Sepolia Testnet + MetaMask + Web3.py)</div>",
        unsafe_allow_html=True,
    )

# =========================================================
# PAGE: BERANDA
# =========================================================

if menu == "Beranda":
    page_header("Beranda", "Ringkasan seluruh program amal yang tercatat di Sepolia Testnet.")

    programs = get_all_programs()
    total_raised = sum(p["terkumpul"] for p in programs)
    total_target = sum(p["target"] for p in programs)
    pct_total = (total_raised / total_target * 100) if total_target else 0

    c1, c2, c3 = st.columns(3)
    c1.markdown(stat_card("Total program", len(programs)), unsafe_allow_html=True)
    c2.markdown(stat_card("Dana terkumpul", fmt_eth(total_raised), "teal"), unsafe_allow_html=True)
    c3.markdown(stat_card("Total target", fmt_eth(total_target), "gold"), unsafe_allow_html=True)

    st.markdown(
        "".join(
            [
                '<div class="flow"><div class="flow-title">Aliran kebaikan</div>',
                f'<div class="camp-meta"><span>{fmt_eth(total_raised)} dari {fmt_eth(total_target)}</span>',
                f"<span>{pct_total:.1f}%</span></div>",
                f'<div class="bar"><div style="width:{min(pct_total, 100):.1f}%"></div></div></div>',
            ]
        ),
        unsafe_allow_html=True,
    )

    st.write("")
    st.subheader("Program terbaru")
    if not programs:
        st.info("Belum ada program di Sepolia. Mulai kebaikan pertama di menu **Buat Program**.")
    else:
        for p in programs[-5:][::-1]:
            st.markdown(campaign_card(p), unsafe_allow_html=True)

# =========================================================
# PAGE: PROGRAM AMAL
# =========================================================

elif menu == "Program Amal":
    page_header("Program Amal", "Semua program yang tercatat di smart contract Sepolia.")
    programs = get_all_programs()

    if not programs:
        st.info("Belum ada program di blockchain.")
    else:
        filter_status = st.pills(
            "Filter status",
            ["Semua"] + [s.capitalize() for s in STATUS_LIST],
            default="Semua",
        )
        shown = [
            p
            for p in programs
            if filter_status in (None, "Semua")
            or status_name(p["status_enum"]).capitalize() == filter_status
        ]
        st.caption(f"Menampilkan {len(shown)} dari {len(programs)} program")
        left, right = st.columns(2)
        for i, p in enumerate(shown):
            (left if i % 2 == 0 else right).markdown(
                campaign_card(p), unsafe_allow_html=True
            )

# =========================================================
# PAGE: BUAT PROGRAM
# =========================================================

elif menu == "Buat Program":
    page_header("Buat Program", "Niatkan kebaikan, lalu catat di blockchain Sepolia via MetaMask.")

    form_col, info_col = st.columns([3, 2], gap="large")

    with form_col:
        nama = st.text_input("Nama program *", key="buat_nama")
        deskripsi = st.text_area("Deskripsi", height=110, key="buat_desc")
        target_eth = st.number_input(
            "Target dana (ETH) *", min_value=0.000001, value=0.01, format="%.6f", key="buat_target"
        )
        metadata_uri = st.text_input(
            "Metadata URI (opsional)", value="https://example.com/amal.json", key="buat_uri"
        )

        st.divider()
        if not nama.strip() or target_eth <= 0:
            st.warning("Isi Nama program dan Target dana (> 0) terlebih dahulu untuk mengaktifkan tombol transaksi.")
            render_metamask_action(key="mm_buat_idle")
        else:
            target_wei_str = str(w3.to_wei(target_eth, "ether"))
            render_metamask_action(
                key="mm_buat_tx",
                fn_name="buatProgramAmal",
                args=[nama.strip(), deskripsi.strip(), target_wei_str, metadata_uri.strip()],
                button_label="Buat Program via MetaMask",
            )

    with info_col:
        st.markdown(
            '<div class="note"><b>Cara kerja di Sepolia:</b><br>'
            "1. Isi data program di sebelah kiri.<br>"
            "2. Pastikan MetaMask terhubung ke jaringan <b>Sepolia</b>.<br>"
            "3. Klik <b>Buat Program via MetaMask</b> dan konfirmasi di pop-up wallet Anda.</div>",
            unsafe_allow_html=True,
        )

# =========================================================
# PAGE: DETAIL & RIWAYAT
# =========================================================

elif menu == "Detail & Riwayat":
    page_header("Detail & Riwayat", "Telusuri data program dan setiap aliran dananya di Sepolia.")

    p, programs = campaign_select("Pilih program")
    if not programs:
        st.info("Belum ada program.")
    else:
        token_id = p["token_id"]
        st.markdown(campaign_card(p, full_desc=True), unsafe_allow_html=True)
        st.markdown(stepper(p["status_enum"]), unsafe_allow_html=True)

        try:
            pengelola = amal_contract.functions.getPengelolaProgram(token_id).call()
            st.caption("Pengelola / pemilik NFT")
            st.code(pengelola, language="text")
        except Exception:
            pass

        st.subheader("Jejak dana")
        try:
            riwayat = amal_contract.functions.getRiwayat(token_id).call()
            if not riwayat:
                st.info("Belum ada riwayat.")
            else:
                st.markdown(timeline(riwayat), unsafe_allow_html=True)
                with st.expander("Lihat tabel lengkap"):
                    rows = [
                        {
                            "Aksi": r[0],
                            "Alamat": r[1],
                            "Jumlah (ETH)": float(eth(r[2])),
                            "Waktu": datetime.fromtimestamp(r[3]).strftime("%Y-%m-%d %H:%M:%S"),
                            "Keterangan": r[4] if len(r) > 4 else "",
                        }
                        for r in riwayat
                    ]
                    st.dataframe(rows, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(f"Gagal mengambil riwayat: {e}")

# =========================================================
# PAGE: SEDEKAH (DONASI)
# =========================================================

elif menu == "Sedekah":
    page_header("Sedekah", "Salurkan donasi ke program pilihan Anda menggunakan MetaMask.")

    p, programs = campaign_select("Pilih program", key="donasi_select")
    if not programs:
        st.info("Belum ada program untuk didonasikan.")
    else:
        token_id = p["token_id"]
        sisa = max(p["target"] - p["terkumpul"], 0)

        info_col, form_col = st.columns([3, 2], gap="large")

        with info_col:
            st.markdown(campaign_card(p), unsafe_allow_html=True)
            st.caption(f"Sisa target: **{fmt_eth(sisa)}**")

        with form_col:
            if p["status_enum"] >= 2:
                st.info("Program ini sudah ditutup untuk donasi karena dana telah disalurkan.")
            elif sisa <= 0:
                st.success("Target program sudah tercapai. Terima kasih para donatur!")
            else:
                max_val = float(eth(sisa))
                nominal = st.number_input(
                    "Nominal donasi (ETH)",
                    min_value=0.000001,
                    max_value=max_val,
                    value=min(0.001, max_val),
                    format="%.6f",
                    key="donasi_nominal",
                )
                confirm = st.checkbox("Saya mengonfirmasi donasi ini", key="donasi_confirm")
                if not confirm:
                    st.caption("Centang konfirmasi di atas untuk memunculkan tombol MetaMask.")
                    render_metamask_action(key="mm_donasi_idle")
                else:
                    render_metamask_action(
                        key="mm_donasi_tx",
                        fn_name="donasi",
                        args=[int(token_id)],
                        value_eth=nominal,
                        button_label=f"Kirim Sedekah ({nominal:.6f} ETH)",
                    )

# =========================================================
# PAGE: PENYALURAN
# =========================================================

elif menu == "Penyaluran":
    page_header("Penyaluran", "Salurkan dana terkumpul ke penerima manfaat, lalu tutup program.")

    p, programs = campaign_select("Pilih program", key="salur_select")
    if not programs:
        st.info("Belum ada program.")
    else:
        token_id = p["token_id"]
        status_enum = p["status_enum"]
        st.markdown(campaign_card(p), unsafe_allow_html=True)
        st.markdown(stepper(status_enum), unsafe_allow_html=True)

        try:
            pengelola = amal_contract.functions.getPengelolaProgram(token_id).call()
        except Exception:
            pengelola = None

        st.write("")
        st.info(
            f"Hanya wallet pengelola program (`{pengelola}`) yang dapat menandatangani "
            "penyaluran atau penyelesaian program di MetaMask."
        )

        if status_enum == 0:
            sisa = max(p["target"] - p["terkumpul"], 0)
            st.info(
                f"Program masih menggalang dana. Sisa target: **{fmt_eth(sisa)}**. "
                "Penyaluran dibuka setelah target tercapai."
            )

        elif status_enum == 1:
            st.markdown(f"Dana yang akan disalurkan: **{fmt_eth(p['terkumpul'])}**")
            penerima = st.text_input("Alamat penerima manfaat *", placeholder="0x...", key="salur_penerima")
            keterangan = st.text_input(
                "Keterangan penyaluran",
                placeholder="mis. Pembangunan sumur di Desa Sukamaju",
                key="salur_ket",
            )
            confirm = st.checkbox("Saya memastikan alamat penerima sudah benar", key="salur_confirm")

            if not Web3.is_address(penerima.strip()) or not confirm:
                st.caption("Isi alamat penerima yang valid (0x...) dan centang konfirmasi.")
                render_metamask_action(key="mm_salur_idle")
            else:
                render_metamask_action(
                    key="mm_salur_tx",
                    fn_name="salurkanDana",
                    args=[
                        int(token_id),
                        Web3.to_checksum_address(penerima.strip()),
                        keterangan.strip(),
                    ],
                    button_label="Salurkan Dana via MetaMask",
                )

        elif status_enum == 2:
            st.markdown("Dana sudah disalurkan. Tutup program dengan catatan penyelesaian.")
            catatan = st.text_input(
                "Catatan penyelesaian",
                placeholder="mis. Sumur selesai dibangun dan sudah dipakai warga",
                key="selesai_catatan",
            )
            render_metamask_action(
                key="mm_selesai_tx",
                fn_name="selesaikanProgram",
                args=[int(token_id), catatan.strip()],
                button_label="Tandai Program Selesai via MetaMask",
            )

        else:
            st.success("Program ini sudah selesai. Lihat perjalanan dananya di menu **Detail & Riwayat**.")

# =========================================================
# PAGE: DOMPET
# =========================================================

elif menu == "Dompet":
    page_header("Dompet", "Hubungkan MetaMask dan periksa saldo Sepolia ETH Anda.")

    wallet_result = render_metamask_action(key="mm_dompet_main")
    wallet = wallet_result.get("wallet", {}) if isinstance(wallet_result, dict) else {}

    if wallet.get("connected") and wallet.get("address"):
        address = Web3.to_checksum_address(wallet["address"])
        st.success("Wallet terhubung.")
        st.code(address, language="text")
        if wallet.get("isSepolia"):
            bal = w3.eth.get_balance(address)
            st.metric("Saldo Sepolia ETH", fmt_eth(bal))
        else:
            st.warning("Silakan klik tombol **Pindah ke Sepolia** di atas agar jaringan sesuai (Chain ID 11155111).")
    else:
        st.info("Klik **Connect MetaMask** di atas untuk menghubungkan akun Sepolia Anda.")

st.write("")
st.caption(
    "Amal Transparan — Praktikum Blockchain · Smart contract: `AmalTransparan.sol` · "
    "Jaringan: Sepolia Testnet."
)