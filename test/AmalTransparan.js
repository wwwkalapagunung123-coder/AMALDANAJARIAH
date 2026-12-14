const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("AmalTransparan", function () {
  async function deployAmalFixture() {
    const [pengelola, donatur1, donatur2, penerima, orangLain] =
      await ethers.getSigners();

    const AmalTransparan = await ethers.getContractFactory("AmalTransparan");
    const amal = await AmalTransparan.deploy();
    await amal.waitForDeployment();

    return { amal, pengelola, donatur1, donatur2, penerima, orangLain };
  }

  it("harus mengatur nama dan simbol NFT dengan benar", async function () {
    const { amal } = await deployAmalFixture();
    expect(await amal.name()).to.equal("Sertifikat Amal Transparan");
    expect(await amal.symbol()).to.equal("AMAL");
  });

  it("harus membuat program amal, mencetak NFT, dan mencatat riwayat awal", async function () {
    const { amal, pengelola } = await deployAmalFixture();
    const target = ethers.parseEther("1.0");

    await expect(
      amal
        .connect(pengelola)
        .buatProgramAmal(
          "Sumur Wakaf",
          "Pembangunan sumur air bersih",
          target,
          "https://example.com/amal/1.json"
        )
    )
      .to.emit(amal, "ProgramDibuat")
      .withArgs(1, pengelola.address, "Sumur Wakaf", target);

    expect(await amal.ownerOf(1)).to.equal(pengelola.address);
    expect(await amal.getPengelolaProgram(1)).to.equal(pengelola.address);

    const program = await amal.daftarProgram(1);
    expect(program.tokenId).to.equal(1);
    expect(program.namaProgram).to.equal("Sumur Wakaf");
    expect(program.targetDana).to.equal(target);
    expect(program.danaTerkumpul).to.equal(0);
    expect(program.status).to.equal(0); // DIBUAT

    const riwayat = await amal.getRiwayat(1);
    expect(riwayat.length).to.equal(1);
    expect(riwayat[0].aksi).to.equal("PROGRAM_DIBUAT");
    expect(riwayat[0].aktor).to.equal(pengelola.address);
  });

  it("harus menolak pembuatan program jika nama kosong atau target 0", async function () {
    const { amal } = await deployAmalFixture();

    await expect(
      amal.buatProgramAmal("", "Deskripsi", ethers.parseEther("1"), "uri")
    ).to.be.revertedWith("Nama program wajib diisi");

    await expect(
      amal.buatProgramAmal("Program A", "Deskripsi", 0, "uri")
    ).to.be.revertedWith("Target dana harus lebih dari 0");
  });

  it("harus menerima donasi dan mengubah status ke TERKUMPUL saat target tercapai", async function () {
    const { amal, pengelola, donatur1, donatur2 } = await deployAmalFixture();
    const target = ethers.parseEther("1.0");

    await amal
      .connect(pengelola)
      .buatProgramAmal("Beasiswa Santri", "Bantuan pendidikan", target, "uri");

    await expect(
      amal.connect(donatur1).donasi(1, { value: ethers.parseEther("0.4") })
    )
      .to.emit(amal, "DonasiDiterima")
      .withArgs(1, donatur1.address, ethers.parseEther("0.4"));

    let program = await amal.daftarProgram(1);
    expect(program.status).to.equal(0); // masih DIBUAT

    await amal.connect(donatur2).donasi(1, { value: ethers.parseEther("0.6") });

    program = await amal.daftarProgram(1);
    expect(program.danaTerkumpul).to.equal(target);
    expect(program.status).to.equal(1); // TERKUMPUL

    const riwayat = await amal.getRiwayat(1);
    expect(riwayat.length).to.equal(3);
    expect(riwayat[1].aksi).to.equal("DONASI_DITERIMA");
    expect(riwayat[2].aksi).to.equal("DONASI_DITERIMA");
  });

  it("harus menolak donasi tidak valid", async function () {
    const { amal, pengelola, donatur1 } = await deployAmalFixture();

    await expect(
      amal.connect(donatur1).donasi(99, { value: ethers.parseEther("0.1") })
    ).to.be.revertedWith("Program amal tidak ditemukan");

    await amal
      .connect(pengelola)
      .buatProgramAmal("Program B", "Desc", ethers.parseEther("1"), "uri");

    await expect(
      amal.connect(donatur1).donasi(1, { value: 0 })
    ).to.be.revertedWith("Jumlah donasi harus lebih dari 0");
  });

  it("hanya pengelola yang dapat menyalurkan dan menyelesaikan program sesuai urutan status", async function () {
    const { amal, pengelola, donatur1, penerima, orangLain } =
      await deployAmalFixture();
    const target = ethers.parseEther("1.0");

    await amal
      .connect(pengelola)
      .buatProgramAmal("Renovasi Masjid", "Perbaikan atap", target, "uri");

    // Belum terkumpul
    await expect(
      amal.connect(pengelola).salurkanDana(1, penerima.address, "Tahap 1")
    ).to.be.revertedWith("Dana belum terkumpul");

    await amal.connect(donatur1).donasi(1, { value: target });

    // Non-pengelola ditolak
    await expect(
      amal.connect(orangLain).salurkanDana(1, penerima.address, "Ilegal")
    ).to.be.revertedWith("Hanya pengelola program");

    // Alamat penerima 0 ditolak
    await expect(
      amal.connect(pengelola).salurkanDana(1, ethers.ZeroAddress, "Invalid")
    ).to.be.revertedWith("Alamat penerima tidak valid");

    // Selesaikan sebelum disalurkan ditolak
    await expect(
      amal.connect(pengelola).selesaikanProgram(1, "Belum salur")
    ).to.be.revertedWith("Dana belum disalurkan");

    // Penyaluran sah
    const txSalur = amal
      .connect(pengelola)
      .salurkanDana(1, penerima.address, "Disalurkan ke panitia");

    await expect(txSalur)
      .to.emit(amal, "DanaDisalurkan")
      .withArgs(1, penerima.address, target);
    await expect(txSalur).to.changeEtherBalances(
      [amal, penerima],
      [-target, target]
    );

    let program = await amal.daftarProgram(1);
    expect(program.status).to.equal(2); // DISALURKAN

    // Donasi setelah disalurkan ditolak
    await expect(
      amal.connect(donatur1).donasi(1, { value: ethers.parseEther("0.1") })
    ).to.be.revertedWith("Program sudah ditutup");

    // Penyelesaian oleh non-pengelola ditolak
    await expect(
      amal.connect(orangLain).selesaikanProgram(1, "Bukan pengelola")
    ).to.be.revertedWith("Hanya pengelola program");

    // Penyelesaian sah
    await expect(
      amal.connect(pengelola).selesaikanProgram(1, "Proyek rampung 100%")
    )
      .to.emit(amal, "ProgramSelesai")
      .withArgs(1, pengelola.address);

    program = await amal.daftarProgram(1);
    expect(program.status).to.equal(3); // SELESAI

    const riwayat = await amal.getRiwayat(1);
    expect(riwayat.length).to.equal(4);
    expect(riwayat[2].aksi).to.equal("DANA_DISALURKAN");
    expect(riwayat[3].aksi).to.equal("PROGRAM_SELESAI");
  });
});
