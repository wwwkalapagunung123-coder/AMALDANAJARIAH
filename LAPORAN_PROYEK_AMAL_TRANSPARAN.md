# LAPORAN PROYEK MATA KULIAH BLOCKCHAIN

---

## BAGIAN AWAL

### HALAMAN SAMPUL

<div align="center">

**LAPORAN PROYEK AKHIR**  
**PENGEMBANGAN PLATFORM PENGGALANGAN DANA TRANSPARAN BERBASIS BLOCKCHAIN ETHEREUM SEPOLIA (*AMAL TRANSPARAN*)**

<br>

`[SISIPKAN LOGO UIN SIBER SYEKH NURJATI CIREBON]`

<br>

**Disusun untuk Memenuhi Tugas Mata Kuliah Blockchain**  
**Dosen Pengampu:** Muhammad Iszul Wilsa, S.Si., M.Cs.

<br>

**Disusun Oleh Kelompok [Nomor Kelompok]:**

| No | Nama Anggota | NIM | Peran |
| :-: | :--- | :--- | :--- |
| 1 | Muhammad David Rizal *(tercatat di riwayat Git)* | `[Isi NIM]` | `[Misal: Smart Contract & Frontend]` |
| 2 | `[Nama Anggota 2]` | `[Isi NIM]` | `[Isi Peran]` |
| 3 | `[Nama Anggota 3]` | `[Isi Peran / NIM]` | `[Isi Peran]` |
| 4 | `[Nama Anggota 4 - jika ada]` | `[Isi NIM]` | `[Isi Peran]` |

<br>

**JURUSAN INFORMATIKA**  
**FAKULTAS ILMU KOMPUTER / FAKULTAS [SESUAIKAN FAKULTAS]**  
**UNIVERSITAS ISLAM NEGERI (UIN) SIBER SYEKH NURJATI CIREBON**  
**2026**

</div>

---

### DAFTAR ISI

- **BAGIAN AWAL**
  - Halaman Sampul
  - Daftar Isi
  - Daftar Gambar
  - Daftar Tabel
  - Daftar Lampiran
- **BAB I. PENDAHULUAN**
  - 1.1 Latar Belakang
  - 1.2 Rumusan Masalah
  - 1.3 Tujuan Proyek
  - 1.4 Manfaat Proyek
- **BAB II. LANDASAN TEORI**
  - 2.1 Konsep Dasar Blockchain
  - 2.2 Karakteristik dan Mekanisme Blockchain
  - 2.3 Smart Contract dan Standar Token ERC-721
  - 2.4 Bahasa Pemrograman Solidity
  - 2.5 Ethereum Virtual Machine (EVM)
  - 2.6 Transaksi dan Gas Fee
  - 2.7 Wallet Blockchain dan MetaMask
  - 2.8 Web3, Web3.py, dan Ethers.js
  - 2.9 Hardhat Development Environment
  - 2.10 Sepolia Testnet
  - 2.11 Teknologi Pendukung Pengembangan Sistem
- **BAB III. ANALISIS DAN PERANCANGAN SISTEM**
  - 3.1 Gambaran Umum Sistem
  - 3.2 Analisis Kebutuhan Sistem
  - 3.3 Perancangan Sistem
  - 3.4 Perancangan Smart Contract
- **BAB IV. IMPLEMENTASI SISTEM**
  - 4.1 Lingkungan Pengembangan
  - 4.2 Implementasi Smart Contract
  - 4.3 Implementasi Fungsi dan Event
  - 4.4 Implementasi Frontend
  - 4.5 Implementasi Integrasi MetaMask
  - 4.6 Implementasi Web3 dan Interaksi Blockchain
  - 4.7 Implementasi Fitur Utama
  - 4.8 Deployment Smart Contract
  - 4.9 Deployment Aplikasi
  - 4.10 Audit Keamanan
- **BAB V. HASIL DAN PEMBAHASAN**
  - 5.1 Hasil Implementasi Sistem
  - 5.2 Hasil Implementasi Smart Contract
  - 5.3 Hasil Deployment
  - 5.4 Hasil Transaksi Blockchain
  - 5.5 Hasil Pengujian Sistem
  - 5.6 Hasil Audit Keamanan
  - 5.7 Pembahasan dan Evaluasi Sistem
  - 5.8 Kendala dan Solusi
- **BAB VII. PENUTUP**
  - 7.1 Kesimpulan
  - 7.2 Saran Pengembangan
- **DAFTAR PUSTAKA**

---

### DAFTAR GAMBAR

- Gambar 3.1 Diagram Arsitektur Sistem *Amal Transparan*
- Gambar 3.2 Diagram Alur Status (*State Machine*) Program Amal
- Gambar 3.3 *Sequence Diagram* Alur Donasi dan Penyaluran Dana
- Gambar 3.4 Rancangan Antarmuka (*Wireframe*) Halaman Utama dan Penyaluran
- Gambar 5.1 Tangkapan Layar Halaman Beranda Aplikasi *Amal Transparan* *(Lampiran Screenshot)*
- Gambar 5.2 Tangkapan Layar Halaman Program Amal dan Filter Status *(Lampiran Screenshot)*
- Gambar 5.3 Tangkapan Layar Halaman Buat Program & Integrasi MetaMask *(Lampiran Screenshot)*
- Gambar 5.4 Tangkapan Layar Halaman Detail & Riwayat Jejak Dana *(Lampiran Screenshot)*
- Gambar 5.5 Tangkapan Layar Halaman Sedekah dan Konfirmasi MetaMask *(Lampiran Screenshot)*
- Gambar 5.6 Tangkapan Layar Halaman Penyaluran Dana *(Lampiran Screenshot)*
- Gambar 5.7 Tangkapan Layar Halaman Dompet dan Verifikasi Kontrak di Sepolia Etherscan *(Lampiran Screenshot)*

---

### DAFTAR TABEL

- Tabel 3.1 Aktor dan Hak Akses Sistem *Amal Transparan*
- Tabel 3.2 Kebutuhan Fungsional Sistem
- Tabel 3.3 Ringkasan Struktur Data dan State Variables Smart Contract `AmalTransparan`
- Tabel 3.4 Daftar Fungsi dan Hak Akses Smart Contract `AmalTransparan`
- Tabel 4.1 Spesifikasi Perangkat Keras dan Perangkat Lunak Lingkungan Pengembangan
- Tabel 5.1 Ringkasan Hasil Kompilasi Smart Contract `AmalTransparan`
- Tabel 5.2 Informasi Deployment Smart Contract dan Aplikasi
- Tabel 5.3 Catatan Hasil Transaksi Blockchain di Jaringan Sepolia Testnet
- Tabel 5.4 Hasil Pengujian Black-Box Sistem *Amal Transparan*
- Tabel 5.5 Hasil Audit Keamanan Smart Contract `AmalTransparan`
- Tabel 5.6 Kendala Pengembangan dan Solusi yang Diterapkan

---

### DAFTAR LAMPIRAN

- Lampiran A: Kode Sumber Lengkap Smart Contract (`contracts/crowdfunding.sol`)
- Lampiran B: Skrip Deployment Hardhat (`scripts/deploy.js`) dan Konfigurasi (`hardhat.config.js`)
- Lampiran C: Konfigurasi Workflow Slither (`.github/workflows/slither.yml`)

---

## BAB I. PENDAHULUAN

### 1.1 Latar Belakang

Penggalangan dana sosial dan sedekah jariyah (*crowdfunding* amal) merupakan instrumen penting dalam pemberdayaan masyarakat, pembangunan fasilitas umum, serta bantuan kemanusiaan. Namun, pada platform penggalangan dana konvensional yang dikelola secara terpusat (*centralized*), seluruh catatan donasi, saldo terkumpul, hingga bukti penyaluran dana tersimpan di dalam basis data privat milik penyedia layanan. Kondisi ini menimbulkan beberapa permasalahan nyata, antara lain rendahnya transparansi aliran dana secara *real-time*, ketergantungan penuh pada kepercayaan terhadap pengelola tanpa mekanisme verifikasi independen, serta potensi manipulasi atau ketidakjelasan laporan penyaluran dana kepada penerima manfaat.

Dalam konteks sedekah jariyah, kepercayaan (*amanah*) dan akuntabilitas menjadi aspek yang sangat krusial. Donatur membutuhkan kepastian bahwa dana yang disedekahkan benar-benar tercatat secara utuh, tidak diubah secara sepihak, dan dapat ditelusuri kapan serta ke alamat mana dana tersebut disalurkan. Di sisi lain, pengelola program membutuhkan bukti autentik kepemilikan dan pertanggungjawaban program yang dapat diverifikasi oleh publik tanpa harus membocorkan kredensial administratif sistem.

Teknologi *blockchain* menawarkan paradigma baru untuk menjawab persoalan transparansi dan akuntabilitas tersebut. Melalui sifat *immutability* (data yang telah tercatat di dalam blok tidak dapat diubah atau dihapus), *transparency* (seluruh transaksi dapat diaudit secara terbuka melalui *block explorer*), dan *decentralization* (eksekusi logika berjalan di atas jaringan node yang terdistribusi tanpa titik kendali tunggal), *blockchain* memungkinkan pencatatan aliran dana amal secara terbuka dan permanen. Dengan memanfaatkan *smart contract* pada jaringan Ethereum (khususnya *testnet* Sepolia), aturan penggalangan dana, pencapaian target, pembatasan hak penyaluran hanya oleh pengelola sah, serta pencatatan riwayat transaksi dapat dijalankan secara deterministik dan otomatis.

Berdasarkan urgensi tersebut, proyek **Amal Transparan** dikembangkan sebagai aplikasi terdesentralisasi (*Decentralized Application* / DApp) untuk penggalangan dana sedekah jariyah. Sistem ini memadukan *smart contract* berbasis standar **ERC-721 (NFT)** sebagai sertifikat kepemilikan program amal, jaringan uji **Ethereum Sepolia Testnet**, dompet digital **MetaMask** untuk penandatanganan transaksi langsung oleh pengguna, serta antarmuka web interaktif berbasis **Streamlit** dan **Web3.py**.

### 1.2 Rumusan Masalah

Berdasarkan latar belakang di atas, rumusan masalah yang ingin diselesaikan melalui proyek ini adalah sebagai berikut:

1. Bagaimana merancang dan mengimplementasikan *smart contract* penggalangan dana sedekah jariyah yang mampu mencatat siklus hidup program secara transparan mulai dari pembuatan, pengumpulan donasi, penyaluran dana, hingga penyelesaian program?
2. Bagaimana mekanisme pembatasan hak akses (*access control*) pada *smart contract* agar hanya pengelola sah yang dapat menyalurkan dana terkumpul dan menutup program amal?
3. Bagaimana mengintegrasikan antarmuka web berbasis Streamlit dengan *Web3.py* (untuk pembacaan data) serta *MetaMask* dan *Ethers.js* (untuk penandatanganan transaksi di browser) pada jaringan Ethereum Sepolia Testnet?
4. Bagaimana memverifikasi fungsionalitas dan keamanan *smart contract* agar terhindar dari celah keamanan umum seperti *reentrancy*, *integer overflow*, dan penyalahgunaan hak akses?

### 1.3 Tujuan Proyek

Tujuan teknis dan fungsional yang dicapai dari pembangunan aplikasi **Amal Transparan** meliputi:

1. Membangun *smart contract* `AmalTransparan` menggunakan bahasa Solidity (`^0.8.28`) yang mewarisi standar `ERC721URIStorage` dari OpenZeppelin untuk menerbitkan NFT Sertifikat Program Amal (`AMAL`) bagi setiap program yang dibuat.
2. Mengimplementasikan alur status program terstruktur (`DIBUAT -> TERKUMPUL -> DISALURKAN -> SELESAI`) beserta pencatatan riwayat aliran dana (`RiwayatAmal`) dan *event log* secara *on-chain*.
3. Mengintegrasikan aplikasi web Streamlit dengan jaringan **Sepolia Testnet** (Chain ID `11155111`) melalui koneksi RPC untuk pembacaan data dan komponen kustom `streamlit.components.v2` bersama MetaMask untuk eksekusi transaksi tulis.
4. Melakukan *deployment* *smart contract* ke jaringan Ethereum Sepolia Testnet menggunakan Hardhat dan mempublikasikan antarmuka web agar dapat diakses secara daring.
5. Melakukan pengujian fungsional (*Black-Box Testing*) dan tinjauan keamanan (*security audit*) terhadap *smart contract* yang dibangun.

### 1.4 Manfaat Proyek

1. **Bagi Donatur / Pengguna Publik:**
   - Memberikan transparansi penuh dalam memantau progres pengumpulan dana, identitas pengelola program, alamat penerima manfaat, nominal donasi, dan riwayat waktu transaksi langsung dari *blockchain* maupun Sepolia Etherscan.
   - Menjamin keamanan dana karena donatur menandatangani transaksi sendiri melalui MetaMask tanpa menyerahkan *private key* kepada server aplikasi.
2. **Bagi Pengelola Program Amal:**
   - Memperoleh sertifikat kepemilikan program berupa token ERC-721 (`Sertifikat Amal Transparan`) yang menjadi bukti otorisasi resmi dalam menyalurkan dan menyelesaikan program.
   - Meningkatkan kredibilitas dan kepercayaan donatur karena setiap langkah penyaluran disertai keterangan dan tercatat permanen secara *on-chain*.
3. **Bagi Pengembang dan Akademisi:**
   - Menjadi studi kasus implementasi arsitektur DApp *hybrid* (Python/Streamlit + Web3.py untuk *read-only* dan JavaScript/Ethers.js + MetaMask untuk *client-side signing*), serta penerapan pola keamanan *Checks-Effects-Interactions* (CEI) pada Solidity.

---

## BAB II. LANDASAN TEORI

### 2.1 Konsep Dasar Blockchain

*Blockchain* adalah struktur data buku besar terdistribusi (*distributed ledger*) yang menyimpan catatan transaksi dalam bentuk blok-blok yang saling terhubung secara kronologis menggunakan fungsi kriptografi (*hash*). Konsep ini pertama kali dipopulerkan oleh Satoshi Nakamoto (2008) sebagai fondasi sistem pembayaran elektronik *peer-to-peer* Bitcoin, kemudian diperluas oleh Vitalik Buterin (2014) melalui Ethereum agar mampu menjalankan kode program terdesentralisasi. Setiap blok pada *blockchain* memuat sekumpulan transaksi yang valid, cap waktu (*timestamp*), dan nilai *hash* dari blok sebelumnya (*previous block hash*), sehingga membentuk rantai data yang saling bergantung dan sangat sulit dimanipulasi.

### 2.2 Karakteristik dan Mekanisme Blockchain

Teknologi *blockchain* memiliki karakteristik utama yang mendukung sistem transparansi dana amal:

1. **Desentralisasi:** Data tidak disimpan di satu server pusat, melainkan direplikasi pada ribuan node yang tersebar di seluruh dunia, sehingga tidak ada otoritas tunggal yang dapat memblokir atau mengubah catatan secara sepihak.
2. **Immutability (Kekekalan Data):** Karena setiap blok menyimpan *hash* dari blok sebelumnya, mengubah satu bit data pada transaksi lama akan mengubah *hash* blok tersebut dan membatalkan seluruh rantai blok setelahnya.
3. **Transparansi dan Auditabilitas:** Pada *public blockchain* seperti Ethereum (dan jaringan ujinya Sepolia), seluruh transaksi, alamat pengirim/penerima, jumlah transfer, serta *event log* bersifat publik dan dapat diverifikasi oleh siapa saja menggunakan *block explorer*.
4. **Mekanisme Konsensus:** Jaringan Ethereum modern (pasca-*The Merge*) menggunakan mekanisme konsensus **Proof of Stake (PoS)**, di mana validator mengunci (*stake*) sejumlah ETH untuk memvalidasi blok baru dan menjaga keamanan jaringan secara hemat energi.

### 2.3 Smart Contract dan Standar Token ERC-721

*Smart contract* adalah program komputer yang tersimpan dan dieksekusi di atas jaringan *blockchain* ketika kondisi yang telah diprogramkan terpenuhi (*deterministic execution*). Dalam proyek *Amal Transparan*, *smart contract* mengelola logika donasi, transisi status program, dan penyimpanan riwayat aliran dana.

Selain mengelola ETH (*native currency*), proyek ini mengadopsi standar **ERC-721 (*Non-Fungible Token* / NFT)** melalui implementasi **`ERC721URIStorage`** dari pustaka **OpenZeppelin Contracts v5.6.1**. Berbeda dengan token ERC-20 yang bersifat *fungible* (saling menggantikan dan bernilai sama), setiap token ERC-721 memiliki `tokenId` yang unik. Pada `AmalTransparan`, setiap program amal baru akan mencetak (*mint*) satu NFT sertifikat (`Sertifikat Amal Transparan`, simbol `AMAL`) kepada pembuatnya. Kepemilikan NFT tersebut berfungsi ganda: sebagai sertifikat digital unik program amal dan sebagai penanda hak akses pengelola (*ownerOf(tokenId)*) yang berhak menyalurkan serta menyelesaikan program.

### 2.4 Bahasa Pemrograman Solidity

**Solidity** adalah bahasa pemrograman berorientasi objek dan *statically typed* yang dirancang khusus untuk menulis *smart contract* yang berjalan di atas *Ethereum Virtual Machine* (EVM). Proyek ini menggunakan Solidity versi **`0.8.28`**. Sejak versi `0.8.0`, Solidity secara bawaan menerapkan pemeriksaan *arithmetic overflow/underflow* otomatis sehingga operasi penjumlahan dan pengurangan tidak lagi rentan terhadap *integer wrap-around*. Selain itu, Solidity mendukung fitur penting seperti `struct`, `enum`, `mapping`, `modifier` untuk validasi akses, `event` untuk pencatatan log murah di luar *storage*, serta `pragma experimental SMTChecker` untuk verifikasi formal kondisi `assert`.

### 2.5 Ethereum Virtual Machine (EVM)

*Ethereum Virtual Machine* (EVM) adalah mesin virtual berbasis *stack* yang berfungsi sebagai lingkungan *runtime* bagi seluruh *smart contract* di jaringan Ethereum. Kode sumber Solidity dikompilasi menjadi *EVM bytecode* dan *Application Binary Interface* (ABI). Setiap node di jaringan menjalankan EVM untuk mengeksekusi *bytecode* yang sama secara deterministik sehingga seluruh node mencapai konsensus terhadap perubahan *state* global. Proyek *Amal Transparan* menargetkan kompilasi EVM versi **`cancun`** sebagaimana dikonfigurasi dalam berkas `hardhat.config.js`.

### 2.6 Transaksi dan Gas Fee

Setiap operasi yang mengubah *state* pada *blockchain* (seperti `buatProgramAmal`, `donasi`, `salurkanDana`, dan `selesaikanProgram`) disebut transaksi tulis (*write transaction*) dan membutuhkan biaya komputasi yang disebut **Gas Fee**. *Gas* adalah satuan ukur usaha komputasi yang dibutuhkan EVM untuk mengeksekusi instruksi, sedangkan biaya total transaksi dihitung dari perkalian *Gas Used* dengan harga per unit gas (dalam satuan **Gwei**, di mana $1\text{ ETH} = 10^9\text{ Gwei} = 10^{18}\text{ Wei}$). Sebaliknya, pemanggilan fungsi baca (`view`/`pure`) seperti `daftarProgram` atau `getRiwayat` tidak mengubah *state* jaringan sehingga tidak memerlukan transaksi *on-chain* maupun *gas fee*.

### 2.7 Wallet Blockchain dan MetaMask

*Wallet blockchain* adalah perangkat lunak yang mengelola pasangan kunci kriptografi (*public key* yang diturunkan menjadi alamat Ethereum `0x...` dan *private key* untuk menandatangani transaksi). **MetaMask** merupakan *non-custodial browser extension wallet* paling populer di ekosistem Ethereum. MetaMask menyuntikkan objek penyedia standar EIP-1193 (`window.ethereum`) ke dalam browser sehingga aplikasi web dapat meminta izin akses akun (`eth_requestAccounts`), memeriksa atau mengganti jaringan (`wallet_switchEthereumChain`), serta memunculkan *pop-up* konfirmasi penandatanganan transaksi oleh pengguna tanpa pernah mengekspos *private key* ke server aplikasi.

### 2.8 Web3, Web3.py, dan Ethers.js

Konsep **Web3** merujuk pada generasi internet terdesentralisasi di mana pengguna berinteraksi langsung dengan protokol *blockchain* melalui dompet digital. Untuk menjembatani aplikasi web dengan node Ethereum melalui protokol JSON-RPC, proyek *Amal Transparan* menggabungkan dua pustaka secara komplementer:

- **Web3.py (`v7.16.0`):** Pustaka Python yang berjalan di sisi server Streamlit. Web3.py digunakan untuk terhubung ke endpoint RPC Sepolia, memverifikasi Chain ID, membaca saldo ETH (`w3.eth.get_balance`), mengonversi satuan Ether/Wei, serta memanggil fungsi baca (`call()`) pada kontrak `AmalTransparan`.
- **Ethers.js (`v6.13.4`):** Pustaka JavaScript ringan yang berjalan di sisi browser pengguna (di dalam komponen kustom Streamlit). Ethers.js membungkus objek `window.ethereum` menggunakan `ethers.BrowserProvider` dan `ethers.Contract` untuk menyusun transaksi tulis dan mengirimkannya ke MetaMask agar ditandatangani langsung oleh pengguna.

### 2.9 Hardhat Development Environment

**Hardhat** (`v2.29.1`) adalah kerangka kerja pengembangan Ethereum berbasis Node.js yang menyediakan lingkungan terintegrasi untuk kompilasi Solidity, pengujian otomatis, *debugging* di jaringan lokal (*Hardhat Network*, Chain ID `31337`), serta *deployment* ke jaringan publik/testnet. Dengan bantuan plugin `@nomicfoundation/hardhat-toolbox` dan pustaka `dotenv`, pengembang dapat mengelola konfigurasi RPC dan *private key* deployer secara aman melalui variabel lingkungan `.env` tanpa menyimpannya ke dalam kode sumber.

### 2.10 Sepolia Testnet

**Sepolia Testnet** (Chain ID: `11155111`, heksadesimal: `0xaa36a7`) adalah jaringan uji resmi (*public testnet*) Ethereum yang menggunakan mekanisme konsensus Proof of Stake dan mereplikasi perilaku jaringan utama (*Mainnet*). ETH di jaringan Sepolia (*SepoliaETH*) tidak memiliki nilai ekonomi nyata dan dapat diperoleh secara gratis melalui *faucet* untuk keperluan pengujian *smart contract* dan DApp. Seluruh transaksi yang dieksekusi di Sepolia dapat diamati secara publik melalui **Sepolia Etherscan** (`https://sepolia.etherscan.io`).

### 2.11 Teknologi Pendukung Pengembangan Sistem

Pengembangan **Amal Transparan** didukung oleh beberapa teknologi pelengkap berikut:

1. **Streamlit (`v1.67.0`) & `streamlit.components.v2`:** Kerangka kerja Python untuk membangun antarmuka web interaktif secara cepat. Fitur `streamlit.components.v2` memungkinkan penyematan komponen HTML/CSS/JS dua arah yang berkomunikasi mulus dengan `session_state` Python.
2. **Alchemy RPC (`eth-sepolia.g.alchemy.com`):** Penyedia infrastruktur node Ethereum (*RPC provider*) yang stabil untuk menghubungkan backend Web3.py serta Hardhat ke jaringan Sepolia.
3. **OpenZeppelin Contracts (`v5.6.1`):** Pustaka standar industri yang menyediakan implementasi *smart contract* teraudit, khususnya `ERC721URIStorage`.
4. **Slither (`crytic/slither-action`):** Alat analisis statis keamanan Solidity yang diintegrasikan pada alur *Continuous Integration* (GitHub Actions) untuk mendeteksi kerentanan kontrak secara otomatis.
5. **Streamlit Community Cloud:** Layanan *hosting* aplikasi Streamlit yang mendukung manajemen rahasia konfigurasi melalui `.streamlit/secrets.toml`.

---

## BAB III. ANALISIS DAN PERANCANGAN SISTEM

### 3.1 Gambaran Umum Sistem

#### Deskripsi dan Tujuan Sistem
**Amal Transparan** adalah aplikasi penggalangan dana sedekah jariyah terdesentralisasi berbasis *smart contract* Ethereum yang dideploy pada jaringan Sepolia Testnet. Setiap program amal yang dibuat direpresentasikan sebagai satu unit aset NFT ERC-721 (`Sertifikat Amal Transparan` / `AMAL`) yang mencatat target dana, total dana terkumpul, status program, serta riwayat jejak dana secara permanen di dalam *blockchain*. Tujuan utama sistem ini adalah menyediakan platform donasi yang transparan, dapat diaudit oleh siapa saja, dan aman dari pengubahan data secara sepihak.

#### Permasalahan yang Diselesaikan
1. Ketertutupan informasi aliran dana pada platform penggalangan dana konvensional (donatur tidak dapat memverifikasi secara langsung apakah dana benar-benar dikirim ke rekening penerima manfaat).
2. Risiko penyalahgunaan wewenang atau perubahan catatan database secara diam-diam oleh administrator sistem terpusat.
3. Risiko keamanan penyimpanan *private key* di sisi server apabila aplikasi web menyimpan kunci dompet pengguna secara terpusat.

#### Solusi yang Ditawarkan
1. Menyimpan seluruh data program, nominal donasi, penerima manfaat, dan cap waktu (*timestamp*) langsung di dalam *smart contract* `AmalTransparan` pada Sepolia Testnet.
2. Menerapkan *state machine* empat tahap (`DIBUAT -> TERKUMPUL -> DISALURKAN -> SELESAI`) yang dikendalikan oleh *smart contract* dan diotorisasi melalui kepemilikan NFT ERC-721 (`hanyaPengelola`).
3. Menerapkan penandatanganan transaksi sisi klien (*client-side signing*) melalui MetaMask dan Ethers.js di browser sehingga pengguna memiliki kendali penuh atas dompetnya.

### 3.2 Analisis Kebutuhan Sistem

#### Aktor atau Pengguna Sistem

| No | Aktor | Deskripsi & Peran | Hak Akses pada Sistem |
| :-: | :--- | :--- | :--- |
| 1 | **Pengelola Program (Pemilik NFT)** | Individu atau lembaga yang mendaftarkan program amal dan menerima NFT sertifikat (`tokenId`). | Membuat program baru (`buatProgramAmal`), menyalurkan dana setelah target tercapai (`salurkanDana`), dan menandai program selesai (`selesaikanProgram`). |
| 2 | **Donatur** | Pengguna yang memiliki akun MetaMask dengan saldo Sepolia ETH dan ingin bersedekah. | Melihat daftar & detail program, menghubungkan MetaMask, dan mengirim donasi ETH (`donasi`). |
| 3 | **Publik / Verifikator** | Masyarakat umum atau auditor yang ingin memeriksa transparansi penyaluran dana. | Melihat statistik Beranda, daftar program, progres status, dan seluruh riwayat transaksi di menu Detail & Riwayat maupun Sepolia Etherscan (tanpa harus login/connect wallet). |
| 4 | **Penerima Manfaat** | Pihak yang berhak menerima dana amal sesuai tujuan program. | Pemilik alamat Ethereum (`address payable`) yang menerima transfer ETH langsung dari *smart contract* saat `salurkanDana` dieksekusi. |

*Tabel 3.1 Aktor dan Hak Akses Sistem Amal Transparan*

#### Kebutuhan Fungsional

| Kode | Kebutuhan Fungsional | Menu Terkait |
| :-: | :--- | :--- |
| **KF-01** | Sistem menampilkan ringkasan total program, total dana terkumpul, total target, dan 5 program terbaru. | Beranda |
| **KF-02** | Sistem menampilkan seluruh program amal dengan fitur penyaringan (*filter*) berdasarkan status (`Semua`, `Dibuat`, `Terkumpul`, `Disalurkan`, `Selesai`). | Program Amal |
| **KF-03** | Pengelola dapat membuat program amal baru (nama, deskripsi, target ETH, metadata URI) dan mencetak NFT sertifikat via MetaMask. | Buat Program |
| **KF-04** | Pengguna dapat menelusuri detail program, alur status 4 tahap (*stepper*), alamat pengelola NFT, *timeline* jejak dana, dan tabel riwayat lengkap. | Detail & Riwayat |
| **KF-05** | Donatur dapat memilih program aktif dan mengirimkan donasi ETH via MetaMask; status otomatis berubah menjadi `TERKUMPUL` saat target tercapai. | Sedekah |
| **KF-06** | Pengelola dapat menyalurkan seluruh dana terkumpul ke alamat penerima manfaat disertai keterangan penyaluran (saat status `TERKUMPUL`). | Penyaluran |
| **KF-07** | Pengelola dapat menutup program dengan catatan penyelesaian setelah dana disalurkan (saat status `DISALURKAN`). | Penyaluran |
| **KF-08** | Pengguna dapat menghubungkan/memutus MetaMask, berpindah jaringan ke Sepolia (Chain ID `11155111`), dan memeriksa saldo Sepolia ETH. | Dompet |

*Tabel 3.2 Kebutuhan Fungsional Sistem*

#### Kebutuhan Non-Fungsional
1. **Keamanan:** Tidak menyimpan *private key* pengguna di server; seluruh transaksi tulis wajib dikonfirmasi melalui MetaMask dan dilindungi validasi `require` serta pola *Checks-Effects-Interactions* pada *smart contract*.
2. **Transparansi:** Setiap perubahan status harus memancarkan (*emit*) *event* Solidity dan menyediakan tautan langsung ke Sepolia Etherscan pasca-transaksi.
3. **Ketersediaan & Aksesibilitas:** Antarmuka responsif berbasis web (Streamlit) dengan dukungan pembacaan data *read-only* tanpa keharusan memasang MetaMask bagi pengunjung umum.

### 3.3 Perancangan Sistem

#### Arsitektur Sistem

Sistem **Amal Transparan** mengadopsi arsitektur *hybrid* dua jalur: jalur **baca (*read*)** menggunakan `Web3.py` di sisi server Streamlit melalui RPC Alchemy Sepolia, dan jalur **tulis (*write*)** menggunakan komponen kustom `streamlit.components.v2` (`Ethers.js`) yang berkomunikasi langsung dengan ekstensi **MetaMask** di browser pengguna.

```mermaid
flowchart LR
    U[Pengguna / Browser] --> ST[Frontend Streamlit app.py]
    U <--> MM[MetaMask Extension window.ethereum]
    ST -->|Read-Only via Web3.py| RPC[Alchemy Sepolia RPC]
    ST <-->|State & Tx Config| COMP[Komponen Kustom v2 Ethers.js v6.13.4]
    COMP <-->|Sign & Send Tx| MM
    MM -->|Signed Tx EIP-1193| SEP[Ethereum Sepolia Testnet Chain ID 11155111]
    RPC <-->|eth_call / eth_getBalance| SEP
    SEP --> SC[Smart Contract AmalTransparan 0x0B7dB1...71E5]
    SEP -.->|Verifikasi Publik| EXP[Sepolia Etherscan]
```

*Gambar 3.1 Diagram Arsitektur Sistem Amal Transparan*

#### Alur Kerja Sistem

Siklus hidup setiap program amal di dalam *smart contract* berjalan secara berurutan melalui empat status utama:

```mermaid
stateDiagram-v2
    [*] --> DIBUAT : buatProgramAmal() + Mint NFT
    DIBUAT --> DIBUAT : donasi() [danaTerkumpul < targetDana]
    DIBUAT --> TERKUMPUL : donasi() [danaTerkumpul >= targetDana]
    TERKUMPUL --> TERKUMPUL : donasi() [masih dibuka s.d. disalurkan]
    TERKUMPUL --> DISALURKAN : salurkanDana() [oleh Pengelola / ownerOf]
    DISALURKAN --> SELESAI : selesaikanProgram() [oleh Pengelola / ownerOf]
    SELESAI --> [*]
```

*Gambar 3.2 Diagram Alur Status (State Machine) Program Amal*

Untuk memperjelas interaksi antar-komponen saat pengguna melakukan donasi maupun penyaluran dana, berikut adalah *sequence diagram* sistem:

```mermaid
sequenceDiagram
    actor User as Donatur / Pengelola
    participant UI as Streamlit UI (app.py)
    participant Comp as Komponen MetaMask (Ethers.js)
    participant MM as MetaMask Wallet
    participant Sepolia as Smart Contract AmalTransparan (Sepolia)

    UI->>Sepolia: Web3.py call daftarProgram() & getRiwayat()
    Sepolia-->>UI: Data program & status terkini
    User->>UI: Isi form (Nominal donasi / Alamat penerima) & Centang konfirmasi
    UI->>Comp: Kirim tx_config (address, ABI, fn_name, args, value_eth)
    User->>Comp: Klik tombol Kirim Transaksi via MetaMask
    Comp->>MM: Panggil contract[fn_name](...args, overrides)
    MM-->>User: Tampilkan Pop-up Konfirmasi & Estimasi Gas Fee
    User->>MM: Setujui & Tandatangani Transaksi
    MM->>Sepolia: Broadcast Signed Transaction ke Sepolia
    Sepolia-->>Comp: Return tx.hash & Wait receipt (tx.wait())
    Comp-->>UI: Tampilkan Link Sepolia Etherscan & Update last_tx
    User->>UI: Klik "Muat ulang data dari Sepolia"
    UI->>Sepolia: Web3.py refresh state terbaru
```

*Gambar 3.3 Sequence Diagram Alur Donasi dan Penyaluran Dana*

#### Rancangan Antarmuka (*Wireframe*)

Antarmuka dibagi menjadi dua area utama: **Sidebar Navigasi** di sisi kiri (berisi logo *Amal Transparan*, 7 tombol menu, indikator koneksi Sepolia & nomor blok terkini, alamat kontrak, serta kutipan hadits sedekah jariyah HR. Muslim) dan **Area Konten Utama** di sisi kanan yang diawali *Hero Banner* bertema Islami (gradien biru-teal dengan ornamen bintang geometris dan aksen emas).

```text
+---------------------------------------------------------------------------------+
| [SIDEBAR]                 | [HERO BANNER]                                       |
| +-----------------------+ |  [صدقة جارية]                                       |
| | [A] Amal Transparan   | |  Amal Transparan                                    |
| | Sedekah jariyah...    | |  Platform penggalangan dana transparan (Sepolia)    |
| +-----------------------+ +-----------------------------------------------------+
|  > Beranda (aktif)        | [BERANDA / KONTEN MENU AKTIF]                       |
|    Program Amal           | +---------------+ +---------------+ +-------------+ |
|    Buat Program           | | Total program | | Dana terkumpul| | Total target| |
|    Detail & Riwayat       | +---------------+ +---------------+ +-------------+ |
|    Sedekah                | +-------------------------------------------------+ |
|    Penyaluran             | | Aliran kebaikan           [=========>    ] 65.0%  | |
|    Dompet                 | +-------------------------------------------------+ |
| ------------------------- | Program terbaru:                                    |
| (*) Sepolia terhubung     | +-------------------------------------------------+ |
|     Block #xxxxxxx        | | #1 Pembangunan Sumur Desa            [Terkumpul]  | |
|     Kontrak: 0x0B7d..71E5 | | [===============================] 100.0%          | |
| +-----------------------+ +-------------------------------------------------+ |
| | "Apabila manusia..."  |                                                     |
| | HR. Muslim            | [PENYALURAN / SEDEKAH: STEPPER & KOMPONEN METAMASK]   |
| +-----------------------+ |  (1)-------(2)-------(3)-------(4)                 |
|                           |  Dibuat  Terkumpul  Disalurkan Selesai              |
|                           |  [Form Input] -> [Connect / Kirim via MetaMask]     |
+---------------------------------------------------------------------------------+
```

*Gambar 3.4 Rancangan Antarmuka (Wireframe) Aplikasi Amal Transparan*

### 3.4 Perancangan Smart Contract

#### Struktur Data, State Variables, dan Event

Kontrak `AmalTransparan` mewarisi `ERC721URIStorage` dan mendefinisikan struktur data sebagai berikut:

| Elemen | Nama | Tipe / Komponen | Keterangan |
| :--- | :--- | :--- | :--- |
| **Enum** | `StatusProgram` | `DIBUAT`, `TERKUMPUL`, `DISALURKAN`, `SELESAI` | Menentukan fase siklus hidup program amal (`0` s.d. `3`). |
| **Struct** | `ProgramAmal` | `tokenId`, `namaProgram`, `deskripsi`, `targetDana`, `danaTerkumpul`, `status`, `createdAt` | Menyimpan informasi utama dan progres finansial setiap program. |
| **Struct** | `RiwayatAmal` | `aksi`, `aktor`, `jumlah`, `timestamp`, `keterangan` | Mencatat log transparansi setiap aktivitas pada program. |
| **State Var** | `nextTokenId` | `uint256 private` (awal `1`) | Penghitung ID NFT inkremental untuk program berikutnya. |
| **Mapping** | `daftarProgram` | `mapping(uint256 => ProgramAmal) public` | Memetakan `tokenId` ke data `ProgramAmal`. |
| **Mapping** | `riwayatProgram` | `mapping(uint256 => RiwayatAmal[]) private` | Memetakan `tokenId` ke daftar riwayat aktivitasnya. |
| **Event** | `ProgramDibuat` | `(indexed tokenId, indexed pembuat, namaProgram, targetDana)` | Dipancarkan saat program baru didaftarkan & NFT dicetak. |
| **Event** | `DonasiDiterima` | `(indexed tokenId, indexed donatur, jumlah)` | Dipancarkan setiap kali donasi masuk. |
| **Event** | `DanaDisalurkan` | `(indexed tokenId, indexed penerima, jumlah)` | Dipancarkan saat seluruh dana dikirim ke penerima manfaat. |
| **Event** | `ProgramSelesai` | `(indexed tokenId, indexed pengelola)` | Dipancarkan saat program resmi ditutup. |

*Tabel 3.3 Ringkasan Struktur Data dan State Variables Smart Contract `AmalTransparan`*

#### Fungsi Utama, Hak Akses, dan Mekanisme Transaksi

| Nama Fungsi | Tipe | Hak Akses / Modifier | Mekanisme & Validasi |
| :--- | :--- | :--- | :--- |
| `constructor()` | Init | Deployer | Menginisialisasi ERC-721 dengan nama `"Sertifikat Amal Transparan"` dan simbol `"AMAL"`. |
| `buatProgramAmal(...)` | Write | `public` (Siapa saja) | Validasi `namaProgram` tidak kosong & `targetDana > 0`; mint NFT ke `msg.sender`; set URI; simpan struct & riwayat; emit `ProgramDibuat`. |
| `donasi(tokenId)` | Write (`payable`) | `public` (Siapa saja) | Validasi token eksis, `msg.value > 0`, status `DIBUAT`/`TERKUMPUL`; tambah `danaTerkumpul`; ubah status ke `TERKUMPUL` jika target tercapai; catat riwayat & emit `DonasiDiterima`. |
| `salurkanDana(...)` | Write | `hanyaPengelola(tokenId)` | Validasi `penerima != address(0)` & status `TERKUMPUL`; ubah status ke `DISALURKAN` & catat riwayat **sebelum** transfer ETH via `penerima.call{value: jumlah}("")` (pola CEI); emit `DanaDisalurkan`. |
| `selesaikanProgram(...)` | Write | `hanyaPengelola(tokenId)` | Validasi status `DISALURKAN`; ubah status ke `SELESAI`; catat riwayat & emit `ProgramSelesai`. |
| `getPengelolaProgram(tokenId)` | Read (`view`) | `public` | Memastikan program eksis dan mengembalikan `ownerOf(tokenId)`. |
| `getRiwayat(tokenId)` | Read (`view`) | `public` | Mengembalikan array `RiwayatAmal[]` untuk `tokenId` terkait. |

*Tabel 3.4 Daftar Fungsi dan Hak Akses Smart Contract `AmalTransparan`*

Mekanisme hak akses `hanyaPengelola(uint256 tokenId)` bekerja dengan memeriksa apakah token telah dicetak (`_ownerOf(tokenId) != address(0)`) dan memastikan `msg.sender == ownerOf(tokenId)`. Dengan demikian, otoritas penyaluran dan penutupan program terikat langsung pada kepemilikan NFT ERC-721 program tersebut.

---

## BAB IV. IMPLEMENTASI SISTEM

### 4.1 Lingkungan Pengembangan

Implementasi proyek dilakukan pada lingkungan pengembangan lokal serta dukungan *container* (`.devcontainer/devcontainer.json`) dengan rincian spesifikasi berikut:

| Komponen | Spesifikasi / Versi yang Digunakan |
| :--- | :--- |
| **Perangkat Keras** | CPU AMD Ryzen 7 6800H with Radeon Graphics (16 logical CPUs), RAM 12 GiB |
| **Sistem Operasi** | Ubuntu 26.04.1 LTS (Linux kernel `7.0.0-44-generic x86_64`) |
| **IDE / Editor** | Visual Studio Code (dilengkapi konfigurasi Dev Container Python 3.11 Bookworm) |
| **Node.js & npm** | Node.js `v22.22.1`, npm `9.2.0` |
| **Hardhat & Toolbox** | `hardhat` `^2.29.1`, `@nomicfoundation/hardhat-toolbox` `^6.1.2` |
| **Solidity & EVM** | Solidity `0.8.28` (`0.8.28+commit.7893614a`), target EVM `cancun` |
| **Smart Contract Library** | `@openzeppelin/contracts` `^5.6.1`, `dotenv` `^18.0.10` |
| **Python & Framework UI** | Python `3.14.4` (virtual environment `.venv`), `streamlit` `1.67.0` |
| **Web3 Library** | `web3` (Web3.py) `7.16.0` (backend read) & `ethers.js` `6.13.4` (browser signing) |
| **RPC & Wallet** | Alchemy Sepolia RPC (`eth-sepolia.g.alchemy.com`), MetaMask Browser Extension |

*Tabel 4.1 Spesifikasi Perangkat Keras dan Perangkat Lunak Lingkungan Pengembangan*

### 4.2 Implementasi Smart Contract

Smart contract diimplementasikan pada berkas `contracts/crowdfunding.sol` dengan kontrak bernama `AmalTransparan` yang mewarisi `ERC721URIStorage`. Pada bagian atas kontrak juga dicantumkan arahan `pragma experimental SMTChecker;` untuk analisis formal:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;
/// #experimental SMTChecker
pragma experimental SMTChecker;

import "@openzeppelin/contracts/token/ERC721/extensions/ERC721URIStorage.sol";

contract AmalTransparan is ERC721URIStorage {
    enum StatusProgram { DIBUAT, TERKUMPUL, DISALURKAN, SELESAI }

    struct ProgramAmal {
        uint256 tokenId;
        string namaProgram;
        string deskripsi;
        uint256 targetDana;
        uint256 danaTerkumpul;
        StatusProgram status;
        uint256 createdAt;
    }

    struct RiwayatAmal {
        string aksi;
        address aktor;
        uint256 jumlah;
        uint256 timestamp;
        string keterangan;
    }

    uint256 private nextTokenId = 1;
    mapping(uint256 => ProgramAmal) public daftarProgram;
    mapping(uint256 => RiwayatAmal[]) private riwayatProgram;

    constructor() ERC721("Sertifikat Amal Transparan", "AMAL") {}

    modifier hanyaPengelola(uint256 tokenId) {
        require(_ownerOf(tokenId) != address(0), "Program amal tidak ditemukan");
        require(msg.sender == ownerOf(tokenId), "Hanya pengelola program");
        _;
    }
```

### 4.3 Implementasi Fungsi dan Event

Setiap transaksi bisnis utama pada kontrak mengimplementasikan validasi input ketat, pembaruan *state*, pencatatan riwayat `RiwayatAmal`, dan pemancaran *event*:

1. **Fungsi `buatProgramAmal`:** Memvalidasi `bytes(namaProgram).length > 0` dan `targetDana > 0`. Mencetak NFT melalui `_safeMint(msg.sender, tokenId)` serta menetapkan URI metadata dengan `_setTokenURI(tokenId, metadataURI)`. Setelah menaikkan `nextTokenId++`, kontrak melakukan pemeriksaan invarian `assert(nextTokenId == tokenId + 1);`, menyimpan struct `ProgramAmal` berstatus `DIBUAT`, menambahkan entri `"PROGRAM_DIBUAT"` ke `riwayatProgram`, dan memancarkan `emit ProgramDibuat(tokenId, msg.sender, namaProgram, targetDana);`.
2. **Fungsi `donasi` (`payable`):** Memastikan program ada dan `msg.value > 0`, serta status masih `DIBUAT` atau `TERKUMPUL`. Saldo `program.danaTerkumpul += msg.value;` ditambahkan, dan apabila `program.danaTerkumpul >= program.targetDana && program.status == StatusProgram.DIBUAT`, status otomatis berubah menjadi `StatusProgram.TERKUMPUL`. Selanjutnya riwayat `"DONASI_DITERIMA"` dicatat dan `emit DonasiDiterima(tokenId, msg.sender, msg.value);` dipancarkan.
3. **Fungsi `salurkanDana` (`hanyaPengelola`):** Memvalidasi `penerima != address(0)` dan `program.status == StatusProgram.TERKUMPUL`. Mengambil `uint256 jumlah = program.danaTerkumpul;`, lalu mengubah `program.status = StatusProgram.DISALURKAN;` (disertai `assert(uint256(program.status) > uint256(statusLama));`) serta menambahkan riwayat `"DANA_DISALURKAN"` **sebelum** mengeksekusi `(bool ok, ) = penerima.call{value: jumlah}(""); require(ok, "Transfer ke penerima gagal");`. Terakhir memancarkan `emit DanaDisalurkan(tokenId, penerima, jumlah);`.
4. **Fungsi `selesaikanProgram` (`hanyaPengelola`):** Memastikan `program.status == StatusProgram.DISALURKAN`, mengubah status ke `StatusProgram.SELESAI`, mencatat `"PROGRAM_SELESAI"` beserta catatan penyelesaian, dan memancarkan `emit ProgramSelesai(tokenId, msg.sender);`.
5. **Fungsi Baca (`view`):** `getPengelolaProgram(tokenId)` mengembalikan pemilik NFT `ownerOf(tokenId)`, dan `getRiwayat(tokenId)` mengembalikan seluruh array `RiwayatAmal` milik program tersebut.

### 4.4 Implementasi Frontend

Antarmuka pengguna diimplementasikan pada berkas `app.py` (1.039 baris) menggunakan Streamlit dengan desain kustom (*custom CSS*) bertema sedekah jariyah:

- **Tipografi dan Warna:** Mengimpor Google Fonts `Amiri` (untuk judul dan kutipan hadits) serta `Plus Jakarta Sans` (untuk teks antarmuka), dipadukan palet warna biru (`#2563eb`), teal (`#0f9d8a`), dan emas (`#d4a017`).
- **Navigasi Sidebar (`NAV_ITEMS`):** Menyediakan 7 halaman (`Beranda`, `Program Amal`, `Buat Program`, `Detail & Riwayat`, `Sedekah`, `Penyaluran`, dan `Dompet`) yang dikelola melalui `st.session_state["menu"]`.
- **Komponen Visual Kustom:** Fungsi `stat_card()`, `campaign_card()` (menampilkan ID, judul, badge status berwarna, deskripsi, *progress bar*, dan persentase ketercapaian), `stepper()` (indikator 4 tahap proses), dan `timeline()` (visualisasi kronologis aliran dana lengkap dengan alamat singkat `short_addr()` dan catatan penyaluran).

### 4.5 Implementasi Integrasi MetaMask

Karena aplikasi Streamlit berjalan di sisi server Python sementara ekstensi MetaMask hanya tersedia di browser klien (`window.ethereum`), proyek ini memanfaatkan **`streamlit.components.v2`** (`components.component(name="amal_sepolia_metamask_tx", ...)`) di `app.py` baris 319–563:

- **Koneksi & Deteksi Jaringan:** Skrip JS memanggil `window.ethereum.request({ method: "eth_accounts" })` dan `eth_chainId`. Jika belum terhubung, tombol **Connect MetaMask** memicu `eth_requestAccounts`. Jika pengguna tidak berada pada jaringan Sepolia (`SEPOLIA_HEX = "0xaa36a7"`, yaitu `11155111`), tombol **Pindah ke Sepolia** memanggil `wallet_switchEthereumChain`.
- **Event Listener:** Memasang listener `accountsChanged` dan `chainChanged` pada `window.ethereum` agar perubahan akun atau jaringan di MetaMask langsung menyinkronkan status ke Python melalui `setStateValue("wallet", ...)`.
- **Pembungkus Python (`render_metamask_action`):** Menerima parameter `fn_name`, `args`, `value_eth`, dan `button_label`, lalu meneruskannya ke komponen JS melalui payload `tx_config`, sekaligus menyediakan tombol **Muat ulang data dari Sepolia** (`st.rerun()`) untuk menyegarkan tampilan setelah transaksi dikonfirmasi.

### 4.6 Implementasi Web3 dan Interaksi Blockchain

Interaksi *blockchain* terbagi menjadi dua lapisan dalam `app.py`:

1. **Lapisan Pembacaan Server-Side (Web3.py):**
   - Membaca `SEPOLIA_RPC_URL` dan `CONTRACT_ADDRESS` dari `st.secrets`, lalu menginisialisasi `w3 = Web3(Web3.HTTPProvider(SEPOLIA_RPC_URL, request_kwargs={"timeout": 15}))`.
   - Memvalidasi koneksi (`w3.is_connected()`) dan kesesuaian jaringan (`w3.eth.chain_id == 11155111`).
   - Memuat ABI secara otomatis dari `artifacts/contracts/crowdfunding.sol/AmalTransparan.json` atau berkas cadangan `contracts/AmalTransparan.json`, kemudian membentuk objek kontrak `amal_contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=CONTRACT_ABI)`.
   - Fungsi `get_all_programs()` melakukan iterasi `token_id` dari `1` hingga `200` memanggil `amal_contract.functions.daftarProgram(token_id).call()` sampai menemukan `data[0] == 0`.
2. **Lapisan Penulisan Client-Side (Ethers.js v6.13.4):**
   - Fungsi `ensureEthers()` memuat `ethers.umd.min.js` secara dinamis dari CDN Cloudflare.
   - Fungsi `sendTransaction()` membentuk `new ethers.BrowserProvider(window.ethereum)`, mengambil `signer`, menginstansiasi `new ethers.Contract(cfg.contract_address, cfg.abi, signer)`, mengonversi `value_eth` via `ethers.parseEther()`, dan mengeksekusi `contract[cfg.fn_name](...args, overrides)`.
   - Selama menunggu konfirmasi blok (`await tx.wait()`), antarmuka langsung menampilkan *transaction hash* beserta tautan ke `https://sepolia.etherscan.io/tx/<hash>`.

### 4.7 Implementasi Fitur Utama

Alur *end-to-end* fitur utama pada aplikasi berjalan sebagai berikut:
1. **Buat Program:** Pengguna mengisi nama, deskripsi, target dana (ETH), dan metadata URI. Saat valid, `app.py` mengonversi target ETH menjadi Wei (`str(w3.to_wei(target_eth, "ether"))`) dan mengaktifkan tombol MetaMask untuk memanggil `buatProgramAmal`.
2. **Sedekah:** Donatur memilih program yang statusnya `< 2` (`DIBUAT` atau `TERKUMPUL`), mengisi nominal donasi (dibatasi UI mulai `0.000001` ETH hingga sisa target), mencentang kotak konfirmasi, lalu menandatangani transaksi `donasi(token_id)` dengan nilai ETH (`value_eth`).
3. **Penyaluran & Penyelesaian:** Pada halaman `Penyaluran`, aplikasi menampilkan alamat pengelola (`getPengelolaProgram(tokenId)`) dan menyesuaikan form secara dinamis sesuai `status_enum`:
   - Jika status `1` (`TERKUMPUL`), pengelola memasukkan alamat penerima manfaat (divalidasi dengan `Web3.is_address`), keterangan penyaluran, dan konfirmasi alamat untuk mengeksekusi `salurkanDana`.
   - Jika status `2` (`DISALURKAN`), pengelola mengisi catatan penyelesaian dan mengeksekusi `selesaikanProgram`.
4. **Detail & Riwayat:** Menampilkan *stepper* posisi tahap program, pemilik NFT pengelola, *timeline* riwayat transaksi berurutan, dan tabel detail (`Aksi`, `Alamat`, `Jumlah (ETH)`, `Waktu`, `Keterangan`) di dalam `st.expander`.

### 4.8 Deployment Smart Contract

Konfigurasi deployment diatur pada `hardhat.config.js` menggunakan `dotenv` untuk membaca `SEPOLIA_RPC_URL` dan `DEPLOYER_PRIVATE_KEY` pada jaringan `sepolia` (`chainId: 11155111`). Proses kompilasi dan deployment dijalankan melalui perintah:

```bash
npx hardhat compile
npx hardhat run scripts/deploy.js --network sepolia
```

Skrip `scripts/deploy.js` men-deploy kontrak `AmalTransparan`, menunggu konfirmasi (`waitForDeployment()`), membaca alamat kontrak serta informasi jaringan (`getNetwork()`), lalu menuliskannya ke dalam berkas `deployment.json`:

```json
{
  "contractName": "AmalTransparan",
  "address": "0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5",
  "network": "sepolia",
  "chainId": 11155111
}
```

### 4.9 Deployment Aplikasi

Untuk menjalankan antarmuka web secara daring (seperti di **Streamlit Community Cloud**), repositori telah disiapkan dengan komponen berikut:
1. **`requirements.txt`:** Berisi dependensi Python minimal (`streamlit` dan `web3`).
2. **Fallback ABI (`contracts/AmalTransparan.json`):** Karena folder `artifacts/` dikecualikan dari Git melalui `.gitignore`, ABI hasil kompilasi disalin ke `contracts/AmalTransparan.json` agar tetap tersedia di repositori publik saat di-deploy ke Streamlit Community Cloud.
3. **Manajemen Secrets (`.streamlit/secrets.toml`):** Menyimpan `SEPOLIA_RPC_URL` (endpoint Alchemy Sepolia) dan `CONTRACT_ADDRESS` (`0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5`) di luar kode sumber; pada Streamlit Community Cloud nilai tersebut dimasukkan melalui menu *App Settings -> Secrets*.
4. **Dev Container (`.devcontainer/devcontainer.json`):** Mendukung peluncuran instan pada GitHub Codespaces menggunakan image `python:1-3.11-bookworm` pada port `8501`.

### 4.10 Audit Keamanan

Pengecekan keamanan dilakukan melalui kombinasi desain defensif dalam kode Solidity, inspeksi manual kerentanan umum, serta otomasi *static analysis*:

1. **Perlindungan Reentrancy:** Fungsi `salurkanDana()` menerapkan pola **Checks-Effects-Interactions (CEI)** dengan mengubah `program.status = StatusProgram.DISALURKAN` dan menyimpan log `riwayatProgram` *sebelum* memanggil `penerima.call{value: jumlah}("")`. Syarat `require(program.status == StatusProgram.TERKUMPUL)` memblokir panggilan ulang jika penerima berupa kontrak jahat.
2. **Access Control:** Fungsi kritis (`salurkanDana` dan `selesaikanProgram`) dilindungi oleh modifier `hanyaPengelola(tokenId)` berbasis kepemilikan ERC-721 (`msg.sender == ownerOf(tokenId)`).
3. **Integer Overflow/Underflow:** Menggunakan compiler Solidity `^0.8.28` dengan *checked arithmetic* bawaan pada `danaTerkumpul += msg.value` dan `nextTokenId++`.
4. **Penanganan Return Value & Validasi Input:** Transfer ETH via `.call` memeriksa nilai kembalian boolean (`require(ok, ...)`), disertai validasi string kosong (`buatProgramAmal`), `msg.value > 0` (`donasi`), dan `penerima != address(0)` (`salurkanDana`).
5. **Otomasi Static Analysis & Formal Verification:** Repositori menyertakan workflow GitHub Actions (`.github/workflows/slither.yml`) menggunakan `crytic/slither-action@v0.3.0` dengan parameter `fail-on: high`, serta penyertaan `pragma experimental SMTChecker;` dan `assert()` pada `crowdfunding.sol`.

---

## BAB V. HASIL DAN PEMBAHASAN

### 5.1 Hasil Implementasi Sistem

Aplikasi **Amal Transparan** berhasil dibangun dengan tujuh menu navigasi aktif di antarmuka Streamlit yang terhubung ke Sepolia Testnet. Berikut adalah dokumentasi tangkapan layar (*screenshot*) antarmuka aplikasi yang berjalan:

> **[CATATAN PENGISIAN]:** Lampirkan tangkapan layar asli aplikasi yang sedang berjalan pada masing-masing slot di bawah ini sebelum pengumpulan laporan.

1. **Gambar 5.1 Halaman Beranda** (`[Sisipkan Screenshot Menu Beranda — menampilkan Hero Banner, 3 Stat Card, Progress Bar Aliran Kebaikan, dan daftar Program Terbaru]`)
2. **Gambar 5.2 Halaman Program Amal** (`[Sisipkan Screenshot Menu Program Amal — menampilkan Filter Pills status dan Grid 2 kolom kartu program]`)
3. **Gambar 5.3 Halaman Buat Program** (`[Sisipkan Screenshot Menu Buat Program — menampilkan form input dan tombol Buat Program via MetaMask]`)
4. **Gambar 5.4 Halaman Detail & Riwayat** (`[Sisipkan Screenshot Menu Detail & Riwayat — menampilkan Stepper 4 tahap, alamat pengelola, Timeline jejak dana, dan tabel]`)
5. **Gambar 5.5 Halaman Sedekah** (`[Sisipkan Screenshot Menu Sedekah — menampilkan form nominal ETH, konfirmasi, dan pop-up/feedback MetaMask]`)
6. **Gambar 5.6 Halaman Penyaluran** (`[Sisipkan Screenshot Menu Penyaluran — menampilkan form input penerima manfaat dan penyelesaian program]`)
7. **Gambar 5.7 Halaman Dompet** (`[Sisipkan Screenshot Menu Dompet — menampilkan status Sepolia aktif, alamat checksum wallet, dan metrik saldo Sepolia ETH]`)

### 5.2 Hasil Implementasi Smart Contract

Hasil pemeriksaan *build artifact* (`artifacts/build-info/aeeee4c2e7bef518fb95a4169cb46e8d.json` dan `contracts/AmalTransparan.json`) serta verifikasi kompilasi melalui `npx hardhat compile` menunjukkan hasil sebagai berikut:

| Parameter Kompilasi | Hasil Observasi |
| :--- | :--- |
| **Nama Kontrak** | `AmalTransparan` (mewarisi `ERC721URIStorage`) |
| **Versi Compiler (`solc`)** | `0.8.28+commit.7893614a` |
| **Target EVM** | `cancun` |
| **Status Kompilasi** | Berhasil tanpa *error* (`0` compiler errors) |
| **Jumlah Entri ABI** | `38` entri (mencakup fungsi, event, dan error kustom ERC-721 + `AmalTransparan`) |
| **Panjang Bytecode** | `35.200` karakter heksadesimal (sekitar `17,6 KB` termasuk prefix `0x`) |
| **Catatan Compiler Lokal** | Terdapat 44 peringatan *non-fatal* terkait SMTChecker karena solver `z3` (`libz3.so.4.12`), `eldarica`, dan `cvc5` tidak terpasang di mesin lokal, serta pemberitahuan bahwa `pragma experimental SMTChecker` berstatus *deprecated*. |

*Tabel 5.1 Ringkasan Hasil Kompilasi Smart Contract `AmalTransparan`*

### 5.3 Hasil Deployment

Smart contract `AmalTransparan` sebelumnya sempat diuji pada jaringan lokal Hardhat (`deployments.json`), kemudian berhasil di-deploy secara resmi ke jaringan **Ethereum Sepolia Testnet** (`deployment.json`):

| Item Deployment | Detail / Bukti |
| :--- | :--- |
| **Jaringan Utama Proyek** | Ethereum Sepolia Testnet (`Chain ID: 11155111`) |
| **Contract Address (Sepolia)** | `0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5` |
| **Tautan Sepolia Etherscan** | `https://sepolia.etherscan.io/address/0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5` |
| **Arsip Address Lokal (`localhost`)** | `0xe7f1725E7734CE288F8367e1Bb143E90bb3F0512` (`Chain ID: 31337`, pada `deployments.json`) |
| **Repositori GitHub** | `https://github.com/wwwkalapagunung123-coder/AMALDANAJARIAH` |
| **URL Aplikasi Online (Streamlit Cloud)** | `[Isi dengan URL aplikasi Streamlit Community Cloud kelompok Anda]` |

*Tabel 5.2 Informasi Deployment Smart Contract dan Aplikasi*

> **[CATATAN PENGISIAN]:** Lampirkan tangkapan layar halaman kontrak `0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5` di Sepolia Etherscan serta tangkapan layar aplikasi online yang sudah aktif.

### 5.4 Hasil Transaksi Blockchain

Berikut adalah format pencatatan bukti transaksi *on-chain* untuk setiap skenario interaksi utama pada kontrak `AmalTransparan` di Sepolia Etherscan:

| No | Jenis Transaksi / Fungsi | Transaction Hash (Tx Hash) | Block | Status | Gas Used & Fee | Event Log Tercatat |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Deploy Contract** (`AmalTransparan`) | `[Isi Tx Hash Deploy]` | `[Block]` | `[Success]` | `[Gas / ETH]` | `Contract Creation` |
| 2 | **Buat Program** (`buatProgramAmal`) | `[Isi Tx Hash]` | `[Block]` | `[Success]` | `[Gas / ETH]` | `Transfer` (ERC-721 Mint), `ProgramDibuat` |
| 3 | **Donasi / Sedekah** (`donasi`) | `[Isi Tx Hash]` | `[Block]` | `[Success]` | `[Gas / ETH]` | `DonasiDiterima` |
| 4 | **Penyaluran Dana** (`salurkanDana`) | `[Isi Tx Hash]` | `[Block]` | `[Success]` | `[Gas / ETH]` | `DanaDisalurkan` |
| 5 | **Penyelesaian Program** (`selesaikanProgram`) | `[Isi Tx Hash]` | `[Block]` | `[Success]` | `[Gas / ETH]` | `ProgramSelesai` |

*Tabel 5.3 Catatan Hasil Transaksi Blockchain di Jaringan Sepolia Testnet*

> **[CATATAN PENGISIAN]:** Buka `https://sepolia.etherscan.io/address/0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5`, salin *Transaction Hash*, *Block*, *Gas Used*, dan tangkapan layar tab **Logs (Events)** untuk melengkapi tabel di atas.

### 5.5 Hasil Pengujian Sistem

Pengujian *Black-Box* dirancang untuk memvalidasi kesesuaian perilaku antarmuka Streamlit, integrasi MetaMask, dan aturan *smart contract* pada skenario normal maupun skenario penolakan (*negative testing*):

| ID Uji | Fitur / Fungsi | Skenario Pengujian | Input / Kondisi | Hasil yang Diharapkan | Status Pengujian |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **BB-01** | Koneksi RPC & Chain | Membuka aplikasi Streamlit dengan konfigurasi `.streamlit/secrets.toml` valid. | `SEPOLIA_RPC_URL` valid, Chain ID `11155111`. | Sidebar menampilkan indikator hijau `Sepolia terhubung · Block ...`. | `[Diisi saat uji live]` |
| **BB-02** | Dompet MetaMask | Klik **Connect MetaMask** pada jaringan selain Sepolia, lalu klik **Pindah ke Sepolia**. | Akun MetaMask di jaringan Mainnet/lainnya. | Muncul peringatan bukan Sepolia; setelah pindah, status menjadi `Sepolia aktif` dan saldo tampil. | `[Diisi saat uji live]` |
| **BB-03** | Buat Program (Valid) | Mengisi seluruh kolom form lalu mengirim transaksi via MetaMask. | Nama terisi, Target `0.001` ETH, URI valid. | NFT `tokenId` baru tercetak, status program `DIBUAT`, event `ProgramDibuat` muncul. | `[Diisi saat uji live]` |
| **BB-04** | Buat Program (Negatif) | Mengirim form dengan Nama program kosong atau Target $\le 0$. | Nama `""` atau Target `0`. | Tombol transaksi MetaMask tidak diaktifkan; kontrak menolak jika dipanggil langsung. | `[Diisi saat uji live]` |
| **BB-05** | Sedekah / Donasi | Mengirim donasi di bawah sisa target, lalu melunasi sisa target. | Nominal `< target` lalu nominal pelunasan. | `danaTerkumpul` bertambah; saat `>= targetDana`, status otomatis menjadi `TERKUMPUL`. | `[Diisi saat uji live]` |
| **BB-06** | Penyaluran (Non-Pengelola) | Akun bukan pemilik NFT mencoba memanggil `salurkanDana`. | Alamat selain `ownerOf(tokenId)`. | Transaksi gagal / *revert* dengan pesan `"Hanya pengelola program"`. | `[Diisi saat uji live]` |
| **BB-07** | Penyaluran (Belum Terkumpul) | Pengelola mencoba menyalurkan program berstatus `DIBUAT`. | Program status `0`. | UI menonaktifkan form salur; di kontrak *revert* `"Dana belum terkumpul"`. | `[Diisi saat uji live]` |
| **BB-08** | Penyaluran (Valid) | Pengelola memasukkan alamat penerima valid (`0x...`) saat status `TERKUMPUL`. | Alamat `0x...` valid, keterangan terisi, centang konfirmasi. | Seluruh `danaTerkumpul` berpindah ke penerima, status menjadi `DISALURKAN`. | `[Diisi saat uji live]` |
| **BB-09** | Penyelesaian Program | Pengelola menandai program selesai setelah status `DISALURKAN`. | Catatan penyelesaian terisi. | Status menjadi `SELESAI`, stepper penuh 4/4, riwayat `"PROGRAM_SELESAI"` tercatat. | `[Diisi saat uji live]` |
| **BB-10** | Detail & Riwayat | Membuka program pada menu Detail & Riwayat. | Pilih `tokenId` yang sudah selesai. | Stepper di tahap 4, timeline menampilkan 4 jenis aksi beserta alamat dan waktu. | `[Diisi saat uji live]` |

*Tabel 5.4 Hasil Pengujian Black-Box Sistem Amal Transparan*

### 5.6 Hasil Audit Keamanan

Berdasarkan pemeriksaan statis pada kode sumber `contracts/crowdfunding.sol` serta konfigurasi *tooling* audit repositori, berikut ringkasan hasil audit keamanan:

| No | Aspek Keamanan | Mekanisme yang Diperiksa | Status | Catatan Teknis |
| :-: | :--- | :--- | :---: | :--- |
| 1 | **Reentrancy Attack** | Pola *Checks-Effects-Interactions* (CEI) pada `salurkanDana()`. | **Aman (Mitigasi Dasar)** | Status diubah ke `DISALURKAN` sebelum `.call{value: jumlah}("")`. Disarankan menambah `ReentrancyGuard` OpenZeppelin untuk pertahanan berlapis. |
| 2 | **Access Control** | Modifier `hanyaPengelola(tokenId)` berbasis `ownerOf(tokenId)`. | **Aman (Dengan Catatan)** | Hanya pemilik NFT yang bisa menyalurkan/menutup program. Catatan: jika NFT ditransfer via ERC-721 `transferFrom`, hak pengelola ikut berpindah ke pemilik baru. |
| 3 | **Integer Overflow / Underflow** | Compiler Solidity `^0.8.28`. | **Aman** | *Checked arithmetic* aktif secara default pada seluruh operasi matematika. |
| 4 | **Unchecked Return Value** | Pemeriksaan `(bool ok, )` pada `penerima.call`. | **Aman** | Dilindungi `require(ok, "Transfer ke penerima gagal")`. |
| 5 | **Zero Address & Input Validation** | Pemeriksaan `penerima != address(0)`, `targetDana > 0`, `msg.value > 0`. | **Aman** | Seluruh input krusial divalidasi sebelum perubahan state. |
| 6 | **Slither Static Analysis (CI)** | `.github/workflows/slither.yml` (`fail-on: high`). | **Terkonfigurasi** | Dijalankan otomatis pada GitHub Actions saat `push`/`pull_request` (tidak terpasang di mesin lokal). |
| 7 | **SMTChecker Formal Verification** | `pragma experimental SMTChecker;` + 2 `assert()`. | **Belum Optimal** | Solver `z3`/`cvc5` tidak tersedia pada lingkungan lokal sehingga analisis CHC/BMC terlewati saat kompilasi lokal. |

*Tabel 5.5 Hasil Audit Keamanan Smart Contract `AmalTransparan`*

### 5.7 Pembahasan dan Evaluasi Sistem

#### Analisis Arsitektur dan Performa
Penerapan arsitektur *hybrid* (**Web3.py** untuk pembacaan server-side dan **Ethers.js + MetaMask** melalui `streamlit.components.v2` untuk transaksi tulis) terbukti efektif menyelesaikan keterbatasan umum aplikasi Python/Streamlit yang biasanya bergantung pada `PRIVATE_KEY` statis di server. Dengan pendekatan ini, pengunjung umum dapat langsung melihat statistik program, *progress bar*, dan *timeline* jejak dana tanpa harus menghubungkan dompet terlebih dahulu, sementara transaksi tulis tetap aman karena ditandatangani secara kriptografis oleh pengguna akhir di browser.

#### Kelebihan Sistem
1. **Akuntabilitas End-to-End:** Setiap transisi status dan aliran dana terekam dalam `RiwayatAmal` dan *event log* EVM sehingga tidak dapat dimanipulasi.
2. **Sertifikat Kepemilikan Berbasis NFT (ERC-721):** Setiap program memiliki identitas aset digital unik (`AMAL`) yang memudahkan verifikasi pengelola sah.
3. **Antarmuka Ramah Pengguna:** Penyajian *stepper* 4 tahap, *timeline* visual, tautan langsung ke Sepolia Etherscan, serta tombol *refresh* state memberikan pengalaman pengguna yang informatif meski berjalan di atas jaringan publik yang memiliki latensi konfirmasi blok (~12 detik per blok).

#### Keterbatasan Sistem
1. **Batas Pembacaan Program (`token_id <= 200`):** Fungsi `get_all_programs()` di `app.py` melakukan iterasi sekuensial via RPC hingga maksimal `200` program. Seiring bertambahnya jumlah program, pemanggilan RPC berulang berpotensi meningkatkan waktu muat halaman (*latency*).
2. **Ketergantungan Layanan RPC Eksternal:** Fungsi pembacaan halaman bergantung pada ketersediaan `SEPOLIA_RPC_URL` (Alchemy). Jika kuota RPC habis atau jaringan terputus, halaman tidak dapat memuat data.
3. **Tidak Ada Batas Waktu (*Deadline*) & Mekanisme *Refund*:** Jika target dana suatu program tidak pernah tercapai (`status == DIBUAT`), belum tersedia fungsi penarikan kembali (*refund*) bagi donatur atau penyaluran parsial secara darurat.
4. **Donasi Setelah Status `TERKUMPUL`:** Di tingkat UI (`app.py`), input donasi dibatasi maksimal sebesar sisa target, namun di tingkat *smart contract* `donasi()` tetap menerima dana selama status `DIBUAT` atau `TERKUMPUL` sebelum `salurkanDana()` dipanggil.

### 5.8 Kendala dan Solusi

Selama proses perancangan, migrasi dari jaringan lokal ke testnet, hingga persiapan deployment aplikasi, terdapat beberapa kendala teknis yang berhasil diatasi:

| No | Kendala Teknis yang Dihadapi | Solusi yang Diterapkan |
| :-: | :--- | :--- |
| 1 | **Keamanan Penandatanganan Transaksi:** Pada versi awal di jaringan Hardhat lokal, transaksi ditandatangani di Python menggunakan `PRIVATE_KEY` statis sehingga tidak cocok dan tidak aman untuk jaringan publik Sepolia. | Memigrasikan alur tulis ke sisi browser menggunakan `streamlit.components.v2`, pustaka **Ethers.js v6.13.4**, dan ekstensi **MetaMask**, sehingga pengguna menandatangani transaksi sendiri tanpa mengirim *private key* ke server. |
| 2 | **Ketidaksinkronan ABI saat Hosting Cloud:** Folder `artifacts/` hasil kompilasi Hardhat masuk ke daftar `.gitignore` sehingga tidak ikut terunggah ke GitHub / Streamlit Community Cloud. | Menyalin berkas ABI `AmalTransparan.json` ke folder `contracts/` dan menerapkan logika *fallback* pada `app.py` (`ARTIFACT_PATH if ARTIFACT_PATH.exists() else FALLBACK_ABI_PATH`). |
| 3 | **Perbedaan Jaringan Pengguna di MetaMask:** Pengguna sering kali masih berada di jaringan Ethereum Mainnet atau jaringan lokal saat mencoba bertransaksi. | Menambahkan pengecekan `eth_chainId` terhadap `0xaa36a7` (Sepolia) serta tombol **Pindah ke Sepolia** otomatis menggunakan metode RPC `wallet_switchEthereumChain`. |
| 4 | **Peringatan Solver SMTChecker Lokal:** Saat kompilasi Solidity `0.8.28`, muncul peringatan `libz3.so.4.12 was not found` karena *formal solver* tidak tersedia di mesin lokal. | Memastikan *static analysis* tetap dijalankan melalui pipeline CI GitHub Actions menggunakan **Slither** (`.github/workflows/slither.yml`) serta memverifikasi logika keamanan secara manual (CEI & access control). |

*Tabel 5.6 Kendala Pengembangan dan Solusi yang Diterapkan*

---

## BAB VII. PENUTUP

### 7.1 Kesimpulan

Berdasarkan hasil perancangan, implementasi, deployment, dan evaluasi yang telah dilakukan pada proyek **Amal Transparan**, dapat ditarik beberapa kesimpulan sebagai berikut:

1. **Smart Contract Siklus Hidup Program Amal:** Kontrak `AmalTransparan` berbasis Solidity `0.8.28` dan standar ERC-721 (`ERC721URIStorage`) berhasil diimplementasikan untuk mengelola seluruh siklus hidup program amal (`DIBUAT -> TERKUMPUL -> DISALURKAN -> SELESAI`) beserta pencatatan riwayat transaksi (`RiwayatAmal`) dan empat *event* utama (`ProgramDibuat`, `DonasiDiterima`, `DanaDisalurkan`, `ProgramSelesai`).
2. **Mekanisme Hak Akses Berbasis NFT:** Pencetakan NFT `Sertifikat Amal Transparan (AMAL)` pada saat pembuatan program berhasil menjadi dasar otorisasi melalui modifier `hanyaPengelola(tokenId)`, sehingga hanya pemegang sertifikat sah yang dapat mengeksekusi penyaluran dana maupun penutupan program.
3. **Integrasi Hybrid Streamlit, Web3.py, Ethers.js, dan MetaMask:** Antarmuka web `app.py` berhasil menghubungkan pembacaan data *real-time* dari Sepolia Testnet melalui Web3.py dan Alchemy RPC dengan penandatanganan transaksi sisi klien melalui komponen kustom `streamlit.components.v2`, Ethers.js, dan MetaMask pada alamat kontrak `0x0B7dB16889B64BBcd13897Ff1cFdbb89CD9271E5`.
4. **Verifikasi Keamanan:** Penerapan pola *Checks-Effects-Interactions* (CEI), validasi input dan status, pemeriksaan *checked arithmetic* Solidity `0.8.28`, serta konfigurasi Slither CI memastikan kontrak terhindar dari kerentanan kritis seperti *reentrancy* maupun *integer overflow*.

### 7.2 Saran Pengembangan

Untuk penyempurnaan sistem pada penelitian atau pengembangan selanjutnya, disarankan beberapa peningkatan berikut:

1. **Penambahan `ReentrancyGuard` dan Pemisahan Role Pengelola:** Menambahkan modifier `nonReentrant` dari OpenZeppelin sebagai lapisan proteksi ekstra, serta memisahkan alamat pengelola program dari kepemilikan NFT (atau memblokir transfer sertifikat selama program aktif) agar otoritas penyaluran tidak berpindah secara tidak sengaja saat NFT dipindahtangankan.
2. **Optimasi Pembacaan Data dan Event Indexing:** Mengganti metode *looping* berurutan `daftarProgram(1..200)` dengan penyimpanan indeks di kontrak (`totalPrograms()` + paginasi) atau membaca *event log* / *subgraph* (The Graph) agar performa tetap cepat saat jumlah program mencapai ribuan.
3. **Penyimpanan Bukti Penyaluran Terdesentralisasi (IPFS):** Mengintegrasikan penyimpanan file dokumentasi foto/kwitansi penyaluran dana dan metadata JSON NFT ke jaringan IPFS (misalnya melalui Pinata) sehingga metadata tidak bergantung pada URL web konvensional.
4. **Fitur Batas Waktu dan Mekanisme *Refund*:** Menambahkan parameter `deadline` pada setiap program amal agar donatur dapat menarik kembali donasinya (*refund*) secara mandiri apabila target dana tidak tercapai hingga batas waktu berakhir.
5. **Peningkatan Pengujian Otomatis Hardhat:** Menulis *unit test* komprehensif di folder `test/` menggunakan Mocha/Chai dan `hardhat-network-helpers` untuk menguji setiap skenario positif dan negatif secara otomatis sebelum deployment ke jaringan utama (*Mainnet*).

---

## DAFTAR PUSTAKA

1. Buterin, V. (2014). *Ethereum: A Next-Generation Smart Contract and Decentralized Application Platform*. Ethereum White Paper. https://ethereum.org/en/whitepaper/
2. Ethereum Foundation. (2024). *Solidity Documentation (v0.8.28)*. https://docs.soliditylang.org/
3. Ethereum Foundation. (2024). *Sepolia Testnet & Ethereum Networks Documentation*. https://ethereum.org/en/developers/docs/networks/
4. Ethers.js Documentation. (2024). *Ethers v6 Documentation: BrowserProvider and Contract Interaction*. https://docs.ethers.org/v6/
5. MetaMask Documentation. (2024). *Ethereum Provider API (EIP-1193) & Network Switching*. https://docs.metamask.io/
6. Nakamoto, S. (2008). *Bitcoin: A Peer-to-Peer Electronic Cash System*. https://bitcoin.org/bitcoin.pdf
7. Nomic Foundation. (2024). *Hardhat Documentation: Ethereum Development Environment*. https://hardhat.org/docs
8. OpenZeppelin. (2024). *OpenZeppelin Contracts v5.x Documentation: ERC721 & ERC721URIStorage*. https://docs.openzeppelin.com/contracts/5.x/
9. Python Software Foundation & Piper Merriam. (2024). *Web3.py Documentation (v7)*. https://web3py.readthedocs.io/
10. Streamlit Inc. (2024). *Streamlit Documentation & Custom Components v2*. https://docs.streamlit.io/
11. Trail of Bits. (2024). *Slither, the Solidity Source Analyzer*. https://github.com/crytic/slither
12. Wood, G. (2014). *Ethereum: A Secure Decentralised Generalised Transaction Ledger (Yellow Paper)*. https://ethereum.github.io/yellowpaper/paper.pdf
