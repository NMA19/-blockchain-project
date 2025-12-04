"""
═══════════════════════════════════════════════════════════════════════════════
                         TP3 TEST GUI
═══════════════════════════════════════════════════════════════════════════════

GUI for TP3 test scenario: Two-node blockchain test with visual interface.

SCENARIO:
---------
This demonstrates a complete blockchain transaction flow between two nodes:
- Node A starts with 12 tokens (from coinbase/mining)
- Node A sends 4 tokens to Node B
- Node B mines the block containing this transaction
- The blockchain is updated with the new block

STEPS:
------
┌─────────────────────────────────────────────────────────────────────────────┐
│ Step 1: Create Transaction                                                  │
│   → Node A creates Tx1 to send 4 tokens to Node B                          │
│                                                                             │
│ Step 2: Send Transaction                                                    │
│   → Validate and broadcast Tx1 to the network                              │
│   → Update wallet balances (A: 12→7.999, B: 0→4)                           │
│                                                                             │
│ Step 3: Create Block                                                        │
│   → Node B wins consensus (gets to create block)                           │
│   → New block created with Tx1                                             │
│                                                                             │
│ Step 4: Send Block                                                          │
│   → Calculate Merkle root of transactions                                   │
│   → Prepare block for mining                                               │
│                                                                             │
│ Step 5: Mine Block                                                          │
│   → Find valid nonce (Proof of Work)                                       │
│   → Block hash must start with "00" (difficulty=2)                         │
│                                                                             │
│ Step 6: Display Chain                                                       │
│   → Add block to blockchain                                                │
│   → Display complete chain with all details                                │
└─────────────────────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════════════
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
from datetime import datetime
from threading import Thread
import time

from core.blockchain import Blockchain
from core.block import Block
from core.transaction import Transaction
from core.wallet import Wallet


class TP3GUI:
    """GUI for TP3 test scenario - Node A & Node B"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("TP3 Test - Node A & Node B")
        self.root.geometry("1300x800")
        self.root.minsize(1100, 700)
        
        # Colors (Dark Theme)
        self.bg = "#0f172a"
        self.card = "#1e293b"
        self.terminal = "#0d1117"
        self.accent = "#00d9ff"
        self.success = "#10b981"
        self.danger = "#ef4444"
        self.warning = "#f59e0b"
        
        self.root.configure(bg=self.bg)
        
        # Initialize blockchain and wallets
        self.blockchain = Blockchain()
        self.wallet_a = Wallet("Node A", initial_balance=12.0)
        self.wallet_b = Wallet("Node B", initial_balance=0.0)
        self.tx1 = None
        self.new_block = None
        self.current_step = 0
        self.step_buttons = []
        self.chain_blocks = []
        
        self.build_gui()
    
    def build_gui(self):
        """Build the GUI"""
        # === TOP BAR ===
        top = tk.Frame(self.root, bg="#1e40af", height=50)
        top.pack(fill=tk.X)
        top.pack_propagate(False)
        
        tk.Label(top, text="⛓️ TP3 Test Scenario", font=("Arial", 14, "bold"),
                 bg="#1e40af", fg="white").pack(side=tk.LEFT, padx=15, pady=12)
        tk.Label(top, text="Node A → Node B | 4 tokens transfer", font=("Arial", 10),
                 bg="#1e40af", fg="#93c5fd").pack(side=tk.LEFT, padx=10)
        
        # === MAIN CONTAINER ===
        main = tk.Frame(self.root, bg=self.bg)
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Steps & Wallets
        left = tk.Frame(main, bg=self.card, width=200)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left.pack_propagate(False)
        
        # Steps
        tk.Label(left, text="🎯 Steps", font=("Arial", 11, "bold"),
                 bg=self.card, fg="white").pack(pady=10)
        
        steps = [
            ("1. Create Tx", self.step_1),
            ("2. Send Tx", self.step_2),
            ("3. Create Block", self.step_3),
            ("4. Send Block", self.step_4),
            ("5. Mine Block", self.step_5),
            ("6. Display Chain", self.step_6),
        ]
        
        for i, (text, cmd) in enumerate(steps):
            btn = tk.Button(left, text=text, font=("Arial", 9, "bold"),
                           bg="#374151", fg="white", relief=tk.FLAT,
                           cursor="hand2", command=cmd,
                           state=tk.NORMAL if i == 0 else tk.DISABLED)
            btn.pack(fill=tk.X, padx=8, pady=3)
            self.step_buttons.append(btn)
        
        tk.Button(left, text="▶ AUTO RUN", font=("Arial", 9, "bold"),
                  bg=self.success, fg="white", relief=tk.FLAT,
                  cursor="hand2", command=self.auto_run).pack(fill=tk.X, padx=8, pady=10)
        
        # Wallets
        tk.Label(left, text="💰 Wallets", font=("Arial", 11, "bold"),
                 bg=self.card, fg="white").pack(pady=(15, 5))
        
        wallet_frame = tk.Frame(left, bg=self.terminal)
        wallet_frame.pack(fill=tk.X, padx=8, pady=5)
        
        tk.Label(wallet_frame, text="Node A", font=("Arial", 9, "bold"),
                 bg=self.terminal, fg="#fbbf24").pack(anchor=tk.W, padx=8, pady=(5,0))
        self.wallet_a_label = tk.Label(wallet_frame, text=f"{self.wallet_a.get_balance():.3f} tokens",
                                        font=("Arial", 11, "bold"), bg=self.terminal, fg="#4ade80")
        self.wallet_a_label.pack(anchor=tk.W, padx=8)
        
        tk.Label(wallet_frame, text="Node B", font=("Arial", 9, "bold"),
                 bg=self.terminal, fg="#fbbf24").pack(anchor=tk.W, padx=8, pady=(10,0))
        self.wallet_b_label = tk.Label(wallet_frame, text=f"{self.wallet_b.get_balance():.3f} tokens",
                                        font=("Arial", 11, "bold"), bg=self.terminal, fg="#4ade80")
        self.wallet_b_label.pack(anchor=tk.W, padx=8, pady=(0,5))
        
        # Right panel - Displays
        right = tk.Frame(main, bg=self.bg)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Grid: 3 columns top, full width bottom
        right.grid_columnconfigure(0, weight=1)
        right.grid_columnconfigure(1, weight=1)
        right.grid_columnconfigure(2, weight=1)
        right.grid_rowconfigure(0, weight=3)
        right.grid_rowconfigure(1, weight=2)
        
        # Row 0: Log | Transaction | Block
        # Log
        log_frame = tk.Frame(right, bg=self.card)
        log_frame.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        tk.Label(log_frame, text="📋 Log", font=("Arial", 10, "bold"),
                 bg=self.card, fg="white").pack(anchor=tk.W, padx=8, pady=5)
        self.log = tk.Text(log_frame, font=("Consolas", 9), bg=self.terminal,
                           fg="#a5b4fc", relief=tk.FLAT, padx=6, pady=6, wrap=tk.WORD)
        self.log.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Transaction display
        tx_frame = tk.Frame(right, bg=self.card)
        tx_frame.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)
        tk.Label(tx_frame, text="💳 Transaction", font=("Arial", 10, "bold"),
                 bg=self.card, fg="white").pack(anchor=tk.W, padx=8, pady=5)
        self.tx_display = tk.Text(tx_frame, font=("Consolas", 9), bg=self.terminal,
                                   fg="#ec4899", relief=tk.FLAT, padx=6, pady=6, wrap=tk.WORD)
        self.tx_display.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Block display
        block_frame = tk.Frame(right, bg=self.card)
        block_frame.grid(row=0, column=2, sticky="nsew", padx=2, pady=2)
        tk.Label(block_frame, text="🔗 Block", font=("Arial", 10, "bold"),
                 bg=self.card, fg="white").pack(anchor=tk.W, padx=8, pady=5)
        self.block_display = tk.Text(block_frame, font=("Consolas", 9), bg=self.terminal,
                                      fg="#fbbf24", relief=tk.FLAT, padx=6, pady=6, wrap=tk.WORD)
        self.block_display.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Row 1: Visual blockchain + Text blockchain
        bottom = tk.Frame(right, bg=self.bg)
        bottom.grid(row=1, column=0, columnspan=3, sticky="nsew", pady=2)
        bottom.grid_columnconfigure(0, weight=2)
        bottom.grid_columnconfigure(1, weight=1)
        bottom.grid_rowconfigure(0, weight=1)
        
        # Visual chain
        visual_frame = tk.Frame(bottom, bg=self.card)
        visual_frame.grid(row=0, column=0, sticky="nsew", padx=(2, 2), pady=2)
        tk.Label(visual_frame, text="⛓️ Blockchain Visual", font=("Arial", 10, "bold"),
                 bg=self.card, fg="white").pack(anchor=tk.W, padx=8, pady=5)
        
        canvas_container = tk.Frame(visual_frame, bg=self.terminal)
        canvas_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        self.chain_canvas = tk.Canvas(canvas_container, bg=self.terminal, highlightthickness=0)
        self.chain_scrollbar = tk.Scrollbar(canvas_container, orient=tk.HORIZONTAL,
                                             command=self.chain_canvas.xview)
        self.chain_canvas.configure(xscrollcommand=self.chain_scrollbar.set)
        self.chain_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.chain_canvas.pack(fill=tk.BOTH, expand=True)
        
        # Chain Details
        text_chain_frame = tk.Frame(bottom, bg=self.card)
        text_chain_frame.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)
        tk.Label(text_chain_frame, text="📜 Chain Details", font=("Arial", 10, "bold"),
                 bg=self.card, fg="white").pack(anchor=tk.W, padx=8, pady=5)
        self.chain_text = tk.Text(text_chain_frame, font=("Consolas", 9), bg=self.terminal,
                                   fg="#10b981", relief=tk.FLAT, padx=6, pady=6, wrap=tk.WORD)
        self.chain_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Initialize
        self.draw_genesis_block()
        self.add_chain_text({
            'index': 0, 'miner': 'Genesis',
            'nonce': 0, 'hash': '0000...0000',
            'merkle': 'N/A', 'tx_count': 0
        })
        self.add_log("✓ Blockchain initialized")
        self.add_log("✓ Node A: 12.0 tokens")
        self.add_log("✓ Node B: 0.0 tokens")
        self.add_log("→ Ready for Step 1")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          DISPLAY METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def add_log(self, msg):
        """Add message to log"""
        self.log.config(state=tk.NORMAL)
        ts = datetime.now().strftime("%H:%M:%S")
        self.log.insert(tk.END, f"[{ts}] {msg}\n")
        self.log.see(tk.END)
        self.log.config(state=tk.DISABLED)
        self.root.update()
    
    def add_chain_text(self, block_data):
        """Add detailed block info to chain details"""
        self.chain_text.config(state=tk.NORMAL)
        self.chain_text.insert(tk.END, f"{'═'*25}\n")
        self.chain_text.insert(tk.END, f" BLOCK {block_data['index']}\n")
        self.chain_text.insert(tk.END, f"{'═'*25}\n")
        self.chain_text.insert(tk.END, f"Miner: {block_data['miner']}\n")
        self.chain_text.insert(tk.END, f"Nonce: {block_data['nonce']}\n")
        self.chain_text.insert(tk.END, f"Hash: {block_data['hash']}\n")
        self.chain_text.insert(tk.END, f"Merkle: {block_data['merkle']}\n")
        self.chain_text.insert(tk.END, f"Txs: {block_data['tx_count']}\n\n")
        self.chain_text.see(tk.END)
        self.chain_text.config(state=tk.DISABLED)
        self.root.update()
    
    def update_wallets(self):
        """Update wallet balance displays"""
        self.wallet_a_label.config(text=f"{self.wallet_a.get_balance():.3f} tokens")
        self.wallet_b_label.config(text=f"{self.wallet_b.get_balance():.3f} tokens")
    
    def enable_next_step(self):
        """Enable the next step button"""
        self.current_step += 1
        if self.current_step < len(self.step_buttons):
            for i, btn in enumerate(self.step_buttons):
                if i == self.current_step:
                    btn.config(state=tk.NORMAL, bg="#3b82f6")
                elif i < self.current_step:
                    btn.config(state=tk.DISABLED, bg=self.success)
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          VISUAL CHAIN METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def draw_genesis_block(self):
        """Draw the genesis block"""
        self.chain_canvas.delete("all")
        self.draw_block(20, 15, "Genesis", "0000", "#6366f1", 0)
        self.chain_blocks = []
    
    def draw_block(self, x, y, miner, hash_short, color, index):
        """Draw a single block"""
        w, h = 90, 55
        self.chain_canvas.create_rectangle(x, y, x+w, y+h, fill=color, outline="#4b5563", width=2)
        self.chain_canvas.create_text(x+w/2, y+12, text=f"Block {index}", font=("Arial", 8, "bold"), fill="white")
        self.chain_canvas.create_text(x+w/2, y+28, text=miner, font=("Arial", 7), fill="#e5e7eb")
        self.chain_canvas.create_text(x+w/2, y+42, text=f"#{hash_short}", font=("Arial", 7), fill="#9ca3af")
    
    def draw_arrow(self, x1, y):
        """Draw arrow connecting blocks"""
        self.chain_canvas.create_line(x1, y+27, x1+25, y+27, fill="#10b981", width=2, arrow=tk.LAST)
    
    def add_block_to_chain(self, block, miner):
        """Add block to visual chain"""
        x = 20 + 115 * (len(self.chain_blocks) + 1)
        y = 15
        self.draw_arrow(x - 25, y)
        hash_short = block.block_hash[:6] if block.block_hash else "..."
        colors = ["#ef4444", "#10b981", "#3b82f6", "#f59e0b"]
        color = colors[len(self.chain_blocks) % len(colors)]
        self.draw_block(x, y, miner, hash_short, color, block.index)
        self.chain_blocks.append(block)
        self.chain_canvas.configure(scrollregion=(0, 0, x + 150, 90))
        self.chain_canvas.xview_moveto(1.0)
        # Add to chain details
        self.add_chain_text({
            'index': block.index,
            'miner': miner,
            'nonce': block.nonce,
            'hash': block.block_hash[:18] + '...',
            'merkle': block.merkle_root[:18] + '...',
            'tx_count': len(block.transactions)
        })
        self.root.update()
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STEP METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def step_1(self):
        """Step 1: Create Transaction (Node A → Node B, 4 tokens)"""
        self.add_log(f"\n{'='*30}")
        self.add_log("STEP 1: CREATE TRANSACTION")
        self.add_log(f"{'='*30}")
        self.add_log("→ Node A sending 4 tokens to Node B")
        
        self.tx1 = Transaction("PUBKEY_NodeA", "PUBKEY_NodeB", 4.0)
        self.add_log("✓ Transaction Tx1 created!")
        
        self.tx_display.config(state=tk.NORMAL)
        self.tx_display.delete(1.0, tk.END)
        self.tx_display.insert(tk.END, self.tx1.to_detailed_string())
        self.tx_display.config(state=tk.DISABLED)
        
        self.step_buttons[0].config(bg=self.success, state=tk.DISABLED)
        self.enable_next_step()
    
    def step_2(self):
        """Step 2: Send Transaction (validate and update balances)"""
        self.add_log(f"\n{'='*30}")
        self.add_log("STEP 2: SEND TRANSACTION")
        self.add_log(f"{'='*30}")
        
        if self.tx1.is_valid():
            self.add_log("✓ Transaction valid!")
            self.wallet_a.send_tokens(4.001)
            self.wallet_b.receive_tokens(4.0)
            self.update_wallets()
            self.add_log(f"✓ Node A: {self.wallet_a.get_balance():.3f}")
            self.add_log(f"✓ Node B: {self.wallet_b.get_balance():.3f}")
        
        self.step_buttons[1].config(bg=self.success, state=tk.DISABLED)
        self.enable_next_step()
    
    def step_3(self):
        """Step 3: Create Block (Node B wins consensus)"""
        self.add_log(f"\n{'='*30}")
        self.add_log("STEP 3: CREATE BLOCK")
        self.add_log(f"{'='*30}")
        self.add_log("→ Node B wins consensus")
        
        prev_hash = self.blockchain.get_last_block_hash()
        self.new_block = Block(len(self.blockchain.get_chain()), prev_hash)
        self.new_block.add_transaction(self.tx1)
        
        self.add_log(f"✓ Block created by Node B")
        self.add_log(f"✓ Transaction added")
        
        self.block_display.config(state=tk.NORMAL)
        self.block_display.delete(1.0, tk.END)
        self.block_display.insert(tk.END, f"Index: {self.new_block.index}\n")
        self.block_display.insert(tk.END, f"Prev: {prev_hash[:25]}...\n")
        self.block_display.insert(tk.END, f"Merkle: {self.new_block.merkle_root[:25]}...\n")
        self.block_display.insert(tk.END, f"Transactions: 1\n")
        self.block_display.config(state=tk.DISABLED)
        
        self.step_buttons[2].config(bg=self.success, state=tk.DISABLED)
        self.enable_next_step()
    
    def step_4(self):
        """Step 4: Send Block (prepare and broadcast)"""
        self.add_log(f"\n{'='*30}")
        self.add_log("STEP 4: SEND BLOCK")
        self.add_log(f"{'='*30}")
        self.add_log("→ Preparing block...")
        
        self.new_block.merkle_root = self.new_block.calculate_merkle_root()
        self.new_block.block_hash = self.new_block.calculate_hash()
        
        self.add_log(f"✓ Merkle: {self.new_block.merkle_root[:25]}...")
        self.add_log(f"✓ Hash: {self.new_block.block_hash[:25]}...")
        self.add_log("✓ Block ready to broadcast!")
        
        self.step_buttons[3].config(bg=self.success, state=tk.DISABLED)
        self.enable_next_step()
    
    def step_5(self):
        """Step 5: Mine Block (find valid nonce)"""
        self.add_log(f"\n{'='*30}")
        self.add_log("STEP 5: MINE BLOCK")
        self.add_log(f"{'='*30}")
        self.add_log("→ Mining (difficulty=2)...")
        
        # Disable button during mining
        self.step_buttons[4].config(state=tk.DISABLED, bg="#f59e0b", text="5. Mining...")
        
        def mine():
            try:
                start = time.time()
                self.new_block.mine_block(2)
                elapsed = time.time() - start
                # Schedule GUI updates on main thread
                self.root.after(10, lambda: self._finish_mining(elapsed))
            except Exception as e:
                self.root.after(10, lambda: self.add_log(f"❌ Mining error: {e}"))
        
        Thread(target=mine, daemon=True).start()
    
    def _finish_mining(self, elapsed_time):
        """Complete mining step on main thread (thread-safe)"""
        try:
            self.add_log(f"✓ Mined in {elapsed_time:.2f}s")
            self.add_log(f"✓ Nonce: {self.new_block.nonce}")
            self.add_log(f"✓ Hash: {self.new_block.block_hash[:25]}...")
            
            self.blockchain.add_block(self.new_block)
            self.add_log("✓ Block added to blockchain!")
            
            # Update visual
            self.add_block_to_chain(self.new_block, "Node B")
            
            # Update block display
            self.block_display.config(state=tk.NORMAL)
            self.block_display.insert(tk.END, f"\n--- MINED ---\n")
            self.block_display.insert(tk.END, f"Nonce: {self.new_block.nonce}\n")
            self.block_display.insert(tk.END, f"Hash: {self.new_block.block_hash}\n")
            self.block_display.config(state=tk.DISABLED)
            
            # Update button and enable next step
            self.step_buttons[4].config(bg=self.success, state=tk.DISABLED, text="5. Mine Block")
            self.enable_next_step()
        except Exception as e:
            self.add_log(f"❌ Error: {e}")
    
    def step_6(self):
        """Step 6: Display final blockchain state"""
        self.add_log(f"\n{'='*30}")
        self.add_log("STEP 6: DISPLAY BLOCKCHAIN")
        self.add_log(f"{'='*30}")
        self.add_log("✓ Blockchain complete!")
        self.add_log(f"✓ Total blocks: {len(self.blockchain.get_chain())}")
        self.add_log(f"✓ Valid: {self.blockchain.is_valid_chain()}")
        self.add_log("\n🎉 TP3 TEST COMPLETE! 🎉")
        
        self.step_buttons[5].config(bg=self.success, state=tk.DISABLED)
    
    def auto_run(self):
        """Run all steps automatically (thread-safe)"""
        def run_step(step_num):
            if step_num == 1:
                self.step_1()
                self.root.after(500, lambda: run_step(2))
            elif step_num == 2:
                self.step_2()
                self.root.after(500, lambda: run_step(3))
            elif step_num == 3:
                self.step_3()
                self.root.after(500, lambda: run_step(4))
            elif step_num == 4:
                self.step_4()
                self.root.after(500, lambda: run_step(5))
            elif step_num == 5:
                self.step_5()
                # Step 5 uses thread for mining, wait and then run step 6
                self._wait_for_mining_then_step6()
        
        run_step(1)
    
    def _wait_for_mining_then_step6(self):
        """Wait for mining to complete then run step 6"""
        if self.current_step >= 5:
            self.root.after(300, self.step_6)
        else:
            self.root.after(200, self._wait_for_mining_then_step6)
    
    def run(self):
        """Start the GUI"""
        self.root.mainloop()


# ═══════════════════════════════════════════════════════════════════════════════
#                                 MAIN ENTRY
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    gui = TP3GUI()
    gui.run()
