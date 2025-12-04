"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                      STEP 3: BLOCKCHAIN (Chain of Blocks)                     ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  The Blockchain is a linked list of blocks where each block contains         ║
║  the hash of the previous block.                                             ║
║                                                                              ║
║  Chain Structure:                                                            ║
║  ┌─────────┐     ┌─────────┐     ┌─────────┐     ┌─────────┐                 ║
║  │ Block 0 │────►│ Block 1 │────►│ Block 2 │────►│ Block 3 │                 ║
║  │ Genesis │     │         │     │         │     │         │                 ║
║  │ prev: 0 │     │prev: h0 │     │prev: h1 │     │prev: h2 │                 ║
║  │ hash:h0 │     │hash: h1 │     │hash: h2 │     │hash: h3 │                 ║
║  └─────────┘     └─────────┘     └─────────┘     └─────────┘                 ║
║                                                                              ║
║  Why is this secure?                                                         ║
║  - If you change Block 1, its hash changes                                   ║
║  - Block 2's "previous_hash" no longer matches Block 1's hash                ║
║  - The chain is BROKEN and the tampering is detected!                        ║
║                                                                              ║
║  Key Operations:                                                             ║
║  1. Create genesis block (the first block)                                   ║
║  2. Add pending transactions                                                 ║
║  3. Mine new blocks (include transactions + find nonce)                      ║
║  4. Validate the entire chain                                                ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import hashlib
from typing import List, Optional
from .block import Block
from .transaction import Transaction


class Blockchain:
    """
    The Blockchain - A chain of blocks linked by hashes.
    
    This class manages:
    - The chain of blocks
    - Pending transactions (waiting to be mined)
    - Mining new blocks
    - Validating the chain integrity
    """
    
    # Mining reward (tokens given to miner for finding a block)
    MINING_REWARD = 10
    
    def __init__(self):
        """
        Initialize the blockchain.
        
        Creates an empty chain and the genesis block.
        """
        self.chain: List[Block] = []           # The blockchain
        self.pending_transactions: List[Transaction] = []  # Waiting to be mined
        
        print("New blockchain created")
        self._create_genesis_block()
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          GENESIS BLOCK
    # ═══════════════════════════════════════════════════════════════════════
    
    def _create_genesis_block(self):
        """
        Create the genesis block (Block 0).
        
        The genesis block is special:
        - Index = 0
        - Previous hash = "0" (no previous block)
        - Usually hardcoded/predetermined
        """
        genesis_block = Block(0, "0")
        self.chain.append(genesis_block)
        print(f"Genesis block created: {genesis_block.block_hash[:16]}...")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          ADDING BLOCKS
    # ═══════════════════════════════════════════════════════════════════════
    
    def add_block(self, block: Block):
        """
        Add a block to the blockchain.
        
        Steps:
        1. Set the block's previous_hash to the last block's hash
        2. Recalculate merkle root and block hash
        3. Append to chain
        """
        if self.chain:
            last_block = self.chain[-1]
            block.previous_hash = last_block.block_hash
        
        # Recalculate hashes
        block.merkle_root = block.calculate_merkle_root()
        block.block_hash = block.calculate_hash()
        
        # Add to chain
        self.chain.append(block)
        print(f"Block added to blockchain: {block.get_display()}")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          TRANSACTIONS
    # ═══════════════════════════════════════════════════════════════════════
    
    def add_pending_transaction(self, transaction: Transaction):
        """
        Add a transaction to the pending pool.
        
        Pending transactions wait here until a miner includes them in a block.
        """
        if transaction.is_valid():
            self.pending_transactions.append(transaction)
            print(f"Pending transaction added: {transaction}")
        else:
            print(f"Invalid transaction rejected: {transaction}")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          MINING
    # ═══════════════════════════════════════════════════════════════════════
    
    def mine_block(self, miner_address: str) -> Optional[Block]:
        """
        Mine a new block with pending transactions.
        
        Steps:
        1. Check if there are pending transactions
        2. Create coinbase/reward transaction for miner
        3. Create new block with all pending transactions
        4. Perform Proof of Work (find valid nonce)
        5. Add block to chain
        6. Clear pending transactions
        """
        if not self.pending_transactions:
            print("No pending transactions to mine")
            return None
        
        # Step 1: Create mining reward transaction
        reward_tx = Transaction("SYSTEM", f"PUBKEY_{miner_address}", self.MINING_REWARD)
        self.pending_transactions.append(reward_tx)
        
        # Step 2: Create new block
        new_block = Block(len(self.chain), self.get_last_block_hash())
        
        # Step 3: Add all pending transactions
        for tx in self.pending_transactions[:]:
            new_block.add_transaction(tx)
        
        # Step 4: Perform Proof of Work
        self._perform_proof_of_work(new_block)
        
        # Step 5: Add block to chain
        self.add_block(new_block)
        
        # Step 6: Clear pending transactions
        self.pending_transactions.clear()
        
        print(f"New block mined successfully by: {miner_address}")
        return new_block
    
    def _perform_proof_of_work(self, block: Block):
        """
        Perform Proof of Work mining.
        
        Find a nonce that makes the block hash start with the target prefix.
        """
        print("Starting block mining...")
        nonce = 0
        target = "0000"  # Difficulty: 4 leading zeros
        
        while True:
            block.nonce = nonce
            block_hash = block.calculate_hash()
            
            if block_hash.startswith(target):
                block.block_hash = block_hash
                print(f"Block mined! Nonce: {nonce}, Hash: {block_hash[:20]}...")
                break
            
            nonce += 1
            
            # Progress indicator
            if nonce % 10000 == 0:
                print(f"Searching for nonce... {nonce} attempts")
            
            # Safety limit
            if nonce > 1000000:
                print("Mining stopped after 1,000,000 attempts")
                break
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          VALIDATION
    # ═══════════════════════════════════════════════════════════════════════
    
    def is_valid_chain(self) -> bool:
        """
        Verify the entire blockchain integrity.
        
        Checks:
        1. Each block's hash is correct
        2. Each block's previous_hash matches the actual previous block's hash
        
        If anyone tampered with a block, this will detect it!
        """
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check 1: Verify current block's hash
            calculated_hash = current_block.calculate_hash()
            if current_block.block_hash != calculated_hash:
                print(f"Invalid hash for block {i}")
                return False
            
            # Check 2: Verify link to previous block
            if current_block.previous_hash != previous_block.block_hash:
                print(f"Invalid link between blocks {i - 1} and {i}")
                return False
        
        return True
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          GETTERS
    # ═══════════════════════════════════════════════════════════════════════
    
    def get_last_block_hash(self) -> str:
        """Get the hash of the last block."""
        if not self.chain:
            return "0"
        return self.chain[-1].block_hash
    
    def get_chain(self) -> List[Block]:
        """Get the entire chain."""
        return self.chain
    
    def get_pending_transactions(self) -> List[Transaction]:
        """Get pending transactions."""
        return self.pending_transactions
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          DISPLAY
    # ═══════════════════════════════════════════════════════════════════════
    
    def display_history(self):
        """Display complete blockchain history."""
        print("\n" + "=" * 60)
        print("                    BLOCKCHAIN HISTORY")
        print("=" * 60)
        
        if not self.chain:
            print("Empty blockchain")
        else:
            for i, block in enumerate(self.chain):
                print(f"\n{'─' * 50}")
                print(f"Block {i}: {block.get_display()}")
                print(f"  Previous: {block.previous_hash[:20]}...")
                print(f"  Transactions: {len(block.transactions)}")
                
                for tx in block.transactions:
                    print(f"    └─ {tx}")
        
        print(f"\n{'─' * 50}")
        print(f"Total blocks: {len(self.chain)}")
        print(f"Pending transactions: {len(self.pending_transactions)}")
        print(f"Chain valid: {'✓ YES' if self.is_valid_chain() else '✗ NO'}")
        print("=" * 60 + "\n")


# ═══════════════════════════════════════════════════════════════════════════════
#                              EXAMPLE USAGE
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("STEP 3: USING THE BLOCKCHAIN")
    print("=" * 60)
    
    # Create blockchain
    print("\n1. Creating new blockchain...")
    bc = Blockchain()
    
    # Create and add transactions
    print("\n2. Adding transactions...")
    tx1 = Transaction("PUBKEY_Alice", "PUBKEY_Bob", 5.0)
    tx2 = Transaction("PUBKEY_Bob", "PUBKEY_Charlie", 2.0)
    
    bc.add_pending_transaction(tx1)
    bc.add_pending_transaction(tx2)
    
    # Mine block
    print("\n3. Mining block (this may take a moment)...")
    bc.mine_block("Miner1")
    
    # Display history
    bc.display_history()
    
    # Validate
    print(f"Blockchain valid: {bc.is_valid_chain()}")
