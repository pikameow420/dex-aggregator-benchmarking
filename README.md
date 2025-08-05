# DEX Aggregator Benchmark Platform

## What This Is

A platform that benchmarks and compares DEX aggregator performance across multiple blockchains. Tests response times, success rates, and output amounts from GlueX, 0x, ODOS, Enso, 1inch, and Liqdswap.

**Supported Chains:** Ethereum, Optimism, BNB Chain, Gnosis, Polygon, Arbitrum, HyperEVM, Base, Avalanche

## Prerequisites

- Python 3.10+
- Node.js 18+ and pnpm
- API keys for GlueX, 0x, and 1inch

## Setup & Run

### 1. Clone Repository
```bash
git clone <repository-url>
cd benchmark
```

### 2. Backend Setup
```bash
# Create virtual environment
cd backend
python -m venv .venv
source .venv/bin/activate  # Linux/macOS or .venv\Scripts\activate on Windows
cd ..

# Install dependencies
pip install -r backend/requirements.txt

# Create API keys file
echo "GLUEX_API_KEY=your_key_here
ZEROX_API_KEY=your_key_here
ONEINCH_API_KEY=your_key_here" > backend/.env

# Initialize database
python -c "from backend.database.db import init_db; init_db()"

# Start backend
uvicorn backend.api.main:app --reload
```

Backend runs on: http://127.0.0.1:8000

### 3. Frontend Setup
```bash
# In new terminal
cd frontend
pnpm install
pnpm dev
```

Frontend runs on: http://localhost:5173

## Running Benchmarks

```bash
# View provider-chain mapping
python backend/scripts/show_provider_chain_mapping.py

# Run single chain (e.g., HyperEVM)
python -c "from backend.engine.runner import run_benchmark; run_benchmark('999')"

# Run all chains
python backend/scripts/run_automated_benchmark.py
```

## API Endpoints

- `GET /` - API status
- `GET /runs` - All benchmark runs
- `GET /analytics/detailed-results` - Latest results
- `GET /analytics/detailed-results?chain=999` - Chain-specific results
- `GET /summary/latest` - Latest summary

## Troubleshooting

**Backend issues:**
- Ensure `.env` file exists in `backend/` directory
- Check API keys are valid
- Virtual environment is activated

**Frontend issues:**
- Run `pnpm install` if dependencies missing
- Use `pnpm dev --port 3000` if port 5173 is taken

**Database issues:**
```bash
rm backend/data/benchmark.db
python -c "from backend.database.db import init_db; init_db()"
```

## Quick Start
```bash
# Terminal 1 - Backend
cd backend && python -m venv .venv && source .venv/bin/activate && cd ..
pip install -r backend/requirements.txt
# Add API keys to backend/.env
python -c "from backend.database.db import init_db; init_db()"
uvicorn backend.api.main:app --reload

# Terminal 2 - Frontend  
cd frontend && pnpm install && pnpm dev
```
```

