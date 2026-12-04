import html
import re
import sys
import webbrowser
import zipfile
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinter import font as tkfont

from pypdf import PdfReader, PdfWriter

APP_NAME = "DocOx"
VERSION = "v0.4.0-beta.3+build.20261204"
TAGLINE = "The document doctor. Remove hidden traces from your files. Works fully offline."
ABOUT_TEXT = (
    "DocOx checks your documents for hidden traces, such as author names, "
    "editing details, and invisible characters, then saves a clean copy. "
    "Your original file is never changed.\n\n"
    "DocOx runs entirely on your computer. It does not send, collect, or store "
    "your files. It is free to use. If it helps you, you can support its "
    "development with a donation."
)
DONATE_URL = "https://sociabuzz.com/docox"
GITHUB_URL = "https://github.com/Doc-Ox/DocOx"
RELEASES_URL = "https://github.com/Doc-Ox/DocOx/releases"

LOGO_LARGE = "icon/docox_logo.png"
LOGO_SMALL = "icon/docox_logo_64.png"

PALETTES = {
    "light": {
        "bg": "#E4ECF8", "surface": "#EEF3FB", "panel": "#F8FAFD",
        "text": "#1E2A3A", "muted": "#5A6B85", "border": "#C3D2E8",
        "accent": "#99AFD7", "accent_hover": "#7E98C6", "accent_text": "#14213D",
        "hover": "#DCE6F5", "toggle_off": "#C9D6EA",
        "hl_space": "#D3EEDB",    # soft green
        "hl_unique": "#FFE0BF",   # soft orange
        "hl_nonkb": "#F8D5E4",    # soft pink
    },
    "dark": {
        "bg": "#16203A", "surface": "#1C2947", "panel": "#223358",
        "text": "#E6EDF8", "muted": "#9AAAC4", "border": "#34456A",
        "accent": "#99AFD7", "accent_hover": "#B3C6E6", "accent_text": "#0F1830",
        "hover": "#2C3F66", "toggle_off": "#3A4D75",
        "hl_space": "#2E5A45",
        "hl_unique": "#6B4D2E",
        "hl_nonkb": "#6A3D5A",
    },
}
P = PALETTES["light"]
FAMILY = "Segoe UI"

MODE_ONLY = "only"
MODE_ALL = "all"
VIEW_TEXT_LIMIT = 200_000

INVISIBLE_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]")
CONTROL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
UNIQUE_RE = re.compile(INVISIBLE_RE.pattern + "|" + CONTROL_RE.pattern)
SPACE_RE = re.compile(r"[\u00a0\u1680\u2000-\u200a\u202f\u205f\u3000]")
NONKB_RE = re.compile(r"[^\x00-\x7f]")

PACKAGE_PARTS = ("word/", "xl/", "ppt/")
META_TAGS = {
    "docProps/core.xml": ["dc:creator", "cp:lastModifiedBy", "cp:keywords",
                          "dc:description", "cp:category"],
    "docProps/app.xml": ["Company", "Manager"],
}
AUTHOR_RE = re.compile(r'w:author="([^"]*)"')
PROPERTY_RE = re.compile(r"<property\b.*?</property>", re.S)
TEXT_NODE_RE = re.compile(r"<(?:[A-Za-z0-9]+:)?t(?:\s[^>]*)?>([^<]*)</(?:[A-Za-z0-9]+:)?t>")

PDF_META_NAMES = {"/Author": "Author", "/Creator": "Creator",
                  "/Producer": "Producer", "/Keywords": "Keywords",
                  "/Subject": "Subject", "/Title": "Title"}
TYPE_NAMES = {"package": "Office or ZIP-based document", "pdf": "PDF",
              "text": "Plain text", "blocked": "Not supported"}


def resource_path(name):
    base = getattr(sys, "_MEIPASS", Path(__file__).resolve().parent)
    return str(Path(base) / name)


def pick_family():
    try:
        available = set(tkfont.families())
    except tk.TclError:
        available = set()
    for name in ("Nunito", "Varela Round", "Segoe UI Variable Text", "Segoe UI"):
        if name in available:
            return name
    return "Segoe UI"


def ease_out_bounce(t):
    n1, d1 = 7.5625, 2.75
    if t < 1 / d1:
        return n1 * t * t
    if t < 2 / d1:
        t -= 1.5 / d1
        return n1 * t * t + 0.75
    if t < 2.5 / d1:
        t -= 2.25 / d1
        return n1 * t * t + 0.9375
    t -= 2.625 / d1
    return n1 * t * t + 0.984375


def rrect(canvas, x1, y1, x2, y2, r, **kw):
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
           x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return canvas.create_polygon(pts, smooth=True, **kw)


# ---------------------------------------------------------------------------
# Document loading and cleaning
# ---------------------------------------------------------------------------
class Doc:
    def __init__(self, kind, path, reason=""):
        self.kind = kind
        self.path = Path(path)
        self.reason = reason
        self.raw_text = ""
        self.parts = {}
        self.meta = []


def tag_re(tag):
    t = re.escape(tag)
    return re.compile(rf"(<{t}(?:\s[^>]*)?>)(.*?)(</{t}>)", re.S)


def load_doc(path):
    src = Path(path)
    with open(src, "rb") as f:
        head = f.read(5)
    if head == b"%PDF-":
        return _load_pdf(src)
    if zipfile.is_zipfile(src):
        return _load_package(src)

    data = src.read_bytes()
    if b"\x00" in data:
        return Doc("blocked", src, "This binary file type is not supported.")
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return Doc("blocked", src, "This file cannot be read as text.")
    doc = Doc("text", src)
    doc.raw_text = text
    return doc


def _load_pdf(src):
    try:
        reader = PdfReader(str(src))
        if reader.is_encrypted and not reader.decrypt(""):
            return Doc("blocked", src, "This PDF is password-protected and cannot be cleaned.")
    except Exception as exc:
        return Doc("blocked", src, f"This PDF could not be read.\n\nDetails: {exc}")

    doc = Doc("pdf", src)
    try:
        doc.raw_text = "\n".join((p.extract_text() or "") for p in reader.pages[:10])
    except Exception:
        doc.raw_text = ""

    info = reader.metadata or {}
    for key, label in PDF_META_NAMES.items():
        value = info.get(key)
        if value and str(value).strip():
            doc.meta.append((label, str(value).strip()))
    try:
        if "/Metadata" in reader.trailer["/Root"]:
            doc.meta.append(("XMP metadata block", "present"))
    except Exception:
        pass
    return doc


def _load_package(src):
    doc = Doc("package", src)
    texts = []
    with zipfile.ZipFile(src) as z:
        for name in z.namelist():
            if not name.endswith((".xml", ".rels")):
                continue
            try:
                xml = z.read(name).decode("utf-8")
            except UnicodeDecodeError:
                continue
            doc.parts[name] = xml
            if name.startswith(PACKAGE_PARTS):
                texts.extend(html.unescape(t) for t in TEXT_NODE_RE.findall(xml))
            doc.meta += _metadata_items(name, xml)
    doc.raw_text = "\n".join(texts)
    return doc


def _metadata_items(name, xml):
    items = []
    for tag in META_TAGS.get(name, []):
        m = tag_re(tag).search(xml)
        if m and m.group(2).strip():
            items.append((tag, m.group(2).strip()))
    if name.startswith(PACKAGE_PARTS):
        authors = sorted({a for a in AUTHOR_RE.findall(xml) if a})
        if authors:
            items.append(("Comment/revision authors", ", ".join(authors)))
    if name == "docProps/custom.xml":
        n = len(PROPERTY_RE.findall(xml))
        if n:
            items.append(("Custom properties", str(n)))
    return items


def clean_text(text, mode):
    text = INVISIBLE_RE.sub("", text)
    if mode == MODE_ALL:
        text = CONTROL_RE.sub("", text)
        text = SPACE_RE.sub(" ", text)
    return text


def strip_metadata(name, xml):
    for tag in META_TAGS.get(name, []):
        xml = tag_re(tag).sub(lambda m: m.group(1) + m.group(3), xml, count=1)
    if name.startswith(PACKAGE_PARTS):
        xml = AUTHOR_RE.sub('w:author=""', xml)
    if name == "docProps/custom.xml":
        xml = PROPERTY_RE.sub("", xml)
    return xml


def _apply(text, mode, stats):
    new = clean_text(text, mode)
    stats["unique"] += len(UNIQUE_RE.findall(text)) - len(UNIQUE_RE.findall(new))
    stats["spaces"] += len(SPACE_RE.findall(text)) - len(SPACE_RE.findall(new))
    return new


def save_doc(doc, dst, mode):
    stats = {"unique": 0, "spaces": 0, "meta": 0}
    notes = []

    if doc.kind == "package":
        with zipfile.ZipFile(doc.path) as zin, \
             zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename in doc.parts:
                    original = doc.parts[item.filename]
                    new = _apply(original, mode, stats)
                    if mode == MODE_ALL:
                        stats["meta"] += len(_metadata_items(item.filename, original))
                        new = strip_metadata(item.filename, new)
                    data = new.encode("utf-8")
                zout.writestr(item.filename, data)

    elif doc.kind == "text":
        Path(dst).write_text(_apply(doc.raw_text, mode, stats), encoding="utf-8")

    elif doc.kind == "pdf":
        reader = PdfReader(str(doc.path))
        if reader.is_encrypted:
            reader.decrypt("")
        writer = PdfWriter(clone_from=reader)
        if mode == MODE_ALL:
            stats["meta"] = len(doc.meta)
            writer.add_metadata({k: "" for k in PDF_META_NAMES})
            root = writer.root_object
            if "/Metadata" in root:
                del root["/Metadata"]
        with open(dst, "wb") as f:
            writer.write(f)
        notes.append("Note: invisible characters are not changed in PDF files.")

    return notes, stats


def count_findings(text):
    return {"unique": len(UNIQUE_RE.findall(text)),
            "spaces": len(SPACE_RE.findall(text)),
            "nonkb": len(NONKB_RE.findall(text))}


def build_pattern(show_unique, show_spaces, show_nonkb):
    parts = []
    if show_unique:
        parts.append(f"(?P<unique>{UNIQUE_RE.pattern})")
    if show_spaces:
        parts.append(f"(?P<space>{SPACE_RE.pattern})")
    if show_nonkb:
        parts.append(f"(?P<nonkb>{NONKB_RE.pattern})")
    return re.compile("|".join(parts)) if parts else None


def preview_segments(text, rx):
    if rx is None:
        return [(text, None)]
    segments, pos = [], 0
    for m in rx.finditer(text):
        if m.start() > pos:
            segments.append((text[pos:m.start()], None))
        tag = m.lastgroup
        if tag == "unique":
            shown = f"[U+{ord(m.group(0)):04X}]"
        elif tag == "space":
            shown = "·"
        else:
            shown = m.group(0)
        segments.append((shown, tag))
        pos = m.end()
    if pos < len(text):
        segments.append((text[pos:], None))
    return segments


# ---------------------------------------------------------------------------
# Custom widgets
# ---------------------------------------------------------------------------
class RoundButton(tk.Canvas):
    def __init__(self, master, text, command, primary=False, bg=None):
        self._btn_text = text
        self._command = command
        self._primary = primary
        self._hovering = False
        self._btn_font = (FAMILY, 10, "bold" if primary else "normal")
        f = tkfont.Font(font=self._btn_font)
        self._bw = f.measure(text) + 40
        self._bh = f.metrics("linespace") + 18
        super().__init__(master, width=self._bw, height=self._bh, highlightthickness=0,
                         bd=0, cursor="hand2", bg=bg or P["bg"])
        self.bind("<Button-1>", self._click)
        self.bind("<Enter>", lambda e: self._set_hover(True))
        self.bind("<Leave>", lambda e: self._set_hover(False))
        self._draw()

    def _click(self, _event=None):
        if self._command:
            self._command()

    def _set_hover(self, value):
        self._hovering = value
        self._draw()

    def _draw(self):
        self.delete("all")
        if self._primary:
            fill = P["accent_hover"] if self._hovering else P["accent"]
            fg, line = P["accent_text"], P["accent_hover"]
        else:
            fill = P["hover"] if self._hovering else P["panel"]
            fg, line = P["text"], P["border"]
        rrect(self, 1, 1, self._bw - 1, self._bh - 1, 12, fill=fill, outline=line, width=1)
        self.create_text(self._bw / 2, self._bh / 2, text=self._btn_text,
                         fill=fg, font=self._btn_font)


class ToggleSwitch(tk.Canvas):
    def __init__(self, master, text, variable, command=None, bg=None):
        self._sw_text = text
        self._sw_var = variable
        self._sw_command = command
        self._sw_font = (FAMILY, 10)
        tw = tkfont.Font(font=self._sw_font).measure(text)
        super().__init__(master, width=44 + 10 + tw + 6, height=30, highlightthickness=0,
                         bd=0, cursor="hand2", bg=bg or P["bg"])
        self._sw_trace = self._sw_var.trace_add("write", lambda *a: self._draw())
        self.bind("<Button-1>", self._toggle)
        self.bind("<Destroy>", self._on_destroy)
        self._draw()

    def _on_destroy(self, _event=None):
        try:
            self._sw_var.trace_remove("write", self._sw_trace)
        except (tk.TclError, RuntimeError):
            pass

    def _toggle(self, _event=None):
        self._sw_var.set(not self._sw_var.get())
        if self._sw_command:
            self._sw_command()

    def _draw(self):
        self.delete("all")
        on = self._sw_var.get()
        x1, y1, x2, y2 = 2, 3, 46, 27
        rrect(self, x1, y1, x2, y2, 12, fill=P["accent"] if on else P["toggle_off"], outline="")
        kx = x2 - 12 if on else x1 + 12
        self.create_oval(kx - 9, 15 - 9, kx + 9, 15 + 9, fill="#FFFFFF", outline="")
        self.create_text(56, 15, text=self._sw_text, anchor="w", fill=P["text"],
                         font=self._sw_font)


class ThemeSwitch(tk.Canvas):
    def __init__(self, master, is_dark, command, bg):
        super().__init__(master, width=70, height=30, highlightthickness=0, bd=0,
                         cursor="hand2", bg=bg)
        self._is_dark = is_dark
        self._th_command = command
        self.bind("<Button-1>", lambda e: self._th_command())
        self._draw()

    def _draw(self):
        self.delete("all")
        rrect(self, 2, 3, 68, 27, 12, fill=P["toggle_off"], outline="")
        kx = 52 if self._is_dark else 18
        self.create_oval(kx - 10, 15 - 10, kx + 10, 15 + 10, fill=P["accent"], outline="")
        sun_color = P["muted"] if self._is_dark else P["accent_text"]
        moon_color = P["accent_text"] if self._is_dark else P["muted"]
        self.create_text(18, 15, text="☀", fill=sun_color, font=(FAMILY, 10))
        self.create_text(52, 15, text="☾", fill=moon_color, font=(FAMILY, 10))


# ---------------------------------------------------------------------------
# App
# ---------------------------------------------------------------------------
class DocOxApp(tk.Tk):
    BAR_H = 68
    LOGO_Y_CENTER = -170         # logo center, offset from the window center
    HEADER_X, HEADER_Y = 40, 34  # logo center in the top-left corner

    def __init__(self):
        super().__init__()
        global FAMILY
        FAMILY = pick_family()
        self.title(APP_NAME)
        self.geometry("980x700")
        self.minsize(900, 640)
        self.resizable(True, True)

        self.mode = "light"
        self._load_images()
        self.apply_style()
        self.configure(bg=P["bg"])

        self.src_var = tk.StringVar()
        self.dst_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.title_var = tk.StringVar(value="None")
        self.spec_var = tk.StringVar()
        self.show_meta = tk.BooleanVar(value=False)
        self.show_spaces = tk.BooleanVar(value=False)
        self.show_nonkb = tk.BooleanVar(value=False)
        self.show_unique = tk.BooleanVar(value=True)
        self.status = tk.StringVar(value="")
        self.version_var = tk.StringVar(value=VERSION)
        self.greeting = "Welcome"
        self.doc = None
        self.page = "intro"
        self._small_logo = False

        self.footer = self._build_footer()
        self.footer.pack(side="bottom", fill="x")
        self.body = ttk.Frame(self)
        self.body.pack(fill="both", expand=True)
        self.topbar = self._build_topbar()

        self.logo = tk.Label(self, bd=0, highlightthickness=0, bg=P["bg"])
        self._set_logo(small=False)
        self._place_logo(0.5, 0.5, 0, self.LOGO_Y_CENTER - 300)

        self.after(200, self._bounce)

    # --- images and style --------------------------------------------------
    def _load_images(self):
        self.logo_large = self._load_image(LOGO_LARGE)
        self.logo_small = self._load_image(LOGO_SMALL)
        if self.logo_large:
            self.iconphoto(True, self.logo_large)

    def _load_image(self, name):
        try:
            return tk.PhotoImage(file=resource_path(name))
        except tk.TclError:
            return None

    def _set_logo(self, small):
        self._small_logo = small
        img = self.logo_small if small and self.logo_small else self.logo_large
        if img is None:
            self.logo.configure(text=APP_NAME, font=(FAMILY, 26, "bold"), fg=P["text"])
            self.logo_w = self.logo_h = 0
            return
        self.logo.configure(image=img, text="")
        self.logo_w, self.logo_h = img.width(), img.height()

    def _place_logo(self, rx, ry, px, py):
        """rx, ry: anchor as a fraction of the window. px, py: pixel offset of the logo center."""
        self.logo.place(relx=rx, rely=ry,
                        x=round(px - self.logo_w / 2), y=round(py - self.logo_h / 2),
                        anchor="nw")

    def apply_style(self):
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure(".", background=P["bg"], foreground=P["text"], font=(FAMILY, 10))
        s.configure("TFrame", background=P["bg"])
        s.configure("Form.TFrame", background=P["bg"])
        s.configure("TLabel", background=P["bg"], foreground=P["text"])
        s.configure("Muted.TLabel", background=P["bg"], foreground=P["muted"])
        s.configure("Title.TLabel", font=(FAMILY, 14, "bold"))
        s.configure("Welcome.TLabel", font=(FAMILY, 20, "bold"))
        s.configure("TEntry", fieldbackground=P["panel"], foreground=P["text"],
                    bordercolor=P["border"], lightcolor=P["border"],
                    darkcolor=P["border"], padding=6)
        s.configure("TCombobox", fieldbackground=P["panel"], foreground=P["text"],
                    background=P["panel"], bordercolor=P["border"],
                    arrowcolor=P["text"], padding=5)
        s.map("TCombobox", fieldbackground=[("readonly", P["panel"])],
              foreground=[("readonly", P["text"])])
        s.configure("Vertical.TScrollbar", background=P["surface"],
                    troughcolor=P["bg"], bordercolor=P["bg"], arrowcolor=P["muted"])
        self.option_add("*TCombobox*Listbox.background", P["panel"])
        self.option_add("*TCombobox*Listbox.foreground", P["text"])
        self.option_add("*TCombobox*Listbox.selectBackground", P["accent"])
        self.option_add("*TCombobox*Listbox.selectForeground", P["accent_text"])

    # --- chrome: top bar and footer ---------------------------------------
    def _build_footer(self):
        f = tk.Frame(self, bg=P["bg"])
        tk.Label(f, textvariable=self.status, bg=P["bg"], fg=P["muted"],
                 font=(FAMILY, 9), anchor="w").pack(side="left", padx=20, pady=6)
        tk.Label(f, textvariable=self.version_var, bg=P["bg"], fg=P["muted"],
                 font=(FAMILY, 8)).pack(side="right", padx=20, pady=6)
        return f

    def _build_topbar(self):
        bar = tk.Frame(self, bg=P["surface"], height=self.BAR_H)
        bar.pack_propagate(False)
        tk.Frame(bar, bg=P["accent"], height=3).pack(side="bottom", fill="x")

        tk.Label(bar, text=APP_NAME, bg=P["surface"], fg=P["text"],
                 font=(FAMILY, 13, "bold")).pack(side="left", padx=(84, 14))
        self._menu_label(bar, "File", [
            ("Home", self.go_home),
            ("Check Update", lambda: webbrowser.open(RELEASES_URL)),
            "-",
            ("Exit", self.destroy),
        ])
        self._menu_label(bar, "Help", [
            ("About DocOx", lambda: self.show_page("about")),
            ("GitHub", lambda: webbrowser.open(GITHUB_URL)),
        ])
        ThemeSwitch(bar, is_dark=(self.mode == "dark"),
                    command=self.toggle_theme, bg=P["surface"]).pack(side="left", padx=(16, 0))
        return bar

    def _menu_label(self, parent, text, items):
        lbl = tk.Label(parent, text=text, bg=P["surface"], fg=P["text"],
                       font=(FAMILY, 10, "bold"), padx=12, pady=8, cursor="hand2")
        lbl.pack(side="left", padx=2)
        menu = tk.Menu(lbl, tearoff=0, bg=P["panel"], fg=P["text"],
                       activebackground=P["accent"], activeforeground=P["accent_text"],
                       bd=0, font=(FAMILY, 10))
        for item in items:
            if item == "-":
                menu.add_separator()
            else:
                menu.add_command(label=item[0], command=item[1])

        def popup(_event=None):
            menu.post(lbl.winfo_rootx(), lbl.winfo_rooty() + lbl.winfo_height())

        lbl.bind("<Button-1>", popup)
        lbl.bind("<Enter>", lambda e: lbl.configure(bg=P["hover"]))
        lbl.bind("<Leave>", lambda e: lbl.configure(bg=P["surface"]))

    def toggle_theme(self):
        global P
        self.mode = "dark" if self.mode == "light" else "light"
        P = PALETTES[self.mode]
        self.apply_style()
        self.configure(bg=P["bg"])
        self._rebuild_chrome()

    def _rebuild_chrome(self):
        self.footer.destroy()
        self.footer = self._build_footer()
        self.footer.pack(side="bottom", fill="x", before=self.body)

        self.topbar.destroy()
        self.topbar = self._build_topbar()

        if self.page == "intro":
            self.logo.configure(bg=P["bg"])
            self.show_intro(animate=False)
        else:
            self.topbar.pack(side="top", fill="x", before=self.body)
            self.logo.configure(bg=P["surface"])
            self.logo.lift()
            self.show_page(self.page)

    def fade_to(self, target, then=None, steps=10):
        start = float(self.attributes("-alpha"))

        def step(i):
            self.attributes("-alpha", start + (target - start) * i / steps)
            if i < steps:
                self.after(16, step, i + 1)
            elif then:
                then()

        step(1)

    def go_home(self):
        self.fade_to(0.0, then=self._home_reset)

    def _home_reset(self):
        self.show_intro(animate=False)
        self.fade_to(1.0)

    # --- intro -------------------------------------------------------------
    def clear_body(self):
        for w in self.body.winfo_children():
            w.destroy()

    def show_intro(self, animate=True):
        self.page = "intro"
        self.status.set("")
        self.clear_body()
        self.topbar.pack_forget()
        self.logo.configure(bg=P["bg"])
        self._set_logo(small=False)
        if animate:
            self._place_logo(0.5, 0.5, 0, self.LOGO_Y_CENTER - 300)
            self.after(200, self._bounce)
        else:
            self._place_logo(0.5, 0.5, 0, self.LOGO_Y_CENTER)
            self._build_form()

    def _bounce(self, i=0, frames=70):
        t = min(i / frames, 1)
        start = self.LOGO_Y_CENTER - 300
        py = start + (self.LOGO_Y_CENTER - start) * ease_out_bounce(t)
        self._place_logo(0.5, 0.5, 0, py)
        if i < frames:
            self.after(16, self._bounce, i + 1, frames)
        else:
            self.after(250, self._build_form)

    def _build_form(self):
        if self.page != "intro":
            return

        ThemeSwitch(self.body, is_dark=(self.mode == "dark"),
                    command=self.toggle_theme, bg=P["bg"]).place(
            relx=1.0, x=-24, y=16, anchor="ne")

        ttk.Label(self.body, text="Welcome Families!", style="Welcome.TLabel").place(
            relx=0.5, rely=0.5, y=20, anchor="center")

        form = ttk.Frame(self.body, style="Form.TFrame", padding=10)
        form.place(relx=0.5, rely=0.5, y=60, anchor="n", width=420)
        form.columnconfigure(1, weight=1)

        ttk.Label(form, text="Name").grid(row=0, column=0, sticky="w", padx=(0, 10))
        name_entry = ttk.Entry(form, textvariable=self.name_var)
        name_entry.grid(row=0, column=1, sticky="ew", pady=4)

        ttk.Label(form, text="Title").grid(row=1, column=0, sticky="w", padx=(0, 10))
        title_box = ttk.Combobox(form, textvariable=self.title_var,
                                 values=["Mr.", "Mrs.", "Specify", "None"], state="readonly")
        title_box.grid(row=1, column=1, sticky="ew", pady=4)
        title_box.bind("<<ComboboxSelected>>", self._on_title_change)

        self.spec_row = ttk.Frame(form, style="Form.TFrame")
        ttk.Label(self.spec_row, text="Specify").grid(row=0, column=0, sticky="w", padx=(0, 10))
        self.spec_entry = ttk.Entry(self.spec_row, textvariable=self.spec_var)
        self.spec_entry.grid(row=0, column=1, sticky="ew")
        self.spec_row.columnconfigure(1, weight=1)
        self.spec_row.grid(row=2, column=0, columnspan=2, sticky="ew", pady=4)
        if self.title_var.get() != "Specify":
            self.spec_row.grid_remove()

        RoundButton(form, "OK", self.on_ok, primary=True, bg=P["bg"]).grid(
            row=3, column=0, columnspan=2, sticky="e", pady=(14, 0))

        name_entry.bind("<Return>", lambda e: self.on_ok())
        self.spec_entry.bind("<Return>", lambda e: self.on_ok())
        name_entry.focus_set()

    def _on_title_change(self, _event=None):
        if self.title_var.get() == "Specify":
            self.spec_row.grid()
            self.spec_entry.focus_set()
        else:
            self.spec_row.grid_remove()

    def on_ok(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning(APP_NAME, "Please type your name.")
            return
        choice = self.title_var.get()
        if choice == "Specify":
            title = self.spec_var.get().strip()
            if not title:
                messagebox.showwarning(APP_NAME, "Please type the title you want.")
                return
        elif choice == "None":
            title = ""
        else:
            title = choice
        display = " ".join(part for part in (title, name) if part)
        self.greeting = f"Welcome, {display}"

        self.clear_body()
        self.page = "moving"
        self.topbar.pack(side="top", fill="x", before=self.body)
        self.logo.configure(bg=P["surface"])
        self.logo.lift()
        self._to_header()

    def _to_header(self, i=0, frames=28):
        t = min(i / frames, 1)
        t = t * t * (3 - 2 * t)
        rx = 0.5 * (1 - t)
        ry = 0.5 * (1 - t)
        px = self.HEADER_X * t
        py = self.LOGO_Y_CENTER * (1 - t) + self.HEADER_Y * t
        if t >= 0.5 and not self._small_logo:
            self._set_logo(small=True)
        self._place_logo(rx, ry, px, py)
        if i < frames:
            self.after(16, self._to_header, i + 1, frames)
        else:
            self.show_page("clean")

    # --- pages -------------------------------------------------------------
    def show_page(self, name):
        self.page = name
        self.logo.configure(bg=P["surface"])
        self.logo.lift()
        if not self._small_logo:
            self._set_logo(small=True)
        self._place_logo(0, 0, self.HEADER_X, self.HEADER_Y)
        self.topbar.pack(side="top", fill="x", before=self.body)
        self.clear_body()
        if name == "about":
            self._build_about()
        else:
            self._build_clean()
            self.render_preview()

    def _build_clean(self):
        page = ttk.Frame(self.body, padding=(24, 18, 24, 12))
        page.pack(fill="both", expand=True)

        ttk.Label(page, text=self.greeting, style="Welcome.TLabel").grid(
            row=0, column=0, columnspan=3, sticky="w")
        ttk.Label(page, text=TAGLINE, style="Muted.TLabel").grid(
            row=1, column=0, columnspan=3, sticky="w", pady=(0, 14))

        ttk.Label(page, text="Input file").grid(row=2, column=0, sticky="w")
        src_entry = ttk.Entry(page, textvariable=self.src_var)
        src_entry.grid(row=2, column=1, sticky="ew", padx=8)
        src_entry.bind("<Return>", lambda e: self.reload_doc())
        src_entry.bind("<FocusOut>", lambda e: self.reload_doc())
        RoundButton(page, "Browse…", self.pick_source, bg=P["bg"]).grid(row=2, column=2)

        ttk.Label(page, text="Save as").grid(row=3, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(page, textvariable=self.dst_var).grid(
            row=3, column=1, sticky="ew", padx=8, pady=(8, 0))
        RoundButton(page, "Browse…", self.pick_dest, bg=P["bg"]).grid(
            row=3, column=2, pady=(8, 0))

        ttk.Label(page, text="Preview").grid(row=4, column=0, sticky="w", pady=(16, 0))
        opts = ttk.Frame(page)
        opts.grid(row=4, column=1, columnspan=2, sticky="w", padx=8, pady=(10, 0))
        toggles = [("Remove metadata", self.show_meta),
                   ("Show spaces", self.show_spaces),
                   ("Show non-keyboard", self.show_nonkb),
                   ("Show unique code", self.show_unique)]
        for i, (label, var) in enumerate(toggles):
            ToggleSwitch(opts, label, var, command=self.render_preview, bg=P["bg"]).grid(
                row=i // 2, column=i % 2, sticky="w", padx=(0, 36), pady=2)

        pv = ttk.Frame(page)
        pv.grid(row=5, column=0, columnspan=3, sticky="nsew", pady=(12, 0))
        self.text = tk.Text(pv, wrap="word", font=("Consolas", 10), bg=P["panel"],
                            fg=P["text"], relief="flat", padx=14, pady=12,
                            highlightthickness=1, highlightbackground=P["border"],
                            borderwidth=0, state="disabled")
        sb = ttk.Scrollbar(pv, command=self.text.yview)
        self.text.configure(yscrollcommand=sb.set)
        self.text.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        self.text.tag_configure("space", background=P["hl_space"])
        self.text.tag_configure("nonkb", background=P["hl_nonkb"])
        self.text.tag_configure("unique", background=P["hl_unique"])

        btns = ttk.Frame(page)
        btns.grid(row=6, column=0, columnspan=3, sticky="w", pady=(14, 0))
        RoundButton(btns, "Fix ONLY invisible characters",
                    lambda: self.fix(MODE_ONLY), bg=P["bg"]).pack(side="left")
        RoundButton(btns, "Fix ALL unicode characters",
                    lambda: self.fix(MODE_ALL), primary=True, bg=P["bg"]).pack(side="left", padx=12)

        page.columnconfigure(1, weight=1)
        page.rowconfigure(5, weight=1)

    def _build_about(self):
        page = ttk.Frame(self.body, padding=32)
        page.pack(fill="both", expand=True)
        ttk.Label(page, text="About DocOx", style="Welcome.TLabel").pack(anchor="w")
        ttk.Label(page, text=VERSION, style="Muted.TLabel").pack(anchor="w", pady=(2, 18))
        ttk.Label(page, text=ABOUT_TEXT, wraplength=640, justify="left").pack(anchor="w")

        links = ttk.Frame(page)
        links.pack(anchor="w", pady=(24, 0))
        RoundButton(links, "♥  Donate", lambda: webbrowser.open(DONATE_URL),
                    primary=True, bg=P["bg"]).pack(side="left")
        RoundButton(links, "GitHub", lambda: webbrowser.open(GITHUB_URL),
                    bg=P["bg"]).pack(side="left", padx=12)

        ttk.Label(page, text="Made with love ❤", style="Muted.TLabel").pack(
            anchor="w", pady=(28, 0))

    # --- file handling -----------------------------------------------------
    def pick_source(self):
        path = filedialog.askopenfilename(title="Choose a document",
                                          filetypes=[("All files", "*.*")])
        if not path:
            return
        p = Path(path)
        self.src_var.set(str(p))
        self.dst_var.set(str(p.with_name(f"{p.stem}_clean{p.suffix}")))
        self.reload_doc()

    def pick_dest(self):
        current = Path(self.dst_var.get() or "clean.docx")
        path = filedialog.asksaveasfilename(
            title="Save clean copy as",
            initialdir=str(current.parent),
            initialfile=current.name,
            defaultextension=current.suffix)
        if path:
            self.dst_var.set(path)

    def reload_doc(self):
        raw = self.src_var.get().strip()
        if not raw or not Path(raw).is_file():
            self.doc = None
            self.render_preview()
            return
        try:
            self.doc = load_doc(raw)
        except Exception as exc:
            self.doc = None
            messagebox.showerror(APP_NAME, f"Could not read this file:\n{exc}")
        self.render_preview()

    # --- preview -----------------------------------------------------------
    def _show(self, content):
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", content)
        self.text.configure(state="disabled")

    def _findings_text(self):
        c = count_findings(self.doc.raw_text)
        return (f"Found {c['unique']} invisible or control characters, "
                f"{c['spaces']} special spaces, {c['nonkb']} non-keyboard characters, "
                f"{len(self.doc.meta)} metadata item(s).")

    def render_preview(self):
        if not hasattr(self, "text"):
            return
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")

        if self.doc is None:
            self.text.insert("end", "Choose a document to see its preview.")
            self.status.set("Choose a document to begin.")
            self.text.configure(state="disabled")
            return
        if self.doc.kind == "blocked":
            self.text.insert("end", f"File: {self.doc.path.name}\n\n{self.doc.reason}")
            self.status.set("This file cannot be cleaned.")
            self.text.configure(state="disabled")
            return

        if self.show_meta.get():
            self.text.insert("end", f"File: {self.doc.path.name}\n")
            self.text.insert("end", f"Type: {TYPE_NAMES[self.doc.kind]}\n\nMetadata:\n")
            if self.doc.meta:
                for label, value in self.doc.meta:
                    self.text.insert("end", f"  {label}: {value}\n")
            else:
                self.text.insert("end", "  None found\n")
            self.text.insert("end", "\n" + "-" * 48 + "\n\n")

        if not self.doc.raw_text.strip():
            self.text.insert("end", "No readable text was found in this file.")
        else:
            rx = build_pattern(self.show_unique.get(), self.show_spaces.get(),
                               self.show_nonkb.get())
            body = self.doc.raw_text[:VIEW_TEXT_LIMIT]
            for chunk, tag in preview_segments(body, rx):
                if tag:
                    self.text.insert("end", chunk, tag)
                else:
                    self.text.insert("end", chunk)

        self.status.set(self._findings_text())
        self.text.configure(state="disabled")

    # --- fixing ------------------------------------------------------------
    def fix(self, mode):
        src = self.src_var.get().strip()
        dst = self.dst_var.get().strip()
        if not src or not Path(src).is_file():
            messagebox.showwarning(APP_NAME, "Please choose an existing input file.")
            return
        if not dst:
            messagebox.showwarning(APP_NAME, "Please choose where to save the copy.")
            return
        if Path(dst).resolve() == Path(src).resolve():
            messagebox.showerror(APP_NAME, "The output must be a different file "
                                           "from the original.")
            return
        if not Path(dst).parent.is_dir():
            messagebox.showerror(APP_NAME, "The output folder does not exist.")
            return

        self.reload_doc()
        if self.doc is None:
            return
        if self.doc.kind == "blocked":
            messagebox.showerror(APP_NAME, self.doc.reason)
            return

        try:
            notes, stats = save_doc(self.doc, dst, mode)
        except Exception as exc:
            messagebox.showerror(APP_NAME, f"Could not save the file:\n{exc}")
            return

        label = ("Fix ONLY invisible characters" if mode == MODE_ONLY
                 else "Fix ALL unicode characters")
        lines = [f"Saved to: {dst}", "", f"Mode: {label}", "", "Removed:",
                 f"  Invisible or control characters: {stats['unique']}"]
        if mode == MODE_ALL:
            lines.append(f"  Special spaces converted to normal spaces: {stats['spaces']}")
            lines.append(f"  Metadata items: {stats['meta']}")
        lines += [""] + notes + ["", "The original file was not changed."]
        self._show("\n".join(lines))
        self.status.set(f"Saved {Path(dst).name}.")
        messagebox.showinfo(APP_NAME, "Clean copy saved.")


if __name__ == "__main__":
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass
    DocOxApp().mainloop()