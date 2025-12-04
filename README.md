# 🔗 Blockchain Project - Educational Implementation

## 📁 Project Structure

```
blockchain_project/
│
├── README.md                    # This file - Project overview
│
├── core/                        # Core blockchain components
│   ├── __init__.py
│   ├── transaction.py           # Step 1: Transaction structure
│   ├── block.py                 # Step 2: Block structure  
│   ├── blockchain.py            # Step 3: Blockchain (chain of blocks)
│   └── wallet.py                # Step 4: Wallet management
│
├── mining/                      # Mining & Proof of Work
│   ├── __init__.py
│   └── proof_of_work.py         # Step 5: Mining algorithm
│
├── network/                     # Network simulation
│   ├── __init__.py
│   └── node_agent.py            # Step 6: Node communication
│
├── gui/                         # Graphical interfaces
│   ├── __init__.py
│   ├── config_gui.py            # Configuration screen
│   ├── blockchain_gui.py        # Multi-node simulation GUI
│   └── tp3_gui.py               # TP3 test scenario GUI
│
├── demo/                        # Demo & Test files
│   ├── __init__.py
│   └── tp3_test.py              # Console-based TP3 test
│
└── main.py                      # Entry point
```

---

## 🎯 Learning Path (Step by Step)

### Step 1: Transaction (`core/transaction.py`)
- What is a transaction?
- Inputs and Outputs (UTXO model)
- Transaction ID and signature
- Validation

### Step 2: Block (`core/block.py`)
- Block structure (header + body)
- Merkle root calculation
- Block hash (SHA-256)
- Nonce and mining target

### Step 3: Blockchain (`core/blockchain.py`)
- Genesis block creation
- Adding blocks to chain
- Chain validation
- Pending transactions

### Step 4: Wallet (`core/wallet.py`)
- Balance management
- Sending/receiving tokens
- Coinbase rewards

### Step 5: Mining (`mining/proof_of_work.py`)
- Proof of Work algorithm
- Finding valid nonce
- Difficulty adjustment
- Mining rewards

### Step 6: Network (`network/node_agent.py`)
- Node communication
- Block propagation
- Consensus (simplified)

---

## 🚀 How to Run

```bash
# Run the main menu
python main.py

# Or run individual demos directly
python main.py step1        # Transaction demo
python main.py step2        # Block demo
python main.py step3        # Blockchain demo
python main.py step4        # Wallet demo
python main.py step5        # Mining demo
python main.py tp3          # TP3 test scenario
python main.py gui          # GUI application

# Or run demos as modules
python -m demo.tp3_test
python -m gui.config_gui
```

---

## 📖 Key Concepts

### Transaction Flow
```
1. Create Transaction → 2. Validate → 3. Add to Pending Pool → 4. Include in Block
```

### Mining Flow
```
1. Get Pending Txs → 2. Create Block → 3. Calculate Merkle Root → 4. Find Nonce (PoW) → 5. Add to Chain
```

### Block Structure
```
┌─────────────────────────────────┐
│         BLOCK HEADER            │
├─────────────────────────────────┤
│ Index: Block number             │
│ Timestamp: Creation time        │
│ Previous Hash: Link to prev     │
│ Merkle Root: Tx hash tree       │
│ Nonce: PoW solution             │
│ Target: Difficulty              │
├─────────────────────────────────┤
│         BLOCK BODY              │
├─────────────────────────────────┤
│ Transaction 1                   │
│ Transaction 2                   │
│ ...                             │
└─────────────────────────────────┘
```

---

## 👥 Authors
TP ALDAD - Blockchain Educational Project
