const { EventEmitterWrapper } = require("hardhat/internal/util/event-emitter");

require("@nomicfoundation/hardhat-toolbox");


module.exports = {
  solidity: {
    version: "0.8.28",
    settings: {
      evmVersion: "cancun",
      modelChecker: {
        engine: "chc",
        targets: [
          "assert",
          "underflow",
          "overflow",
          "divByZero",
          "outOfBounds"
        ],
        timeout: 20000
      }
    }
  }
};