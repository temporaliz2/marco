"""
╔══════════════════════════════════════════════════════╗
║         MINI SUITE  —  3 herramientas en 1           ║
║  Calculadora · Hábitos/To-Do · Conversor de Unidades ║
╚══════════════════════════════════════════════════════╝
Requisitos: Python 3.8+  (tkinter viene incluido)
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import date

# ── Paleta de colores ──────────────────────────────────────────────────────────
BG        = "#0F1117"   # fondo principal
SURFACE   = "#1A1D27"   # tarjetas / paneles
SURFACE2  = "#242837"   # inputs / botones secundarios
ACCENT    = "#7C6FF7"   # violeta principal
ACCENT2   = "#5EEAD4"   # cian de apoyo
TEXT      = "#E8E8F0"   # texto principal
SUBTEXT   = "#8888A8"   # texto secundario
SUCCESS   = "#4ADE80"   # verde progreso
DANGER    = "#F87171"   # rojo borrar
BORDER    = "#2E3248"   # bordes sutiles

FONT_TITLE  = ("Segoe UI", 13, "bold")
FONT_BODY   = ("Segoe UI", 10)
FONT_SMALL  = ("Segoe UI", 9)
FONT_CALC   = ("Consolas", 22, "bold")
FONT_CALC_S = ("Consolas", 13)

DATA_FILE = "mini_suite_data.json"

# ── Persistencia ───────────────────────────────────────────────────────────────

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"tasks": [], "habits": []}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ══════════════════════════════════════════════════════════════════════════════
#  HELPERS UI
# ══════════════════════════════════════════════════════════════════════════════

def styled_frame(parent, **kw):
    kw.setdefault("bg", SURFACE)
    kw.setdefault("bd", 0)
    return tk.Frame(parent, **kw)

def label(parent, text, font=FONT_BODY, fg=TEXT, bg=SURFACE, **kw):
    return tk.Label(parent, text=text, font=font, fg=fg, bg=bg, **kw)

def button(parent, text, command, bg=ACCENT, fg="white", font=FONT_BODY,
           width=None, padx=12, pady=6, **kw):
    b = tk.Button(parent, text=text, command=command,
                  bg=bg, fg=fg, font=font,
                  relief="flat", cursor="hand2",
                  activebackground=ACCENT2, activeforeground=BG,
                  padx=padx, pady=pady, **kw)
    if width:
        b.config(width=width)
    return b

def entry(parent, textvariable=None, width=20, font=FONT_BODY, **kw):
    e = tk.Entry(parent, textvariable=textvariable, width=width, font=font,
                 bg=SURFACE2, fg=TEXT, insertbackground=TEXT,
                 relief="flat", bd=4, **kw)
    return e

# ══════════════════════════════════════════════════════════════════════════════
#  PESTAÑA 1: CALCULADORA
# ══════════════════════════════════════════════════════════════════════════════

class CalculatorTab(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.expression = ""
        self._build()

    def _build(self):
        # Pantalla
        screen_frame = tk.Frame(self, bg=SURFACE, pady=10, padx=10)
        screen_frame.pack(fill="x", padx=20, pady=(20, 8))

        self.expr_var = tk.StringVar(value="")
        self.result_var = tk.StringVar(value="0")

        tk.Label(screen_frame, textvariable=self.expr_var,
                 font=FONT_CALC_S, fg=SUBTEXT, bg=SURFACE,
                 anchor="e").pack(fill="x")
        tk.Label(screen_frame, textvariable=self.result_var,
                 font=FONT_CALC, fg=TEXT, bg=SURFACE,
                 anchor="e").pack(fill="x")

        # Teclado
        btn_frame = tk.Frame(self, bg=BG)
        btn_frame.pack(padx=20, pady=4)

        layout = [
            ["C",  "±",  "%",  "÷"],
            ["7",  "8",  "9",  "×"],
            ["4",  "5",  "6",  "−"],
            ["1",  "2",  "3",  "+"],
            ["⌫",  "0",  ".",  "="],
        ]
        for r, row in enumerate(layout):
            for c, ch in enumerate(row):
                bg   = ACCENT  if ch == "=" else \
                       DANGER  if ch in ("C", "⌫") else \
                       SURFACE2
                fg   = "white"
                b = tk.Button(
                    btn_frame, text=ch, font=FONT_CALC_S,
                    bg=bg, fg=fg, relief="flat", cursor="hand2",
                    width=4, height=2,
                    activebackground=ACCENT2, activeforeground=BG,
                    command=lambda x=ch: self._press(x)
                )
                b.grid(row=r, column=c, padx=3, pady=3, sticky="nsew")

        # Historial
        hist_lbl = label(self, "Historial", font=("Segoe UI", 9, "bold"),
                         fg=SUBTEXT, bg=BG)
        hist_lbl.pack(anchor="w", padx=22)

        self.history_box = tk.Listbox(
            self, bg=SURFACE, fg=SUBTEXT, font=FONT_SMALL,
            relief="flat", bd=0, height=5,
            selectbackground=ACCENT, selectforeground="white"
        )
        self.history_box.pack(fill="both", padx=20, pady=(2, 10))

    def _press(self, ch):
        op_map = {"×": "*", "÷": "/", "−": "-"}
        if ch == "C":
            self.expression = ""
            self.expr_var.set("")
            self.result_var.set("0")
        elif ch == "⌫":
            self.expression = self.expression[:-1]
            self.expr_var.set(self.expression)
            self._preview()
        elif ch == "=":
            self._calculate()
        elif ch == "±":
            try:
                val = float(eval(self.expression or "0"))
                self.expression = str(-val)
                self.expr_var.set(self.expression)
                self._preview()
            except Exception:
                pass
        elif ch == "%":
            try:
                val = float(eval(self.expression or "0")) / 100
                self.expression = str(val)
                self.expr_var.set(self.expression)
                self._preview()
            except Exception:
                pass
        else:
            self.expression += op_map.get(ch, ch)
            self.expr_var.set(self.expression)
            self._preview()

    def _preview(self):
        try:
            result = eval(self.expression)
            self.result_var.set(self._fmt(result))
        except Exception:
            pass

    def _calculate(self):
        try:
            result = eval(self.expression)
            display = self._fmt(result)
            self.history_box.insert(0, f"{self.expression} = {display}")
            if self.history_box.size() > 20:
                self.history_box.delete(20)
            self.result_var.set(display)
            self.expr_var.set(self.expression + " =")
            self.expression = display
        except ZeroDivisionError:
            self.result_var.set("÷ 0  Error")
            self.expression = ""
        except Exception:
            self.result_var.set("Error")
            self.expression = ""

    @staticmethod
    def _fmt(val):
        if isinstance(val, float) and val.is_integer():
            return str(int(val))
        return str(round(val, 10)).rstrip("0").rstrip(".")

# ══════════════════════════════════════════════════════════════════════════════
#  PESTAÑA 2: HÁBITOS / TO-DO  con barra de progreso
# ══════════════════════════════════════════════════════════════════════════════

class HabitsTab(tk.Frame):
    def __init__(self, parent, data, save_fn):
        super().__init__(parent, bg=BG)
        self.data    = data
        self.save_fn = save_fn
        self._build()

    # ── Construcción ──────────────────────────────────────────────────────────

    def _build(self):
        # Cabecera con progreso global
        header = tk.Frame(self, bg=SURFACE, pady=12, padx=16)
        header.pack(fill="x", padx=20, pady=(20, 8))

        label(header, "📋  Mis Hábitos & Tareas",
              font=FONT_TITLE, bg=SURFACE).pack(anchor="w")

        self.prog_label = label(header, "", font=FONT_SMALL,
                                fg=SUBTEXT, bg=SURFACE)
        self.prog_label.pack(anchor="w", pady=(4, 2))

        self.progress_bar = ttk.Progressbar(
            header, orient="horizontal", length=400, mode="determinate"
        )
        self.progress_bar.pack(fill="x", pady=(0, 4))

        # Formulario agregar tarea
        add_frame = tk.Frame(self, bg=BG)
        add_frame.pack(fill="x", padx=20, pady=6)

        self.new_task_var = tk.StringVar()
        e = entry(add_frame, textvariable=self.new_task_var, width=36)
        e.pack(side="left", padx=(0, 8))
        e.bind("<Return>", lambda _: self._add_task())

        self.cat_var = tk.StringVar(value="📌 Tarea")
        cats = ["📌 Tarea", "💪 Hábito", "⭐ Meta", "🔥 Urgente"]
        om = tk.OptionMenu(add_frame, self.cat_var, *cats)
        om.config(bg=SURFACE2, fg=TEXT, font=FONT_SMALL,
                  relief="flat", activebackground=ACCENT,
                  activeforeground="white", bd=0)
        om["menu"].config(bg=SURFACE2, fg=TEXT, font=FONT_SMALL)
        om.pack(side="left", padx=(0, 8))

        button(add_frame, "＋ Agregar", self._add_task,
               bg=ACCENT).pack(side="left")

        # Canvas con scroll para las tareas
        list_outer = tk.Frame(self, bg=BG)
        list_outer.pack(fill="both", expand=True, padx=20, pady=4)

        canvas = tk.Canvas(list_outer, bg=BG, bd=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(list_outer, orient="vertical",
                                  command=canvas.yview)
        self.task_frame = tk.Frame(canvas, bg=BG)

        self.task_frame.bind("<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=self.task_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self._refresh()

    # ── Lógica ────────────────────────────────────────────────────────────────

    def _add_task(self):
        text = self.new_task_var.get().strip()
        if not text:
            return
        task = {
            "id":      id(object()),
            "text":    text,
            "cat":     self.cat_var.get(),
            "done":    False,
            "created": str(date.today())
        }
        self.data["tasks"].insert(0, task)
        self.save_fn(self.data)
        self.new_task_var.set("")
        self._refresh()

    def _toggle(self, task_id):
        for t in self.data["tasks"]:
            if t["id"] == task_id:
                t["done"] = not t["done"]
                break
        self.save_fn(self.data)
        self._refresh()

    def _delete(self, task_id):
        self.data["tasks"] = [t for t in self.data["tasks"]
                              if t["id"] != task_id]
        self.save_fn(self.data)
        self._refresh()

    def _refresh(self):
        for widget in self.task_frame.winfo_children():
            widget.destroy()

        tasks = self.data.get("tasks", [])
        total = len(tasks)
        done  = sum(1 for t in tasks if t["done"])

        # Barra de progreso
        pct = int(done / total * 100) if total else 0
        self.progress_bar["value"] = pct
        self.prog_label.config(
            text=f"{done}/{total} completadas  —  {pct}%"
        )

        if not tasks:
            label(self.task_frame,
                  "No hay tareas aún. ¡Agrega una arriba!",
                  fg=SUBTEXT, bg=BG).pack(pady=20)
            return

        for t in tasks:
            row = tk.Frame(self.task_frame, bg=SURFACE, pady=6, padx=10)
            row.pack(fill="x", pady=3)

            # Check
            var = tk.BooleanVar(value=t["done"])
            chk = tk.Checkbutton(
                row, variable=var, bg=SURFACE,
                activebackground=SURFACE,
                command=lambda tid=t["id"]: self._toggle(tid),
                selectcolor=ACCENT, fg=ACCENT
            )
            chk.pack(side="left")

            # Categoría
            label(row, t["cat"], font=FONT_SMALL,
                  fg=ACCENT2, bg=SURFACE).pack(side="left", padx=(2, 8))

            # Texto
            color     = SUBTEXT if t["done"] else TEXT
            task_font = ("Segoe UI", 10, "overstrike") if t["done"] else FONT_BODY
            tk.Label(row, text=t["text"], font=task_font,
                     fg=color, bg=SURFACE
                     ).pack(side="left", fill="x", expand=True)

            # Fecha
            label(row, t.get("created", ""), font=FONT_SMALL,
                  fg=BORDER, bg=SURFACE).pack(side="left", padx=6)

            # Borrar
            button(row, "✕", lambda tid=t["id"]: self._delete(tid),
                   bg=SURFACE, fg=DANGER, padx=6, pady=2,
                   font=FONT_SMALL).pack(side="right")

# ══════════════════════════════════════════════════════════════════════════════
#  PESTAÑA 3: CONVERSOR DE UNIDADES
# ══════════════════════════════════════════════════════════════════════════════

CONVERSIONS = {
    "🌡️  Temperatura": {
        "units": ["Celsius", "Fahrenheit", "Kelvin"],
        "convert": None,   # caso especial
    },
    "📏  Longitud": {
        "units": ["Metro", "Kilómetro", "Centímetro", "Milímetro",
                  "Milla", "Pie", "Pulgada", "Yarda"],
        # factores a metros
        "to_base": {
            "Metro": 1, "Kilómetro": 1000, "Centímetro": 0.01,
            "Milímetro": 0.001, "Milla": 1609.344,
            "Pie": 0.3048, "Pulgada": 0.0254, "Yarda": 0.9144
        }
    },
    "💱  Monedas": {
        "units": ["USD", "EUR", "DOP", "GBP", "JPY", "MXN", "COP", "BTC"],
        # tasas aproximadas a USD (actualizables)
        "to_base": {
            "USD": 1, "EUR": 1.08, "DOP": 0.017, "GBP": 1.27,
            "JPY": 0.0067, "MXN": 0.058, "COP": 0.00025,
            "BTC": 68000
        },
        "note": "⚠️ Tasas aproximadas — no en tiempo real"
    },
    "⚖️  Masa": {
        "units": ["Kilogramo", "Gramo", "Libra", "Onza", "Tonelada"],
        "to_base": {
            "Kilogramo": 1, "Gramo": 0.001,
            "Libra": 0.453592, "Onza": 0.0283495, "Tonelada": 1000
        }
    },
    "💻  Datos": {
        "units": ["Bit", "Byte", "KB", "MB", "GB", "TB"],
        "to_base": {
            "Bit": 0.125, "Byte": 1, "KB": 1024,
            "MB": 1048576, "GB": 1073741824, "TB": 1099511627776
        }
    }
}

def temp_convert(val, frm, to):
    # pasar todo a Celsius primero
    if frm == "Fahrenheit": val = (val - 32) * 5/9
    elif frm == "Kelvin":   val = val - 273.15
    # de Celsius al destino
    if to == "Fahrenheit":  return val * 9/5 + 32
    if to == "Kelvin":      return val + 273.15
    return val


class ConversorTab(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.cat_var   = tk.StringVar(value=list(CONVERSIONS.keys())[0])
        self.from_var  = tk.StringVar()
        self.to_var    = tk.StringVar()
        self.input_var = tk.StringVar()
        self.input_var.trace_add("write", lambda *_: self._convert())
        self._build()

    def _build(self):
        label(self, "🔄  Conversor de Unidades",
              font=FONT_TITLE, fg=TEXT, bg=BG
              ).pack(anchor="w", padx=24, pady=(20, 4))

        # Selector de categoría (estilo tabs)
        cat_frame = tk.Frame(self, bg=BG)
        cat_frame.pack(fill="x", padx=20, pady=8)

        self.cat_buttons = {}
        for cat in CONVERSIONS:
            b = tk.Button(
                cat_frame, text=cat, font=FONT_SMALL,
                bg=SURFACE2, fg=SUBTEXT, relief="flat",
                cursor="hand2", padx=8, pady=5,
                activebackground=ACCENT, activeforeground="white",
                command=lambda c=cat: self._select_cat(c)
            )
            b.pack(side="left", padx=2)
            self.cat_buttons[cat] = b

        # Cuerpo conversor
        body = styled_frame(self)
        body.pack(fill="both", padx=20, pady=8)

        # Fila FROM
        row1 = tk.Frame(body, bg=SURFACE)
        row1.pack(fill="x", padx=16, pady=(14, 4))
        label(row1, "De:", fg=SUBTEXT, bg=SURFACE, width=4).pack(side="left")
        self.from_menu = tk.OptionMenu(row1, self.from_var, "")
        self._style_om(self.from_menu)
        self.from_menu.pack(side="left", padx=8)
        self.input_entry = entry(row1, textvariable=self.input_var, width=16)
        self.input_entry.pack(side="left")

        # Fila TO
        row2 = tk.Frame(body, bg=SURFACE)
        row2.pack(fill="x", padx=16, pady=4)
        label(row2, "A:", fg=SUBTEXT, bg=SURFACE, width=4).pack(side="left")
        self.to_menu = tk.OptionMenu(row2, self.to_var, "")
        self._style_om(self.to_menu)
        self.to_menu.pack(side="left", padx=8)

        # Resultado
        result_frame = tk.Frame(body, bg=SURFACE2, pady=14)
        result_frame.pack(fill="x", padx=16, pady=12)
        self.result_var = tk.StringVar(value="—")
        tk.Label(result_frame, textvariable=self.result_var,
                 font=("Segoe UI", 20, "bold"),
                 fg=ACCENT2, bg=SURFACE2).pack()
        self.formula_var = tk.StringVar(value="")
        tk.Label(result_frame, textvariable=self.formula_var,
                 font=FONT_SMALL, fg=SUBTEXT, bg=SURFACE2).pack()

        # Nota (monedas)
        self.note_var = tk.StringVar(value="")
        tk.Label(body, textvariable=self.note_var,
                 font=FONT_SMALL, fg=DANGER, bg=SURFACE
                 ).pack(pady=(0, 10))

        # Botón swap
        button(body, "⇅  Intercambiar", self._swap,
               bg=SURFACE2, fg=ACCENT).pack(pady=(0, 14))

        self._select_cat(list(CONVERSIONS.keys())[0])
        self.from_var.trace_add("write", lambda *_: self._convert())
        self.to_var.trace_add("write", lambda *_: self._convert())

    @staticmethod
    def _style_om(om):
        om.config(bg=SURFACE2, fg=TEXT, font=FONT_BODY,
                  relief="flat", activebackground=ACCENT,
                  activeforeground="white", bd=0, width=12)
        om["menu"].config(bg=SURFACE2, fg=TEXT, font=FONT_BODY)

    def _select_cat(self, cat):
        self.cat_var.set(cat)
        for c, b in self.cat_buttons.items():
            b.config(bg=ACCENT if c == cat else SURFACE2,
                     fg="white" if c == cat else SUBTEXT)

        units = CONVERSIONS[cat]["units"]
        self._update_menu(self.from_menu, self.from_var, units, units[0])
        self._update_menu(self.to_menu,   self.to_var,   units,
                          units[1] if len(units) > 1 else units[0])

        note = CONVERSIONS[cat].get("note", "")
        self.note_var.set(note)
        self._convert()

    @staticmethod
    def _update_menu(menu, var, choices, default):
        m = menu["menu"]
        m.delete(0, "end")
        for ch in choices:
            m.add_command(label=ch, command=lambda v=ch: var.set(v))
        var.set(default)

    def _swap(self):
        f, t = self.from_var.get(), self.to_var.get()
        self.from_var.set(t)
        self.to_var.set(f)
        self._convert()

    def _convert(self):
        try:
            val  = float(self.input_var.get().replace(",", "."))
        except (ValueError, AttributeError):
            self.result_var.set("—")
            self.formula_var.set("")
            return

        cat  = self.cat_var.get()
        frm  = self.from_var.get()
        to   = self.to_var.get()
        info = CONVERSIONS.get(cat, {})

        try:
            if cat == "🌡️  Temperatura":
                result = temp_convert(val, frm, to)
            else:
                base   = info["to_base"]
                result = val * base[frm] / base[to]

            # Formateo inteligente
            if abs(result) >= 1e9 or (abs(result) < 0.0001 and result != 0):
                disp = f"{result:.6e}"
            elif result == int(result):
                disp = f"{int(result):,}"
            else:
                disp = f"{result:,.8f}".rstrip("0").rstrip(".")

            self.result_var.set(f"{disp} {to}")
            self.formula_var.set(f"{val} {frm}  →  {disp} {to}")
        except Exception as ex:
            self.result_var.set("Error")
            self.formula_var.set(str(ex))

# ══════════════════════════════════════════════════════════════════════════════
#  VENTANA PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Mini Suite")
        self.configure(bg=BG)
        self.geometry("560x680")
        self.resizable(True, True)
        self.minsize(480, 560)

        # Estilo ttk
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TProgressbar",
                         troughcolor=SURFACE2,
                         background=ACCENT,
                         bordercolor=BG,
                         lightcolor=ACCENT,
                         darkcolor=ACCENT)
        style.configure("TScrollbar",
                         background=SURFACE2,
                         troughcolor=BG,
                         bordercolor=BG)

        self.data    = load_data()
        self.save_fn = save_data

        self._build_nav()
        self._build_pages()
        self._show_page("calc")

    def _build_nav(self):
        nav = tk.Frame(self, bg=SURFACE, pady=0)
        nav.pack(fill="x")

        # Logo
        tk.Label(nav, text="  ◈  Mini Suite",
                 font=("Segoe UI", 11, "bold"),
                 fg=ACCENT, bg=SURFACE, pady=10).pack(side="left")

        self.nav_buttons = {}
        tabs = [
            ("calc",     "🧮 Calculadora"),
            ("habits",   "📋 Hábitos"),
            ("conversor","🔄 Conversor"),
        ]
        for key, name in tabs:
            b = tk.Button(nav, text=name, font=FONT_SMALL,
                          bg=SURFACE, fg=SUBTEXT, relief="flat",
                          cursor="hand2", padx=14, pady=10,
                          activebackground=SURFACE2, activeforeground=TEXT,
                          command=lambda k=key: self._show_page(k))
            b.pack(side="right")
            self.nav_buttons[key] = b

        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")

    def _build_pages(self):
        container = tk.Frame(self, bg=BG)
        container.pack(fill="both", expand=True)

        self.pages = {
            "calc":      CalculatorTab(container),
            "habits":    HabitsTab(container, self.data, self.save_fn),
            "conversor": ConversorTab(container),
        }
        for page in self.pages.values():
            page.place(relx=0, rely=0, relwidth=1, relheight=1)

    def _show_page(self, key):
        self.pages[key].lift()
        for k, b in self.nav_buttons.items():
            b.config(bg=ACCENT if k == key else SURFACE,
                     fg="white" if k == key else SUBTEXT)


# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    app = App()
    app.mainloop()
