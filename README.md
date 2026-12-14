# Amal Transparan

Platform penggalangan dana dan sedekah jariyah transparan berbasis blockchain Ethereum **Sepolia Testnet**. Setiap program amal dicetak sebagai sertifikat NFT (ERC-721), dan seluruh aliran dana—mulai dari pembuatan program, donasi, penyaluran, hingga penyelesaian—tercatat permanen di *smart contract* sehingga dapat diaudit secara terbuka.

**Teknologi:** Solidity `0.8.28` + OpenZeppelin (ERC-721), Hardhat, Web3.py, Ethers.js v6 + MetaMask, Streamlit.

## Alur Program

```text
Dibuat  ->  Terkumpul  ->  Disalurkan  ->  Selesai
```

| Tahap | Terjadi saat | Aktor |
| :--- | :--- | :--- |
| **Dibuat** | Program didaftarkan & NFT sertifikat (`AMAL`) dicetak | Pengelola |
| **Terkumpul** | Total donasi mencapai target secara otomatis | Donatur |
| **Disalurkan** | Seluruh dana dikirim ke alamat penerima manfaat | Pengelola |
| **Selesai** | Program ditutup dengan catatan penyelesaian | Pengelola |

## Prasyarat

- Node.js 18 atau lebih baru
- Python 3.10 atau lebih baru
- Ekstensi browser **MetaMask** (dengan jaringan **Sepolia Testnet** & saldo Sepolia ETH)
- Endpoint RPC Sepolia (mis. dari Alchemy atau Infura)

## Struktur Proyek

```text
AMALDANAJARIAH/
├── .github/workflows/
│   └── slither.yml               # Static analysis CI untuk smart contract
├── .streamlit/
│   └── secrets.toml.example      # Contoh konfigurasi secrets Streamlit
├── contracts/
│   ├── crowdfunding.sol          # Smart contract AmalTransparan (ERC-721)
│   └── AmalTransparan.json       # ABI kontrak (fallback untuk deployment UI)
├── scripts/
│   └── deploy.js                 # Skrip deploy Hardhat (menulis deployment.json)
├── test/
│   └── AmalTransparan.js         # Unit test smart contract (Hardhat + Chai)
├── .env.example                  # Contoh environment variable Hardhat
├── app.py                        # Aplikasi web Streamlit + komponen MetaMask
├── deployment.json               # Informasi alamat kontrak di Sepolia
├── hardhat.config.js             # Konfigurasi compiler Solidity & jaringan Sepolia
├── package.json                  # Dependensi Node.js / Hardhat
└── requirements.txt              # Dependensi Python (streamlit, web3)
```

## Instalasi & Menjalankan Aplikasi

### 1. Kloning & Instalasi Dependensi

```bash
# Dependensi Python (disarankan menggunakan virtual environment)
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Dependensi Hardhat & OpenZeppelin (opsional jika ingin compile/test/deploy kontrak)
npm install
```

### 2. Konfigurasi Secrets Aplikasi

Salin `.streamlit/secrets.toml.example` menjadi `.streamlit/secrets.toml` lalu isi RPC URL Sepolia dan alamat kontrak:

```toml
SEPOLIA_RPC_URL = "https://eth-sepolia.g.alchemy.com/v2/YOUR_API_KEY"
CONTRACT_ADDRESS = "0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5"
```

### 3. Jalankan Aplikasi Streamlit

```bash
streamlit run app.py
```

Buka alamat yang ditampilkan di terminal (default: `http://localhost:8501`).

## Pengujian & Deployment Smart Contract (Opsional)

Untuk mengompilasi dan menjalankan *unit test* lokal Hardhat:

```bash
npm run compile
npm test
```

Jika ingin men-deploy ulang *smart contract* ke Sepolia:

1. Salin `.env.example` menjadi `.env`, lalu isi `SEPOLIA_RPC_URL` dan `DEPLOYER_PRIVATE_KEY`.
2. Jalankan perintah deploy:

```bash
npm run deploy:sepolia
```

Skrip `scripts/deploy.js` akan otomatis memperbarui `deployment.json`. Pastikan juga menyinkronkan `CONTRACT_ADDRESS` di `.streamlit/secrets.toml` serta ABI di `contracts/AmalTransparan.json` jika kontrak diubah.

## Kontrak Ter-deploy (Sepolia Testnet)

- **Contract Name:** `AmalTransparan` (`AMAL`)
- **Network:** Ethereum Sepolia (`Chain ID: 11155111`)
- **Address:** `0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5`

## Catatan Keamanan

- Penandatanganan transaksi dilakukan sepenuhnya di sisi browser melalui **MetaMask** — aplikasi tidak pernah meminta atau menyimpan *private key* pengguna.
- Jangan pernah melakukan *commit* file `.env` atau `.streamlit/secrets.toml` ke repositori publik.
# CROWDFUNDING
# CROWDFUNDING
