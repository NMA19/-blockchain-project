"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                        STEP 6: NETWORK & NODES                                ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  In a real blockchain network, multiple nodes communicate with each other    ║
║  to share transactions and blocks, and reach consensus.                      ║
║                                                                              ║
║  Network Topology:                                                           ║
║  ┌─────────────────────────────────────────────────────────────────────┐     ║
║  │                                                                     │     ║
║  │     ┌────────┐         ┌────────┐         ┌────────┐               │     ║
║  │     │ Node A │◄───────►│ Node B │◄───────►│ Node C │               │     ║
║  │     └────────┘         └────────┘         └────────┘               │     ║
║  │         ▲                   ▲                   ▲                   │     ║
║  │         │                   │                   │                   │     ║
║  │         └───────────────────┴───────────────────┘                   │     ║
║  │                                                                     │     ║
║  │  Each node has:                                                     │     ║
║  │  - Its own copy of the blockchain                                   │     ║
║  │  - Pending transactions pool                                        │     ║
║  │  - Mining capability                                                │     ║
║  │  - Communication with other nodes                                   │     ║
║  │                                                                     │     ║
║  └─────────────────────────────────────────────────────────────────────┘     ║
║                                                                              ║
║  Node Operations:                                                            ║
║  1. Create transactions and broadcast to network                             ║
║  2. Receive transactions from other nodes                                    ║
║  3. Mine blocks (compete with other miners)                                  ║
║  4. Receive and validate new blocks from network                             ║
║  5. Reach consensus (longest valid chain wins)                               ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import random
import time
from threading import Thread
from typing import List, Optional

# Add parent to path for imports
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from core.blockchain import Blockchain
from core.block import Block
from core.transaction import Transaction


class NodeAgent:
    """
    Blockchain node agent that simulates a network participant.
    
    Each node:
    - Maintains its own copy of the blockchain
    - Creates and broadcasts transactions
    - Mines blocks
    - Communicates with other nodes
    """
    
    def __init__(self, node_name: str):
        """
        Initialize a blockchain node.
        
        Args:
            node_name: Unique identifier for this node (e.g., "Node A")
        """
        self.node_name = node_name
        self.blockchain = Blockchain()
        self.other_agents: List[str] = []     # Names of other nodes
        self.is_running = False
        
        print(f"🖥️  Node '{node_name}' initialized")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          NETWORK SETUP
    # ═══════════════════════════════════════════════════════════════════════
    
    def connect_to_network(self, other_nodes: List[str]):
        """
        Connect this node to other nodes in the network.
        
        Args:
            other_nodes: List of other node names
        """
        self.other_agents = [n for n in other_nodes if n != self.node_name]
        print(f"📡 {self.node_name} connected to network: {self.other_agents}")
    
    def setup(self):
        """
        Start the node's behaviors (mining and transactions).
        """
        self.is_running = True
        self._start_mining_behavior()
        self._start_transaction_behavior()
        print(f"✓ {self.node_name} is now active")
    
    def stop(self):
        """Stop the node's behaviors."""
        self.is_running = False
        print(f"⏹️  {self.node_name} stopped")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          TRANSACTIONS
    # ═══════════════════════════════════════════════════════════════════════
    
    def create_transaction(self, receiver: str = None, amount: float = None) -> Transaction:
        """
        Create a new transaction.
        
        Args:
            receiver: Recipient node (random if not specified)
            amount: Amount to send (random if not specified)
            
        Returns:
            The created transaction
        """
        # Choose random receiver if not specified
        if receiver is None and self.other_agents:
            receiver = random.choice(self.other_agents)
        elif receiver is None:
            receiver = "Unknown"
        
        # Choose random amount if not specified
        if amount is None:
            amount = round(10 + random.random() * 40, 2)
        
        # Create transaction
        tx = Transaction(f"PUBKEY_{self.node_name}", f"PUBKEY_{receiver}", amount)
        
        # Add to pending pool
        self.blockchain.add_pending_transaction(tx)
        
        print(f"💸 {self.node_name} → {receiver}: {amount:.2f} tokens")
        return tx
    
    def _start_transaction_behavior(self):
        """Start automatic transaction creation."""
        def transaction_loop():
            while self.is_running:
                time.sleep(random.uniform(3, 7))  # Random interval
                if self.is_running and self.other_agents:
                    self.create_transaction()
        
        Thread(target=transaction_loop, daemon=True).start()
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          MINING
    # ═══════════════════════════════════════════════════════════════════════
    
    def mine_block(self) -> Optional[Block]:
        """
        Mine a new block with pending transactions.
        
        Returns:
            The mined block, or None if no transactions
        """
        pending = self.blockchain.get_pending_transactions()
        if not pending:
            return None
        
        # Create new block
        block = Block(
            index=len(self.blockchain.get_chain()),
            previous_hash=self._get_latest_hash()
        )
        
        # Add pending transactions
        for tx in pending:
            block.add_transaction(tx)
        
        # Mine the block (find valid nonce)
        print(f"⛏️  {self.node_name} is mining block {block.index}...")
        block.mine_block(difficulty=4)
        
        # Add to blockchain
        self.blockchain.add_block(block)
        
        # Clear pending transactions
        self.blockchain.pending_transactions.clear()
        
        print(f"✓ {self.node_name} mined block: {block.get_display()}")
        return block
    
    def _start_mining_behavior(self):
        """Start automatic mining."""
        def mining_loop():
            while self.is_running:
                time.sleep(random.uniform(8, 15))  # Random interval
                if self.is_running:
                    self.mine_block()
        
        Thread(target=mining_loop, daemon=True).start()
    
    def _get_latest_hash(self) -> str:
        """Get the hash of the latest block."""
        chain = self.blockchain.get_chain()
        return "0" if not chain else chain[-1].block_hash
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STATUS & DISPLAY
    # ═══════════════════════════════════════════════════════════════════════
    
    def get_status(self) -> dict:
        """Get current node status."""
        return {
            'name': self.node_name,
            'blocks': len(self.blockchain.get_chain()),
            'pending_tx': len(self.blockchain.get_pending_transactions()),
            'running': self.is_running,
            'peers': len(self.other_agents)
        }
    
    def display_status(self):
        """Display node status."""
        status = self.get_status()
        print(f"\n{'═' * 40}")
        print(f"🖥️  Node: {status['name']}")
        print(f"{'─' * 40}")
        print(f"  Blocks: {status['blocks']}")
        print(f"  Pending Tx: {status['pending_tx']}")
        print(f"  Peers: {status['peers']}")
        print(f"  Running: {'Yes' if status['running'] else 'No'}")
        print(f"{'═' * 40}\n")
    
    def display_blockchain(self):
        """Display this node's blockchain."""
        print(f"\n{'═' * 50}")
        print(f"📜 Blockchain from {self.node_name}'s perspective")
        print(f"{'═' * 50}")
        self.blockchain.display_history()


# ═══════════════════════════════════════════════════════════════════════════════
#                          NETWORK SIMULATION
# ═══════════════════════════════════════════════════════════════════════════════

class Network:
    """
    Simulates a blockchain network with multiple nodes.
    """
    
    def __init__(self, node_names: List[str]):
        """
        Create a network with the specified nodes.
        
        Args:
            node_names: List of node names
        """
        self.nodes: List[NodeAgent] = []
        
        # Create nodes
        for name in node_names:
            node = NodeAgent(name)
            self.nodes.append(node)
        
        # Connect all nodes to each other
        all_names = [n.node_name for n in self.nodes]
        for node in self.nodes:
            node.connect_to_network(all_names)
        
        print(f"\n✓ Network created with {len(self.nodes)} nodes")
    
    def start(self):
        """Start all nodes."""
        print("\n🚀 Starting network...")
        for node in self.nodes:
            node.setup()
    
    def stop(self):
        """Stop all nodes."""
        print("\n⏹️  Stopping network...")
        for node in self.nodes:
            node.stop()
    
    def display_status(self):
        """Display status of all nodes."""
        print("\n" + "=" * 60)
        print("NETWORK STATUS")
        print("=" * 60)
        for node in self.nodes:
            node.display_status()


# ═══════════════════════════════════════════════════════════════════════════════
#                              EXAMPLE USAGE
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("=" * 60)
    print("STEP 6: NETWORK SIMULATION")
    print("=" * 60)
    
    # Create a simple network with 3 nodes
    print("\n1. Creating network...")
    network = Network(["Node A", "Node B", "Node C"])
    
    # Start the network
    print("\n2. Starting network...")
    network.start()
    
    # Let it run for a while
    print("\n3. Network running for 30 seconds...")
    print("   (Nodes will create transactions and mine blocks)")
    
    try:
        time.sleep(30)
    except KeyboardInterrupt:
        print("\n   Interrupted!")
    
    # Stop and show status
    network.stop()
    network.display_status()
    
    # Show blockchain from Node A's perspective
    network.nodes[0].display_blockchain()
