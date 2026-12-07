const hre = require("hardhat");
const fs = require("fs");
const path = require("path");

async function main() {
    console.log("Memulai deployment Amal Transparan...");

    const ContractFactory =
        await hre.ethers.getContractFactory("AmalTransparan");

    const contract = await ContractFactory.deploy();

    await contract.waitForDeployment();

    const contractAddress = await contract.getAddress();
    const networkInfo = await hre.ethers.provider.getNetwork();

    console.log("Deployment berhasil!");
    console.log("Alamat kontrak:", contractAddress);

    const deploymentData = {
        contractName: "AmalTransparan",
        address: contractAddress,
        network: hre.network.name,
        chainId: Number(networkInfo.chainId),
    };

    const deploymentFilePath = path.join(
        __dirname,
        "..",
        "deployment.json"
    );

    fs.writeFileSync(
        deploymentFilePath,
        JSON.stringify(deploymentData, null, 2)
    );

    console.log("Alamat kontrak telah disimpan ke file deployment.json");
}

main().catch((error) => {
    console.error(error);
    process.exitCode = 1;
});