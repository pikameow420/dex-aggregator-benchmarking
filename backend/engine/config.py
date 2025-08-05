import os
from dotenv import load_dotenv

load_dotenv()

# --- API Keys ---
GLUEX_API_KEY = os.getenv("GLUEX_API_KEY")
ZEROX_API_KEY = os.getenv("ZEROX_API_KEY")
ONEINCH_API_KEY = os.getenv("ONEINCH_API_KEY")

# --- URLs ---
GLUEX_URL = "https://router.gluex.xyz/v1/test?endpoint=price"
ZEROX_URL = "https://api.0x.org/swap/permit2/price"
EXCHANGE_RATES_URL = "https://exchange-rates.gluex.xyz/"
ODOS_URL = "https://api.odos.xyz/sor/quote/v2"
ENSO_URL = "https://api.enso.finance/api/v1/shortcuts/route"
ONEINCH_URL = "https://api.1inch.dev/swap/v6.0"

# --- User ---
USER_ADDRESS = "0x7fdE1b16b07f60aAe9F1B5e24118d918E8C1Ad90"

# --- Token Configuration ---
CHAIN_CONFIG = {
    "1": {  # Ethereum Mainnet
        "blockchain": "ethereum",
        "normalization_token": {
            "address": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48",
            "symbol": "USDC",
            "decimals": 6
        },
        "trading_tokens": [
            {
                "address": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2",
                "symbol": "WETH",
                "decimals": 18
            },
            {
                "address": "0x514910771AF9Ca656af840dff83E8264EcF986CA",
                "symbol": "LINK",
                "decimals": 18
            },
            {
                "address": "0x6B175474E89094C44Da98b954EedeAC495271d0F",
                "symbol": "DAI",
                "decimals": 18
            },
            {
                "address" : "0x7f39C581F595B53c5cb19bD0b3f8dA6c935E2Ca0",
                "symbol" : "wstETH",
                "decimals" : 18
            },
            {
                "address": "0x2260fac5e5542a773aa44fbcfedf7c193bc2c599",
                "symbol": "WBTC",
                "decimals": 8  
            },
        ]
    },
    "56": {  # BNB Chain
        "blockchain": "bnb",
        "normalization_token": {
            "address": "0x8AC76a51cc950d9822D68b83fE1Ad97B32Cd580d",
            "symbol": "USDC",
            "decimals": 18
        },
        "trading_tokens": [
            {
                "address": "0xBB4CdB9CBd36B01bD1cBaEBF2De08D9173BC095c",
                "symbol": "WBNB",
                "decimals": 18
            },
            {
                "address": "0x55d398326F99059fF775485246999027B3197955",
                "symbol": "USDT",
                "decimals": 18
            },
            {
                "address": "0xe9e7CEA3DedcA5984780Bafc599bD69ADd087D56",
                "symbol": "BUSD",
                "decimals": 18
            },
            {
                "address": "0x25d887ce7a35172c62febfd67a1856f20faebb00",
                "symbol": "PEPE",
                "decimals": 18
            },
# 
            {
                "address": "0x2170Ed0880ac9A755fd29B2688956BD959F933F8",
                "symbol": "WETH",
                "decimals": 18
            }
        ]
    },
# 
# 
    "42161": {  # Arbitrum
        "blockchain": "arbitrum",
        "normalization_token": {
            "address": "0xFF970A61A04b1cA14834A43f5dE4533eBDDB5CC8",
            "symbol": "USDC",
            "decimals": 6
        },
        "trading_tokens": [
            {
                "address": "0x82aF49447D8a07e3bd95BD0d56f35241523fBab1",
                "symbol": "WETH",
                "decimals": 18
            },
            {
                "address": "0x912CE59144191C1204E64559FE8253a0e49E6548",
                "symbol": "ARB",
                "decimals": 18
            },
            {
                "address": "0xDA10009cBd5D07dd0CeCc66161FC93D7c9000da1",
                "symbol": "DAI",
                "decimals": 18
            },
            {
                "address": "0xf97f4df75117a78c1A5a0DBb814Af92458539FB4",
                "symbol": "LINK",
                "decimals": 18
            },
            {
                "address": "0xFd086bC7CD5C481DCC9C85ebE478A1C0b69FCbb9",
                "symbol": "USDT",
                "decimals": 6
            },
        ]
    },
    "8453": {  # Base
        "blockchain": "base",
        "normalization_token": {
            "address": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
            "symbol": "USDC",
            "decimals": 6
        },
        "trading_tokens": [
            {
                "address": "0x4200000000000000000000000000000000000006",
                "symbol": "WETH",
                "decimals": 18
            },
            {
                "address": "0xd403d1624daef243fbcbd4a80d8a6f36affe32b2",
                "symbol": "LINK",
                "decimals": 18
            },
            {
                "address": "0xcbB7C0000aB88B473b1f5aFd9ef808440eed33Bf",
                "symbol": "cbBTC",
                "decimals": 8
            },
            {
                "address": "0x63706e401c06ac8513145b7687A14804d17f814b",
                "symbol": "AAVE",
                "decimals": 18
            },
            {
                "address": "0x0b3e328455c4059eeb9e3f84b5543f74e24e7e1b",
                "symbol": "VIRTUAL",
                "decimals": 18
            }
        ]
    },
    "10": {  # Optimism
        "blockchain": "optimism",
        "normalization_token": {
            "address": "0x7F5c764cBc14f9669B88837ca1490cCa17c31607",
            "symbol": "USDC",
            "decimals": 6
        },
        "trading_tokens": [
            {
                "address": "0x4200000000000000000000000000000000000042",
                "symbol": "OP",
                "decimals": 18
            },
            {
                "address": "0xa1cdab15bba75a80df4089cafba013e376957cf5",
                "symbol": "BUIDL",
                "decimals": 6
            },
            {
                "address": "0xdC6fF44d5d932Cbd77B52E5612Ba0529DC6226F1",
                "symbol": "WLD",
                "decimals": 18
            },
            {
                "address": "0x350a791Bfc2C21F9Ed5d10980Dad2e2638ffa7f6",
                "symbol": "LINK",
                "decimals": 18
            },
            {
                "address": "0x6fd9d7AD17242c41f7131d257212c54A0e816691",
                "symbol": "UNI",
                "decimals": 18
            },
            {
                "address": "0x76FB31fb4af56892A25e32cFC43De717950c9278",
                "symbol": "AAVE",
                "decimals": 18
            }
        ]
    },            
            # 
    "43114": {  # Avalanche
        "blockchain": "avalanche",
        "normalization_token": {
            "address": "0xb97ef9ef8734c71904d8002f8b6bc66dd9c48a6e",
            "symbol": "USDC",
            "decimals": 6
        },
        "trading_tokens": [
            {
                "address": "0xB31f66AA3C1e785363F0875A1B74E27b85FD66c7",
                "symbol": "WAVAX",
                "decimals": 18
            },
            {
                "address": "0xdAC17F958D2ee523a2206206994597C13D831ec7",
                "symbol": "USDT",
                "decimals": 6
            },
            {
                "address": "0x50b7545627a5162F82A992c33b87aDc75187B218",
                "symbol": "WBTC",
                "decimals": 8
            },
            {
                "address": "0x6e84a6216ea6dacc71ee8e6b0a5b7322eebc0fdd",
                "symbol": "JOE",
                "decimals": 18
            },
            {
                "address": "0xb8d7710f7d8349a506b75dd184f05777c82dad0c",
                "symbol": "ARENA",
                "decimals": 18
            }
        ]
    },
    "100":{#Gnosis
        "blockchain": "gnosis",
        "normalization_token": {
            "address": "0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee",
            "symbol": "xDAI",
            "decimals": 18
        },
        "trading_tokens": [
            {
                "address": "0x177127622c4A00F3d409B75571e12cB3c8973d3c",
                "symbol": "COW",
                "decimals": 18
            },
            {
                "address": "0x4d18815d14fe5c3304e87b3fa18318baa5c23820",
                "symbol": "SAFE",
                "decimals": 18
            },
            {
                "address": "0x6a023ccd1ff6f2045c3309768ead9e68f978f6e1",
                "symbol": "WETH",
                "decimals": 18
            },
            {
                "address": "0x9c58bacc331c9aa871afd802db6379a98e80cedb",
                "symbol": "GNO",
                "decimals": 18
            }
        ]
    },
    "130":{ # Unichain
        "blockchain": "unichain",
        "normalization_token": {
            "address": "0x078D782b760474a361dDA0AF3839290b0EF57AD6",
            "symbol": "USDC",
            "decimals": 6
        },
        "trading_tokens": [
            {
                "address": "0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee",
                "symbol": "ETH",
                "decimals": 18
            },
            {
                "address": "0x8f187aA05619a017077f5308904739877ce9eA21",
                "symbol": "UNI",
                "decimals": 18
            },
            {
                "address": "0x6319F47719b6713b1624C1b3A8e2DBf15b5D03FE",
                "symbol":"EUL",
                "decimals": 18
            },
            {
                "address": "0x116EE4d63847fb295dD919aE57B768EA3B2f7Bb4",
                "symbol": "USDS",
                "decimals": 18
            },
            {
                "address": "0x9151434b16b9763660705744891fA906F660EcC5",
                "symbol": "USDT0",
                "decimals": 6
            },
            {
                "address": "0x03C2868c6D7fD27575426f395EE081498B1120dd",
                "symbol": "GRG",
                "decimals": 18
            }
        ]
    },
    "137":{ # Polygon
        "blockchain": "polygon",
        "normalization_token": {
            "address": "0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174",
            "symbol": "USDC.e",
            "decimals": 6
        },
        "trading_tokens": [
            {
                "address": "0x0000000000000000000000000000000000001010",
                "symbol": "POL",
                "decimals": 18
            },
            {
                "address": "0xc2132D05D31c914a87C6611C10748AEb04B58e8F",
                "symbol": "USDT",
                "decimals": 6
            },
            {
                "address": "0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6",
                "symbol": "WBTC",
                "decimals": 18
            },
            {
                "address": "0xa649325aa7c5093d12d6f98eb4378deae68ce23f",
                "symbol": "WBNB",
                "decimals": 18
            },
            {
                "address": "0xd93f7e271cb87c23aaa73edc008a79646d1f9912",
                "symbol": "SOL",
                "decimals": 9
            },
            {
                "address": "0x53E0bca35eC356BD5ddDFebbD1Fc0fD03FaBad39",
                "symbol": "LINK",
                "decimals": 18
            },
        ]
    },
    "999": {  # HyperEVM
        "blockchain": "hyperevm",
        "normalization_token": {
            "address": "0x5d3a1ff2b6bab83b63cd9ad0787074081a52ef34",  # USDe
            "symbol": "USDe",
            "decimals": 18
        },
        "trading_tokens": [
            {
                "address": "0xb8ce59fc3717ada4c02eadf9682a9e934f625ebb",  # USDT0
                "symbol": "USDT0",
                "decimals": 6
            },
            {
                "address": "0x02c6a2fa58cc01a18b8d9e00ea48d65e4df26c70",  # FEUSD
                "symbol": "FEUSD",
                "decimals": 18
            },
            {
                "address": "0x2222222222222222222222222222222222222222",  # HYPE
                "symbol": "HYPE",
                "decimals": 18
            },
            {
                "address": "0xffaa4a3d97fe9107cef8a3f48c069f577ff76cc1",  # stHYPE
                "symbol": "stHYPE",
                "decimals": 18
            },
            {
                "address": "0x5748ae796ae46a4f1348a1693de4b50560485562",  # LHYPE
                "symbol": "LHYPE",
                "decimals": 18
            },
            {
                "address": "0xca79db4b49f608ef54a5cb813fbed3a6387bc645",  # USDXL
                "symbol": "USDXL",
                "decimals": 18
            },
            {
                "address": "0x9fdbda0a5e284c32744d2f17ee5c74b284993463",  # UBTC
                "symbol": "UBTC",
                "decimals": 8
            },
            {
                "address": "0x94e8396e0869c9f2200760af0621afd240e1cf38",  # WSTHYPE
                "symbol": "WSTHYPE",
                "decimals": 18
            },
            {
                "address": "0x9b498c3c8a0b8cd8ba1d9851d40d186f1872b44e",  # PURR
                "symbol": "PURR",
                "decimals": 18
            },
            {
                "address": "0xfD739d4e423301CE9385c1fb8850539D657C296D",  # kHYPE
                "symbol": "kHYPE",
                "decimals": 18
            },
            {
                "address": "0xcb0ac0aa94c67dde8688ac34c8e4d6c18e78b638",  # LIQD
                "symbol": "LIQD",
                "decimals": 6
            },
            {
                "address": "0xf4d9235269a96aadafc9adae454a0618ebe37949",  # XAUTO
                "symbol": "XAUTO",
                "decimals": 6
            },
            {
                "address": "0x27ec642013bcb3d80ca3706599d3cda04f6f4452",  # UPUMP
                "symbol": "UPUMP",
                "decimals": 6
            },
            {
                "address": "0xb50A96253aBDF803D85efcDce07Ad8becBc52BD5",  # USDHL
                "symbol": "USDHL",
                "decimals": 6
            },
        ]
    },
}


# --- Test Amounts ---
TEST_AMOUNTS = [
    {"usd": 5000},
    {"usd": 50000},
    {"usd": 200000},
    {"usd": 500000},
    {"usd": 1000000}
] 