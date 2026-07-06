import tkinter as tk
from tkinter import ttk, messagebox

from graph_data import GRAPH, NODES, EDGES
from dijkstra import dijkstra, build_path
import theme as th


class DijkstraApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Aplikasi Metode Dijkstra - Pencarian Jalur Terpendek")
        self.geometry("760x640")
        self.configure(bg=th.COLOR_BG)
        self.resizable(False, False)

        self._build_style()
        self._build_header()
        self._build_control_panel()
        self._build_result_table()
        self._build_detail_box()
        self._build_footer()

    def _build_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(
            "Treeview.Heading",
            background=th.COLOR_NAVY,
            foreground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.configure(
            "Treeview",
            background="white",
            fieldbackground="white",
            foreground=th.COLOR_TEXT,
            rowheight=26,
            font=th.FONT_BODY,
        )
        style.map("Treeview", background=[("selected", th.COLOR_GOLD)])

        style.configure(
            "Gold.TButton",
            background=th.COLOR_GOLD,
            foreground=th.COLOR_NAVY,
            font=("Segoe UI", 10, "bold"),
            padding=8,
            borderwidth=0,
        )
        style.map("Gold.TButton", background=[("active", th.COLOR_GOLD_DARK)])

        style.configure(
            "Navy.TCombobox",
            fieldbackground="white",
            background="white",
        )

    def _build_header(self):
        header = tk.Frame(self, bg=th.COLOR_NAVY, height=80)
        header.pack(fill="x")
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="Algoritma Dijkstra",
            bg=th.COLOR_NAVY,
            fg="white",
            font=th.FONT_TITLE,
        )
        title.pack(side="left", padx=25, pady=10)

        subtitle = tk.Label(
            header,
            text="Pencarian Jalur Terpendek pada Graf Berarah",
            bg=th.COLOR_NAVY,
            fg=th.COLOR_GOLD,
            font=th.FONT_SUBTITLE,
        )
        subtitle.pack(side="left", pady=10)

        accent = tk.Frame(self, bg=th.COLOR_GOLD, height=4)
        accent.pack(fill="x")

    def _build_control_panel(self):
        panel = tk.Frame(self, bg=th.COLOR_BG, pady=18)
        panel.pack(fill="x", padx=25)

        lbl = tk.Label(
            panel,
            text="Pilih Simpul Awal:",
            bg=th.COLOR_BG,
            fg=th.COLOR_NAVY,
            font=th.FONT_LABEL,
        )
        lbl.pack(side="left")

        self.start_var = tk.StringVar(value="A")
        combo = ttk.Combobox(
            panel,
            textvariable=self.start_var,
            values=NODES,
            width=6,
            state="readonly",
            style="Navy.TCombobox",
            font=th.FONT_BODY,
        )
        combo.pack(side="left", padx=10)

        btn = ttk.Button(
            panel,
            text="Hitung Jalur Terpendek",
            style="Gold.TButton",
            command=self.run_dijkstra,
        )
        btn.pack(side="left", padx=15)

        info = tk.Label(
            panel,
            text=f"({len(EDGES)} edge | {len(NODES)} simpul)",
            bg=th.COLOR_BG,
            fg=th.COLOR_MUTED,
            font=("Segoe UI", 9),
        )
        info.pack(side="left", padx=5)

    def _build_result_table(self):
        frame = tk.Frame(self, bg=th.COLOR_BG)
        frame.pack(fill="x", padx=25, pady=(0, 10))

        lbl = tk.Label(
            frame,
            text="Hasil Jarak Terpendek",
            bg=th.COLOR_BG,
            fg=th.COLOR_NAVY,
            font=th.FONT_HEADING,
        )
        lbl.pack(anchor="w", pady=(0, 6))

        columns = ("simpul", "jarak", "rute")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings", height=8)
        self.tree.heading("simpul", text="Simpul Tujuan")
        self.tree.heading("jarak", text="Jarak Terpendek")
        self.tree.heading("rute", text="Rute")
        self.tree.column("simpul", width=120, anchor="center")
        self.tree.column("jarak", width=140, anchor="center")
        self.tree.column("rute", width=440, anchor="w")
        self.tree.pack(fill="x")

    def _build_detail_box(self):
        frame = tk.Frame(self, bg=th.COLOR_BG)
        frame.pack(fill="both", expand=True, padx=25, pady=(0, 10))

        lbl = tk.Label(
            frame,
            text="Detail Langkah Algoritma",
            bg=th.COLOR_BG,
            fg=th.COLOR_NAVY,
            font=th.FONT_HEADING,
        )
        lbl.pack(anchor="w", pady=(0, 6))

        text_frame = tk.Frame(frame, bg=th.COLOR_GOLD, bd=1)
        text_frame.pack(fill="both", expand=True)

        self.detail_text = tk.Text(
            text_frame,
            bg="white",
            fg=th.COLOR_TEXT,
            font=th.FONT_MONO,
            wrap="word",
            relief="flat",
            padx=10,
            pady=8,
        )
        self.detail_text.pack(fill="both", expand=True, padx=1, pady=1)

        scrollbar = tk.Scrollbar(self.detail_text, command=self.detail_text.yview)
        self.detail_text.config(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def _build_footer(self):
        footer = tk.Frame(self, bg=th.COLOR_NAVY, height=30)
        footer.pack(fill="x", side="bottom")
        footer.pack_propagate(False)
        lbl = tk.Label(
            footer,
            text="Algoritma Graf (Dijkstra)",
            bg=th.COLOR_NAVY,
            fg=th.COLOR_GOLD,
            font=th.FONT_FOOTER,
        )
        lbl.pack(pady=5)

    def run_dijkstra(self):
        start = self.start_var.get()
        if start not in GRAPH:
            messagebox.showerror("Error", "Simpul awal tidak valid.")
            return

        dist, prev, steps = dijkstra(GRAPH, start)

        for row in self.tree.get_children():
            self.tree.delete(row)

        for i, node in enumerate(NODES):
            if node == start:
                continue
            d = dist[node]
            if d == float("inf"):
                jarak_str = "Tidak terjangkau"
                rute_str = "-"
            else:
                jarak_str = str(d)
                path = build_path(prev, start, node)
                rute_str = " → ".join(path) if path else "-"

            tag = "oddrow" if i % 2 else "evenrow"
            self.tree.insert("", "end", values=(node, jarak_str, rute_str), tags=(tag,))

        self.tree.tag_configure("evenrow", background="white")
        self.tree.tag_configure("oddrow", background=th.COLOR_ROW_ALT)

        self.detail_text.delete("1.0", tk.END)
        self.detail_text.insert(tk.END, f"=== Dijkstra dari simpul '{start}' ===\n\n")
        for s in steps:
            self.detail_text.insert(tk.END, s + "\n")
