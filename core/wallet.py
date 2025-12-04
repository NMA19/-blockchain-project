"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                          STEP 4: WALLET                                       ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  A wallet manages a user's balance and transactions.                          ║
║                                                                              ║
║  In a real blockchain:                                                       ║
║  - Wallet stores private/public key pairs                                    ║
║  - Balance is calculated from UTXOs (Unspent Transaction Outputs)            ║
║  - Wallet signs transactions with the private key                            ║
║                                                                              ║
║  In this simplified version:                                                 ║
║  - Wallet stores a simple balance                                            ║
║  - Tracks sent/received transactions                                         ║
║                                                                              ║
║  Wallet Operations:                                                          ║
║  ┌────────────────────────────────────────────────────────────────────┐      ║
║  │                                                                    │      ║
║  │  ┌─────────────┐      SEND        ┌─────────────┐                  │      ║
║  │  │  Wallet A   │ ───────────────► │  Wallet B   │                  │      ║
║  │  │  Balance:12 │      4 tokens    │  Balance:0  │                  │      ║
║  │  └─────────────┘                  └─────────────┘                  │      ║
║  │                                                                    │      ║
║  │  After transaction:                                                │      ║
║  │  Wallet A: 12 - 4 - 0.001(fee) = 7.999                             │      ║
║  │  Wallet B: 0 + 4 = 4                                               │      ║
║  │                                                                    │      ║
║  └────────────────────────────────────────────────────────────────────┘      ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""


class Wallet:
    """
    Simple wallet to manage node balances.
    
    In a real implementation, wallets would:
    - Generate and store cryptographic key pairs
    - Sign transactions with private key
    - Calculate balance from blockchain UTXOs
    
    This simplified version tracks balance directly.
    """
    
    def __init__(self, owner: str, initial_balance: float = 0.0):
        """
        Create a new wallet.
        
        Args:
            owner: Name/identifier of the wallet owner
            initial_balance: Starting balance (e.g., from coinbase)
        """
        self.owner = owner                    # Wallet owner name
        self.balance = initial_balance        # Current balance
        self.transactions = []                # Transaction history
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          BALANCE OPERATIONS
    # ═══════════════════════════════════════════════════════════════════════
    
    def add_coinbase(self, amount: float):
        """
        Add coinbase (initial tokens from mining or system).
        
        Coinbase is special:
        - In Bitcoin, miners receive coinbase as reward
        - It's "new" money that didn't exist before
        """
        self.balance += amount
        self.transactions.append(f"COINBASE: +{amount}")
        print(f"💰 {self.owner} received {amount} tokens as coinbase.")
        print(f"   New balance: {self.balance}")
    
    def send_tokens(self, amount: float) -> bool:
        """
        Send tokens (decrease balance).
        
        Returns:
            True if successful, False if insufficient balance
        """
        if self.balance >= amount:
            self.balance -= amount
            self.transactions.append(f"SENT: -{amount}")
            return True
        else:
            print(f"❌ Insufficient balance! Have: {self.balance}, Need: {amount}")
            return False
    
    def receive_tokens(self, amount: float):
        """
        Receive tokens (increase balance).
        """
        self.balance += amount
        self.transactions.append(f"RECEIVED: +{amount}")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          GETTERS
    # ═══════════════════════════════════════════════════════════════════════
    
    def get_balance(self) -> float:
        """Get current balance."""
        return self.balance
    
    def get_owner(self) -> str:
        """Get wallet owner."""
        return self.owner
    
    def get_transaction_history(self) -> list:
        """Get transaction history."""
        return self.transactions
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          DISPLAY
    # ═══════════════════════════════════════════════════════════════════════
    
    def display_balance(self):
        """Display wallet information."""
        print(f"\n{'═' * 50}")
        print(f"💼 Wallet: {self.owner}")
        print(f"{'─' * 50}")
        print(f"   Balance: {self.balance:.3f} tokens")
        print(f"   Transactions: {len(self.transactions)}")
        print(f"{'═' * 50}\n")
    
    def display_history(self):
        """Display full transaction history."""
        print(f"\n{'═' * 50}")
        print(f"💼 Wallet: {self.owner} - Transaction History")
        print(f"{'─' * 50}")
        for i, tx in enumerate(self.transactions, 1):
            print(f"   {i}. {tx}")
        print(f"{'─' * 50}")
        print(f"   Current Balance: {self.balance:.3f} tokens")
        print(f"{'═' * 50}\n")
    
    def __str__(self):
        return f"Wallet[{self.owner}]: {self.balance:.3f} tokens"


# ═══════════════════════════════════════════════════════════════════════════════
#                              EXAMPLE USAGE
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("STEP 4: USING WALLETS")
    print("=" * 60)
    
    # Create wallets
    print("\n1. Creating wallets...")
    wallet_a = Wallet("Node A", initial_balance=0.0)
    wallet_b = Wallet("Node B", initial_balance=0.0)
    
    print(f"   {wallet_a}")
    print(f"   {wallet_b}")
    
    # Add coinbase to Node A (simulating mining reward)
    print("\n2. Node A receives coinbase (mining reward)...")
    wallet_a.add_coinbase(12.0)
    
    # Transfer tokens
    print("\n3. Node A sends 4 tokens to Node B...")
    amount = 4.0
    fee = 0.001
    
    if wallet_a.send_tokens(amount + fee):
        wallet_b.receive_tokens(amount)
        print(f"   ✓ Transfer successful!")
    
    # Display balances
    print("\n4. Final balances:")
    wallet_a.display_balance()
    wallet_b.display_balance()
    
    # Show history
    print("\n5. Transaction history:")
    wallet_a.display_history()
    wallet_b.display_history()
