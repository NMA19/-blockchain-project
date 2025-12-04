"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                      STEP 5: MINING & PROOF OF WORK                           ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  Mining is the process of finding a valid block hash by trying different     ║
║  nonce values until the hash meets the difficulty requirement.               ║
║                                                                              ║
║  How Proof of Work works:                                                    ║
║  ┌────────────────────────────────────────────────────────────────────┐      ║
║  │                                                                    │      ║
║  │  Block Data + Nonce = 0  →  Hash: "a3f28b1c..."  ❌ (no zeros)     │      ║
║  │  Block Data + Nonce = 1  →  Hash: "7bc91d2e..."  ❌ (no zeros)     │      ║
║  │  Block Data + Nonce = 2  →  Hash: "f1e2a3b4..."  ❌ (no zeros)     │      ║
║  │          ...                                                       │      ║
║  │  Block Data + Nonce = 52341 → Hash: "0000abc..."  ✓ (4 zeros!)    │      ║
║  │                                                                    │      ║
║  └────────────────────────────────────────────────────────────────────┘      ║
║                                                                              ║
║  Key Properties:                                                             ║
║  - HARD to find: Must try many nonces (computational work)                   ║
║  - EASY to verify: Just hash once and check the prefix                       ║
║  - ADJUSTABLE: More zeros = harder = more secure                             ║
║                                                                              ║
║  Difficulty:                                                                 ║
║  - difficulty=1: Hash must start with "0"        (~16 tries)                 ║
║  - difficulty=2: Hash must start with "00"       (~256 tries)                ║
║  - difficulty=3: Hash must start with "000"      (~4,096 tries)              ║
║  - difficulty=4: Hash must start with "0000"     (~65,536 tries)             ║
║  - difficulty=5: Hash must start with "00000"    (~1,048,576 tries)          ║
║                                                                              ║
║  Bitcoin adjusts difficulty every 2016 blocks to maintain ~10 min/block      ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import hashlib
import time
from typing import Callable, Optional

# Add parent to path for imports
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.block import Block


class ProofOfWork:
    """
    Proof of Work mining algorithm.
    
    This class implements the mining algorithm that:
    1. Takes a block
    2. Tries different nonce values
    3. Finds a nonce that produces a hash with required leading zeros
    """
    
    def __init__(self, difficulty: int = 4):
        """
        Initialize the Proof of Work miner.
        
        Args:
            difficulty: Number of leading zeros required in hash
                       Higher = harder = more secure
        """
        self.difficulty = difficulty
        self.target_prefix = "0" * difficulty
        
        # Statistics
        self.attempts = 0
        self.time_taken = 0.0
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          MINING
    # ═══════════════════════════════════════════════════════════════════════
    
    def mine(self, block: Block, progress_callback: Optional[Callable] = None) -> int:
        """
        Mine a block by finding a valid nonce.
        
        Args:
            block: The block to mine
            progress_callback: Optional function to call with progress updates
            
        Returns:
            The valid nonce that was found
        """
        print(f"\n{'='*50}")
        print(f"⛏️  STARTING MINING")
        print(f"{'='*50}")
        print(f"Difficulty: {self.difficulty} (hash must start with '{self.target_prefix}')")
        print(f"Block Index: {block.index}")
        print(f"Transactions: {len(block.transactions)}")
        print(f"{'='*50}\n")
        
        start_time = time.time()
        nonce = 0
        
        while True:
            # Set the nonce and calculate hash
            block.nonce = nonce
            block_hash = block.calculate_hash()
            
            # Check if hash meets difficulty requirement
            if block_hash.startswith(self.target_prefix):
                # FOUND IT!
                block.block_hash = block_hash
                self.time_taken = time.time() - start_time
                self.attempts = nonce + 1
                
                print(f"\n✓ BLOCK MINED SUCCESSFULLY!")
                print(f"  Nonce: {nonce}")
                print(f"  Hash: {block_hash}")
                print(f"  Attempts: {self.attempts:,}")
                print(f"  Time: {self.time_taken:.2f} seconds")
                print(f"  Hash rate: {self.attempts / self.time_taken:.0f} H/s")
                
                return nonce
            
            # Progress indicator
            if nonce % 10000 == 0 and nonce > 0:
                elapsed = time.time() - start_time
                rate = nonce / elapsed if elapsed > 0 else 0
                print(f"  Searching... {nonce:,} attempts ({rate:.0f} H/s)")
                
                if progress_callback:
                    progress_callback(nonce, elapsed)
            
            nonce += 1
            
            # Safety limit (prevent infinite loop)
            if nonce > 10000000:
                print("⚠️ Mining stopped: exceeded 10 million attempts")
                return -1
    
    def verify(self, block: Block) -> bool:
        """
        Verify that a block's hash is valid.
        
        This is FAST - just one hash calculation!
        """
        calculated_hash = block.calculate_hash()
        
        # Check 1: Hash matches stored hash
        if calculated_hash != block.block_hash:
            print(f"❌ Hash mismatch!")
            return False
        
        # Check 2: Hash meets difficulty requirement
        if not calculated_hash.startswith(self.target_prefix):
            print(f"❌ Hash doesn't meet difficulty!")
            return False
        
        print(f"✓ Block hash is valid!")
        return True
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STATISTICS
    # ═══════════════════════════════════════════════════════════════════════
    
    def get_stats(self) -> dict:
        """Get mining statistics."""
        return {
            'difficulty': self.difficulty,
            'attempts': self.attempts,
            'time_taken': self.time_taken,
            'hash_rate': self.attempts / self.time_taken if self.time_taken > 0 else 0
        }


# ═══════════════════════════════════════════════════════════════════════════════
#                          HELPER FUNCTION
# ═══════════════════════════════════════════════════════════════════════════════

def mine_block(block: Block, difficulty: int = 4) -> int:
    """
    Convenience function to mine a block.
    
    Args:
        block: Block to mine
        difficulty: Number of leading zeros required
        
    Returns:
        The valid nonce
    """
    miner = ProofOfWork(difficulty)
    return miner.mine(block)


# ═══════════════════════════════════════════════════════════════════════════════
#                          DEMONSTRATION
# ═══════════════════════════════════════════════════════════════════════════════

def demonstrate_difficulty():
    """
    Demonstrate how difficulty affects mining time.
    """
    print("\n" + "=" * 60)
    print("DIFFICULTY DEMONSTRATION")
    print("=" * 60)
    print("\nShowing how difficulty affects mining time...\n")
    
    from _1_core.transaction import Transaction
    
    results = []
    
    for diff in [1, 2, 3, 4]:
        print(f"\n{'─' * 40}")
        print(f"Testing difficulty = {diff}")
        print(f"{'─' * 40}")
        
        # Create a fresh block
        block = Block(1, "previous_hash_example")
        tx = Transaction("PUBKEY_A", "PUBKEY_B", 5.0)
        block.add_transaction(tx)
        
        # Mine it
        miner = ProofOfWork(diff)
        miner.mine(block)
        
        results.append(miner.get_stats())
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"{'Difficulty':<12} {'Attempts':>12} {'Time (s)':>12} {'Hash Rate':>12}")
    print("─" * 60)
    for stats in results:
        print(f"{stats['difficulty']:<12} {stats['attempts']:>12,} {stats['time_taken']:>12.3f} {stats['hash_rate']:>12,.0f}")


# ═══════════════════════════════════════════════════════════════════════════════
#                              EXAMPLE USAGE
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("STEP 5: PROOF OF WORK MINING")
    print("=" * 60)
    
    # Import from parent package
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent.parent))
    
    from core.block import Block
    from core.transaction import Transaction
    
    # Create a block
    print("\n1. Creating block...")
    block = Block(1, "0000abcdef1234567890")
    
    # Add transaction
    print("\n2. Adding transaction...")
    tx = Transaction("PUBKEY_NodeA", "PUBKEY_NodeB", 4.0)
    block.add_transaction(tx)
    
    print(f"   Block: {block.get_display()}")
    print(f"   Current hash: {block.block_hash}")
    
    # Mine it!
    print("\n3. Mining block (difficulty=4)...")
    miner = ProofOfWork(difficulty=4)
    nonce = miner.mine(block)
    
    # Verify
    print("\n4. Verifying mined block...")
    is_valid = miner.verify(block)
    print(f"   Valid: {is_valid}")
    
    # Show stats
    print("\n5. Mining statistics:")
    stats = miner.get_stats()
    for key, value in stats.items():
        if isinstance(value, float):
            print(f"   {key}: {value:.2f}")
        else:
            print(f"   {key}: {value:,}")
