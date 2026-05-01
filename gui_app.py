"""
Password Strength Checker - Desktop GUI application.
"""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from checker.analyzer import PasswordAnalyzer


class PasswordCheckerGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Password Strength Checker")
        self.root.geometry("860x640")
        self.root.minsize(820, 600)

        self.custom_wordlist_path: Path | None = None
        self.analyzer = PasswordAnalyzer()

        self._configure_style()
        self._build_layout()

    def _configure_style(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("App.TFrame", background="#111827")
        style.configure("Card.TFrame", background="#1f2937")
        style.configure("Heading.TLabel", font=("Segoe UI", 18, "bold"), background="#111827", foreground="#f9fafb")
        style.configure("Sub.TLabel", font=("Segoe UI", 10), background="#111827", foreground="#9ca3af")
        style.configure("Body.TLabel", font=("Segoe UI", 10), background="#1f2937", foreground="#e5e7eb")
        style.configure("Result.TLabel", font=("Segoe UI", 16, "bold"), background="#1f2937", foreground="#93c5fd")
        style.configure("TButton", font=("Segoe UI", 10, "bold"))

    def _build_layout(self) -> None:
        container = ttk.Frame(self.root, style="App.TFrame", padding=16)
        container.pack(fill="both", expand=True)

        ttk.Label(container, text="Password Strength Checker", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(
            container,
            text="Cybersecurity-focused password audit utility",
            style="Sub.TLabel",
        ).pack(anchor="w", pady=(0, 12))

        input_card = ttk.Frame(container, style="Card.TFrame", padding=14)
        input_card.pack(fill="x", pady=(0, 10))

        ttk.Label(input_card, text="Password:", style="Body.TLabel").grid(row=0, column=0, sticky="w")
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(input_card, textvariable=self.password_var, show="*", width=55)
        self.password_entry.grid(row=0, column=1, padx=8, pady=6, sticky="we")

        self.show_password_var = tk.BooleanVar(value=False)
        show_check = ttk.Checkbutton(
            input_card,
            text="Show",
            variable=self.show_password_var,
            command=self._toggle_password_visibility,
        )
        show_check.grid(row=0, column=2, sticky="w")

        wordlist_row = ttk.Frame(input_card, style="Card.TFrame")
        wordlist_row.grid(row=1, column=0, columnspan=3, sticky="we", pady=(6, 4))
        wordlist_row.columnconfigure(1, weight=1)

        ttk.Label(wordlist_row, text="Custom wordlist:", style="Body.TLabel").grid(row=0, column=0, sticky="w")
        self.wordlist_label_var = tk.StringVar(value="Default dataset")
        ttk.Label(wordlist_row, textvariable=self.wordlist_label_var, style="Body.TLabel").grid(
            row=0, column=1, sticky="w", padx=(10, 0)
        )
        ttk.Button(wordlist_row, text="Browse", command=self._pick_wordlist).grid(row=0, column=2, padx=(12, 0))

        actions = ttk.Frame(input_card, style="Card.TFrame")
        actions.grid(row=2, column=0, columnspan=3, sticky="we", pady=(8, 0))
        ttk.Button(actions, text="Analyze", command=self._run_analysis).pack(side="left")
        ttk.Button(actions, text="Clear", command=self._clear).pack(side="left", padx=8)

        input_card.columnconfigure(1, weight=1)

        result_card = ttk.Frame(container, style="Card.TFrame", padding=14)
        result_card.pack(fill="both", expand=True)

        self.score_label_var = tk.StringVar(value="Strength: N/A")
        self.meta_label_var = tk.StringVar(value="Entropy: N/A | Length: N/A")
        self.risk_label_var = tk.StringVar(value="Common Password: N/A | Pattern Risk: N/A")

        ttk.Label(result_card, textvariable=self.score_label_var, style="Result.TLabel").pack(anchor="w")
        ttk.Label(result_card, textvariable=self.meta_label_var, style="Body.TLabel").pack(anchor="w", pady=(4, 0))
        ttk.Label(result_card, textvariable=self.risk_label_var, style="Body.TLabel").pack(anchor="w", pady=(2, 8))

        self.progress = ttk.Progressbar(result_card, orient="horizontal", mode="determinate", length=500, maximum=100)
        self.progress.pack(fill="x", pady=(0, 10))

        ttk.Label(result_card, text="Detected Patterns", style="Body.TLabel").pack(anchor="w")
        self.patterns_box = tk.Text(
            result_card,
            height=6,
            bg="#0f172a",
            fg="#e5e7eb",
            insertbackground="#e5e7eb",
            relief="flat",
            wrap="word",
        )
        self.patterns_box.pack(fill="x", pady=(4, 8))

        ttk.Label(result_card, text="Security Recommendations", style="Body.TLabel").pack(anchor="w")
        self.feedback_box = tk.Text(
            result_card,
            height=10,
            bg="#0f172a",
            fg="#e5e7eb",
            insertbackground="#e5e7eb",
            relief="flat",
            wrap="word",
        )
        self.feedback_box.pack(fill="both", expand=True, pady=(4, 0))

    def _toggle_password_visibility(self) -> None:
        self.password_entry.configure(show="" if self.show_password_var.get() else "*")

    def _pick_wordlist(self) -> None:
        selected = filedialog.askopenfilename(
            title="Select custom common-password list",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )
        if not selected:
            return
        self.custom_wordlist_path = Path(selected)
        self.wordlist_label_var.set(self.custom_wordlist_path.name)
        self.analyzer = PasswordAnalyzer(common_passwords_file=self.custom_wordlist_path)

    def _run_analysis(self) -> None:
        password = self.password_var.get()
        if not password:
            messagebox.showwarning("Input required", "Please enter a password to analyze.")
            return

        report = self.analyzer.analyze(password)
        self.score_label_var.set(f"Strength: {report.strength_label} ({report.score}/100)")
        self.meta_label_var.set(f"Entropy: {report.entropy_bits:.2f} bits | Length: {report.length}")
        self.risk_label_var.set(
            f"Common Password: {'YES' if report.is_common_password else 'NO'} | "
            f"Pattern Risk: {'YES' if report.has_pattern_risk else 'NO'}"
        )
        self.progress["value"] = report.score

        self.patterns_box.delete("1.0", tk.END)
        if report.detected_patterns:
            self.patterns_box.insert(tk.END, "\n".join(f"- {p}" for p in report.detected_patterns))
        else:
            self.patterns_box.insert(tk.END, "No risky patterns detected.")

        self.feedback_box.delete("1.0", tk.END)
        if report.feedback:
            self.feedback_box.insert(tk.END, "\n".join(f"- {f}" for f in report.feedback))
        else:
            self.feedback_box.insert(tk.END, "No major weaknesses found.")

    def _clear(self) -> None:
        self.password_var.set("")
        self.score_label_var.set("Strength: N/A")
        self.meta_label_var.set("Entropy: N/A | Length: N/A")
        self.risk_label_var.set("Common Password: N/A | Pattern Risk: N/A")
        self.progress["value"] = 0
        self.patterns_box.delete("1.0", tk.END)
        self.feedback_box.delete("1.0", tk.END)


def main() -> None:
    root = tk.Tk()
    app = PasswordCheckerGUI(root)
    app.password_entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()
