require("dotenv").config();
const { ethers } = require("ethers");

async function provideLiquidity() {
  const provider = new ethers.providers.JsonRpcProvider(process.env.INFURA_URL);
  const wallet = new ethers.Wallet(process.env.PRIVATE_KEY, provider);
  const pool = new ethers.Contract(
    process.env.UNISWAP_POOL_ADDRESS,
    require("./UniswapV3PoolABI.json"),
    wallet
  );
  const tx = await pool.mint(
    process.env.TOKEN0_ADDRESS,
    process.env.TOKEN1_ADDRESS,
    process.env.LOWER_TICK,
    process.env.UPPER_TICK,
    process.env.LIQUIDITY_AMOUNT,
    { gasLimit: 500000 }
  );
  console.log(tx.hash);
  return tx;
}

if (require.main === module) {
  provideLiquidity().catch((error) => {
    console.error(error);
    process.exit(1);
  });
}

module.exports = { provideLiquidity };
