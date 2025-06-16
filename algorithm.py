import tkinter as tk
from tkinter import ttk
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random
import numpy as np



def get_seeds(G, k):
    """Select k seeds using degree centrality."""
    degrees = dict(G.degree())
    seeds = sorted(degrees, key=degrees.get, reverse=True)[:k]
    return set(seeds)

def run_si_history(G, seeds, beta, max_steps):
    # States: 0=Susceptible, 1=Infected
    current_infected = set(seeds)
    history = []
    
    # Initial state
    state = {n: (1 if n in seeds else 0) for n in G.nodes()}
    history.append(state.copy())
    
    for _ in range(max_steps):
        new_infected = set()
        for node in current_infected:
            for neighbor in G.neighbors(node):
                if neighbor not in current_infected:
                    if random.random() < beta:
                        new_infected.add(neighbor)
        
        if not new_infected:
            # If nothing changes, just repeat the last state to keep timeline consistent
            history.append(state.copy())
            continue
            
        current_infected.update(new_infected)
        for n in new_infected:
            state[n] = 1
        history.append(state.copy())
        
        if len(current_infected) == len(G.nodes()):
            break
            
    return history

def run_sis_history(G, seeds, beta, gamma, max_steps):
    # States: 0=Susceptible, 1=Infected
    current_infected = set(seeds)
    history = []
    
    state = {n: (1 if n in seeds else 0) for n in G.nodes()}
    history.append(state.copy())
    
    for _ in range(max_steps):
        new_infected = set()
        recovered_nodes = set()
        
        # Spread
        for node in current_infected:
            for neighbor in G.neighbors(node):
                if neighbor not in current_infected:
                    if random.random() < beta:
                        new_infected.add(neighbor)
        
        # Recovery
        for node in current_infected:
            if random.random() < gamma:
                recovered_nodes.add(node)
                
        # Update sets
        current_infected.difference_update(recovered_nodes)
        current_infected.update(new_infected)
        
        # Update state dict
        for n in new_infected:
            state[n] = 1
        for n in recovered_nodes:
            state[n] = 0
            
        history.append(state.copy())
        
    return history

def run_sir_history(G, seeds, beta, gamma, max_steps):
    # States: 0=Susceptible, 1=Infected, 2=Recovered
    current_infected = set(seeds)
    current_recovered = set()
    history = []
    
    state = {n: 0 for n in G.nodes()}
    for n in seeds: state[n] = 1
    history.append(state.copy())
    
    for _ in range(max_steps):
        new_infected = set()
        new_recovered = set()
        
        # Spread
        for node in current_infected:
            for neighbor in G.neighbors(node):
                if neighbor not in current_infected and neighbor not in current_recovered:
                    if random.random() < beta:
                        new_infected.add(neighbor)
        
        # Recovery
        for node in current_infected:
            if random.random() < gamma:
                new_recovered.add(node)
        
        # Update sets
        current_infected.difference_update(new_recovered)
        current_recovered.update(new_recovered)
        current_infected.update(new_infected)
        
        # Update state dict
        for n in new_infected: state[n] = 1
        for n in new_recovered: state[n] = 2
        
        history.append(state.copy())
        
        if not current_infected:
            break
            
    return history

def run_ic_history(G, seeds, p, max_steps):
    # Independent Cascade
    # States: 0=Susceptible, 1=Active (Infected), 2=Processed (Already tried to infect)
    # For viz, we usually just treat Active+Processed as "Infected" (Red)
    active = set(seeds)
    processed = set()
    history = []
    
    # 0=S, 1=I
    state = {n: (1 if n in seeds else 0) for n in G.nodes()}
    history.append(state.copy())
    
    newly_active = set(seeds)
    
    for _ in range(max_steps):
        if not newly_active:
            break
            
        current_new_active = set()
        for node in newly_active:
            for neighbor in G.neighbors(node):
                if neighbor not in active:
                    if random.random() < p:
                        current_new_active.add(neighbor)
        
        active.update(current_new_active)
        processed.update(newly_active)
        newly_active = current_new_active
        
        for n in current_new_active:
            state[n] = 1
            
        history.append(state.copy())
        
    return history



class NetworkSpreadApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Network Spread Simulator")
        self.root.geometry("1100x700")

        # Data placeholders
        self.G = None
        self.pos = None
        self.history = []
        self.current_step = 0
        
        # Colors
        self.COLOR_S = "#CCCCCC" # Susceptible (Gray)
        self.COLOR_I = "#FF4444" # Infected (Red)
        self.COLOR_R = "#44AA44" # Recovered (Green)

        # --- Layout Containers ---
        self.left_panel = tk.Frame(root, width=300, bg="#f0f0f0", padx=10, pady=10)
        self.left_panel.pack(side=tk.LEFT, fill=tk.Y)
        
        self.right_panel = tk.Frame(root, bg="white")
        self.right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # --- Controls (Left Panel) ---
        
        # 1. Network Selection
        tk.Label(self.left_panel, text="1. Select Network", bg="#f0f0f0", font=("Arial", 10, "bold")).pack(anchor="w", pady=(0, 5))
        self.net_var = tk.StringVar(value="Karate Club")
        self.net_combo = ttk.Combobox(self.left_panel, textvariable=self.net_var, values=["Karate Club", "Les Miserables", "Florentine Families"])
        self.net_combo.pack(fill=tk.X)
        self.net_combo.bind("<<ComboboxSelected>>", self.load_network)

        tk.Frame(self.left_panel, height=15, bg="#f0f0f0").pack() # Spacer

        # 2. Algorithm Selection
        tk.Label(self.left_panel, text="2. Select Model", bg="#f0f0f0", font=("Arial", 10, "bold")).pack(anchor="w", pady=(0, 5))
        self.model_var = tk.StringVar(value="SI")
        self.model_combo = ttk.Combobox(self.left_panel, textvariable=self.model_var, values=["SI", "SIS", "SIR", "Independent Cascade (IC)"])
        self.model_combo.pack(fill=tk.X)
        self.model_combo.bind("<<ComboboxSelected>>", self.update_controls_visibility)

        tk.Frame(self.left_panel, height=15, bg="#f0f0f0").pack() 

        # 3. Parameters
        tk.Label(self.left_panel, text="3. Parameters", bg="#f0f0f0", font=("Arial", 10, "bold")).pack(anchor="w", pady=(0, 5))

        # Seeds
        tk.Label(self.left_panel, text="Seeds (Top K):", bg="#f0f0f0").pack(anchor="w")
        self.slider_k = tk.Scale(self.left_panel, from_=1, to=10, orient=tk.HORIZONTAL)
        self.slider_k.set(2)
        self.slider_k.pack(fill=tk.X)

        # Beta / P
        self.lbl_beta = tk.Label(self.left_panel, text="Infection Prob (Beta/P):", bg="#f0f0f0")
        self.lbl_beta.pack(anchor="w")
        self.slider_beta = tk.Scale(self.left_panel, from_=0.01, to=1.0, resolution=0.01, orient=tk.HORIZONTAL)
        self.slider_beta.set(0.2)
        self.slider_beta.pack(fill=tk.X)

        # Gamma
        self.lbl_gamma = tk.Label(self.left_panel, text="Recovery Prob (Gamma):", bg="#f0f0f0")
        self.lbl_gamma.pack(anchor="w")
        self.slider_gamma = tk.Scale(self.left_panel, from_=0.01, to=1.0, resolution=0.01, orient=tk.HORIZONTAL)
        self.slider_gamma.set(0.1)
        self.slider_gamma.pack(fill=tk.X)

        tk.Frame(self.left_panel, height=20, bg="#f0f0f0").pack() 

        # Run Button
        self.btn_run = tk.Button(self.left_panel, text="RUN SIMULATION", bg="#2196F3", fg="white", font=("Arial", 11, "bold"), command=self.run_simulation)
        self.btn_run.pack(fill=tk.X, pady=10)

        # Stats Label
        self.lbl_stats = tk.Label(self.left_panel, text="Status: Ready", bg="#f0f0f0", fg="#333", justify=tk.LEFT)
        self.lbl_stats.pack(anchor="w", pady=10)

        # --- Visualization (Right Panel) ---
        
        # Matplotlib Figure
        self.fig, self.ax = plt.subplots(figsize=(6, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.right_panel)
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # Timeline Slider
        self.slider_time = tk.Scale(self.right_panel, from_=0, to=0, orient=tk.HORIZONTAL, label="Timeline Step", command=self.on_time_change)
        self.slider_time.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=10)

        # Initial Load
        self.load_network()
        self.update_controls_visibility()

    def load_network(self, event=None):
        name = self.net_var.get()
        if name == "Karate Club":
            self.G = nx.karate_club_graph()
        elif name == "Les Miserables":
            self.G = nx.les_miserables_graph()
        elif name == "Florentine Families":
            self.G = nx.florentine_families_graph()
        
        # Compute layout once
        self.pos = nx.spring_layout(self.G, seed=42)
        self.plot_network(node_colors=[self.COLOR_S]*len(self.G))
        self.lbl_stats.config(text=f"Loaded: {name}\nNodes: {len(self.G)}\nEdges: {len(self.G.edges())}")
        
        # Reset timeline
        self.slider_time.config(to=0)
        self.slider_time.set(0)

    def update_controls_visibility(self, event=None):
        model = self.model_var.get()
        if model == "SI" or model == "Independent Cascade (IC)":
            self.lbl_gamma.pack_forget()
            self.slider_gamma.pack_forget()
        else:
            self.lbl_gamma.pack(anchor="w", after=self.slider_beta)
            self.slider_gamma.pack(fill=tk.X, after=self.lbl_gamma)

    def run_simulation(self):
        if not self.G: return
        
        model = self.model_var.get()
        k = self.slider_k.get()
        beta = self.slider_beta.get()
        gamma = self.slider_gamma.get()
        
        seeds = get_seeds(self.G, k)
        
        if model == "SI":
            self.history = run_si_history(self.G, seeds, beta, max_steps=50)
        elif model == "SIS":
            self.history = run_sis_history(self.G, seeds, beta, gamma, max_steps=50)
        elif model == "SIR":
            self.history = run_sir_history(self.G, seeds, beta, gamma, max_steps=50)
        elif model == "Independent Cascade (IC)":
            self.history = run_ic_history(self.G, seeds, beta, max_steps=50)
            
        # Update Slider
        max_t = len(self.history) - 1
        self.slider_time.config(to=max_t)
        self.slider_time.set(max_t) # Jump to end
        self.update_viz(max_t)

    def on_time_change(self, val):
        if not self.history: return
        step = int(val)
        self.update_viz(step)

    def update_viz(self, step):
        state = self.history[step]
        colors = []
        infected_count = 0
        
        for n in self.G.nodes():
            s = state.get(n, 0)
            if s == 0:
                colors.append(self.COLOR_S)
            elif s == 1:
                colors.append(self.COLOR_I)
                infected_count += 1
            elif s == 2:
                colors.append(self.COLOR_R)
        
        self.plot_network(colors)
        
        cov = (infected_count / len(self.G)) * 100
        self.lbl_stats.config(text=f"Step: {step}\nInfected: {infected_count}\nCoverage: {cov:.2f}%")

    def plot_network(self, node_colors):
        self.ax.clear()
        nx.draw_networkx_edges(self.G, self.pos, ax=self.ax, alpha=0.2)
        nx.draw_networkx_nodes(self.G, self.pos, ax=self.ax, node_color=node_colors, node_size=100, edgecolors="#555")
        self.ax.axis('off')
        self.canvas.draw()



if __name__ == "__main__":
    root = tk.Tk()
    app = NetworkSpreadApp(root)
    root.mainloop()
