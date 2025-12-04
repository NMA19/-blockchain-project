"""
═══════════════════════════════════════════════════════════════════════════════
                         CONFIGURATION GUI
═══════════════════════════════════════════════════════════════════════════════

Entry point GUI for the blockchain application.

PURPOSE:
--------
This is the main configuration screen that appears when you start the app.
Users can choose between different modes:
1. Multi-Node Simulation - Run 2-10 nodes with step-by-step mining
2. TP3 Test Scenario - Two-node test with predefined transaction

LAYOUT:
-------
┌──────────────────────────────────────────────────────────────┐
│                     ⛓️ BLOCKCHAIN                            │
│         Multi-Node Distributed Ledger System                │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  📌 Select Mode                                              │
│  ┌─────────────────────────────────────────────────────────┐│
│  │ ◉ 🖥️ Multi-Node Simulation                              ││
│  │   Run multiple nodes with step-by-step mining           ││
│  │───────────────────────────────────────────────────────────│
│  │ ○ 🧪 TP3 Test Scenario                                  ││
│  │   Two nodes: Node A sends 4 tokens to Node B            ││
│  └─────────────────────────────────────────────────────────┘│
│                                                              │
│  ⚙️ Configuration                                            │
│  ┌─────────────────────────────────────────────────────────┐│
│  │ Number of Nodes: [3] (2-10)                             ││
│  └─────────────────────────────────────────────────────────┘│
│                                                              │
│  ℹ️ Information                                              │
│  ┌─────────────────────────────────────────────────────────┐│
│  │ ✓ Run 2-10 independent blockchain nodes                 ││
│  │ ✓ Step-by-step block mining with Proof-of-Work          ││
│  │ ✓ Manual transaction processing                         ││
│  │ ✓ Live monitoring dashboard                             ││
│  └─────────────────────────────────────────────────────────┘│
│                                                              │
│  ┌─────────────────────────────────────────────────────────┐│
│  │              ▶  START BLOCKCHAIN                        ││
│  └─────────────────────────────────────────────────────────┘│
└──────────────────────────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════════════
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
from tkinter import messagebox
import threading


class ConfigGUI:
    """Configuration GUI for blockchain - Dark Theme Design"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("⛓️ Blockchain Configuration")
        self.root.geometry("550x650")
        self.root.resizable(False, False)
        
        # Dark color palette
        self.bg_dark = "#111827"
        self.bg_card = "#1f2937"
        self.bg_input = "#374151"
        self.accent = "#3b82f6"
        self.accent_hover = "#2563eb"
        self.success = "#10b981"
        self.text_primary = "#f9fafb"
        self.text_secondary = "#9ca3af"
        self.border = "#374151"
        
        self.node_count_field = None
        self.mode_var = None
        self.initialize_gui()
    
    def initialize_gui(self):
        """Initialize GUI with dark design"""
        self.root.configure(bg=self.bg_dark)
        
        # ===== HEADER =====
        header = tk.Frame(self.root, bg=self.accent, height=100)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title = tk.Label(
            header,
            text="⛓️ BLOCKCHAIN",
            font=("Arial", 32, "bold"),
            bg=self.accent,
            fg="#ffffff"
        )
        title.pack(pady=(20, 5))
        
        subtitle = tk.Label(
            header,
            text="Multi-Node Distributed Ledger System",
            font=("Arial", 10),
            bg=self.accent,
            fg="#dbeafe"
        )
        subtitle.pack()
        
        # ===== MAIN CONTENT =====
        content = tk.Frame(self.root, bg=self.bg_dark)
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=25)
        
        # ===== MODE SELECTION =====
        mode_title = tk.Label(
            content,
            text="📌 Select Mode",
            font=("Arial", 12, "bold"),
            bg=self.bg_dark,
            fg=self.text_primary
        )
        mode_title.pack(anchor=tk.W, pady=(0, 10))
        
        mode_card = tk.Frame(content, bg=self.bg_card)
        mode_card.pack(fill=tk.X, pady=(0, 20))
        
        self.mode_var = tk.StringVar(value="simulation")
        
        # Simulation option
        sim_frame = tk.Frame(mode_card, bg=self.bg_card)
        sim_frame.pack(fill=tk.X, padx=15, pady=12)
        
        sim_radio = tk.Radiobutton(
            sim_frame,
            text="🖥️  Multi-Node Simulation",
            variable=self.mode_var,
            value="simulation",
            font=("Arial", 11, "bold"),
            bg=self.bg_card,
            fg=self.text_primary,
            selectcolor=self.bg_dark,
            activebackground=self.bg_card,
            activeforeground=self.accent,
            highlightthickness=0,
            command=self.on_mode_change
        )
        sim_radio.pack(anchor=tk.W)
        
        sim_desc = tk.Label(
            sim_frame,
            text="Run multiple nodes with step-by-step mining",
            font=("Arial", 9),
            bg=self.bg_card,
            fg=self.text_secondary
        )
        sim_desc.pack(anchor=tk.W, padx=25)
        
        # Separator
        sep = tk.Frame(mode_card, bg=self.border, height=1)
        sep.pack(fill=tk.X, padx=15)
        
        # TP3 option
        tp3_frame = tk.Frame(mode_card, bg=self.bg_card)
        tp3_frame.pack(fill=tk.X, padx=15, pady=12)
        
        tp3_radio = tk.Radiobutton(
            tp3_frame,
            text="🧪  TP3 Test Scenario",
            variable=self.mode_var,
            value="tp3",
            font=("Arial", 11, "bold"),
            bg=self.bg_card,
            fg=self.text_primary,
            selectcolor=self.bg_dark,
            activebackground=self.bg_card,
            activeforeground=self.accent,
            highlightthickness=0,
            command=self.on_mode_change
        )
        tp3_radio.pack(anchor=tk.W)
        
        tp3_desc = tk.Label(
            tp3_frame,
            text="Two-node test: Node A sends 4 tokens to Node B",
            font=("Arial", 9),
            bg=self.bg_card,
            fg=self.text_secondary
        )
        tp3_desc.pack(anchor=tk.W, padx=25)
        
        # ===== CONFIGURATION =====
        config_title = tk.Label(
            content,
            text="⚙️ Configuration",
            font=("Arial", 12, "bold"),
            bg=self.bg_dark,
            fg=self.text_primary
        )
        config_title.pack(anchor=tk.W, pady=(15, 10))
        
        config_card = tk.Frame(content, bg=self.bg_card)
        config_card.pack(fill=tk.X, pady=(0, 20))
        
        config_inner = tk.Frame(config_card, bg=self.bg_card)
        config_inner.pack(fill=tk.X, padx=15, pady=15)
        
        nodes_label = tk.Label(
            config_inner,
            text="Number of Nodes:",
            font=("Arial", 11),
            bg=self.bg_card,
            fg=self.text_primary
        )
        nodes_label.pack(side=tk.LEFT)
        
        self.node_count_field = tk.Entry(
            config_inner,
            font=("Arial", 12, "bold"),
            width=5,
            relief=tk.FLAT,
            bg=self.bg_input,
            fg=self.accent,
            insertbackground=self.accent,
            justify=tk.CENTER
        )
        self.node_count_field.insert(0, "3")
        self.node_count_field.pack(side=tk.LEFT, padx=(15, 10), ipady=8)
        
        hint = tk.Label(
            config_inner,
            text="(2-10)",
            font=("Arial", 9),
            bg=self.bg_card,
            fg=self.text_secondary
        )
        hint.pack(side=tk.LEFT)
        
        # ===== INFO BOX =====
        info_title = tk.Label(
            content,
            text="ℹ️ Information",
            font=("Arial", 12, "bold"),
            bg=self.bg_dark,
            fg=self.text_primary
        )
        info_title.pack(anchor=tk.W, pady=(0, 10))
        
        self.info_card = tk.Frame(content, bg=self.bg_card)
        self.info_card.pack(fill=tk.X, pady=(0, 25))
        
        self.info_text = tk.Label(
            self.info_card,
            text="✓ Run 2-10 independent blockchain nodes\n✓ Step-by-step block mining with Proof-of-Work\n✓ Manual transaction processing\n✓ Live monitoring dashboard",
            font=("Arial", 10),
            bg=self.bg_card,
            fg=self.text_secondary,
            justify=tk.LEFT
        )
        self.info_text.pack(anchor=tk.W, padx=15, pady=15)
        
        # ===== START BUTTON =====
        self.start_button = tk.Button(
            content,
            text="▶  START BLOCKCHAIN",
            font=("Arial", 12, "bold"),
            bg=self.success,
            fg="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            activebackground="#059669",
            activeforeground="#ffffff",
            pady=12,
            command=self.start_blockchain
        )
        self.start_button.pack(fill=tk.X, ipady=4)
        
        # Hover effect
        self.start_button.bind("<Enter>", lambda e: self.start_button.config(bg="#059669"))
        self.start_button.bind("<Leave>", lambda e: self.start_button.config(bg=self.success))
    
    def on_mode_change(self):
        """Handle mode change"""
        mode = self.mode_var.get()
        
        if mode == "simulation":
            self.node_count_field.config(state=tk.NORMAL)
            self.start_button.config(text="▶  START BLOCKCHAIN")
            self.info_text.config(
                text="✓ Run 2-10 independent blockchain nodes\n✓ Step-by-step block mining with Proof-of-Work\n✓ Manual transaction processing\n✓ Live monitoring dashboard"
            )
        else:
            self.node_count_field.config(state=tk.DISABLED)
            self.start_button.config(text="▶  RUN TP3 TEST")
            self.info_text.config(
                text="✓ Two nodes: Node A and Node B\n✓ Node A starts with 12 tokens (coinbase)\n✓ Create and send transaction (4 tokens)\n✓ Mine block and add to blockchain"
            )
    
    def start_blockchain(self):
        """Start the blockchain based on selected mode"""
        mode = self.mode_var.get()
        
        if mode == "simulation":
            self.start_simulation_mode()
        else:
            self.start_tp3_mode()
    
    def start_simulation_mode(self):
        """Start multi-node simulation mode"""
        try:
            nodes = int(self.node_count_field.get())
            if nodes < 2 or nodes > 10:
                messagebox.showerror("Error", "Number of nodes must be between 2 and 10")
                return
            
            print(f"=== STARTING BLOCKCHAIN WITH {nodes} NODES ===")
            
            gui_thread = threading.Thread(target=self._create_blockchain_gui, args=(nodes,), daemon=True)
            gui_thread.start()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")
    
    def start_tp3_mode(self):
        """Start TP3 test scenario"""
        try:
            print("=== STARTING TP3 TEST SCENARIO GUI ===")
            
            gui_thread = threading.Thread(target=self._create_tp3_gui, daemon=True)
            gui_thread.start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start TP3 test: {str(e)}")
    
    def _create_tp3_gui(self):
        """Create TP3 GUI in separate thread"""
        try:
            from gui.tp3_gui import TP3GUI
            gui = TP3GUI()
            gui.run()
        except ImportError as e:
            print(f"Error: Cannot import tp3_gui module: {e}")
        except Exception as e:
            print(f"Error: {e}")
    
    def _create_blockchain_gui(self, nodes):
        """Create blockchain GUI in separate thread"""
        try:
            from gui.blockchain_gui import BlockchainGUI
            gui = BlockchainGUI(nodes)
            gui.run()
        except ImportError as e:
            print(f"Error: Cannot import blockchain_gui module: {e}")
        except Exception as e:
            print(f"Error: {e}")
    
    def run(self):
        """Run the GUI"""
        self.root.mainloop()


# ═══════════════════════════════════════════════════════════════════════════════
#                                 MAIN ENTRY
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    config = ConfigGUI()
    config.run()
