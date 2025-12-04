"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                        BLOCKCHAIN PROJECT - MAIN                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  This is the main entry point for the blockchain educational project.        ║
║                                                                              ║
║  Run different demos:                                                        ║
║  - python main.py              → Interactive menu                            ║
║  - python main.py step1        → Transaction demo                            ║
║  - python main.py step2        → Block demo                                  ║
║  - python main.py step3        → Blockchain demo                             ║
║  - python main.py step4        → Wallet demo                                 ║
║  - python main.py step5        → Mining demo                                 ║
║  - python main.py tp3          → TP3 test scenario                           ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))


def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 60)
    print("     ⛓️  BLOCKCHAIN EDUCATIONAL PROJECT  ⛓️")
    print("=" * 60)
    print("""
    Choose a demo to run:
    
    CORE COMPONENTS:
    ─────────────────────────────────────────────────────
    1. Transaction Demo    - Learn how transactions work
    2. Block Demo          - Learn block structure
    3. Blockchain Demo     - Learn how blocks chain together
    4. Wallet Demo         - Learn wallet management
    
    MINING:
    ─────────────────────────────────────────────────────
    5. Mining Demo         - Learn Proof of Work
    
    COMPLETE SCENARIOS:
    ─────────────────────────────────────────────────────
    6. TP3 Test (Console)  - Complete transaction flow
    7. GUI Application     - Graphical interface
    
    0. Exit
    """)
    print("=" * 60)


def run_transaction_demo():
    """Run the transaction demo."""
    print("\n" + "=" * 60)
    print("TRANSACTION DEMO")
    print("=" * 60)
    
    from core.transaction import Transaction
    
    # Create a transaction
    print("\n1. Creating transaction: Node A sends 4 tokens to Node B")
    tx = Transaction("PUBKEY_NodeA", "PUBKEY_NodeB", 4.0)
    
    print(tx.to_detailed_string())
    print(f"\nSimple display: {tx}")
    print(f"Is valid: {tx.is_valid()}")


def run_block_demo():
    """Run the block demo."""
    print("\n" + "=" * 60)
    print("BLOCK DEMO")
    print("=" * 60)
    
    from core.block import Block
    from core.transaction import Transaction
    
    # Create genesis block
    print("\n1. Creating Genesis Block...")
    genesis = Block(0, "0")
    print(genesis.to_detailed_string())
    
    # Create block 1
    print("\n2. Creating Block 1 linked to genesis...")
    block1 = Block(1, genesis.block_hash)
    
    # Add transaction
    print("\n3. Adding transaction...")
    tx = Transaction("PUBKEY_NodeA", "PUBKEY_NodeB", 4.0)
    block1.add_transaction(tx)
    
    print(block1.to_detailed_string())
    
    # Show the chain link
    print("\n4. Chain link:")
    print(f"   Genesis hash: {genesis.block_hash[:30]}...")
    print(f"   Block 1 prev: {block1.previous_hash[:30]}...")
    print(f"   Match: {genesis.block_hash == block1.previous_hash}")


def run_blockchain_demo():
    """Run the blockchain demo."""
    print("\n" + "=" * 60)
    print("BLOCKCHAIN DEMO")
    print("=" * 60)
    
    from core.blockchain import Blockchain
    from core.transaction import Transaction
    
    # Create blockchain
    print("\n1. Creating new blockchain...")
    bc = Blockchain()
    
    # Add transactions
    print("\n2. Adding transactions...")
    tx1 = Transaction("PUBKEY_Alice", "PUBKEY_Bob", 5.0)
    tx2 = Transaction("PUBKEY_Bob", "PUBKEY_Charlie", 2.0)
    bc.add_pending_transaction(tx1)
    bc.add_pending_transaction(tx2)
    
    # Mine
    print("\n3. Mining block...")
    bc.mine_block("Miner1")
    
    # Display
    bc.display_history()


def run_wallet_demo():
    """Run the wallet demo."""
    print("\n" + "=" * 60)
    print("WALLET DEMO")
    print("=" * 60)
    
    from core.wallet import Wallet
    
    # Create wallets
    print("\n1. Creating wallets...")
    wallet_a = Wallet("Node A")
    wallet_b = Wallet("Node B")
    
    # Add coinbase
    print("\n2. Node A receives coinbase...")
    wallet_a.add_coinbase(12.0)
    
    # Transfer
    print("\n3. Node A sends 4 tokens to Node B...")
    if wallet_a.send_tokens(4.001):
        wallet_b.receive_tokens(4.0)
        print("   ✓ Transfer successful!")
    
    # Display
    print("\n4. Final balances:")
    wallet_a.display_balance()
    wallet_b.display_balance()


def run_mining_demo():
    """Run the mining demo."""
    print("\n" + "=" * 60)
    print("MINING DEMO")
    print("=" * 60)
    
    from core.block import Block
    from core.transaction import Transaction
    import time
    
    # Create block
    print("\n1. Creating block...")
    block = Block(1, "0000abcdef")
    tx = Transaction("PUBKEY_A", "PUBKEY_B", 5.0)
    block.add_transaction(tx)
    
    print(f"   Initial hash: {block.block_hash[:30]}...")
    
    # Mine with different difficulties
    for diff in [2, 3, 4]:
        block = Block(1, "0000abcdef")
        block.add_transaction(tx)
        
        print(f"\n2. Mining with difficulty {diff}...")
        start = time.time()
        block.mine_block(diff)
        elapsed = time.time() - start
        
        print(f"   ✓ Found nonce: {block.nonce}")
        print(f"   ✓ Hash: {block.block_hash[:40]}...")
        print(f"   ✓ Time: {elapsed:.3f}s")


def run_tp3_demo():
    """Run the TP3 test scenario."""
    from demo.tp3_test import TP3TestScenario
    test = TP3TestScenario()
    test.run_complete_test()


def run_gui():
    """Run the GUI application."""
    print("\nStarting GUI application...")
    
    # Try to import and run the config GUI from gui module
    try:
        from gui.config_gui import ConfigGUI
        gui = ConfigGUI()
        gui.run()
    except ImportError as e:
        print(f"Could not import GUI: {e}")
        print("Make sure tkinter is installed.")
    except Exception as e:
        print(f"Error starting GUI: {e}")


def main():
    """Main entry point."""
    # Check for command line arguments
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        
        if arg == "step1" or arg == "transaction":
            run_transaction_demo()
        elif arg == "step2" or arg == "block":
            run_block_demo()
        elif arg == "step3" or arg == "blockchain":
            run_blockchain_demo()
        elif arg == "step4" or arg == "wallet":
            run_wallet_demo()
        elif arg == "step5" or arg == "mining":
            run_mining_demo()
        elif arg == "tp3":
            run_tp3_demo()
        elif arg == "gui":
            run_gui()
        else:
            print(f"Unknown argument: {arg}")
            print("Use: step1, step2, step3, step4, step5, tp3, or gui")
        return
    
    # Interactive menu
    while True:
        show_menu()
        
        try:
            choice = input("\nEnter your choice (0-7): ").strip()
            
            if choice == "0":
                print("\nGoodbye! 👋")
                break
            elif choice == "1":
                run_transaction_demo()
            elif choice == "2":
                run_block_demo()
            elif choice == "3":
                run_blockchain_demo()
            elif choice == "4":
                run_wallet_demo()
            elif choice == "5":
                run_mining_demo()
            elif choice == "6":
                run_tp3_demo()
            elif choice == "7":
                run_gui()
            else:
                print("\nInvalid choice. Please try again.")
            
            input("\nPress Enter to continue...")
            
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"\nError: {e}")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
