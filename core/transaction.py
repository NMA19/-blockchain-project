"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                     STEP 1: TRANSACTION STRUCTURE                             ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  A transaction represents a transfer of value between two parties.           ║
║                                                                              ║
║  Key Concepts:                                                               ║
║  - Sender: The person sending tokens                                         ║
║  - Receiver: The person receiving tokens                                     ║
║  - Amount: How much is being transferred                                     ║
║  - Inputs: Where the money comes from (previous transactions)                ║
║  - Outputs: Where the money goes (receiver + change)                         ║
║  - Signature: Proof that sender authorized this transaction                  ║
║                                                                              ║
║  UTXO Model (Unspent Transaction Output):                                    ║
║  ┌─────────────┐                                                             ║
║  │   INPUT     │  ←── Reference to previous transaction output               ║
║  │  100 tokens │                                                             ║
║  └──────┬──────┘                                                             ║
║         │                                                                    ║
║         ▼                                                                    ║
║  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                           ║
║  │  OUTPUT 1   │  │  OUTPUT 2   │  │  OUTPUT 3   │                           ║
║  │  4 tokens   │  │ 95.999 tkns │  │ 0.001 fee   │                           ║
║  │ (receiver)  │  │  (change)   │  │  (miner)    │                           ║
║  └─────────────┘  └─────────────┘  └─────────────┘                           ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import hashlib
from datetime import datetime
from typing import List


class Transaction:
    """
    Transaction with complete structure including inputs and outputs.
    
    A transaction transfers value from sender to receiver.
    It follows the UTXO (Unspent Transaction Output) model.
    """
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          INNER CLASSES
    # ═══════════════════════════════════════════════════════════════════════
    
    class Input:
        """
        Transaction Input - References a previous transaction output.
        
        In real Bitcoin:
        - previous_tx: Hash of the transaction containing the output we're spending
        - index: Which output from that transaction
        - script_sig: Signature proving we can spend this
        - value: Amount being spent
        """
        def __init__(self, previous_tx: str, index: int, script_sig: str, value: float):
            self.previous_tx = previous_tx   # Reference to previous transaction
            self.index = index               # Output index in previous tx
            self.script_sig = script_sig     # Signature (proof of ownership)
            self.value = value               # Amount in this input
        
        def __str__(self):
            prev_tx_display = self.previous_tx[:10] + "..." if len(self.previous_tx) > 10 else self.previous_tx
            script_display = self.script_sig[:10] + "..." if len(self.script_sig) > 10 else self.script_sig
            return f"Input[{prev_tx_display}:{self.index}] -> {self.value:.3f} -> Sig: {script_display}"
    
    class Output:
        """
        Transaction Output - Defines where tokens go.
        
        - value: Amount of tokens
        - script_pub_key: Public key of recipient (who can spend this)
        """
        def __init__(self, value: float, script_pub_key: str):
            self.value = value                 # Amount being sent
            self.script_pub_key = script_pub_key  # Recipient's public key
        
        def __str__(self):
            key_display = self.script_pub_key[:10] + "..." if len(self.script_pub_key) > 10 else self.script_pub_key
            return f"Output: {self.value:.3f} -> {key_display}"
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          CONSTRUCTOR
    # ═══════════════════════════════════════════════════════════════════════
    
    def __init__(self, sender_public_key: str, receiver_public_key: str, amount: float):
        """
        Create a new transaction.
        
        Args:
            sender_public_key: Public key of the sender
            receiver_public_key: Public key of the receiver  
            amount: Amount to transfer
        """
        # === HEADER ===
        self.version = "1.0"
        self.sender = sender_public_key
        self.sender_public_key = sender_public_key
        self.sender_hash = self._calculate_hash(sender_public_key)
        self.timestamp = int(datetime.now().timestamp() * 1000)
        self.receiver = receiver_public_key
        self.amount = amount
        self.fee = 0.001
        
        # === INPUTS (where the money comes from) ===
        self.inputs = []
        input_amount = 100.0  # Simplified: assume sender has 100 tokens
        self.inputs.append(
            self.Input(f"TX_INIT_{sender_public_key}", 0, sender_public_key, input_amount)
        )
        
        # === OUTPUTS (where the money goes) ===
        self.outputs = []
        change = input_amount - amount - self.fee
        
        # Output 1: To receiver
        self.outputs.append(self.Output(amount, receiver_public_key))
        # Output 2: Change back to sender
        self.outputs.append(self.Output(change, sender_public_key))
        # Output 3: Mining fee
        self.outputs.append(self.Output(self.fee, "MINER_FEES"))
        
        # === TRANSACTION ID & SIGNATURE ===
        self.transaction_id = self._calculate_transaction_id()
        self.tx_hash = self.transaction_id
        self.signature = self._generate_signature()
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          CRYPTOGRAPHIC METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def _calculate_hash(self, data: str) -> str:
        """
        Calculate SHA-256 hash of data.
        
        SHA-256 produces a 64-character hexadecimal string (256 bits).
        This is used to create unique identifiers and signatures.
        """
        try:
            hash_object = hashlib.sha256(data.encode('utf-8'))
            return hash_object.hexdigest()
        except Exception as e:
            return "hash_error"
    
    def _calculate_transaction_id(self) -> str:
        """
        Calculate unique transaction ID.
        
        The ID is derived from:
        - Version
        - Sender's public key
        - Sender's hash
        - Timestamp
        - All inputs
        """
        data = f"{self.version}{self.sender_public_key}{self.sender_hash}{self.timestamp}"
        for input_obj in self.inputs:
            data += f"{input_obj.previous_tx}{input_obj.index}"
        return f"TX_{self._calculate_hash(data)[:16]}"
    
    def _generate_signature(self) -> str:
        """
        Generate transaction signature.
        
        In real blockchain: This would use the sender's private key
        to create a digital signature that proves ownership.
        """
        data_to_sign = f"{self.sender_hash}{self.timestamp}"
        return f"SIG_{self._calculate_hash(data_to_sign)[:16]}"
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          VALIDATION
    # ═══════════════════════════════════════════════════════════════════════
    
    def is_valid(self) -> bool:
        """
        Validate the transaction.
        
        A transaction is valid if:
        - Total inputs >= Total outputs (conservation of value)
        - Signature is valid (not checked in this simplified version)
        - Amount is positive
        """
        total_input = self.get_total_input()
        total_output = self.get_total_output()
        return total_input >= total_output and self.amount > 0
    
    def get_total_input(self) -> float:
        """Calculate total input value."""
        return sum(input_obj.value for input_obj in self.inputs)
    
    def get_total_output(self) -> float:
        """Calculate total output value."""
        return sum(output.value for output in self.outputs)
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          GETTERS
    # ═══════════════════════════════════════════════════════════════════════
    
    def get_receiver_public_key(self) -> str:
        """Get receiver's public key."""
        for output in self.outputs:
            if output.script_pub_key != "MINER_FEES" and output.script_pub_key != self.sender_public_key:
                return output.script_pub_key
        return "UNKNOWN"
    
    def get_amount(self) -> float:
        """Get transaction amount (to receiver)."""
        for output in self.outputs:
            if output.script_pub_key != "MINER_FEES" and output.script_pub_key != self.sender_public_key:
                return output.value
        return 0.0
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          DISPLAY METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def to_detailed_string(self) -> str:
        """Get detailed transaction display."""
        sb = []
        sb.append("╔════════════════════════════════════════╗")
        sb.append("║           TRANSACTION DETAILS          ║")
        sb.append("╠════════════════════════════════════════╣")
        sb.append(f"║ ID: {self.transaction_id}")
        sb.append(f"║ Version: {self.version}")
        sb.append(f"║ Sender: {self.sender_public_key}")
        sb.append(f"║ Sender Hash: {self.sender_hash[:20]}...")
        sb.append(f"║ Timestamp: {datetime.fromtimestamp(self.timestamp / 1000)}")
        sb.append(f"║ Signature: {self.signature}")
        sb.append(f"║ Valid: {'VALID' if self.is_valid() else 'INVALID'}")
        
        sb.append(f"║ Inputs: {len(self.inputs)}")
        for input_obj in self.inputs:
            sb.append(f"║   {input_obj}")
        
        sb.append(f"║ Outputs: {len(self.outputs)}")
        for output in self.outputs:
            sb.append(f"║   {output}")
        
        sb.append(f"║ Total Input: {self.get_total_input():.3f}")
        sb.append(f"║ Total Output: {self.get_total_output():.3f}")
        sb.append(f"║ Miner Fee: {self.fee}")
        sb.append("╚════════════════════════════════════════╝")
        
        return "\n".join(sb)
    
    def __str__(self):
        sender_display = self.sender_public_key.replace("PUBKEY_", "")
        receiver_display = self.get_receiver_public_key().replace("PUBKEY_", "")
        return f"{self.transaction_id} | {sender_display} -> {receiver_display} | {self.get_amount():.2f}"


# ═══════════════════════════════════════════════════════════════════════════════
#                              EXAMPLE USAGE
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("STEP 1: CREATING A TRANSACTION")
    print("=" * 60)
    
    # Create a transaction: Node A sends 4 tokens to Node B
    tx = Transaction("PUBKEY_NodeA", "PUBKEY_NodeB", 4.0)
    
    print(tx.to_detailed_string())
    print(f"\nTransaction valid: {tx.is_valid()}")
    print(f"Simple display: {tx}")
