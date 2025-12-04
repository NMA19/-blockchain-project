"""
═══════════════════════════════════════════════════════════════════════════════
                         BLOCKCHAIN GUI
═══════════════════════════════════════════════════════════════════════════════

GUI for multi-node blockchain simulation with step-by-step visualization.

PURPOSE:
--------
This GUI shows how multiple nodes interact in a blockchain network.
Each node creates transactions, forms blocks, and mines them.

FEATURES:
---------
- Multi-node simulation (2-10 nodes)
- Step-by-step block creation and mining
- Visual blockchain representation
- Transaction and block details
- Auto-run mode for quick demo

LAYOUT:
-------
┌────────────────────────────────────────────────────────────────┐
│ ⛓️ Multi-Node Blockchain                     Node 1 / 3        │
├──────────┬──────────┬──────────┬──────────┬───────────────────┤
│          │          │          │          │                   │
│  Steps   │   Log    │   Tx     │  Blocks  │  Chain Details    │
│  Buttons │          │          │          │                   │
│          │          │          │          │                   │
├──────────┴──────────┴──────────┴──────────┴───────────────────┤
│                   ⛓️ Blockchain Visual                         │
│  [Genesis] → [Block 1] → [Block 2] → ...                      │
└───────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════════════
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
from datetime import datetime
from threading import Thread
import time
import random

from core.block import Block
from core.transaction import Transaction


class BlockchainGUI:
    """GUI for blockchain simulation with step-by-step buttons"""
    
    def __init__(self, node_count: int):
        self.node_count = node_count
        self.root = tk.Tk()
        self.root.title(f"⛓️ Blockchain - {node_count} Nodes")
        self.root.geometry("1300x800")
        self.root.minsize(1100, 700)
        
        # Colors (Dark Theme)
        self.bg = "#0f172a"
        self.card = "#1e293b"
        self.terminal = "#0d1117"
        self.accent = "#3b82f6"
        self.success = "#10b981"
        self.danger = "#ef4444"
        self.warning = "#f59e0b"
        
        self.root.configure(bg=self.bg)
        
        # State
        self.current_node = 1
        self.current_step = 0
        self.block_index = 1
        self.current_tx = None
        self.current_block = None
        self.step_buttons = []
        self.chain_blocks = []
        
        self.build_gui()
    
    def build_gui(self):
        """Build the GUI"""
        # === TOP BAR ===
        top = tk.Frame(self.root, bg=self.accent, height=50)
        top.pack(fill=tk.X)
        top.pack_propagate(False)
        
        tk.Label(top, text="⛓️ Multi-Node Blockchain", font=("Arial", 14, "bold"),
                 bg=self.accent, fg="white").pack(side=tk.LEFT, padx=15, pady=12)
        
        self.node_label = tk.Label(top, text=f"Current: Node 1 / {self.node_count}",
                                    font=("Arial", 10, "bold"), bg=self.accent, fg="#dbeafe")
        self.node_label.pack(side=tk.RIGHT, padx=15)
        
        # === MAIN CONTAINER ===
        main = tk.Frame(self.root, bg=self.bg)
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Buttons (fixed width)
        left = tk.Frame(main, bg=self.card, width=200)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left.pack_propagate(False)
        
        tk.Label(left, text="🎯 Steps", font=("Arial", 11, "bold"),
                 bg=self.card, fg="white").pack(pady=10)
        
        # Step buttons with descriptions
        steps = [
            ("1. Create Tx", self.step_1),
            ("2. Send Tx", self.step_2),
            ("3. Create Block", self.step_3),
            ("4. Prepare Block", self.step_4),
            ("5. Mine Block", self.step_5),
            ("6. Chain Block", self.step_6),
        ]
        
        for i, (text, cmd) in enumerate(steps):
            btn = tk.Button(left, text=text, font=("Arial", 9, "bold"),
                           bg="#374151", fg="white", relief=tk.FLAT,
                           cursor="hand2", command=cmd,
                           state=tk.NORMAL if i == 0 else tk.DISABLED)
            btn.pack(fill=tk.X, padx=8, pady=3)
            self.step_buttons.append(btn)
        
        tk.Frame(left, bg=self.card, height=10).pack()
        
        tk.Button(left, text="▶ AUTO RUN", font=("Arial", 9, "bold"),
                  bg=self.success, fg="white", relief=tk.FLAT,
                  cursor="hand2", command=self.auto_run).pack(fill=tk.X, padx=8, pady=3)
        
        self.next_node_btn = tk.Button(left, text="➡ NEXT NODE", font=("Arial", 9, "bold"),
                                        bg=self.warning, fg="white", relief=tk.FLAT,
                                        cursor="hand2", command=self.next_node, state=tk.DISABLED)
        self.next_node_btn.pack(fill=tk.X, padx=8, pady=3)
        
        tk.Button(left, text="🔄 RESET", font=("Arial", 9),
                  bg=self.danger, fg="white", relief=tk.FLAT,
                  cursor="hand2", command=self.reset).pack(fill=tk.X, padx=8, pady=3)
        
        # Right panel - All displays
        right = tk.Frame(main, bg=self.bg)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Configure grid: 4 columns, 2 rows
        right.grid_columnconfigure(0, weight=1)
        right.grid_columnconfigure(1, weight=1)
        right.grid_columnconfigure(2, weight=1)
        right.grid_columnconfigure(3, weight=1)
        right.grid_rowconfigure(0, weight=3)
        right.grid_rowconfigure(1, weight=2)
        
        # Row 0: Log | Transaction | Blocks | Chain Details
        # Log area
        log_frame = tk.Frame(right, bg=self.card)
        log_frame.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        tk.Label(log_frame, text="📋 Log", font=("Arial", 10, "bold"),
                 bg=self.card, fg="white").pack(anchor=tk.W, padx=8, pady=5)
        self.log = tk.Text(log_frame, font=("Consolas", 9), bg=self.terminal,
                           fg="#a5b4fc", relief=tk.FLAT, padx=6, pady=6, wrap=tk.WORD)
        self.log.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Transaction display area
        tx_frame = tk.Frame(right, bg=self.card)
        tx_frame.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)
        tk.Label(tx_frame, text="💳 Transaction", font=("Arial", 10, "bold"),
                 bg=self.card, fg="white").pack(anchor=tk.W, padx=8, pady=5)
        self.tx_display = tk.Text(tx_frame, font=("Consolas", 9), bg=self.terminal,
                              fg="#ec4899", relief=tk.FLAT, padx=6, pady=6, wrap=tk.WORD)
        self.tx_display.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Blocks info area
        blocks_frame = tk.Frame(right, bg=self.card)
        blocks_frame.grid(row=0, column=2, sticky="nsew", padx=2, pady=2)
        tk.Label(blocks_frame, text="🔗 Blocks", font=("Arial", 10, "bold"),
                 bg=self.card, fg="white").pack(anchor=tk.W, padx=8, pady=5)
        self.blocks = tk.Text(blocks_frame, font=("Consolas", 9), bg=self.terminal,
                              fg="#fbbf24", relief=tk.FLAT, padx=6, pady=6, wrap=tk.WORD)
        self.blocks.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Chain Details display
        chain_text_frame = tk.Frame(right, bg=self.card)
        chain_text_frame.grid(row=0, column=3, sticky="nsew", padx=2, pady=2)
        tk.Label(chain_text_frame, text="📜 Chain Details", font=("Arial", 10, "bold"),
                 bg=self.card, fg="white").pack(anchor=tk.W, padx=8, pady=5)
        self.chain_text = tk.Text(chain_text_frame, font=("Consolas", 9), bg=self.terminal,
                                   fg="#10b981", relief=tk.FLAT, padx=6, pady=6, wrap=tk.WORD)
        self.chain_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))
        
        # Row 1: Visual blockchain (spans all columns)
        visual_frame = tk.Frame(right, bg=self.card)
        visual_frame.grid(row=1, column=0, columnspan=4, sticky="nsew", padx=2, pady=2)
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
        
        # Initialize
        self.draw_genesis_block()
        self.add_chain_text({
            'index': 0, 'miner': 'Genesis',
            'nonce': 0, 'hash': '0000...0000',
            'merkle': 'N/A', 'tx_count': 0
        })
        self.add_log("System ready.")
        self.add_log(f"Nodes: {self.node_count}")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          DISPLAY METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def add_log(self, msg):
        """Add message to log display"""
        self.log.config(state=tk.NORMAL)
        ts = datetime.now().strftime("%H:%M:%S")
        self.log.insert(tk.END, f"[{ts}] {msg}\n")
        self.log.see(tk.END)
        self.log.config(state=tk.DISABLED)
        self.root.update()
    
    def add_tx_info(self, tx):
        """Display transaction details"""
        self.tx_display.config(state=tk.NORMAL)
        self.tx_display.delete(1.0, tk.END)
        self.tx_display.insert(tk.END, f"{'='*22}\n")
        self.tx_display.insert(tk.END, f" CURRENT TRANSACTION\n")
        self.tx_display.insert(tk.END, f"{'='*22}\n\n")
        self.tx_display.insert(tk.END, f"From: {tx.sender[:15]}...\n")
        self.tx_display.insert(tk.END, f"To: {tx.receiver[:15]}...\n")
        self.tx_display.insert(tk.END, f"Amount: {tx.amount}\n")
        self.tx_display.insert(tk.END, f"Fee: {tx.fee}\n")
        self.tx_display.insert(tk.END, f"Valid: {tx.is_valid()}\n")
        self.tx_display.insert(tk.END, f"\nHash:\n{tx.tx_hash[:30]}...\n")
        self.tx_display.config(state=tk.DISABLED)
        self.root.update()
        self.log.config(state=tk.DISABLED)
        self.root.update()
    
    def add_block_info(self, msg):
        """Add block info to blocks display"""
        self.blocks.config(state=tk.NORMAL)
        self.blocks.insert(tk.END, msg + "\n")
        self.blocks.see(tk.END)
        self.blocks.config(state=tk.DISABLED)
        self.root.update()
    
    def add_chain_text(self, block_data):
        """Add detailed block info to chain details"""
        self.chain_text.config(state=tk.NORMAL)
        self.chain_text.insert(tk.END, f"{'═'*30}\n")
        self.chain_text.insert(tk.END, f" BLOCK {block_data['index']}\n")
        self.chain_text.insert(tk.END, f"{'═'*30}\n")
        self.chain_text.insert(tk.END, f"Miner: {block_data['miner']}\n")
        self.chain_text.insert(tk.END, f"Nonce: {block_data['nonce']}\n")
        self.chain_text.insert(tk.END, f"Hash: {block_data['hash']}\n")
        self.chain_text.insert(tk.END, f"Merkle: {block_data['merkle']}\n")
        self.chain_text.insert(tk.END, f"Txs: {block_data['tx_count']}\n")
        self.chain_text.insert(tk.END, f"\n")
        self.chain_text.see(tk.END)
        self.chain_text.config(state=tk.DISABLED)
        self.root.update()
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          VISUAL CHAIN METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def draw_genesis_block(self):
        """Draw the genesis block"""
        self.chain_canvas.delete("all")
        self.draw_block(20, 20, "Genesis", "0000", "#6366f1", 0)
        self.chain_blocks = []
    
    def draw_block(self, x, y, miner, hash_short, color, index):
        """Draw a single block on canvas"""
        w, h = 90, 60
        self.chain_canvas.create_rectangle(x, y, x+w, y+h, fill=color, outline="#4b5563", width=2)
        self.chain_canvas.create_text(x+w/2, y+12, text=f"Block {index}", font=("Arial", 8, "bold"), fill="white")
        self.chain_canvas.create_text(x+w/2, y+28, text=miner, font=("Arial", 7), fill="#e5e7eb")
        self.chain_canvas.create_text(x+w/2, y+44, text=f"#{hash_short}", font=("Arial", 7), fill="#9ca3af")
        return x + w
    
    def draw_arrow(self, x1, y):
        """Draw arrow connecting blocks"""
        self.chain_canvas.create_line(x1, y+30, x1+25, y+30, fill="#10b981", width=2, arrow=tk.LAST)
    
    def add_block_to_chain(self, block, miner):
        """Add a new block to the visual chain"""
        x = 20 + 115 * (len(self.chain_blocks) + 1)
        y = 20
        self.draw_arrow(x - 25, y)
        hash_short = block.block_hash[:6] if block.block_hash else "..."
        colors = ["#ef4444", "#f59e0b", "#10b981", "#3b82f6", "#8b5cf6", "#ec4899"]
        color = colors[len(self.chain_blocks) % len(colors)]
        self.draw_block(x, y, miner, hash_short, color, block.index)
        self.chain_blocks.append(block)
        self.chain_canvas.configure(scrollregion=(0, 0, x + 150, 100))
        self.chain_canvas.xview_moveto(1.0)
        # Add to chain details
        self.add_chain_text({
            'index': block.index,
            'miner': miner,
            'nonce': block.nonce,
            'hash': block.block_hash[:20] + '...',
            'merkle': block.merkle_root[:20] + '...',
            'tx_count': len(block.transactions)
        })
        self.root.update()
    
    def enable_step(self, step_num):
        """Enable/disable step buttons"""
        for i, btn in enumerate(self.step_buttons):
            if i == step_num:
                btn.config(state=tk.NORMAL, bg=self.accent)
            elif i < step_num:
                btn.config(state=tk.DISABLED, bg=self.success)
            else:
                btn.config(state=tk.DISABLED, bg="#374151")
    
    # ═══════════════════════════════════════════════════════════════════════
    #                          STEP METHODS
    # ═══════════════════════════════════════════════════════════════════════
    
    def step_1(self):
        """Step 1: Create Transaction"""
        node = f"Node{self.current_node}"
        receiver = f"Node{(self.current_node % self.node_count) + 1}"
        amount = round(10 + random.random() * 30, 2)
        
        self.add_log(f"\n{'='*30}")
        self.add_log(f"STEP 1: CREATE TX")
        self.add_log(f"{'='*30}")
        self.add_log(f"→ {node} → {receiver}: {amount}")
        
        self.current_tx = Transaction(f"PUBKEY_{node}", f"PUBKEY_{receiver}", amount)
        self.add_tx_info(self.current_tx)
        self.add_log(f"✓ Transaction created!")
        self.current_step = 1
        self.enable_step(1)
    
    def step_2(self):
        """Step 2: Send Transaction"""
        self.add_log(f"\n{'='*30}")
        self.add_log(f"STEP 2: SEND TX")
        self.add_log(f"{'='*30}")
        if self.current_tx.is_valid():
            self.add_log(f"✓ Valid & sent!")
        self.current_step = 2
        self.enable_step(2)
    
    def step_3(self):
        """Step 3: Create Block"""
        node = f"Node{self.current_node}"
        self.add_log(f"\n{'='*30}")
        self.add_log(f"STEP 3: CREATE BLOCK")
        self.add_log(f"{'='*30}")
        self.add_log(f"→ {node} wins consensus")
        
        self.current_block = Block(self.block_index, node)
        self.current_block.add_transaction(self.current_tx)
        self.add_log(f"✓ Block {self.block_index} created!")
        self.current_step = 3
        self.enable_step(3)
    
    def step_4(self):
        """Step 4: Prepare Block (calculate merkle root)"""
        self.add_log(f"\n{'='*30}")
        self.add_log(f"STEP 4: PREPARE BLOCK")
        self.add_log(f"{'='*30}")
        self.current_block.merkle_root = self.current_block.calculate_merkle_root()
        self.add_log(f"✓ Merkle: {self.current_block.merkle_root[:20]}...")
        self.current_block.block_hash = self.current_block.calculate_hash()
        self.add_log(f"✓ Ready to mine!")
        self.current_step = 4
        self.enable_step(4)
    
    def step_5(self):
        """Step 5: Mine Block (find valid nonce)"""
        self.add_log(f"\n{'='*30}")
        self.add_log(f"STEP 5: MINE BLOCK")
        self.add_log(f"{'='*30}")
        self.add_log(f"→ Mining (difficulty=2)...")
        
        start = time.time()
        self.current_block.mine_block(2)
        t = time.time() - start
        
        self.add_log(f"✓ Mined in {t:.2f}s")
        self.add_log(f"✓ Nonce: {self.current_block.nonce}")
        self.add_log(f"✓ Hash: {self.current_block.block_hash[:25]}...")
        self.current_step = 5
        self.enable_step(5)
    
    def step_6(self):
        """Step 6: Add Block to Chain"""
        node = f"Node{self.current_node}"
        self.add_log(f"\n{'='*30}")
        self.add_log(f"STEP 6: CHAIN BLOCK")
        self.add_log(f"{'='*30}")
        self.add_log(f"✓ Block {self.block_index} chained!")
        self.add_log(f"✓✓✓ {node} DONE! ✓✓✓\n")
        
        # Add to blocks info
        self.add_block_info(f"{'═'*25}")
        self.add_block_info(f" BLOCK {self.block_index} - {node}")
        self.add_block_info(f"{'═'*25}")
        self.add_block_info(f"Nonce: {self.current_block.nonce}")
        self.add_block_info(f"Hash: {self.current_block.block_hash[:18]}...")
        self.add_block_info("")
        
        # Add to visual chain
        self.add_block_to_chain(self.current_block, node)
        
        self.block_index += 1
        self.current_step = 6
        for btn in self.step_buttons:
            btn.config(state=tk.DISABLED, bg=self.success)
        
        if self.current_node < self.node_count:
            self.next_node_btn.config(state=tk.NORMAL)
        else:
            self.add_log("🎉 ALL NODES COMPLETE! 🎉")
    
    def next_node(self):
        """Move to next node"""
        self.current_node += 1
        self.current_step = 0
        self.current_tx = None
        self.current_block = None
        self.node_label.config(text=f"Current: Node {self.current_node} / {self.node_count}")
        self.add_log(f"\n{'#'*30}")
        self.add_log(f" SWITCH TO NODE {self.current_node}")
        self.add_log(f"{'#'*30}\n")
        self.next_node_btn.config(state=tk.DISABLED)
        self.enable_step(0)
    
    def auto_run(self):
        """Run all steps automatically (thread-safe)"""
        def run_step(step_num):
            if step_num == 1:
                self.step_1()
                self.root.after(300, lambda: run_step(2))
            elif step_num == 2:
                self.step_2()
                self.root.after(300, lambda: run_step(3))
            elif step_num == 3:
                self.step_3()
                self.root.after(300, lambda: run_step(4))
            elif step_num == 4:
                self.step_4()
                self.root.after(300, lambda: run_step(5))
            elif step_num == 5:
                self.step_5()
                self.root.after(300, lambda: run_step(6))
            elif step_num == 6:
                self.step_6()
        
        run_step(1)
    
    def reset(self):
        """Reset the simulation"""
        self.current_node = 1
        self.current_step = 0
        self.block_index = 1
        self.current_tx = None
        self.current_block = None
        self.node_label.config(text=f"Current: Node 1 / {self.node_count}")
        self.next_node_btn.config(state=tk.DISABLED)
        self.enable_step(0)
        
        for widget in [self.log, self.blocks, self.chain_text, self.tx_display]:
            widget.config(state=tk.NORMAL)
            widget.delete(1.0, tk.END)
            widget.config(state=tk.DISABLED)
        
        self.draw_genesis_block()
        self.add_chain_text({
            'index': 0, 'miner': 'Genesis',
            'nonce': 0, 'hash': '0000...0000',
            'merkle': 'N/A', 'tx_count': 0
        })
        self.add_log("System reset.")
        self.add_log(f"Nodes: {self.node_count}")
    
    def run(self):
        """Start the GUI"""
        self.root.mainloop()


# ═══════════════════════════════════════════════════════════════════════════════
#                                 MAIN ENTRY
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    gui = BlockchainGUI(3)
    gui.run()
