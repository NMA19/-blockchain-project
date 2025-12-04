"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                         STEP 2: BLOCK STRUCTURE                               ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  A block is a container that holds transactions and links to the previous    ║
║  block, forming a chain.                                                     ║
║                                                                              ║
║  Block Structure:                                                            ║
║  ┌─────────────────────────────────────────────────────────────────────┐     ║
║  │                         BLOCK HEADER                                │     ║
║  ├─────────────────────────────────────────────────────────────────────┤     ║
║  │  Index         │ Position in the blockchain (0, 1, 2, ...)          │     ║
║  │  Version       │ Block version number                               │     ║
║  │  Timestamp     │ When the block was created                         │     ║
║  │  Previous Hash │ Hash of the previous block (the "chain" link)      │     ║
║  │  Merkle Root   │ Hash of all transactions combined                  │     ║
║  │  Nonce         │ Number found during mining (Proof of Work)         │     ║
║  │  Target        │ Difficulty target for mining                       │     ║
║  │  Block Hash    │ SHA-256 hash of all header fields                  │     ║
║  ├─────────────────────────────────────────────────────────────────────┤     ║
║  │                          BLOCK BODY                                 │     ║
║  ├─────────────────────────────────────────────────────────────────────┤     ║
║  │  Transactions  │ List of all transactions in this block             │     ║
║  └─────────────────────────────────────────────────────────────────────┘     ║
║                                                                              ║
║  The "chain" comes from each block containing the hash of the previous       ║
║  block. If anyone tries to modify a block, its hash changes, which           ║
║  breaks the link to the next block!                                          ║
║                                                                              ║
║  Block 0 ──hash──► Block 1 ──hash──► Block 2 ──hash──► ...                   ║
║  (Genesis)                                                                   ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import hashlib
from datetime import datetime
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .transaction import Transaction


class Block:
    """
    Represents a blockchain block with header and body.
    
    The block header contains metadata and the proof-of-work solution.
    The block body contains the list of transactions.
    """
    
    def __init__(self, index: int, previous_hash: str = "0"):
        """
        Create a new block.
        
        Args:
            index: Position in the blockchain (0 for genesis, 1, 2, ...)
            previous_hash: Hash of the previous block (creates the chain)
        """
        # ═══════════════════════════════════════════════════════════════════
        #                          BLOCK HEADER
        # ═══════════════════════════════════════════════════════════════════
        
        self.index = index                    # Block number
        self.version = 1                      # Block version
        self.timestamp = int(datetime.now().timestamp() * 1000)  # Creation time
        self.previous_hash = previous_hash    # Link to previous block (THE CHAIN!)
        self.nonce = 0                        # Will be found during mining
        self.target = "0000ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
        
        # ═══════════════════════════════════════════════════════════════════
        #                          BLOCK BODY
        # ═══════════════════════════════════════════════════════════════════
        
        self.transactions = []                # List of transactions
        
        # ═══════════════════════════════════════════════════════════════════
        #                          COMPUTED FIELDS
        # ═══════════════════════════════════════════════════════════════════
        
        self.merkle_root = self.calculate_merkle_root()  # Hash of all transactions
        self.block_hash = self.calculate_hash()          # Hash of this block
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          HASH CALCULATIONS
    # ═══════════════════════════════════════════════════════════════════════
    
    def calculate_hash(self) -> str:
        """
        Calculate SHA-256 hash of the block header.
        
        The hash is calculated from:
        - Index
        - Version  
        - Timestamp
        - Previous hash
        - Merkle root
        - Nonce
        - Target
        
        This hash uniquely identifies the block.
        If ANY field changes, the hash completely changes!
        """
        try:
            # Concatenate all header fields
            data = (f"{self.index}{self.version}{self.timestamp}"
                   f"{self.previous_hash}{self.merkle_root}{self.nonce}{self.target}")
            
            # Calculate SHA-256 hash
            hash_object = hashlib.sha256(data.encode('utf-8'))
            return hash_object.hexdigest()
        except Exception as e:
            return "error"
    
    def calculate_merkle_root(self) -> str:
        """
        Calculate Merkle root from all transactions.
        
        The Merkle root is a single hash that represents ALL transactions
        in the block. It's built as a tree of hashes:
        
                    Merkle Root (ABCD)
                   /                  \
             Hash(AB)              Hash(CD)
            /        \            /        \
        Hash(A)   Hash(B)    Hash(C)   Hash(D)
           |         |          |         |
          Tx1       Tx2        Tx3       Tx4
        
        This allows efficient verification: you can prove a transaction
        is in a block without downloading all transactions.
        """
        if not self.transactions:
            return "0"  # No transactions = "0"
        
        try:
            # Simplified: just concatenate all transaction IDs and hash
            all_tx = "".join(tx.transaction_id for tx in self.transactions)
            hash_object = hashlib.sha256(all_tx.encode('utf-8'))
            return hash_object.hexdigest()
        except Exception as e:
            return "merkle_error"
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          MINING (Proof of Work)
    # ═══════════════════════════════════════════════════════════════════════
    
    def mine_block(self, difficulty: int = 4):
        """
        Mine the block by finding a valid nonce.
        
        Mining = Finding a nonce that makes the block hash start with
        a certain number of zeros.
        
        Example with difficulty=4:
        - Need hash starting with "0000"
        - Try nonce=0: hash="a3f2..." ❌
        - Try nonce=1: hash="7b1c..." ❌
        - Try nonce=2: hash="00002abc..." ✓ FOUND!
        
        This is computationally expensive but easy to verify.
        """
        target_prefix = "0" * difficulty  # e.g., "0000" for difficulty=4
        
        while not self.block_hash.startswith(target_prefix):
            self.nonce += 1
            self.block_hash = self.calculate_hash()
        
        return self.nonce
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          TRANSACTION MANAGEMENT
    # ═══════════════════════════════════════════════════════════════════════
    
    def add_transaction(self, tx):
        """
        Add a transaction to the block.
        
        After adding, recalculate the Merkle root and block hash.
        """
        self.transactions.append(tx)
        self.merkle_root = self.calculate_merkle_root()
        self.block_hash = self.calculate_hash()
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          DISPLAY METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def get_display(self) -> str:
        """Get short display string."""
        return f"Block {self.index} | Nonce: {self.nonce} | Hash: {self.block_hash[:16]}..."
    
    def to_detailed_string(self) -> str:
        """Get detailed block information."""
        lines = []
        lines.append("╔════════════════════════════════════════════════════════╗")
        lines.append("║                    BLOCK DETAILS                       ║")
        lines.append("╠════════════════════════════════════════════════════════╣")
        lines.append(f"║ Index: {self.index}")
        lines.append(f"║ Version: {self.version}")
        lines.append(f"║ Timestamp: {datetime.fromtimestamp(self.timestamp / 1000)}")
        lines.append(f"║ Previous Hash: {self.previous_hash[:32]}...")
        lines.append(f"║ Merkle Root: {self.merkle_root[:32]}...")
        lines.append(f"║ Nonce: {self.nonce}")
        lines.append(f"║ Target: {self.target[:16]}...")
        lines.append(f"║ Block Hash: {self.block_hash[:32]}...")
        lines.append(f"║ Transactions: {len(self.transactions)}")
        lines.append("╚════════════════════════════════════════════════════════╝")
        return "\n".join(lines)
    
    def __str__(self):
        return self.get_display()


# ═══════════════════════════════════════════════════════════════════════════════
#                              EXAMPLE USAGE
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    from transaction import Transaction
    
    print("=" * 60)
    print("STEP 2: CREATING A BLOCK")
    print("=" * 60)
    
    # Create genesis block (index 0, no previous hash)
    print("\n1. Creating Genesis Block...")
    genesis = Block(0, "0")
    print(genesis.to_detailed_string())
    
    # Create block 1
    print("\n2. Creating Block 1 (linked to genesis)...")
    block1 = Block(1, genesis.block_hash)
    
    # Add a transaction
    print("\n3. Adding transaction to Block 1...")
    tx = Transaction("PUBKEY_NodeA", "PUBKEY_NodeB", 4.0)
    block1.add_transaction(tx)
    
    print(block1.to_detailed_string())
    
    # Mine the block
    print("\n4. Mining Block 1 (finding valid nonce)...")
    print("This may take a moment...")
    nonce = block1.mine_block(difficulty=4)
    print(f"✓ Block mined! Nonce: {nonce}")
    print(f"✓ Hash: {block1.block_hash}")
