# 📋 RAPPORT - Projet Blockchain Éducatif

## 📌 Introduction

Ce projet implémente une blockchain simplifiée à des fins éducatives. Il démontre les concepts fondamentaux de la technologie blockchain : transactions, blocs, minage (Proof of Work), et consensus entre nœuds.

---

## 🏗️ Architecture du Projet

### Structure des Dossiers

```
blockchain_project/
│
├── main.py                      # Point d'entrée principal
├── README.md                    # Documentation
├── RAPPORT.md                   # Ce rapport
│
├── core/                        # Composants de base
│   ├── __init__.py
│   ├── transaction.py           # Classe Transaction
│   ├── block.py                 # Classe Block
│   ├── blockchain.py            # Classe Blockchain
│   └── wallet.py                # Classe Wallet
│
├── mining/                      # Module de minage
│   ├── __init__.py
│   └── proof_of_work.py         # Algorithme Proof of Work
│
├── network/                     # Simulation réseau
│   ├── __init__.py
│   └── node_agent.py            # Agent de nœud
│
├── gui/                         # Interfaces graphiques
│   ├── __init__.py
│   ├── config_gui.py            # Écran de configuration
│   ├── blockchain_gui.py        # GUI multi-nœuds
│   └── tp3_gui.py               # GUI scénario TP3
│
└── demo/                        # Démonstrations
    ├── __init__.py
    └── tp3_test.py              # Test console TP3
```

---

## 📊 Diagramme de Classes

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                           DIAGRAMME DE CLASSES - BLOCKCHAIN                          │
└─────────────────────────────────────────────────────────────────────────────────────┘

                                    ┌───────────────────┐
                                    │    Blockchain     │
                                    ├───────────────────┤
                                    │ - chain: List     │
                                    │ - pending_tx: List│
                                    │ - difficulty: int │
                                    ├───────────────────┤
                                    │ + create_genesis()│
                                    │ + add_block()     │
                                    │ + mine_block()    │
                                    │ + is_valid_chain()│
                                    │ + get_chain()     │
                                    └─────────┬─────────┘
                                              │
                                              │ contient 1..*
                                              ▼
┌───────────────────┐             ┌───────────────────────────┐
│      Wallet       │             │          Block            │
├───────────────────┤             ├───────────────────────────┤
│ - owner: str      │             │ - index: int              │
│ - balance: float  │             │ - timestamp: int          │
│ - transactions:   │             │ - previous_hash: str      │
│   List            │             │ - nonce: int              │
├───────────────────┤             │ - merkle_root: str        │
│ + get_balance()   │             │ - block_hash: str         │
│ + send_tokens()   │             │ - transactions: List      │
│ + receive_tokens()│             ├───────────────────────────┤
│ + add_coinbase()  │             │ + calculate_hash()        │
└───────────────────┘             │ + calculate_merkle_root() │
        │                         │ + mine_block()            │
        │ crée                    │ + add_transaction()       │
        ▼                         └─────────────┬─────────────┘
┌───────────────────────────────┐               │
│        Transaction            │               │ contient 0..*
├───────────────────────────────┤               ▼
│ - transaction_id: str         │◄──────────────┘
│ - version: str                │
│ - sender: str                 │
│ - receiver: str               │
│ - amount: float               │
│ - fee: float                  │
│ - timestamp: datetime         │
│ - signature: str              │
│ - inputs: List[TxInput]       │
│ - outputs: List[TxOutput]     │
├───────────────────────────────┤
│ + is_valid(): bool            │
│ + calculate_hash(): str       │
│ + to_detailed_string(): str   │
└───────────────────────────────┘

                    ┌───────────────────┐       ┌───────────────────┐
                    │      TxInput      │       │     TxOutput      │
                    ├───────────────────┤       ├───────────────────┤
                    │ - tx_id: str      │       │ - amount: float   │
                    │ - output_index:int│       │ - recipient: str  │
                    │ - signature: str  │       └───────────────────┘
                    └───────────────────┘


┌─────────────────────────────────────────────────────────────────────────────────────┐
│                              CLASSES GUI (Interface)                                 │
└─────────────────────────────────────────────────────────────────────────────────────┘

┌───────────────────┐     lance      ┌───────────────────┐
│    ConfigGUI      │───────────────►│  BlockchainGUI    │
├───────────────────┤                ├───────────────────┤
│ - root: Tk        │                │ - node_count: int │
│ - mode_var: str   │                │ - current_node:int│
│ - node_count: int │                │ - current_step:int│
├───────────────────┤                │ - chain_blocks:   │
│ + initialize_gui()│                │   List            │
│ + start_blockchain│                ├───────────────────┤
│ + on_mode_change()│                │ + step_1() à      │
└───────────────────┘                │   step_6()        │
        │                            │ + auto_run()      │
        │ lance                      │ + next_node()     │
        ▼                            └───────────────────┘
┌───────────────────┐
│     TP3GUI        │
├───────────────────┤
│ - blockchain:     │
│   Blockchain      │
│ - wallet_a: Wallet│
│ - wallet_b: Wallet│
│ - tx1: Transaction│
│ - new_block: Block│
├───────────────────┤
│ + step_1() à      │
│   step_6()        │
│ + auto_run()      │
│ + _finish_mining()│
└───────────────────┘
```

---

## 🔄 Étapes du Fonctionnement

### Scénario TP3 : Transfert de Tokens (Node A → Node B)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                        FLUX D'EXÉCUTION - SCÉNARIO TP3                               │
└─────────────────────────────────────────────────────────────────────────────────────┘

   INITIALISATION
   ══════════════
   
   ┌──────────────┐     ┌──────────────┐     ┌──────────────────┐
   │   Wallet A   │     │   Wallet B   │     │   Blockchain     │
   │  12 tokens   │     │   0 tokens   │     │  [Genesis Block] │
   └──────────────┘     └──────────────┘     └──────────────────┘


   STEP 1: CREATE TRANSACTION (Créer la Transaction)
   ═════════════════════════════════════════════════
   
   ┌─────────────────────────────────────────────────────────────┐
   │  Node A crée une transaction pour envoyer 4 tokens à Node B │
   └─────────────────────────────────────────────────────────────┘
                                │
                                ▼
   ┌─────────────────────────────────────────────────────────────┐
   │  Transaction Tx1:                                           │
   │  ┌─────────────────────────────────────────────────────┐   │
   │  │ ID: TX_xxxx                                          │   │
   │  │ From: PUBKEY_NodeA                                   │   │
   │  │ To: PUBKEY_NodeB                                     │   │
   │  │ Amount: 4.0 tokens                                   │   │
   │  │ Fee: 0.001 tokens                                    │   │
   │  │ Inputs: [Previous UTXO]                              │   │
   │  │ Outputs: [4.0→NodeB, 7.999→NodeA (change)]          │   │
   │  └─────────────────────────────────────────────────────┘   │
   └─────────────────────────────────────────────────────────────┘


   STEP 2: SEND TRANSACTION (Envoyer la Transaction)
   ═════════════════════════════════════════════════
   
   ┌──────────────┐                      ┌──────────────┐
   │   Wallet A   │ ───── 4 tokens ────► │   Wallet B   │
   │  12 → 7.999  │                      │   0 → 4.0    │
   └──────────────┘                      └──────────────┘
          │
          │  Validation:
          │  ✓ Signature valide
          │  ✓ Solde suffisant
          │  ✓ Inputs non dépensés
          ▼
   ┌─────────────────────────────────────────────────────────────┐
   │  Transaction ajoutée au pool de transactions en attente     │
   └─────────────────────────────────────────────────────────────┘


   STEP 3: CREATE BLOCK (Créer le Bloc)
   ═════════════════════════════════════
   
   ┌─────────────────────────────────────────────────────────────┐
   │  Node B gagne le consensus et crée un nouveau bloc          │
   └─────────────────────────────────────────────────────────────┘
                                │
                                ▼
   ┌─────────────────────────────────────────────────────────────┐
   │  Block 1:                                                    │
   │  ┌─────────────────────────────────────────────────────┐   │
   │  │ HEADER:                                              │   │
   │  │   Index: 1                                           │   │
   │  │   Previous Hash: [Hash du Genesis]                   │   │
   │  │   Timestamp: [Heure actuelle]                        │   │
   │  │   Nonce: 0 (pas encore miné)                         │   │
   │  │   Merkle Root: [À calculer]                          │   │
   │  ├─────────────────────────────────────────────────────┤   │
   │  │ BODY:                                                │   │
   │  │   Transactions: [Tx1]                                │   │
   │  └─────────────────────────────────────────────────────┘   │
   └─────────────────────────────────────────────────────────────┘


   STEP 4: SEND BLOCK (Préparer le Bloc)
   ══════════════════════════════════════
   
   ┌─────────────────────────────────────────────────────────────┐
   │  Calcul du Merkle Root:                                      │
   │                                                              │
   │              Merkle Root                                     │
   │                  │                                           │
   │            ┌─────┴─────┐                                     │
   │            │           │                                     │
   │         Hash(Tx1)   Hash(Tx1)  ← (dupliqué si impair)       │
   │            │                                                 │
   │           Tx1                                                │
   └─────────────────────────────────────────────────────────────┘
                                │
                                ▼
   ┌─────────────────────────────────────────────────────────────┐
   │  Bloc prêt à être miné avec:                                 │
   │  - Merkle Root calculé                                       │
   │  - Hash initial calculé                                      │
   └─────────────────────────────────────────────────────────────┘


   STEP 5: MINE BLOCK (Miner le Bloc) - PROOF OF WORK
   ═══════════════════════════════════════════════════
   
   ┌─────────────────────────────────────────────────────────────┐
   │  Objectif: Trouver un nonce tel que le hash commence        │
   │            par "00" (difficulty = 2)                         │
   └─────────────────────────────────────────────────────────────┘
   
   Essai 1: nonce=0  → hash="a3f2b1c..."  ❌
   Essai 2: nonce=1  → hash="7bc91d0..."  ❌
   Essai 3: nonce=2  → hash="f1e8a22..."  ❌
      ...
   Essai N: nonce=184 → hash="00fe37a..."  ✓ TROUVÉ!
   
   ┌─────────────────────────────────────────────────────────────┐
   │  Bloc miné avec succès!                                      │
   │  - Nonce: 184                                                │
   │  - Hash: 00fe37ab729a60b39d6f64aa75f36e...                  │
   │  - Temps: ~0.01s                                             │
   └─────────────────────────────────────────────────────────────┘


   STEP 6: DISPLAY CHAIN (Afficher la Chaîne)
   ═══════════════════════════════════════════
   
   ┌─────────────────────────────────────────────────────────────┐
   │                    BLOCKCHAIN FINALE                         │
   └─────────────────────────────────────────────────────────────┘
   
   ┌──────────────┐         ┌──────────────┐
   │   Block 0    │         │   Block 1    │
   │   (Genesis)  │────────►│   (Tx1)      │
   ├──────────────┤         ├──────────────┤
   │ Hash: 1310.. │         │ Hash: 00fe.. │
   │ Prev: 0000.. │         │ Prev: 1310.. │
   │ Nonce: 0     │         │ Nonce: 184   │
   │ Txs: 0       │         │ Txs: 1       │
   └──────────────┘         └──────────────┘
   
   État final:
   ┌──────────────┐     ┌──────────────┐
   │   Wallet A   │     │   Wallet B   │
   │  7.999 tokens│     │  4.0 tokens  │
   └──────────────┘     └──────────────┘
```

---

## 🔧 Description des Classes

### 1. Transaction (`core/transaction.py`)

La classe `Transaction` représente un transfert de tokens entre deux parties.

**Attributs:**
| Attribut | Type | Description |
|----------|------|-------------|
| `transaction_id` | str | Identifiant unique (TX_xxxx) |
| `sender` | str | Clé publique de l'expéditeur |
| `receiver` | str | Clé publique du destinataire |
| `amount` | float | Montant transféré |
| `fee` | float | Frais de transaction (0.001) |
| `inputs` | List[TxInput] | Entrées (UTXO consommés) |
| `outputs` | List[TxOutput] | Sorties (nouveaux UTXO) |
| `signature` | str | Signature numérique |

**Méthodes:**
- `is_valid()` : Vérifie la validité de la transaction
- `calculate_hash()` : Calcule le hash de la transaction
- `to_detailed_string()` : Affichage formaté

---

### 2. Block (`core/block.py`)

La classe `Block` représente un bloc dans la chaîne.

**Attributs:**
| Attribut | Type | Description |
|----------|------|-------------|
| `index` | int | Position dans la chaîne |
| `timestamp` | int | Horodatage de création |
| `previous_hash` | str | Hash du bloc précédent |
| `nonce` | int | Valeur trouvée par minage |
| `merkle_root` | str | Racine de l'arbre Merkle |
| `block_hash` | str | Hash du bloc |
| `transactions` | List | Liste des transactions |

**Méthodes:**
- `calculate_hash()` : Calcule le hash SHA-256
- `calculate_merkle_root()` : Calcule la racine Merkle
- `mine_block(difficulty)` : Trouve un nonce valide
- `add_transaction(tx)` : Ajoute une transaction

---

### 3. Blockchain (`core/blockchain.py`)

La classe `Blockchain` gère la chaîne de blocs.

**Attributs:**
| Attribut | Type | Description |
|----------|------|-------------|
| `chain` | List[Block] | Liste des blocs |
| `pending_transactions` | List | Transactions en attente |
| `difficulty` | int | Difficulté de minage |

**Méthodes:**
- `create_genesis_block()` : Crée le bloc initial
- `add_block(block)` : Ajoute un bloc à la chaîne
- `mine_block(miner)` : Mine les transactions en attente
- `is_valid_chain()` : Vérifie l'intégrité de la chaîne

---

### 4. Wallet (`core/wallet.py`)

La classe `Wallet` gère le solde d'un nœud.

**Attributs:**
| Attribut | Type | Description |
|----------|------|-------------|
| `owner` | str | Nom du propriétaire |
| `balance` | float | Solde actuel |

**Méthodes:**
- `get_balance()` : Retourne le solde
- `send_tokens(amount)` : Envoie des tokens
- `receive_tokens(amount)` : Reçoit des tokens
- `add_coinbase(amount)` : Ajoute une récompense

---

## 🖥️ Interfaces Graphiques

### ConfigGUI
Écran de configuration permettant de choisir:
- **Mode Simulation**: 2-10 nœuds avec minage step-by-step
- **Mode TP3**: Test à 2 nœuds (Node A → Node B)

### BlockchainGUI
Interface multi-nœuds avec:
- 6 étapes de création de bloc
- Visualisation de la chaîne
- Détails des transactions et blocs

### TP3GUI
Interface pour le scénario de test:
- Transfert de 4 tokens
- Affichage des wallets
- Visualisation du minage

---

## 📈 Diagramme de Séquence - Scénario TP3

```
┌──────────┐    ┌──────────┐    ┌───────────────┐    ┌───────────┐    ┌────────────┐
│  User    │    │  GUI     │    │  Transaction  │    │   Block   │    │ Blockchain │
└────┬─────┘    └────┬─────┘    └──────┬────────┘    └─────┬─────┘    └─────┬──────┘
     │               │                 │                   │                │
     │ Click Step 1  │                 │                   │                │
     │──────────────►│                 │                   │                │
     │               │ new Transaction │                   │                │
     │               │────────────────►│                   │                │
     │               │                 │                   │                │
     │               │◄─── Tx1 ────────│                   │                │
     │               │                 │                   │                │
     │ Click Step 2  │                 │                   │                │
     │──────────────►│ is_valid()      │                   │                │
     │               │────────────────►│                   │                │
     │               │◄─── true ───────│                   │                │
     │               │                 │                   │                │
     │ Click Step 3  │                 │                   │                │
     │──────────────►│                 │  new Block        │                │
     │               │─────────────────────────────────────►│                │
     │               │                 │  add_transaction  │                │
     │               │─────────────────────────────────────►│                │
     │               │                 │                   │                │
     │ Click Step 4  │                 │                   │                │
     │──────────────►│                 │ calculate_merkle  │                │
     │               │─────────────────────────────────────►│                │
     │               │                 │  calculate_hash   │                │
     │               │─────────────────────────────────────►│                │
     │               │                 │                   │                │
     │ Click Step 5  │                 │                   │                │
     │──────────────►│                 │   mine_block(2)   │                │
     │               │─────────────────────────────────────►│                │
     │               │                 │   (trouve nonce)  │                │
     │               │◄────────────────────────────────────│                │
     │               │                 │                   │  add_block     │
     │               │─────────────────────────────────────────────────────►│
     │               │                 │                   │                │
     │ Click Step 6  │                 │                   │                │
     │──────────────►│                 │                   │   get_chain    │
     │               │─────────────────────────────────────────────────────►│
     │               │◄────────────────────────────────────────────────────│
     │◄──────────────│                 │                   │                │
     │  Display OK   │                 │                   │                │
     │               │                 │                   │                │
```

---

## 🔐 Concepts Cryptographiques

### 1. Hash SHA-256
```python
# Utilisé pour:
# - Hash des transactions
# - Hash des blocs
# - Merkle root

import hashlib
hash = hashlib.sha256(data.encode()).hexdigest()
# Résultat: 64 caractères hexadécimaux
```

### 2. Merkle Root
```
        Merkle Root (ABCD)
       /                  \
   Hash(AB)            Hash(CD)
   /      \            /      \
Hash(A)  Hash(B)  Hash(C)  Hash(D)
   |        |        |        |
  Tx1      Tx2      Tx3      Tx4
```

### 3. Proof of Work
```
Difficulté = 2 → Le hash doit commencer par "00"
Difficulté = 4 → Le hash doit commencer par "0000"

Algorithme:
1. nonce = 0
2. hash = SHA256(block_data + nonce)
3. Si hash.startswith("00"): TROUVÉ
4. Sinon: nonce++ et retour à 2
```

---

## 🎯 Conclusion

Ce projet démontre les principes fondamentaux de la blockchain:

1. **Immutabilité**: Chaque bloc référence le hash du précédent
2. **Transparence**: Toutes les transactions sont visibles
3. **Décentralisation**: Simulation multi-nœuds
4. **Consensus**: Proof of Work pour valider les blocs
5. **Sécurité**: Signatures et validation des transactions

Le code est structuré de manière modulaire pour faciliter la compréhension et l'enseignement de ces concepts.

---

## 👥 Auteurs

**TP ALDAD** - Projet Éducatif Blockchain

---

*Généré le 4 décembre 2025*
