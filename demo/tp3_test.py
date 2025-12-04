"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                      TP3 TEST SCENARIO (CONSOLE VERSION)                      ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  This demonstrates a complete blockchain transaction flow:                    ║
║                                                                              ║
║  Scenario:                                                                   ║
║  - Node A starts with 12 tokens (coinbase)                                   ║
║  - Node A sends 4 tokens to Node B                                           ║
║  - Node B mines the block containing the transaction                         ║
║                                                                              ║
║  Steps:                                                                      ║
║  ┌────────────────────────────────────────────────────────────────────┐      ║
║  │ Step 1: Create Transaction (Node A → Node B: 4 tokens)            │      ║
║  │ Step 2: Send Transaction (validate and process)                    │      ║
║  │ Step 3: Create Block (Node B wins consensus)                       │      ║
║  │ Step 4: Prepare Block (add transactions, calculate merkle)         │      ║
║  │ Step 5: Mine Block (Proof of Work)                                 │      ║
║  │ Step 6: Add to Chain (blockchain grows)                            │      ║
║  └────────────────────────────────────────────────────────────────────┘      ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import time
import sys
from pathlib import Path

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.blockchain import Blockchain
from core.block import Block
from core.transaction import Transaction
from core.wallet import Wallet


class TP3TestScenario:
    """
    Test scenario demonstrating a complete blockchain transaction.
    
    This follows the TP3 requirements:
    1. Two nodes: Node A and Node B
    2. Node A has 12 tokens (coinbase)
    3. Node A sends 4 tokens to Node B
    4. Transaction is mined into a block
    """
    
    def __init__(self):
        """Initialize the test scenario."""
        print("\n" + "=" * 60)
        print("   TP3 - TEST SCENARIO: TWO NODE BLOCKCHAIN")
        print("=" * 60 + "\n")
        
        # Create blockchain
        self.blockchain = Blockchain()
        
        # Create wallets
        self.wallet_a = Wallet("Node A", initial_balance=12.0)
        self.wallet_b = Wallet("Node B", initial_balance=0.0)
        
        # Transaction and block holders
        self.tx1 = None
        self.new_block = None
        
        print("✓ Blockchain initialized")
        print("✓ Node A wallet: 12 tokens (coinbase)")
        print("✓ Node B wallet: 0 tokens")
        time.sleep(1)
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STEP 1: CREATE TRANSACTION
    # ═══════════════════════════════════════════════════════════════════════
    
    def step_1_create_transaction(self):
        """
        Step 1: Create a transaction.
        
        Node A wants to transfer 4 tokens to Node B.
        """
        print("\n" + "=" * 60)
        print("STEP 1: CREATE TRANSACTION")
        print("=" * 60)
        
        amount = 4.0
        print(f"\n→ Node A wants to send {amount} tokens to Node B")
        print(f"→ Node A current balance: {self.wallet_a.get_balance()} tokens")
        
        # Create the transaction
        self.tx1 = Transaction(
            sender_public_key="PUBKEY_NodeA",
            receiver_public_key="PUBKEY_NodeB",
            amount=amount
        )
        
        print(f"\n✓ Transaction created!")
        print(self.tx1.to_detailed_string())
        
        time.sleep(2)
        return self.tx1
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STEP 2: SEND TRANSACTION
    # ═══════════════════════════════════════════════════════════════════════
    
    def step_2_send_transaction(self, tx):
        """
        Step 2: Send the transaction.
        
        Validate and process the transaction, updating wallet balances.
        """
        print("\n" + "=" * 60)
        print("STEP 2: SEND TRANSACTION")
        print("=" * 60)
        
        amount = tx.get_amount()
        fee = 0.001
        
        # Validate transaction
        if not tx.is_valid():
            print("\n✗ Transaction is invalid!")
            return False
        print("\n✓ Transaction is valid")
        
        # Check sender balance
        if self.wallet_a.get_balance() < (amount + fee):
            print(f"\n✗ Insufficient balance!")
            return False
        print("✓ Sender has sufficient balance")
        
        # Process transaction
        print(f"\n→ Processing transaction...")
        print(f"→ Amount: {amount} tokens")
        print(f"→ Fee: {fee} tokens")
        
        # Update wallets
        self.wallet_a.send_tokens(amount + fee)
        self.wallet_b.receive_tokens(amount)
        
        print("\n✓ Transaction sent successfully!")
        
        # Display balances
        print("\n--- WALLET BALANCES ---")
        self.wallet_a.display_balance()
        self.wallet_b.display_balance()
        
        time.sleep(2)
        return True
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STEP 3: CREATE BLOCK
    # ═══════════════════════════════════════════════════════════════════════
    
    def step_3_create_block(self, tx):
        """
        Step 3: Create a block.
        
        Node B wins consensus and creates a new block.
        """
        print("\n" + "=" * 60)
        print("STEP 3: CREATE BLOCK")
        print("=" * 60)
        
        print("\n→ Consensus: Node B selected as block creator")
        
        # Get previous block hash
        prev_hash = self.blockchain.get_last_block_hash()
        block_index = len(self.blockchain.get_chain())
        
        # Create new block
        self.new_block = Block(block_index, prev_hash)
        
        print(f"\n✓ New block created!")
        print(f"  Index: {block_index}")
        print(f"  Previous Hash: {prev_hash[:20]}...")
        
        time.sleep(2)
        return self.new_block
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STEP 4: PREPARE BLOCK
    # ═══════════════════════════════════════════════════════════════════════
    
    def step_4_prepare_block(self, block, tx):
        """
        Step 4: Prepare the block.
        
        Add transactions to the block and calculate the Merkle root.
        """
        print("\n" + "=" * 60)
        print("STEP 4: PREPARE BLOCK")
        print("=" * 60)
        
        print("\n→ Adding transaction to block...")
        block.add_transaction(tx)
        
        print(f"\n✓ Transaction added!")
        print(f"  Transactions in block: {len(block.transactions)}")
        print(f"  Merkle Root: {block.merkle_root[:30]}...")
        
        time.sleep(2)
        return block
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STEP 5: MINE BLOCK
    # ═══════════════════════════════════════════════════════════════════════
    
    def step_5_mine_block(self, block):
        """
        Step 5: Mine the block.
        
        Perform Proof of Work to find a valid nonce.
        """
        print("\n" + "=" * 60)
        print("STEP 5: MINE BLOCK (Proof of Work)")
        print("=" * 60)
        
        print("\n→ Starting mining...")
        print("→ Target: Hash must start with '0000'")
        print("→ This may take a moment...\n")
        
        # Mine the block
        start_time = time.time()
        block.mine_block(difficulty=4)
        elapsed = time.time() - start_time
        
        print(f"\n✓ Block mined!")
        print(f"  Nonce: {block.nonce}")
        print(f"  Hash: {block.block_hash}")
        print(f"  Time: {elapsed:.2f} seconds")
        
        # Add to blockchain
        self.blockchain.add_block(block)
        print("\n✓ Block added to blockchain!")
        
        time.sleep(2)
        return block
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STEP 6: DISPLAY BLOCKCHAIN
    # ═══════════════════════════════════════════════════════════════════════
    
    def step_6_display_blockchain(self):
        """
        Step 6: Display the complete blockchain.
        """
        print("\n" + "=" * 60)
        print("STEP 6: DISPLAY BLOCKCHAIN")
        print("=" * 60)
        
        self.blockchain.display_history()
        
        # Validate
        is_valid = self.blockchain.is_valid_chain()
        print(f"Blockchain Validation: {'✓ VALID' if is_valid else '✗ INVALID'}")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          RUN COMPLETE TEST
    # ═══════════════════════════════════════════════════════════════════════
    
    def run_complete_test(self):
        """Run the complete TP3 test scenario."""
        try:
            # Step 1
            tx1 = self.step_1_create_transaction()
            
            # Step 2
            if not self.step_2_send_transaction(tx1):
                print("\n✗ Test failed at step 2")
                return False
            
            # Step 3
            block = self.step_3_create_block(tx1)
            
            # Step 4
            block = self.step_4_prepare_block(block, tx1)
            
            # Step 5
            self.step_5_mine_block(block)
            
            # Step 6
            self.step_6_display_blockchain()
            
            print("\n" + "=" * 60)
            print("🎉 TP3 TEST SCENARIO COMPLETED SUCCESSFULLY! 🎉")
            print("=" * 60 + "\n")
            return True
            
        except Exception as e:
            print(f"\n✗ Error during test: {e}")
            import traceback
            traceback.print_exc()
            return False


# ═══════════════════════════════════════════════════════════════════════════════
#                              MAIN
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    test = TP3TestScenario()
    test.run_complete_test()
