import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.scrolledtext as st
import networkx as nx
import matplotlib.pyplot as plt
import os
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

# =====================================================================
# ÉCRAN DE DÉMARRAGE  (Splash Screen)
# =====================================================================

def launch_splash():
    splash = tk.Tk()
    splash.title("Smart Grid Optimization System")
    splash.configure(bg="#0B1426")
    splash.overrideredirect(True)   # frameless window

    # ── Centre the splash on screen ──────────────────────────────────
    W, H = 860, 560
    sw = splash.winfo_screenwidth()
    sh = splash.winfo_screenheight()
    x = (sw - W) // 2
    y = (sh - H) // 2
    splash.geometry(f"{W}x{H}+{x}+{y}")

    # ── Canvas – gradient-like dark background ────────────────────────
    canvas = tk.Canvas(splash, width=W, height=H, bg="#0B1426",
                        highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # Blue gradient strip at top
    canvas.create_rectangle(0, 0, W, 6, fill="#0EA5E9", outline="")
    # Subtle glowing oval behind logo area
    canvas.create_oval(290, 30, 570, 200, fill="#0d1f3c", outline="#0EA5E9", width=1)

    # ── Border frame around whole window ─────────────────────────────
    canvas.create_rectangle(2, 2, W-2, H-2,
                            outline="#0EA5E9", width=2)
    # inner subtle rect
    canvas.create_rectangle(10, 10, W-10, H-10,
                            outline="#1e3a5f", width=1)

    # ── EMI Logo ─────────────────────────────────────────────────────
    logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "emi_logo.png")
    logo_loaded = False
    if PIL_AVAILABLE and os.path.exists(logo_path):
        try:
            img = Image.open(logo_path).convert("RGBA")
            img = img.resize((160, 94), Image.LANCZOS)
            # background color for transparent PNG
            bg_img = Image.new("RGBA", img.size, (11, 20, 38, 255))
            bg_img.paste(img, mask=img.split()[3])
            logo_img = ImageTk.PhotoImage(bg_img.convert("RGB"))
            canvas.create_image(W//2, 100, image=logo_img, anchor="center")
            splash._logo_ref = logo_img   # keep reference
            logo_loaded = True
        except Exception:
            pass

    if not logo_loaded:
        # Fallback text logo
        canvas.create_text(W//2, 70, text="EMI",
                           font=("Segoe UI", 36, "bold"),
                           fill="#0EA5E9", anchor="center")
        canvas.create_text(W//2, 108,
                           text="Ecole Mohammadia d'Ingénieurs",
                           font=("Segoe UI", 11, "italic"),
                           fill="#38BDF8", anchor="center")

    # ── Horizontal separator ──────────────────────────────────────────
    canvas.create_line(80, 195, W-80, 195, fill="#1e3a5f", width=1)

    # ── Project title ─────────────────────────────────────────────────
    canvas.create_text(W//2, 220,
        text="Recherche Opérationnelle Appliquée",
        font=("Segoe UI", 11, "italic"),
        fill="#38BDF8", anchor="center")

    canvas.create_text(W//2, 258,
        text="Optimisation & Gestion Intelligente\ndes Réseaux Électriques — Smart Grid",
        font=("Segoe UI", 16, "bold"),
        fill="#F8FAFC", anchor="center", justify="center")

    # ── Separator ─────────────────────────────────────────────────────
    canvas.create_line(120, 305, W-120, 305, fill="#1e3a5f", width=1)

    # ── Info cards (student / supervisor) ────────────────────────────
    # Student card
    canvas.create_rectangle(90, 318, 390, 368,
                            fill="#0d1f3c", outline="#0EA5E9", width=1)
    canvas.create_text(240, 333,
                       text="Réalisée par",
                       font=("Segoe UI", 9, "italic"),
                       fill="#94A3B8", anchor="center")
    canvas.create_text(240, 353,
                       text="Yasmine Moujane",
                       font=("Segoe UI", 13, "bold"),
                       fill="#F8FAFC", anchor="center")

    # Supervisor card
    canvas.create_rectangle(470, 318, W-90, 368,
                            fill="#0d1f3c", outline="#0EA5E9", width=1)
    canvas.create_text(620, 333,
                       text="Encadrée par",
                       font=("Segoe UI", 9, "italic"),
                       fill="#94A3B8", anchor="center")
    canvas.create_text(620, 353,
                       text="Dr. El Mkhalet Mouna",
                       font=("Segoe UI", 13, "bold"),
                       fill="#F8FAFC", anchor="center")

    # ── Separator ─────────────────────────────────────────────────────
    canvas.create_line(80, 385, W-80, 385, fill="#1e3a5f", width=1)

    # ── Module badge ─────────────────────────────────────────────────
    canvas.create_rectangle(W//2 - 160, 395, W//2 + 160, 420,
                            fill="#0d1f3c", outline="#1e3a5f", width=1)
    canvas.create_text(W//2, 407,
                       text="Module : Recherche Opérationnelle  |  Génie Électrique – S2",
                       font=("Segoe UI", 9),
                       fill="#94A3B8", anchor="center")

    # ── Animated START button ─────────────────────────────────────────
    btn_frame = tk.Frame(splash, bg="#0B1426")
    # Place frame via canvas window
    btn_window = canvas.create_window(W//2, 475, anchor="center",
                                      window=btn_frame)

    def on_enter(e):
        start_btn.config(bg="#0284C7")

    def on_leave(e):
        start_btn.config(bg="#0EA5E9")

    def start_app():
        splash.destroy()
        build_main_app()

    start_btn = tk.Button(
        btn_frame,
        text="  ▶   DÉMARRER L'APPLICATION  ",
        font=("Segoe UI", 13, "bold"),
        bg="#0EA5E9", fg="white",
        activebackground="#0284C7", activeforeground="white",
        relief="flat", cursor="hand2",
        padx=24, pady=10,
        bd=0,
        command=start_app
    )
    start_btn.pack()
    start_btn.bind("<Enter>", on_enter)
    start_btn.bind("<Leave>", on_leave)

    # ── Decorative dots ───────────────────────────────────────────────
    for i, col in enumerate(["#0EA5E9", "#38BDF8", "#7DD3FC"]):
        canvas.create_oval(W//2 - 22 + i*14, 515,
                           W//2 - 14 + i*14, 523,
                           fill=col, outline="")

    # ── Fade-in animation ─────────────────────────────────────────────
    splash.attributes("-alpha", 0.0)
    def fade_in(alpha=0.0):
        alpha += 0.06
        if alpha <= 1.0:
            splash.attributes("-alpha", alpha)
            splash.after(20, lambda: fade_in(alpha))
    fade_in()

    splash.mainloop()


# =====================================================================
# MAIN APP BUILDER  (called after splash)
# =====================================================================

def build_main_app():


    # =====================
    # NOM DE L'AUTEUR
    # =====================
    NOM = "Yasmine Moujane"

    # Global UI references for dynamic input grids
    global transport_entries, supply_entries, demand_entries
    global simplex_c_entries, simplex_a_entries, simplex_rel_combos, simplex_b_entries, simplex_opt_type
    transport_entries = []
    supply_entries = []
    demand_entries = []
    
    simplex_c_entries = []
    simplex_a_entries = []
    simplex_rel_combos = []
    simplex_b_entries = []
    simplex_opt_type = None


    # =====================
    # ALGORITHMES DE TRANSPORT ET MODI
    # =====================

    def solve_transportation(supply_orig, demand_orig, costs_orig, initial_method="moindre_cout"):
        """
        Résout le problème de transport en équilibrant l'offre et la demande,
        en générant une solution de base, puis en optimisant via la méthode MODI.
        """
        supply = list(supply_orig)
        demand = list(demand_orig)
        costs = [list(row) for row in costs_orig]

        sum_supply = sum(supply)
        sum_demand = sum(demand)

        if sum_supply > sum_demand:
            dummy_diff = sum_supply - sum_demand
            demand.append(dummy_diff)
            for row in costs:
                row.append(0.0)
        elif sum_supply < sum_demand:
            dummy_diff = sum_demand - sum_supply
            supply.append(dummy_diff)
            costs.append([0.0] * len(demand))

        num_sources = len(supply)
        num_dests = len(demand)

        allocation = [[0.0] * num_dests for _ in range(num_sources)]

        # Solution initiale
        if initial_method == "nord_ouest":
            s_temp = list(supply)
            d_temp = list(demand)
            i = j = 0
            basic_cells = []
            while i < num_sources and j < num_dests:
                basic_cells.append((i, j))
                val = min(s_temp[i], d_temp[j])
                allocation[i][j] = val
                s_temp[i] -= val
                d_temp[j] -= val
                if s_temp[i] == 0 and i < num_sources - 1:
                    if d_temp[j] == 0 and j < num_dests - 1:
                        basic_cells.append((i, j + 1))
                        j += 1
                    i += 1
                else:
                    j += 1
        else: # moindre_cout
            s_temp = list(supply)
            d_temp = list(demand)
            basic_cells = []
            remaining_sources = set(range(num_sources))
            remaining_dests = set(range(num_dests))

            while len(remaining_sources) > 0 and len(remaining_dests) > 0:
                min_c = float('inf')
                min_i, min_j = -1, -1
                for i in remaining_sources:
                    for j in remaining_dests:
                        if costs[i][j] < min_c:
                            min_c = costs[i][j]
                            min_i, min_j = i, j

                val = min(s_temp[min_i], d_temp[min_j])
                allocation[min_i][min_j] = val
                basic_cells.append((min_i, min_j))
                s_temp[min_i] -= val
                d_temp[min_j] -= val

                if s_temp[min_i] == 0 and d_temp[min_j] == 0:
                    remaining_sources.remove(min_i)
                    if len(remaining_sources) > 0:
                        pass
                    else:
                        if min_j in remaining_dests:
                            remaining_dests.remove(min_j)
                elif s_temp[min_i] == 0:
                    remaining_sources.remove(min_i)
                else:
                    remaining_dests.remove(min_j)

            while len(basic_cells) < num_sources + num_dests - 1:
                added = False
                for i in range(num_sources):
                    for j in range(num_dests):
                        if (i, j) not in basic_cells:
                            if not forms_cycle(basic_cells + [(i, j)], num_sources, num_dests):
                                basic_cells.append((i, j))
                                added = True
                                break
                    if added:
                        break
                if not added:
                    break

        # MODI Method
        max_iter = 100
        for iteration in range(max_iter):
            u = [None] * num_sources
            v = [None] * num_dests
            u[0] = 0.0

            while any(x is None for x in u) or any(y is None for y in v):
                progress = False
                for i, j in basic_cells:
                    if u[i] is not None and v[j] is None:
                        v[j] = costs[i][j] - u[i]
                        progress = True
                    elif v[j] is not None and u[i] is None:
                        u[i] = costs[i][j] - v[j]
                        progress = True
                if not progress:
                    # Break deadlock by finding the first None in u or v to set to 0.0
                    found_breaker = False
                    for idx_u in range(num_sources):
                        if u[idx_u] is None:
                            u[idx_u] = 0.0
                            found_breaker = True
                            break
                    if not found_breaker:
                        for idx_v in range(num_dests):
                            if v[idx_v] is None:
                                v[idx_v] = 0.0
                                found_breaker = True
                                break
                    if not found_breaker:
                        break

            min_delta = -1e-9
            enter_cell = None
            for i in range(num_sources):
                for j in range(num_dests):
                    if (i, j) not in basic_cells:
                        delta = costs[i][j] - (u[i] + v[j])
                        if delta < min_delta:
                            min_delta = delta
                            enter_cell = (i, j)

            if enter_cell is None:
                break

            cycle = find_cycle(basic_cells, enter_cell, num_sources, num_dests)
            if not cycle:
                break

            sub_cells = cycle[1::2]
            add_cells = cycle[0::2]
            min_flow = min(allocation[r][c] for r, c in sub_cells)

            for r, c in add_cells:
                allocation[r][c] += min_flow
            for r, c in sub_cells:
                allocation[r][c] -= min_flow

            basic_cells.append(enter_cell)
            removed = False
            for cell in sub_cells:
                if abs(allocation[cell[0]][cell[1]]) < 1e-9:
                    basic_cells.remove(cell)
                    removed = True
                    break
            if not removed:
                basic_cells.remove(sub_cells[0])

        total_cost = 0.0
        for i in range(num_sources):
            for j in range(num_dests):
                total_cost += allocation[i][j] * costs[i][j]

        final_allocation = []
        for i in range(len(supply_orig)):
            row_alloc = []
            for j in range(len(demand_orig)):
                row_alloc.append(allocation[i][j])
            final_allocation.append(row_alloc)

        return final_allocation, total_cost

    def forms_cycle(cells, num_rows, num_cols):
        adj = {f"R{i}": [] for i in range(num_rows)}
        for j in range(num_cols):
            adj[f"C{j}"] = []
        for i, j in cells:
            adj[f"R{i}"].append(f"C{j}")
            adj[f"C{j}"].append(f"R{i}")

        visited = set()
        def dfs(u, parent):
            visited.add(u)
            for v in adj[u]:
                if v != parent:
                    if v in visited:
                        return True
                    if dfs(v, u):
                        return True
            return False

        for u in adj:
            if u not in visited:
                if dfs(u, None):
                    return True
        return False

    def find_cycle(basic_cells, enter_cell, num_rows, num_cols):
        cells = basic_cells + [enter_cell]
        adj = {f"R{i}": [] for i in range(num_rows)}
        for j in range(num_cols):
            adj[f"C{j}"] = []
        for i, j in cells:
            adj[f"R{i}"].append((i, j))
            adj[f"C{j}"].append((i, j))

        pruned = True
        while pruned:
            pruned = False
            for node in list(adj.keys()):
                if len(adj[node]) == 1: # Fixed: only prune when degree is exactly 1
                    for cell in list(adj[node]):
                        r, c = cell
                        other = f"C{c}" if node == f"R{r}" else f"R{r}"
                        if cell in adj[other]:
                            adj[other].remove(cell)
                    adj[node] = []
                    pruned = True

        cycle_cells = []
        for node in adj:
            for cell in adj[node]:
                if cell not in cycle_cells:
                    cycle_cells.append(cell)

        ordered_cycle = [enter_cell]
        curr = enter_cell
        curr_is_row = True
        while len(ordered_cycle) < len(cycle_cells):
            r_curr, c_curr = curr
            found = False
            for cell in cycle_cells:
                if cell not in ordered_cycle:
                    if curr_is_row and cell[0] == r_curr:
                        ordered_cycle.append(cell)
                        curr = cell
                        curr_is_row = False
                        found = True
                        break
                    elif not curr_is_row and cell[1] == c_curr:
                        ordered_cycle.append(cell)
                        curr = cell
                        curr_is_row = True
                        found = True
                        break
            if not found:
                break
        return ordered_cycle


    # =====================
    # ALGORITHME SIMPLEXE (ECONOMIC DISPATCH)
    # =====================

    def simplex_economic_dispatch(generators, demand):
        """
        Minimise le coût total de production d'énergie.
        Modèle PL sous forme standard avec Phase I et Phase II.
        """
        n = len(generators)
        num_rows = n + 3
        num_cols = 2 * n + 2
        tableau = [[0.0] * num_cols for _ in range(num_rows)]

        col_a = 2 * n
        col_rhs = 2 * n + 1

        for j in range(n):
            tableau[0][j] = -1.0
        tableau[0][col_rhs] = -demand

        for i in range(n):
            r = i + 1
            tableau[r][i] = 1.0
            tableau[r][n + i] = 1.0
            tableau[r][col_rhs] = generators[i]['capacity']

        for j in range(n):
            tableau[n+1][j] = 1.0
        tableau[n+1][col_a] = 1.0
        tableau[n+1][col_rhs] = demand

        for j in range(n):
            tableau[n+2][j] = generators[j]['cost']
        tableau[n+2][col_rhs] = 0.0

        basic_vars = [0] * (n + 2)
        for i in range(n):
            basic_vars[i + 1] = n + i
        basic_vars[n + 1] = col_a

        def pivot(tab, r_pivot, c_pivot):
            pivot_val = tab[r_pivot][c_pivot]
            for col in range(len(tab[0])):
                tab[r_pivot][col] /= pivot_val
            for row in range(len(tab)):
                if row != r_pivot:
                    factor = tab[row][c_pivot]
                    for col in range(len(tab[0])):
                        tab[row][col] -= factor * tab[r_pivot][col]

        # Phase I
        while True:
            min_coeff = -1e-9
            c_enter = -1
            for col in range(2 * n + 1):
                if tableau[0][col] < min_coeff:
                    min_coeff = tableau[0][col]
                    c_enter = col
            if c_enter == -1:
                break

            min_ratio = float('inf')
            r_leave = -1
            for r in range(1, n + 2):
                val = tableau[r][c_enter]
                if val > 1e-9:
                    ratio = tableau[r][col_rhs] / val
                    if ratio < min_ratio:
                        min_ratio = ratio
                        r_leave = r

            if r_leave == -1:
                return "Infeasible", None, None

            pivot(tableau, r_leave, c_enter)
            basic_vars[r_leave] = c_enter

        phase_i_obj = tableau[0][col_rhs]
        if abs(phase_i_obj) > 1e-5:
            return "Infeasible", None, None

        # Phase II
        tableau_p2 = []
        for r in range(1, n + 2):
            row_data = tableau[r][:col_a] + [tableau[r][col_rhs]]
            tableau_p2.append(row_data)
        row_data = tableau[n+2][:col_a] + [tableau[n+2][col_rhs]]
        tableau_p2.append(row_data)

        col_rhs_p2 = 2 * n
        basic_vars_p2 = basic_vars[1:]

        for r in range(n + 1):
            b_var = basic_vars_p2[r]
            coeff = tableau_p2[n + 1][b_var]
            if abs(coeff) > 1e-9:
                for col in range(len(tableau_p2[0])):
                    tableau_p2[n + 1][col] -= coeff * tableau_p2[r][col]

        while True:
            min_coeff = -1e-9
            c_enter = -1
            for col in range(2 * n):
                if tableau_p2[n + 1][col] < min_coeff:
                    min_coeff = tableau_p2[n + 1][col]
                    c_enter = col
            if c_enter == -1:
                break

            min_ratio = float('inf')
            r_leave = -1
            for r in range(n + 1):
                val = tableau_p2[r][c_enter]
                if val > 1e-9:
                    ratio = tableau_p2[r][col_rhs_p2] / val
                    if ratio < min_ratio:
                        min_ratio = ratio
                        r_leave = r

            if r_leave == -1:
                return "Unbounded", None, None

            pivot(tableau_p2, r_leave, c_enter)
            basic_vars_p2[r_leave] = c_enter

        optimal_cost = -tableau_p2[n + 1][col_rhs_p2]
        power_allocation = [0.0] * n
        for r in range(n + 1):
            b_var = basic_vars_p2[r]
            if b_var < n:
                power_allocation[b_var] = tableau_p2[r][col_rhs_p2]

        return "Optimal", optimal_cost, power_allocation


    # =====================
    # LOGIQUE ET PARSING DES GRILLES DE CONFIGURATION
    # =====================

    def parse_graph():
        """Construit un objet networkx.Graph depuis le Treeview."""
        G = nx.Graph()
        items = graph_tree.get_children()
        if not items:
            raise ValueError("Le tableau de liaisons est vide. Veuillez ajouter des lignes.")
        for item in items:
            values = graph_tree.item(item, 'values')
            u, v = values[0], values[1]
            try:
                w = float(values[2])
                c = float(values[3])
            except ValueError:
                raise ValueError("L'impédance et la capacité doivent être des valeurs numériques.")
            G.add_edge(u, v, weight=w, capacity=c)
        return G

    def get_graph_nodes():
        G = parse_graph()
        src = graph_src_entry.get().strip()
        dst = graph_dst_entry.get().strip()
        if not src or not dst:
            raise ValueError("Veuillez renseigner les nœuds de départ et d'arrivée.")
        if src not in G.nodes:
            raise ValueError(f"Le nœud de départ '{src}' n'existe pas dans le graphe.")
        if dst not in G.nodes:
            raise ValueError(f"Le nœud d'arrivée '{dst}' n'existe pas dans le graphe.")
        return G, src, dst

    def get_transport_inputs():
        if not transport_entries:
            raise ValueError("Le tableau de transport n'est pas généré. Cliquez sur 'Créer Table'.")
        m = len(transport_entries)
        n = len(transport_entries[0])
        costs = []
        for i in range(m):
            row = []
            for j in range(n):
                val = transport_entries[i][j].get().strip()
                if not val:
                    raise ValueError(f"Coût C{i+1},{j+1} manquant.")
                row.append(float(val))
            costs.append(row)
        supply = []
        for i in range(m):
            val = supply_entries[i].get().strip()
            if not val:
                raise ValueError(f"Offre S{i+1} manquante.")
            supply.append(float(val))
        demand = []
        for j in range(n):
            val = demand_entries[j].get().strip()
            if not val:
                raise ValueError(f"Demande D{j+1} manquante.")
            demand.append(float(val))
            
        sum_s = sum(supply)
        sum_d = sum(demand)
        if abs(sum_s - sum_d) > 1e-9:
            raise ValueError(
                f"Le problème de transport n'est pas équilibré !\n"
                f"Somme des Offres = {sum_s}  |  Somme des Demandes = {sum_d}\n"
                f"Condition requise : Σ offres = Σ demandes"
            )
            
        return supply, demand, costs


    def get_simplex_inputs():
        """Retourne des générateurs par défaut (codés en dur)."""
        demand = 80.0
        generators = [
            {'name': 'Gen1', 'cost': 2.0, 'capacity': 50.0},
            {'name': 'Gen2', 'cost': 3.0, 'capacity': 40.0},
            {'name': 'Gen3', 'cost': 5.0, 'capacity': 30.0},
        ]
        return generators, demand

    def log_console(title, message, is_error=False):

        console.configure(state='normal')
        console.delete('1.0', tk.END)
        header = "❌ ERREUR" if is_error else "⚡ SUCCÈS"
        console.insert(tk.END, f"==================================================\n")
        console.insert(tk.END, f" {header} : {title.upper()}\n")
        console.insert(tk.END, f"==================================================\n\n")
        if is_error:
            console.insert(tk.END, message, "error")
        else:
            console.insert(tk.END, message)
        console.configure(state='disabled')

    # =====================
    # ACTIONS DU PROGRAMME
    # =====================

    # Actions Graph
    def action_dijkstra():
        try:
            G, src, dst = get_graph_nodes()
            path = nx.dijkstra_path(G, src, dst)
            cost = nx.dijkstra_path_length(G, src, dst)
            output = f"Chemin optimal trouvé (Dijkstra) :\n\n"
            output += " -> ".join(path) + "\n\n"
            output += f"Impédance / Coût Total : {cost:.2f} ohms"
            log_console("Dijkstra", output)
        except nx.NetworkXNoPath:
            log_console("Dijkstra", f"Aucun chemin n'existe entre '{src}' et '{dst}'.", is_error=True)
        except Exception as e:
            log_console("Dijkstra", str(e), is_error=True)

    def action_bellman():
        try:
            G, src, dst = get_graph_nodes()
            path = nx.bellman_ford_path(G, src, dst)
            cost = nx.bellman_ford_path_length(G, src, dst)
            output = f"Chemin optimal trouvé (Bellman-Ford) :\n\n"
            output += " -> ".join(path) + "\n\n"
            output += f"Impédance / Coût Total : {cost:.2f} ohms"
            log_console("Bellman-Ford", output)
        except nx.NetworkXNoPath:
            log_console("Bellman-Ford", f"Aucun chemin n'existe entre '{src}' et '{dst}'.", is_error=True)
        except Exception as e:
            log_console("Bellman-Ford", str(e), is_error=True)

    def action_kruskal():
        try:
            G = parse_graph()
            mst = nx.minimum_spanning_tree(G)
            edges = list(mst.edges(data=True))
            total_w = sum(d.get('weight', 1.0) for u, v, d in edges)

            output = f"Arbre Couvrant Minimum (Kruskal) :\n"
            output += f"Connectivité optimisée globale.\n\n"
            output += f"Liaisons sélectionnées :\n"
            for u, v, d in edges:
                output += f"  - {u} <---> {v} (Poids: {d.get('weight', 1.0)})\n"
            output += f"\nPoids global minimal : {total_w:.2f}"
            log_console("Kruskal (MST)", output)
        except Exception as e:
            log_console("Kruskal", str(e), is_error=True)

    def action_ford_fulkerson():
        try:
            G, src, dst = get_graph_nodes()
            DG = nx.DiGraph()
            for u, v, d in G.edges(data=True):
                cap = d.get('capacity', 10.0)
                DG.add_edge(u, v, capacity=cap)
                DG.add_edge(v, u, capacity=cap)

            flow_value, flow_dict = nx.maximum_flow(DG, src, dst)

            output = f"Flux de puissance maximal (Ford-Fulkerson) :\n"
            output += f"Générateur source : {src}  --->  Point de distribution : {dst}\n\n"
            output += f"Capacité totale maximale transmissible : {flow_value:.2f} MW\n\n"
            output += f"Distribution effective du flux par ligne :\n"

            for u in sorted(flow_dict.keys()):
                for v, val in sorted(flow_dict[u].items()):
                    if val > 0.0:
                        orig_cap = G[u][v]['capacity'] if G.has_edge(u, v) else G[v][u]['capacity']
                        output += f"  - Ligne {u} -> {v} : {val:.1f} / {orig_cap:.1f} MW\n"

            log_console("Ford-Fulkerson", output)
        except nx.NetworkXNoPath:
            log_console("Ford-Fulkerson", f"Aucun canal de transmission entre '{src}' et '{dst}'.", is_error=True)
        except Exception as e:
            log_console("Ford-Fulkerson", str(e), is_error=True)

    def action_welsh_powell():
        try:
            G = parse_graph()

            # 1. Calculer les degrés
            degrees = dict(G.degree())

            # 2. Trier les nœuds par degré décroissant (et ordre alphabétique en cas d'égalité)
            sorted_nodes = sorted(G.nodes(), key=lambda x: (-degrees[x], x))

            # 3. Algorithme de coloration de Welsh-Powell
            coloring = {}
            color_steps = []
            current_color = 0

            color_names = ["Bleu ciel", "Vert émeraude", "Rose", "Jaune d'or", "Violet", "Rouge", "Turquoise", "Corail", "Limette", "Bleu roi"]

            while len(coloring) < len(G.nodes()):
                colored_in_this_step = []
                for node in sorted_nodes:
                    if node not in coloring:
                        # Vérifier si le nœud est adjacent à un nœud déjà coloré avec current_color dans cette étape
                        is_adjacent = False
                        for neighbor in G.neighbors(node):
                            if neighbor in colored_in_this_step:
                                is_adjacent = True
                                break
                        if not is_adjacent:
                            coloring[node] = current_color
                            colored_in_this_step.append(node)

                c_name = color_names[current_color % len(color_names)]
                color_steps.append(f"  - Canal {current_color + 1} ({c_name}) : Nœud(s) {', '.join(sorted(colored_in_this_step))}")
                current_color += 1

            unique_colors = current_color

            # Préparer le texte pour la console
            output = f"Algorithme Welsh-Powell (Coloration Réseau) :\n"
            output += f"Application : Allocation de fréquences/canaux sans interférence.\n\n"

            output += f"1. Degrés des nœuds :\n"
            for node in sorted(G.nodes()):
                output += f"  - Noeud {node} : Degré {degrees[node]}\n"

            output += f"\n2. Ordre de traitement (degré décroissant) :\n"
            output += f"  " + " -> ".join(sorted_nodes) + "\n\n"

            output += f"3. Étapes de coloration :\n"
            output += "\n".join(color_steps) + "\n\n"

            output += f"4. Résumé de l'allocation :\n"
            for node in sorted(coloring.keys()):
                output += f"  - Noeud {node} : Canal {coloring[node] + 1}\n"

            log_console("Welsh-Powell", output)

            # Coloration visuelle du graphe
            pos = nx.spring_layout(G)
            color_palette = [
                "#38bdf8", "#34d399", "#f472b6", "#fbbf24", "#a78bfa", 
                "#f87171", "#2dd4bf", "#fb7185", "#a3e635", "#60a5fa"
            ]

            node_colors = []
            for node in G.nodes():
                color_idx = coloring.get(node, 0) % len(color_palette)
                node_colors.append(color_palette[color_idx])

            weights = nx.get_edge_attributes(G, 'weight')
            capacities = nx.get_edge_attributes(G, 'capacity')
            edge_labels = {}
            for u, v in G.edges():
                w = weights.get((u, v), 1.0)
                c = capacities.get((u, v), 10.0)
                edge_labels[(u, v)] = f"w:{w}, c:{c}"

            plt.figure("Welsh-Powell Coloring - Smart Grid", figsize=(8, 6))
            nx.draw(G, pos,
                    with_labels=True,
                    node_color=node_colors,
                    node_size=1500,
                    font_weight="bold",
                    font_color="black",
                    edge_color="#cbd5e1",
                    width=2)
            nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
            plt.title(f"Coloration Welsh-Powell ({unique_colors} Canaux requis)", fontsize=11, fontweight="bold")
            plt.show()
        except Exception as e:
            log_console("Welsh-Powell", str(e), is_error=True)

    def action_show_graph():
        try:
            G = parse_graph()
            pos = nx.spring_layout(G)
            weights = nx.get_edge_attributes(G, 'weight')
            capacities = nx.get_edge_attributes(G, 'capacity')

            edge_labels = {}
            for u, v in G.edges():
                w = weights.get((u, v), 1.0)
                c = capacities.get((u, v), 10.0)
                edge_labels[(u, v)] = f"w:{w}, c:{c}"

            plt.figure("Visualisation Smart Grid", figsize=(8, 6))
            nx.draw(G, pos,
                    with_labels=True,
                    node_color="#0ea5e9",
                    node_size=1500,
                    font_weight="bold",
                    font_color="white",
                    edge_color="#64748b",
                    width=2)
            nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
            plt.title("Réseau de distribution (w = impédance, c = capacité max)", fontsize=11, fontweight="bold")
            plt.show()
        except Exception as e:
            log_console("Affichage Graphe", str(e), is_error=True)

    # Actions Transport
    def format_transport_output(method_name, allocation, cost, supply, demand, costs):
        def fmt_val(v):
            if abs(v - round(v)) < 1e-9:
                return str(int(round(v)))
            return f"{v:.1f}"

        m = len(supply)
        n = len(demand)

        table_data = []
        
        # Row 0
        header_row = ["Usine \\ Dest"]
        for j in range(n):
            header_row.append(f"W{j+1}")
        header_row.append("Offre")
        table_data.append(header_row)
        
        # Rows 1..m
        for i in range(m):
            row = [f"F{i+1}"]
            for j in range(n):
                c_val = costs[i][j]
                a_val = allocation[i][j]
                if a_val > 0.001:
                    row.append(f"{fmt_val(c_val)} ({fmt_val(a_val)})")
                else:
                    row.append(f"{fmt_val(c_val)} ( - )")
            row.append(fmt_val(supply[i]))
            table_data.append(row)
            
        # Row m+1 (Footer)
        footer_row = ["Demande"]
        for j in range(n):
            footer_row.append(fmt_val(demand[j]))
        
        sum_s = sum(supply)
        sum_d = sum(demand)
        footer_row.append(f"{fmt_val(sum_s)}/{fmt_val(sum_d)}")
        table_data.append(footer_row)
        
        # Calculate column widths
        col_widths = []
        num_cols = n + 2
        for col_idx in range(num_cols):
            max_w = max(len(table_data[row_idx][col_idx]) for row_idx in range(m + 2))
            col_widths.append(max_w)
            
        # Format the table with borders
        output = f"Plan de Transport Optimal ({method_name}) :\n"
        output += f"Coût global minimal du dispatch : {cost:.2f} $\n\n"
        output += f"Tableau des Allocations :\n"
        
        sep = "+" + "+".join("-" * (w + 2) for w in col_widths) + "+"
        
        output += sep + "\n"
        output += "|" + "|".join(f" {table_data[0][col_idx].center(col_widths[col_idx])} " for col_idx in range(num_cols)) + "|\n"
        output += sep + "\n"
        
        for i in range(1, m + 1):
            output += "|" + "|".join(f" {table_data[i][col_idx].center(col_widths[col_idx])} " for col_idx in range(num_cols)) + "|\n"
            output += sep + "\n"
            
        output += "|" + "|".join(f" {table_data[m+1][col_idx].center(col_widths[col_idx])} " for col_idx in range(num_cols)) + "|\n"
        output += sep + "\n"
        
        return output

    def action_nord_ouest():
        try:
            supply, demand, costs = get_transport_inputs()
            alloc, cost = solve_transportation(supply, demand, costs, initial_method="nord_ouest")
            log_console("Nord-Ouest (MODI)", format_transport_output("Nord-Ouest + MODI", alloc, cost, supply, demand, costs))
        except Exception as e:
            log_console("Nord-Ouest", str(e), is_error=True)

    def action_moindre_cout():
        try:
            supply, demand, costs = get_transport_inputs()
            alloc, cost = solve_transportation(supply, demand, costs, initial_method="moindre_cout")
            log_console("Moindre Coût (MODI)", format_transport_output("Moindre Coût + MODI", alloc, cost, supply, demand, costs))
        except Exception as e:
            log_console("Moindre Coût", str(e), is_error=True)

    def action_potentiel_metra():
        try:
            supply, demand, costs = get_transport_inputs()
            alloc, cost = solve_transportation(supply, demand, costs, initial_method="moindre_cout")
            output = format_transport_output("MODI / Méthode des Potentiels de Transport", alloc, cost, supply, demand, costs)
            output += "\n\nNote: MODI (Modified Distribution) est la méthode d'optimisation par excellence de la distribution d'énergie."
            log_console("Potentiel Métra (MODI)", output)
        except Exception as e:
            log_console("Potentiel Métra", str(e), is_error=True)

    # General Simplex Solver Algorithm
    def solve_simplex_general(c_orig, A_orig, b_orig, relations, is_max=True):
        nv = len(c_orig)
        nc = len(b_orig)
        
        c = [val if is_max else -val for val in c_orig]
        A = [row[:] for row in A_orig]
        b = b_orig[:]
        rels = relations[:]
        
        # Ensure RHS is positive
        for i in range(nc):
            if b[i] < 0:
                b[i] = -b[i]
                rels[i] = '<=' if rels[i] == '>=' else ('>=' if rels[i] == '<=' else '=')
                A[i] = [-val for val in A[i]]
                
        # Variable names
        var_names = [f"X{j+1}" for j in range(nv)]
        basis = []
        for i in range(nc):
            if rels[i] == '<=':
                var_names.append(f"S{i+1}")
                basis.append(f"S{i+1}")
            elif rels[i] == '>=':
                var_names.append(f"E{i+1}")
                var_names.append(f"A{i+1}")
                basis.append(f"A{i+1}")
            elif rels[i] == '=':
                var_names.append(f"A{i+1}")
                basis.append(f"A{i+1}")
                
        num_total_vars = len(var_names)
        col_map = {name: idx for idx, name in enumerate(var_names)}
        
        has_artificial = any(name.startswith('A') for name in var_names)
        num_rows = nc + (2 if has_artificial else 1)
        num_cols = num_total_vars + 1
        
        tableau = [[0.0] * num_cols for _ in range(num_rows)]
        
        # Fill constraints
        for i in range(nc):
            for j in range(nv):
                tableau[i][j] = A[i][j]
            if rels[i] == '<=':
                tableau[i][col_map[f"S{i+1}"]] = 1.0
            elif rels[i] == '>=':
                tableau[i][col_map[f"E{i+1}"]] = -1.0
                tableau[i][col_map[f"A{i+1}"]] = 1.0
            elif rels[i] == '=':
                tableau[i][col_map[f"A{i+1}"]] = 1.0
            tableau[i][-1] = b[i]
            
        # Z Row
        for j in range(nv):
            tableau[nc][j] = -c[j]
        tableau[nc][-1] = 0.0
        
        # W Row (Phase I)
        if has_artificial:
            w_row = nc + 1
            for name in var_names:
                if name.startswith('A'):
                    tableau[w_row][col_map[name]] = 1.0
                    
            for i in range(nc):
                if basis[i].startswith('A'):
                    for col in range(num_cols):
                        tableau[w_row][col] -= tableau[i][col]
                        
        iteration_tableaus = []
        
        def format_tableau(tab, basis_vars, step_title):
            out = f"=== {step_title} ===\n"
            hdr = f"{'Base':<8}" + "".join(f"{var_names[j]:<10}" for j in range(len(var_names))) + f"{'RHS':<10}\n"
            out += hdr
            out += "-" * len(hdr) + "\n"
            for row_idx in range(nc):
                row_str = f"{basis_vars[row_idx]:<8}" + "".join(f"{tab[row_idx][j]:<10.2f}" for j in range(num_cols))
                out += row_str + "\n"
            out += "-" * len(hdr) + "\n"
            z_str = f"{'Z':<8}" + "".join(f"{tab[nc][j]:<10.2f}" for j in range(num_cols))
            out += z_str + "\n"
            if has_artificial and len(tab) > nc + 1:
                w_str = f"{'W':<8}" + "".join(f"{tab[nc+1][j]:<10.2f}" for j in range(num_cols))
                out += w_str + "\n"
            out += "\n"
            return out
            
        def pivot(tab, pr, pc):
            pval = tab[pr][pc]
            for col in range(num_cols):
                tab[pr][col] /= pval
            for row_idx in range(len(tab)):
                if row_idx != pr:
                    factor = tab[row_idx][pc]
                    for col in range(num_cols):
                        tab[row_idx][col] -= factor * tab[pr][col]
                        
        # Phase I
        if has_artificial:
            w_row = nc + 1
            iteration_tableaus.append(format_tableau(tableau, basis, "Phase I - Initial"))
            
            while True:
                c_enter = -1
                min_val = -1e-9
                for j in range(num_cols - 1):
                    if tableau[w_row][j] < min_val:
                        min_val = tableau[w_row][j]
                        c_enter = j
                        
                if c_enter == -1:
                    break
                    
                r_leave = -1
                min_ratio = float('inf')
                for i in range(nc):
                    val = tableau[i][c_enter]
                    if val > 1e-9:
                        ratio = tableau[i][-1] / val
                        if ratio < min_ratio:
                            min_ratio = ratio
                            r_leave = i
                            
                if r_leave == -1:
                    return "Non bornée (Phase I)", None, None, iteration_tableaus
                    
                pivot(tableau, r_leave, c_enter)
                basis[r_leave] = var_names[c_enter]
                iteration_tableaus.append(format_tableau(tableau, basis, f"Phase I - Pivot: {var_names[c_enter]} entre en base"))
                
            if abs(tableau[w_row][-1]) > 1e-5:
                return "Non réalisable (Phase I)", None, None, iteration_tableaus
                
            # Transition to Phase II
            p2_var_names = [name for name in var_names if not name.startswith('A')]
            p2_num_cols = len(p2_var_names) + 1
            p2_col_map = {name: idx for idx, name in enumerate(p2_var_names)}
            
            p2_tableau = [[0.0] * p2_num_cols for _ in range(nc + 1)]
            for i in range(nc + 1):
                for name in p2_var_names:
                    p2_tableau[i][p2_col_map[name]] = tableau[i][col_map[name]]
                p2_tableau[i][-1] = tableau[i][-1]
                
            tableau = p2_tableau
            var_names = p2_var_names
            col_map = p2_col_map
            num_cols = p2_num_cols
            has_artificial = False
            
            # Eliminate basic variables from Z row
            for i in range(nc):
                basic_name = basis[i]
                b_col = col_map[basic_name]
                coeff = tableau[nc][b_col]
                if abs(coeff) > 1e-9:
                    for col in range(num_cols):
                        tableau[nc][col] -= coeff * tableau[i][col]
                        
        # Phase II
        z_row = nc
        iteration_tableaus.append(format_tableau(tableau, basis, "Phase II - Initial"))
        
        while True:
            c_enter = -1
            min_val = -1e-9
            for j in range(num_cols - 1):
                if tableau[z_row][j] < min_val:
                    min_val = tableau[z_row][j]
                    c_enter = j
                    
            if c_enter == -1:
                break
                
            r_leave = -1
            min_ratio = float('inf')
            for i in range(nc):
                val = tableau[i][c_enter]
                if val > 1e-9:
                    ratio = tableau[i][-1] / val
                    if ratio < min_ratio:
                        min_ratio = ratio
                        r_leave = i
                        
            if r_leave == -1:
                return "Non bornée", None, None, iteration_tableaus
                
            pivot(tableau, r_leave, c_enter)
            basis[r_leave] = var_names[c_enter]
            iteration_tableaus.append(format_tableau(tableau, basis, f"Phase II - Pivot: {var_names[c_enter]} entre en base"))
            
        sol = {name: 0.0 for name in var_names}
        for i in range(nc):
            sol[basis[i]] = tableau[i][-1]
            
        final_Z = tableau[z_row][-1]
        actual_Z = final_Z if is_max else -final_Z
        
        return "Optimale", actual_Z, sol, iteration_tableaus

    def action_simplexe_general():
        try:
            if not simplex_c_entries:
                raise ValueError("Le tableau du simplexe n'est pas généré. Cliquez sur 'Créer Table'.")
                
            nv = len(simplex_c_entries)
            nc = len(simplex_b_entries)
            
            c_vals = []
            for j in range(nv):
                val = simplex_c_entries[j].get().strip()
                if not val:
                    raise ValueError(f"Coefficient C{j+1} manquant.")
                c_vals.append(float(val))
                
            A_vals = []
            rels = []
            b_vals = []
            for i in range(nc):
                row = []
                for j in range(nv):
                    val = simplex_a_entries[i][j].get().strip()
                    if not val:
                        raise ValueError(f"Coefficient A{i+1}{j+1} manquant.")
                    row.append(float(val))
                A_vals.append(row)
                
                rel = simplex_rel_combos[i].get()
                if not rel:
                    raise ValueError(f"Relation pour contrainte C{i+1} manquante.")
                rels.append(rel)
                
                b_val = simplex_b_entries[i].get().strip()
                if not b_val:
                    raise ValueError(f"Valeur de B pour contrainte C{i+1} manquante.")
                b_vals.append(float(b_val))
                
            is_max = (simplex_opt_type.get() == "Maximiser")
            
            status, z_val, sol, tableaus = solve_simplex_general(c_vals, A_vals, b_vals, rels, is_max)
            
            # --- FORMULATION D'AFFICHAGE DES EQUATIONS ---
            lp_str = "Méthode/ Algorithme du Simplexe :\n\n"
            opt_str = "Max" if is_max else "Min"
            
            obj_terms = []
            for j in range(nv):
                coeff = c_vals[j]
                coeff_disp = int(coeff) if coeff == int(coeff) else coeff
                
                # S'assurer d'un affichage correct des signes
                if j == 0:
                    obj_terms.append(f"{coeff_disp}X{j+1}")
                else:
                    if coeff >= 0:
                        obj_terms.append(f"+ {coeff_disp}X{j+1}")
                    else:
                        obj_terms.append(f"- {abs(coeff_disp)}X{j+1}")
            
            lp_str += f"{opt_str} Z = " + " ".join(obj_terms) + "\n\n"
            
            for i in range(nc):
                con_terms = []
                for j in range(nv):
                    coeff = A_vals[i][j]
                    coeff_disp = int(coeff) if coeff == int(coeff) else coeff
                    if j == 0:
                        con_terms.append(f"{coeff_disp}X{j+1}")
                    else:
                        if coeff >= 0:
                            con_terms.append(f"+ {coeff_disp}X{j+1}")
                        else:
                            con_terms.append(f"- {abs(coeff_disp)}X{j+1}")
                
                rel_sign = rels[i]
                if rel_sign == "<=":
                    rel_sign_disp = "≤"
                elif rel_sign == ">=":
                    rel_sign_disp = "≥"
                else:
                    rel_sign_disp = "="
                
                b_val_disp = int(b_vals[i]) if b_vals[i] == int(b_vals[i]) else b_vals[i]
                lp_str += f"    " + " ".join(con_terms) + f" {rel_sign_disp} {b_val_disp}\n"
                
            non_neg_vars = ", ".join([f"X{j+1}" for j in range(nv)])
            lp_str += f"    {non_neg_vars} ≥ 0\n\n"
            lp_str += "--------------------------------------------------\n\n"
            
            output = lp_str
            output += f"Résolution du Simplexe (Général) :\n"
            output += f"Statut : {status.upper()}\n\n"
            if status == "Optimale":
                output += f"Z Optimal = {z_val:.4f}\n\n"
                output += "Variables de décision :\n"
                for j in range(nv):
                    name = f"X{j+1}"
                    val = sol.get(name, 0.0)
                    output += f"  - {name} = {val:.4f}\n"
                
                extra_vars = [name for name in sol if not name.startswith('X')]
                if extra_vars:
                    output += "\nVariables d'écart / surplus :\n"
                    for name in sorted(extra_vars):
                        val = sol[name]
                        output += f"  - {name} = {val:.4f}\n"
                        
                output += "\n=== DÉTAILS DU TABLEAU ET DES ITÉRATIONS ===\n\n"
                output += "".join(tableaus)
            else:
                output += f"Impossible d'optimiser : {status}\n"
                output += "\n=== DÉTAILS DU TABLEAU ET DES ITÉRATIONS ===\n\n"
                output += "".join(tableaus)
                
            log_console("Simplexe", output)
        except Exception as e:
            log_console("Simplexe", str(e), is_error=True)

    # Actions Simplex
    def action_simplexe():
        try:
            generators, demand = get_simplex_inputs()
            status, cost, allocation = simplex_economic_dispatch(generators, demand)

            if status != "Optimal":
                log_console("Simplexe (Economic Dispatch)", f"Statut : Non Réalisable / Infeasible\nLa charge demandée de {demand:.1f} MW dépasse la capacité totale de production ou n'a pas de solution.", is_error=True)
                return

            output = f"Optimisation de Production (Algorithme Simplexe) :\n"
            output += f"Statut : OPTIMAL\n"
            output += f"Coût total de génération horaire : {cost:.2f} $/h\n\n"
            output += f"Puissance allouée aux centrales pour une demande de {demand:.1f} MW :\n\n"

            output += f"  {'Centrale':<15} | {'Production (MW)':<18} | {'Capacité Max (MW)':<18} | {'Coût ($/MWh)':<12}\n"
            output += "  " + "-" * 72 + "\n"
            for i, gen in enumerate(generators):
                val = allocation[i]
                output += f"  {gen['name']:<15} | {val:<18.2f} | {gen['capacity']:<18.2f} | {gen['cost']:<12.2f}\n"

            log_console("Simplexe (Economic Dispatch)", output)
        except Exception as e:
            log_console("Simplexe", str(e), is_error=True)


    # =====================
    # INTERFACE GRAPHIQUE (TKINTER)
    # =====================

    # Scrollable Frame Helper
    class ScrollableFrame(tk.Frame):
        def __init__(self, container, *args, **kwargs):
            super().__init__(container, *args, **kwargs)
            self.canvas = tk.Canvas(self, bg=container.cget("bg"), highlightthickness=0)
            self.scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
            self.scrollable_frame = tk.Frame(self.canvas, bg=container.cget("bg"))
            
            self.scrollable_frame.bind(
                "<Configure>",
                lambda e: self.canvas.configure(
                    scrollregion=self.canvas.bbox("all")
                )
            )
            
            self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
            self.canvas.configure(yscrollcommand=self.scrollbar.set)
            
            self.canvas.pack(side="left", fill="both", expand=True)
            self.scrollbar.pack(side="right", fill="y")

    root = tk.Tk()
    root.title("Smart Grid Optimization System")
    root.geometry("1150x740")
    root.configure(bg="#f1f5f9")

    # Palette de couleurs moderne
    BG_DARK = "#f1f5f9"
    BG_CARD = "#ffffff"
    BG_CONSOLE = "#ffffff"
    TEXT_LIGHT = "#0f172a"
    TEXT_MUTED = "#64748b"
    ACCENT_BLUE = "#2563eb"
    ACCENT_GREEN = "#16a34a"
    ACCENT_HOVER = "#1d4ed8"

    # Configuration du style ttk pour le tableau (Treeview)
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview",
                    background=BG_CARD,
                    foreground=TEXT_LIGHT,
                    fieldbackground=BG_CARD,
                    rowheight=24,
                    font=("Segoe UI", 9))
    style.map("Treeview",
              background=[('selected', ACCENT_BLUE)],
              foreground=[('selected', 'white')])
    style.configure("Treeview.Heading",
                    background=BG_DARK,
                    foreground=TEXT_LIGHT,
                    relief="flat",
                    font=("Segoe UI", 9, "bold"))

    # En-tête de l'application
    header_frame = tk.Frame(root, bg=BG_DARK, height=60)
    header_frame.pack(fill="x", side="top", padx=20, pady=10)

    title_label = tk.Label(header_frame,
        text="Smart Grid Optimization System ⚡",
        bg=BG_DARK, fg=ACCENT_BLUE,
        font=("Segoe UI", 16, "bold"))
    title_label.pack(side="left")

    author_label = tk.Label(header_frame,
        text=f"Réalisé par : {NOM}",
        bg=BG_DARK, fg=TEXT_LIGHT,
        font=("Segoe UI", 10, "italic"))
    author_label.pack(side="right", pady=5)

    # Zone principale (Deux Colonnes)
    main_frame = tk.Frame(root, bg=BG_DARK)
    main_frame.pack(fill="both", expand=True, padx=20, pady=10)

    # Colonne Gauche : Configuration des Algorithmes
    left_panel = tk.Frame(main_frame, bg=BG_CARD, width=480, bd=1, relief="flat")
    left_panel.pack(fill="both", side="left", expand=False, padx=(0, 10), pady=0)
    left_panel.pack_propagate(False)

    label_style = {"bg": BG_CARD, "fg": TEXT_LIGHT, "font": ("Segoe UI", 9)}
    entry_style = {"bg": BG_DARK, "fg": TEXT_LIGHT, "insertbackground": "black", "relief": "flat", "font": ("Segoe UI", 9)}

    # TABS NAVIGATION AT THE TOP OF LEFT PANEL
    tabs_frame = tk.Frame(left_panel, bg=BG_CARD)
    tabs_frame.pack(fill="x", side="top", padx=10, pady=10)
    
    graph_tab_frame = tk.Frame(left_panel, bg=BG_CARD)
    ro_tab_frame = tk.Frame(left_panel, bg=BG_CARD)
    
    transport_tab_frame = tk.Frame(ro_tab_frame, bg=BG_CARD)
    simplex_tab_frame = tk.Frame(ro_tab_frame, bg=BG_CARD)
    
    def select_tab(tab):
        graph_tab_frame.pack_forget()
        ro_tab_frame.pack_forget()
        
        btn_tab_graph.config(bg=BG_DARK, fg=TEXT_MUTED)
        btn_tab_ro.config(bg=BG_DARK, fg=TEXT_MUTED)
        
        if tab == "graph":
            graph_tab_frame.pack(fill="both", expand=True, padx=10, pady=5)
            btn_tab_graph.config(bg=ACCENT_BLUE, fg="white")
        elif tab == "ro":
            ro_tab_frame.pack(fill="both", expand=True, padx=10, pady=5)
            btn_tab_ro.config(bg=ACCENT_BLUE, fg="white")

    btn_tab_graph = tk.Button(tabs_frame, text="Graphe / Réseau", font=("Segoe UI", 9, "bold"),
                              bg=BG_DARK, fg=TEXT_MUTED, activebackground=ACCENT_BLUE, activeforeground="white",
                              relief="flat", cursor="hand2", command=lambda: select_tab("graph"))
    btn_tab_graph.pack(side="left", fill="x", expand=True, padx=2)

    btn_tab_ro = tk.Button(tabs_frame, text="Recherche Opérationnelle", font=("Segoe UI", 9, "bold"),
                            bg=BG_DARK, fg=TEXT_MUTED, activebackground=ACCENT_BLUE, activeforeground="white",
                            relief="flat", cursor="hand2", command=lambda: select_tab("ro"))
    btn_tab_ro.pack(side="left", fill="x", expand=True, padx=2)

    # Sub-tabs for Recherche Opérationnelle
    ro_sub_tabs_frame = tk.Frame(ro_tab_frame, bg=BG_CARD)
    ro_sub_tabs_frame.pack(fill="x", side="top", padx=10, pady=(5, 10))

    def select_ro_sub_tab(sub_tab):
        transport_tab_frame.pack_forget()
        simplex_tab_frame.pack_forget()
        btn_sub_trans.config(bg=BG_DARK, fg=TEXT_MUTED)
        btn_sub_simplex.config(bg=BG_DARK, fg=TEXT_MUTED)
        
        if sub_tab == "transport":
            transport_tab_frame.pack(fill="both", expand=True)
            btn_sub_trans.config(bg=ACCENT_GREEN, fg="white")
        elif sub_tab == "simplex":
            simplex_tab_frame.pack(fill="both", expand=True)
            btn_sub_simplex.config(bg=ACCENT_GREEN, fg="white")

    btn_sub_trans = tk.Button(ro_sub_tabs_frame, text="Transport (MODI)", font=("Segoe UI", 8, "bold"),
                              bg=BG_DARK, fg=TEXT_MUTED, activebackground=ACCENT_GREEN, activeforeground="white",
                              relief="flat", cursor="hand2", command=lambda: select_ro_sub_tab("transport"))
    btn_sub_trans.pack(side="left", fill="x", expand=True, padx=2)

    btn_sub_simplex = tk.Button(ro_sub_tabs_frame, text="Simplexe", font=("Segoe UI", 8, "bold"),
                                bg=BG_DARK, fg=TEXT_MUTED, activebackground=ACCENT_GREEN, activeforeground="white",
                                relief="flat", cursor="hand2", command=lambda: select_ro_sub_tab("simplex"))
    btn_sub_simplex.pack(side="left", fill="x", expand=True, padx=2)

    # ═══════════════════════════════════════════════════
    #  TAB 1: GRAPHE / RÉSEAU
    # ═══════════════════════════════════════════════════
    # -- GÉNÉRATION RAPIDE DE RÉSEAU --
    gen_frame = tk.LabelFrame(graph_tab_frame, text="Génération rapide de réseau", bg=BG_CARD, fg=TEXT_MUTED, font=("Segoe UI", 9, "bold"))
    gen_frame.pack(fill="x", pady=(0, 10))

    tk.Label(gen_frame, text="Nb Sommets :", **label_style).grid(row=0, column=0, padx=5, pady=5, sticky="w")
    gen_n_entry = tk.Entry(gen_frame, width=8, **entry_style)
    gen_n_entry.grid(row=0, column=1, padx=5, pady=5)
    gen_n_entry.insert(0, "5")

    tk.Label(gen_frame, text="Départ (Entrée) :", **label_style).grid(row=0, column=2, padx=5, pady=5, sticky="w")
    gen_src_entry = tk.Entry(gen_frame, width=8, **entry_style)
    gen_src_entry.grid(row=0, column=3, padx=5, pady=5)
    gen_src_entry.insert(0, "1")

    tk.Label(gen_frame, text="Arrivée (Sortie) :", **label_style).grid(row=1, column=0, padx=5, pady=5, sticky="w")
    gen_dst_entry = tk.Entry(gen_frame, width=8, **entry_style)
    gen_dst_entry.grid(row=1, column=1, padx=5, pady=5)
    gen_dst_entry.insert(0, "5")

    def quick_generate_network():
        try:
            n = int(gen_n_entry.get().strip())
            src = gen_src_entry.get().strip()
            dst = gen_dst_entry.get().strip()
        except ValueError:
            messagebox.showerror("Erreur", "Veuillez saisir un nombre valide de sommets.")
            return

        if n < 2:
            messagebox.showerror("Erreur", "Le nombre de sommets doit être supérieur ou égal à 2.")
            return

        for item in graph_tree.get_children():
            graph_tree.delete(item)

        import random
        for i in range(1, n):
            w = round(random.uniform(1.0, 10.0), 1)
            c = round(random.uniform(5.0, 20.0), 1)
            graph_tree.insert('', 'end', values=(str(i), str(i+1), w, c))

        if n > 3:
            num_shortcuts = min(n // 2, 8)
            for _ in range(num_shortcuts):
                u = random.randint(1, n - 2)
                v = random.randint(u + 2, n)
                w = round(random.uniform(1.0, 15.0), 1)
                c = round(random.uniform(5.0, 20.0), 1)
                already_exists = False
                for item in graph_tree.get_children():
                    vals = graph_tree.item(item, 'values')
                    if (vals[0] == str(u) and vals[1] == str(v)) or (vals[0] == str(v) and vals[1] == str(u)):
                        already_exists = True
                        break
                if not already_exists:
                    graph_tree.insert('', 'end', values=(str(u), str(v), w, c))

        graph_src_entry.delete(0, tk.END)
        graph_src_entry.insert(0, src if src else "1")
        graph_dst_entry.delete(0, tk.END)
        graph_dst_entry.insert(0, dst if dst else str(n))

    def random_generate_network():
        import random
        n = random.randint(5, 10)
        src = "1"
        dst = str(n)
        gen_n_entry.delete(0, tk.END)
        gen_n_entry.insert(0, str(n))
        gen_src_entry.delete(0, tk.END)
        gen_src_entry.insert(0, src)
        gen_dst_entry.delete(0, tk.END)
        gen_dst_entry.insert(0, dst)
        quick_generate_network()
        log_console("Graphe (Génération Aléatoire)", f"Graphe de {n} sommets généré de manière aléatoire (source={src}, cible={dst}).")

    btn_quick_gen = tk.Button(gen_frame, text="Générer Réseau", bg=ACCENT_BLUE, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", command=quick_generate_network)
    btn_quick_gen.grid(row=1, column=2, padx=5, pady=5, sticky="ew")

    btn_random_gen = tk.Button(gen_frame, text="Générer Aléatoire", bg=ACCENT_GREEN, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", command=random_generate_network)
    btn_random_gen.grid(row=1, column=3, padx=5, pady=5, sticky="ew")

    # Tableau des liaisons
    graph_tree_frame = tk.Frame(graph_tab_frame, bg=BG_CARD)
    graph_tree_frame.pack(fill="both", expand=True, pady=5)

    columns = ('node1', 'node2', 'weight', 'capacity')
    graph_tree = ttk.Treeview(graph_tree_frame, columns=columns, show='headings', height=6)
    graph_tree.heading('node1', text='Nœud A')
    graph_tree.heading('node2', text='Nœud B')
    graph_tree.heading('weight', text='Impédance (Ω)')
    graph_tree.heading('capacity', text='Capacité (MW)')

    graph_tree.column('node1', width=75, anchor='center')
    graph_tree.column('node2', width=75, anchor='center')
    graph_tree.column('weight', width=105, anchor='center')
    graph_tree.column('capacity', width=105, anchor='center')

    tree_scroll = ttk.Scrollbar(graph_tree_frame, orient="vertical", command=graph_tree.yview)
    graph_tree.configure(yscrollcommand=tree_scroll.set)

    graph_tree.pack(side="left", fill="both", expand=True)
    tree_scroll.pack(side="right", fill="y")

    # Formulaire d'ajout
    add_edge_frame = tk.LabelFrame(graph_tab_frame, text="Ajouter une liaison au réseau", bg=BG_CARD, fg=TEXT_MUTED, font=("Segoe UI", 9, "bold"))
    add_edge_frame.pack(fill="x", pady=5)

    tk.Label(add_edge_frame, text="Nœud A :", **label_style).grid(row=0, column=0, padx=5, pady=5, sticky="w")
    add_u_entry = tk.Entry(add_edge_frame, width=8, **entry_style)
    add_u_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(add_edge_frame, text="Nœud B :", **label_style).grid(row=0, column=2, padx=5, pady=5, sticky="w")
    add_v_entry = tk.Entry(add_edge_frame, width=8, **entry_style)
    add_v_entry.grid(row=0, column=3, padx=5, pady=5)

    tk.Label(add_edge_frame, text="Impédance :", **label_style).grid(row=1, column=0, padx=5, pady=5, sticky="w")
    add_w_entry = tk.Entry(add_edge_frame, width=8, **entry_style)
    add_w_entry.grid(row=1, column=1, padx=5, pady=5)
    add_w_entry.insert(0, "1.0")

    tk.Label(add_edge_frame, text="Capacité :", **label_style).grid(row=1, column=2, padx=5, pady=5, sticky="w")
    add_c_entry = tk.Entry(add_edge_frame, width=8, **entry_style)
    add_c_entry.grid(row=1, column=3, padx=5, pady=5)
    add_c_entry.insert(0, "10.0")

    def add_edge_to_tree():
        u = add_u_entry.get().strip().upper()
        v = add_v_entry.get().strip().upper()
        w_str = add_w_entry.get().strip()
        c_str = add_c_entry.get().strip()

        if not u or not v:
            messagebox.showerror("Erreur", "Veuillez saisir les nœuds A et B.")
            return
        try:
            w = float(w_str)
            c = float(c_str)
        except ValueError:
            messagebox.showerror("Erreur", "L'impédance et la capacité doivent être des nombres.")
            return

        graph_tree.insert('', 'end', values=(u, v, w, c))
        add_u_entry.delete(0, tk.END)
        add_v_entry.delete(0, tk.END)

    def delete_selected_edge():
        selected = graph_tree.selection()
        if not selected:
            messagebox.showinfo("Info", "Sélectionnez une ligne dans le tableau pour la supprimer.")
            return
        for item in selected:
            graph_tree.delete(item)

    btn_add_edge = tk.Button(add_edge_frame, text="Ajouter", bg=ACCENT_GREEN, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", command=add_edge_to_tree)
    btn_add_edge.grid(row=0, column=4, rowspan=2, padx=10, pady=5)

    # Saisie rapide de connectivité (ex: A-B, B-C...)
    quick_conn_frame = tk.LabelFrame(graph_tab_frame, text="Saisie rapide de connectivité", bg=BG_CARD, fg=TEXT_MUTED, font=("Segoe UI", 9, "bold"))
    quick_conn_frame.pack(fill="x", pady=5)
    
    tk.Label(quick_conn_frame, text="Liaisons (ex: 1-2, 2-3) :", **label_style).grid(row=0, column=0, padx=5, pady=5, sticky="w")
    quick_conn_entry = tk.Entry(quick_conn_frame, width=22, **entry_style)
    quick_conn_entry.grid(row=0, column=1, padx=5, pady=5)
    
    def add_quick_connectivity():
        val = quick_conn_entry.get().strip()
        if not val:
            return
        # Split by comma or space
        parts = re.split(r'[\s,]+', val)
        added_count = 0
        for part in parts:
            if not part: continue
            m = re.match(r'^([^\-=>:]+)[\-=>:](.+)$', part)
            if m:
                u = m.group(1).strip().upper()
                v = m.group(2).strip().upper()
                if u and v:
                    exists = False
                    for item in graph_tree.get_children():
                        vals = graph_tree.item(item)['values']
                        if (str(vals[0]).upper() == u and str(vals[1]).upper() == v) or (str(vals[0]).upper() == v and str(vals[1]).upper() == u):
                            exists = True
                            break
                    if not exists:
                        graph_tree.insert('', 'end', values=(u, v, 1.0, 10.0))
                        added_count += 1
        quick_conn_entry.delete(0, tk.END)
        if added_count > 0:
            log_console("Graphe (Saisie Rapide)", f"{added_count} liaison(s) ajoutée(s) avec succès (impédance=1.0, capacité=10.0).")
        else:
            messagebox.showwarning("Attention", "Format invalide ou liaison(s) déjà existante(s). Utilisez le format A-B, B-C.")
            
    btn_add_quick_conn = tk.Button(quick_conn_frame, text="Ajouter", bg=ACCENT_BLUE, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", command=add_quick_connectivity)
    btn_add_quick_conn.grid(row=0, column=2, padx=10, pady=5)

    # Suppression et presets
    controls_graph_frame = tk.Frame(graph_tab_frame, bg=BG_CARD)
    controls_graph_frame.pack(fill="x", pady=5)

    btn_del_edge = tk.Button(controls_graph_frame, text="Supprimer sélection", bg="#ef4444", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", command=delete_selected_edge)
    btn_del_edge.pack(side="left", padx=5)

    def load_default_graph():
        for item in graph_tree.get_children():
            graph_tree.delete(item)
        default_edges = [
            ("A", "B", 4.0, 10.0),
            ("A", "C", 2.0, 10.0),
            ("B", "C", 1.0, 10.0),
            ("B", "D", 5.0, 10.0),
            ("C", "D", 8.0, 10.0),
            ("D", "E", 2.0, 10.0)
        ]
        for u, v, w, c in default_edges:
            graph_tree.insert('', 'end', values=(u, v, w, c))

    btn_reset_graph = tk.Button(controls_graph_frame, text="Charger défaut", bg="#64748b", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", command=load_default_graph)
    btn_reset_graph.pack(side="right", padx=5)

    # Source / Cible
    nodes_frame = tk.Frame(graph_tab_frame, bg=BG_CARD)
    nodes_frame.pack(fill="x", pady=5)
    tk.Label(nodes_frame, text="Nœud Source :", **label_style).grid(row=0, column=0, sticky="w", padx=2, pady=2)
    graph_src_entry = tk.Entry(nodes_frame, width=8, **entry_style)
    graph_src_entry.grid(row=0, column=1, sticky="w", padx=5, pady=2)
    graph_src_entry.insert(0, "A")

    tk.Label(nodes_frame, text="Nœud Cible / Récepteur :", **label_style).grid(row=0, column=2, sticky="w", padx=10, pady=2)
    graph_dst_entry = tk.Entry(nodes_frame, width=8, **entry_style)
    graph_dst_entry.grid(row=0, column=3, sticky="w", padx=5, pady=2)
    graph_dst_entry.insert(0, "E")

    load_default_graph()

    # ═══════════════════════════════════════════════════
    #  TAB 2: TRANSPORT (MODI)
    # ═══════════════════════════════════════════════════
    transport_top_frame = tk.Frame(transport_tab_frame, bg=BG_CARD)
    transport_top_frame.pack(fill="x", pady=(0, 10))

    tk.Label(transport_top_frame, text="Nb Sources :", **label_style).grid(row=0, column=0, padx=5, pady=5, sticky="w")
    nb_sources_entry = tk.Entry(transport_top_frame, width=6, **entry_style)
    nb_sources_entry.grid(row=0, column=1, padx=5, pady=5)
    nb_sources_entry.insert(0, "3")

    tk.Label(transport_top_frame, text="Nb Dest :", **label_style).grid(row=0, column=2, padx=5, pady=5, sticky="w")
    nb_dests_entry = tk.Entry(transport_top_frame, width=6, **entry_style)
    nb_dests_entry.grid(row=0, column=3, padx=5, pady=5)
    nb_dests_entry.insert(0, "3")

    transport_scroll = ScrollableFrame(transport_tab_frame, bg=BG_CARD)
    transport_scroll.pack(fill="both", expand=True, pady=5)
    transport_grid_inner = transport_scroll.scrollable_frame

    def generate_transport_table_ui():
        for widget in transport_grid_inner.winfo_children():
            widget.destroy()

        try:
            m = int(nb_sources_entry.get().strip())
            n = int(nb_dests_entry.get().strip())
        except ValueError:
            messagebox.showerror("Erreur", "Dimensions invalides.")
            return

        if m < 1 or n < 1:
            messagebox.showerror("Erreur", "Dimensions doivent être >= 1.")
            return

        tk.Label(transport_grid_inner, text="Coûts", bg=BG_CARD, fg=TEXT_MUTED, font=("Segoe UI", 9, "bold")).grid(row=0, column=0, padx=5, pady=5)
        for j in range(n):
            tk.Label(transport_grid_inner, text=f"D{j+1}", bg=BG_CARD, fg=TEXT_LIGHT, font=("Segoe UI", 9, "bold")).grid(row=0, column=j+1, padx=5, pady=5)
        tk.Label(transport_grid_inner, text="Offre", bg=BG_CARD, fg=ACCENT_BLUE, font=("Segoe UI", 9, "bold")).grid(row=0, column=n+1, padx=5, pady=5)

        global transport_entries, supply_entries, demand_entries
        transport_entries = []
        supply_entries = []
        demand_entries = []

        import random
        supplies, demands = generate_balanced_supply_demand(m, n)

        for i in range(m):
            tk.Label(transport_grid_inner, text=f"S{i+1}", bg=BG_CARD, fg=TEXT_LIGHT, font=("Segoe UI", 9, "bold")).grid(row=i+1, column=0, padx=5, pady=5)
            row_entries = []
            for j in range(n):
                ent = tk.Entry(transport_grid_inner, width=7, **entry_style)
                ent.grid(row=i+1, column=j+1, padx=3, pady=3)
                ent.insert(0, str(float(random.randint(2, 12))))
                row_entries.append(ent)
            transport_entries.append(row_entries)

            sup_ent = tk.Entry(transport_grid_inner, width=7, bg=BG_DARK, fg=ACCENT_BLUE, insertbackground="black", relief="flat", font=("Segoe UI", 9))
            sup_ent.grid(row=i+1, column=n+1, padx=3, pady=3)
            sup_ent.insert(0, str(float(supplies[i])))
            supply_entries.append(sup_ent)

        tk.Label(transport_grid_inner, text="Demande", bg=BG_CARD, fg=ACCENT_BLUE, font=("Segoe UI", 9, "bold")).grid(row=m+1, column=0, padx=5, pady=5)
        for j in range(n):
            dem_ent = tk.Entry(transport_grid_inner, width=7, bg=BG_DARK, fg=ACCENT_BLUE, insertbackground="black", relief="flat", font=("Segoe UI", 9))
            dem_ent.grid(row=m+1, column=j+1, padx=3, pady=3)
            dem_ent.insert(0, str(float(demands[j])))
            demand_entries.append(dem_ent)

    def generate_balanced_supply_demand(m, n):
        import random
        supplies = [random.randint(10, 50) for _ in range(m)]
        total = sum(supplies)
        parts = []
        remaining = total
        for i in range(n - 1):
            min_val = 5
            max_val = max(5, remaining - 5 * (n - 1 - i))
            val = random.randint(min_val, max_val)
            parts.append(val)
            remaining -= val
        parts.append(remaining)
        random.shuffle(parts)
        return supplies, parts

    def random_generate_transport():
        import random
        m = random.randint(2, 4)
        n = random.randint(2, 4)
        nb_sources_entry.delete(0, tk.END)
        nb_sources_entry.insert(0, str(m))
        nb_dests_entry.delete(0, tk.END)
        nb_dests_entry.insert(0, str(n))
        generate_transport_table_ui()
        
        for i in range(m):
            for j in range(n):
                val = random.randint(2, 15)
                transport_entries[i][j].delete(0, tk.END)
                transport_entries[i][j].insert(0, str(float(val)))
                
        supplies, demands = generate_balanced_supply_demand(m, n)
        for i, s in enumerate(supplies):
            supply_entries[i].delete(0, tk.END)
            supply_entries[i].insert(0, str(float(s)))
        for j, d in enumerate(demands):
            demand_entries[j].delete(0, tk.END)
            demand_entries[j].insert(0, str(float(d)))
        log_console("Transport (Génération Aléatoire)", f"Problème de transport aléatoire {m}x{n} équilibré généré avec succès.")

    btn_gen_trans_table = tk.Button(transport_top_frame, text="Créer Table", bg=ACCENT_BLUE, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", command=generate_transport_table_ui)
    btn_gen_trans_table.grid(row=0, column=4, padx=5, pady=5)

    btn_random_trans = tk.Button(transport_top_frame, text="Générer Aléatoire", bg=ACCENT_GREEN, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", command=random_generate_transport)
    btn_random_trans.grid(row=0, column=5, padx=5, pady=5)
    
    generate_transport_table_ui()

    # ═══════════════════════════════════════════════════
    #  TAB 3: DISPATCH / SIMPLEXE
    # ═══════════════════════════════════════════════════
    simplex_top_frame = tk.Frame(simplex_tab_frame, bg=BG_CARD)
    simplex_top_frame.pack(fill="x", pady=(0, 10))

    tk.Label(simplex_top_frame, text="Nb Vars :", **label_style).grid(row=0, column=0, padx=5, pady=5, sticky="w")
    nb_vars_entry = tk.Entry(simplex_top_frame, width=6, **entry_style)
    nb_vars_entry.grid(row=0, column=1, padx=5, pady=5)
    nb_vars_entry.insert(0, "2")

    tk.Label(simplex_top_frame, text="Nb Contraintes :", **label_style).grid(row=0, column=2, padx=5, pady=5, sticky="w")
    nb_constraints_entry = tk.Entry(simplex_top_frame, width=6, **entry_style)
    nb_constraints_entry.grid(row=0, column=3, padx=5, pady=5)
    nb_constraints_entry.insert(0, "3")

    tk.Label(simplex_top_frame, text="Objectif :", **label_style).grid(row=1, column=0, padx=5, pady=5, sticky="w")
    simplex_opt_type = ttk.Combobox(simplex_top_frame, values=["Maximiser", "Minimiser"], width=10, state="readonly")
    simplex_opt_type.grid(row=1, column=1, padx=5, pady=5)
    simplex_opt_type.current(0)

    simplex_scroll = ScrollableFrame(simplex_tab_frame, bg=BG_CARD)
    simplex_scroll.pack(fill="both", expand=True, pady=5)
    simplex_grid_inner = simplex_scroll.scrollable_frame

    def generate_simplex_table_ui():
        for widget in simplex_grid_inner.winfo_children():
            widget.destroy()

        try:
            nv = int(nb_vars_entry.get().strip())
            nc = int(nb_constraints_entry.get().strip())
        except ValueError:
            messagebox.showerror("Erreur", "Dimensions invalides.")
            return

        if nv < 1 or nc < 1:
            messagebox.showerror("Erreur", "Dimensions doivent être >= 1.")
            return

        global simplex_c_entries, simplex_a_entries, simplex_rel_combos, simplex_b_entries
        simplex_c_entries = []
        simplex_a_entries = []
        simplex_rel_combos = []
        simplex_b_entries = []

        tk.Label(simplex_grid_inner, text="Coefficients Z (Auteur) :", bg=BG_CARD, fg=ACCENT_BLUE, font=("Segoe UI", 9, "bold")).grid(row=0, column=0, columnspan=2*nv, padx=5, pady=(5, 10), sticky="w")
        
        for j in range(nv):
            tk.Label(simplex_grid_inner, text=f"C{j+1} (X{j+1}) :", bg=BG_CARD, fg=TEXT_LIGHT, font=("Segoe UI", 9)).grid(row=1, column=2*j, padx=2, pady=2, sticky="e")
            ent = tk.Entry(simplex_grid_inner, width=7, **entry_style)
            ent.grid(row=1, column=2*j+1, padx=5, pady=2)
            if j == 0: ent.insert(0, "3.0")
            elif j == 1: ent.insert(0, "5.0")
            else: ent.insert(0, "1.0")
            simplex_c_entries.append(ent)

        tk.Frame(simplex_grid_inner, height=2, bg=BG_DARK).grid(row=2, column=0, columnspan=2*nv+4, sticky="ew", pady=10)

        tk.Label(simplex_grid_inner, text="Contraintes (A·X Signe B) :", bg=BG_CARD, fg=ACCENT_BLUE, font=("Segoe UI", 9, "bold")).grid(row=3, column=0, columnspan=nv+1, padx=5, pady=(5, 10), sticky="w")

        for j in range(nv):
            tk.Label(simplex_grid_inner, text=f"X{j+1}", bg=BG_CARD, fg=TEXT_LIGHT, font=("Segoe UI", 9, "bold")).grid(row=4, column=j+1, padx=5, pady=5)
        tk.Label(simplex_grid_inner, text="Signe", bg=BG_CARD, fg=TEXT_LIGHT, font=("Segoe UI", 9, "bold")).grid(row=4, column=nv+1, padx=5, pady=5)
        tk.Label(simplex_grid_inner, text="B (RHS)", bg=BG_CARD, fg=TEXT_LIGHT, font=("Segoe UI", 9, "bold")).grid(row=4, column=nv+2, padx=5, pady=5)

        for i in range(nc):
            tk.Label(simplex_grid_inner, text=f"C{i+1} :", bg=BG_CARD, fg=TEXT_LIGHT, font=("Segoe UI", 9, "bold")).grid(row=i+5, column=0, padx=5, pady=5)
            row_entries = []
            for j in range(nv):
                ent = tk.Entry(simplex_grid_inner, width=7, **entry_style)
                ent.grid(row=i+5, column=j+1, padx=3, pady=3)
                val = "1.0"
                if i == 0 and j == 0: val = "2.0"
                elif i == 0 and j == 1: val = "1.0"
                elif i == 1 and j == 0: val = "1.0"
                elif i == 1 and j == 1: val = "2.0"
                elif i == 2 and j == 0: val = "1.0"
                elif i == 2 and j == 1: val = "1.0"
                ent.insert(0, val)
                row_entries.append(ent)
            simplex_a_entries.append(row_entries)

            rel = ttk.Combobox(simplex_grid_inner, values=["<=", ">=", "="], width=4, state="readonly")
            rel.grid(row=i+5, column=nv+1, padx=3, pady=3)
            rel.current(0)
            simplex_rel_combos.append(rel)

            b_ent = tk.Entry(simplex_grid_inner, width=7, bg=BG_DARK, fg=ACCENT_BLUE, insertbackground="black", relief="flat", font=("Segoe UI", 9))
            b_ent.grid(row=i+5, column=nv+2, padx=3, pady=3)
            val = "5.0"
            if i == 0: val = "8.0"
            elif i == 1: val = "8.0"
            b_ent.insert(0, val)
            simplex_b_entries.append(b_ent)

    btn_gen_simplex_table = tk.Button(simplex_top_frame, text="Créer Table", bg=ACCENT_BLUE, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", command=generate_simplex_table_ui)
    btn_gen_simplex_table.grid(row=1, column=2, columnspan=2, padx=10, pady=5, sticky="ew")

    generate_simplex_table_ui()

    btn_solve_gen_simplex = tk.Button(simplex_tab_frame, text="🚀 Résoudre le Simplexe", bg=ACCENT_GREEN, fg="white", font=("Segoe UI", 10, "bold"), relief="flat", height=2, cursor="hand2", command=action_simplexe_general)
    btn_solve_gen_simplex.pack(fill="x", pady=10, padx=10)

    # DEFAULT TAB TO SELECT
    select_tab("graph")
    select_ro_sub_tab("transport")

    # Colonne Droite : Exécution & Console de Sortie
    right_panel = tk.Frame(main_frame, bg=BG_DARK)
    right_panel.pack(fill="both", side="right", expand=True, padx=(10, 0), pady=0)

    # Section 1: Panneau des Boutons d'Action
    actions_frame = tk.Frame(right_panel, bg=BG_CARD, pady=10, padx=10)
    actions_frame.pack(fill="x", pady=(0, 10))

    # Tous les Algorithmes
    grp_graph = tk.LabelFrame(actions_frame, text="Algorithmes (Graphe & Optimisation)", bg=BG_CARD, fg=ACCENT_BLUE, font=("Segoe UI", 9, "bold"))
    grp_graph.pack(fill="x", padx=10, pady=5)

    btn_dijkstra = tk.Button(grp_graph, text="Dijkstra", bg=ACCENT_BLUE, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_dijkstra)
    btn_dijkstra.grid(row=0, column=0, padx=5, pady=5)

    btn_bellman = tk.Button(grp_graph, text="Bellman-Ford", bg=ACCENT_BLUE, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_bellman)
    btn_bellman.grid(row=0, column=1, padx=5, pady=5)

    btn_kruskal = tk.Button(grp_graph, text="Kruskal (MST)", bg=ACCENT_BLUE, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_kruskal)
    btn_kruskal.grid(row=0, column=2, padx=5, pady=5)

    btn_flow = tk.Button(grp_graph, text="Ford-Fulkerson", bg=ACCENT_BLUE, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_ford_fulkerson)
    btn_flow.grid(row=0, column=3, padx=5, pady=5)

    btn_color = tk.Button(grp_graph, text="Welsh-Powell", bg=ACCENT_BLUE, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_welsh_powell)
    btn_color.grid(row=1, column=0, padx=5, pady=5)

    btn_nw = tk.Button(grp_graph, text="Nord-Ouest", bg=ACCENT_GREEN, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_nord_ouest)
    btn_nw.grid(row=1, column=1, padx=5, pady=5)

    btn_lc = tk.Button(grp_graph, text="Moindre Coût", bg=ACCENT_GREEN, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_moindre_cout)
    btn_lc.grid(row=1, column=2, padx=5, pady=5)

    btn_metra = tk.Button(grp_graph, text="Potentiel Métra", bg=ACCENT_GREEN, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_potentiel_metra)
    btn_metra.grid(row=1, column=3, padx=5, pady=5)

    btn_simplex = tk.Button(grp_graph, text="Simplexe Dispatch", bg="#f59e0b", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_simplexe)
    btn_simplex.grid(row=2, column=0, padx=5, pady=5)

    btn_simplex_gen = tk.Button(grp_graph, text="Simplexe Général", bg=ACCENT_GREEN, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_simplexe_general)
    btn_simplex_gen.grid(row=2, column=1, padx=5, pady=5)

    btn_draw = tk.Button(grp_graph, text="Afficher Réseau", bg="#64748b", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", width=14, cursor="hand2", command=action_show_graph)
    btn_draw.grid(row=2, column=2, columnspan=2, padx=5, pady=5, sticky="ew")

    # Section 2: Console de Sortie
    console_frame = tk.Frame(right_panel, bg=BG_CARD)
    console_frame.pack(fill="both", expand=True)

    console_title = tk.Label(console_frame, text="Console de résultats", bg=BG_CARD, fg=TEXT_MUTED, font=("Segoe UI", 10, "bold"))
    console_title.pack(anchor="w", padx=15, pady=(10, 2))

    console = st.ScrolledText(console_frame, bg=BG_CONSOLE, fg=TEXT_LIGHT, insertbackground="black",
                               font=("Consolas", 11), relief="flat")
    console.pack(fill="both", expand=True, padx=15, pady=(0, 15))

    console.tag_config("error", foreground="#ef4444")
    console.tag_config("success", foreground="#10b981")

    # Message d'accueil
    welcome_msg = """============================================================
Optimisation & Gestion Intelligente des Réseaux Électriques (Smart Grid)
Projet de Recherche Opérationnelle Appliquée
============================================================
Étudiante   : Yasmine Moujane (Génie Électrique, S2)
Encadrante  : Dr. El Mkhalet Mouna
EMI - Ecole Mohammadia d'Ingénieurs
============================================================

Bienvenue dans le Smart Grid Optimization System !

    Configurez votre réseau via le tableau (Graphe) à gauche :
      - Ajoutez des nœuds, des impédances et des capacités.
      - Définissez les nœuds Source et Cible pour les algorithmes de chemin.

    Algorithmes disponibles (panneau droit) :
      • Dijkstra / Bellman-Ford  — Plus court chemin
      • Kruskal (MST)            — Arbre couvrant minimal
      • Ford-Fulkerson           — Flux maximal
      • Welsh-Powell             — Coloration du graphe
      • Nord-Ouest / Moindre Coût / Potentiel Métra — Transport (données du tableau)
      • Simplexe Général / Dispatch — Optimisation production & dispatch
    """
    console.insert(tk.END, welcome_msg)
    console.configure(state='disabled')

    root.mainloop()


# ── Entry point ────────────────────────────────────────────────────
if __name__ == '__main__':
    launch_splash()
