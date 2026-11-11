"""StudySphere - one-file app: screens, reader, Canva-style text/draw tools, storage and theme.

Run with:  python app.py   (Android entry point is this same file; see buildozer.spec)
"""


# ==========================================================================
# ui_theme
# ==========================================================================

"""Shared, theme-aware UI pieces for StudySphere (mobile).

Kivy's stock Popup / ColorPicker / FileChooser are drawn on a dark background,
which is why some cards looked black against the light Canva-style app.
Everything here draws its own rounded card using the app palette instead.
"""
import colorsys
import io
import os

from PIL import Image as PILImage, ImageFilter
from kivy.core.image import Image as CoreImage
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivy.logger import Logger
from kivy.metrics import dp
from kivy.properties import ListProperty
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.popup import Popup as _KivyPopup
from kivy.uix.slider import Slider
from kivy.uix.widget import Widget

# Light "Canva" palette (default). app.py calls set_palette() when the theme changes.
_PAL = {
    "CARD_BG": (1.0, 1.0, 1.0, 1),
    "TEXT_PRIMARY": (0.059, 0.063, 0.082, 1),
    "TEXT_MUTED": (0.42, 0.44, 0.52, 1),
    "ACCENT_TEAL": (0.0, 0.769, 0.800, 1),
    "ACCENT_PURPLE": (0.490, 0.165, 0.910, 1),
    "BORDER_COLOR": (0.86, 0.87, 0.92, 1),
    "BUTTON_BG": (0.933, 0.941, 0.988, 1),
}


def set_palette(palette):
    """Update the colours used by popups created from now on."""
    for key in ("CARD_BG", "TEXT_PRIMARY", "TEXT_MUTED", "ACCENT_TEAL",
                "BORDER_COLOR", "BUTTON_BG"):
        if key in palette:
            _PAL[key] = tuple(palette[key])


def palette():
    return dict(_PAL)


class ThemedPopup(_KivyPopup):
    """Drop-in replacement for kivy Popup: rounded card in the app theme."""

    def __init__(self, **kw):
        pal = dict(_PAL)
        pal.update(kw.pop("palette", None) or {})
        self._blur_background = kw.pop("blur_background", False)
        self._blur_backdrop = None
        # Colour arguments from old call-sites are ignored on purpose: the
        # card always follows the theme so it can never turn out black.
        for key in ("background_color", "title_color"):
            kw.pop(key, None)
        kw["background"] = ""
        kw["background_color"] = (0, 0, 0, 0)
        kw["title_color"] = pal["TEXT_PRIMARY"]
        kw.setdefault("separator_color", pal["ACCENT_TEAL"])
        kw.setdefault("separator_height", dp(2))
        kw.setdefault("title_size", "16sp")
        kw.setdefault("title_align", "left")
        kw.setdefault("auto_dismiss", True)
        # Kivy paints overlay_color over the whole window *including the card*,
        # which turned white popups dull grey. The dimming is drawn as a
        # separate scrim underneath the popup instead (see _add_scrim).
        self._scrim_alpha = kw.pop("overlay_color", (0, 0, 0, 0.40))[3]
        kw["overlay_color"] = (0, 0, 0, 0)
        super().__init__(**kw)
        self._pal = pal
        with self.canvas.before:
            Color(*pal["CARD_BG"])
            self._card = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(20)])
            Color(*pal["BORDER_COLOR"])
        self.bind(pos=self._sync_card, size=self._sync_card)
        self.bind(on_dismiss=self._remove_blur_backdrop)

    def _sync_card(self, *_):
        self._card.pos, self._card.size = self.pos, self.size

    def open(self, *args, **kwargs):
        if self._blur_background:
            self._add_blurred_backdrop()
        if self._blur_backdrop is None:
            self._add_scrim()
        return super().open(*args, **kwargs)

    def _add_scrim(self):
        scrim = Widget(size_hint=(None, None), size=Window.size, pos=(0, 0))
        with scrim.canvas:
            Color(0.05, 0.06, 0.10, min(self._scrim_alpha, 0.5))
            self._scrim_rect = Rectangle(pos=(0, 0), size=Window.size)
        self._blur_backdrop = scrim
        Window.add_widget(scrim)
        Window.bind(size=self._resize_blur_backdrop)

    def _add_blurred_backdrop(self):
        screenshot_path = ""
        try:
            screenshot_path = Window.screenshot()
            if not screenshot_path or not os.path.isfile(screenshot_path):
                raise OSError("Kivy did not create a popup backdrop screenshot.")
            with PILImage.open(screenshot_path) as screenshot:
                blurred = screenshot.convert("RGBA").filter(
                    ImageFilter.GaussianBlur(radius=dp(8))
                )
                image_bytes = io.BytesIO()
                blurred.save(image_bytes, format="PNG")
            image_bytes.seek(0)
            texture = CoreImage(image_bytes, ext="png").texture
            self._blur_backdrop = Image(
                texture=texture,
                size=Window.size,
                pos=(0, 0),
                size_hint=(None, None),
                fit_mode="fill",
                color=(0.82, 0.83, 0.88, 1),
            )
            Window.add_widget(self._blur_backdrop)
            Window.bind(size=self._resize_blur_backdrop)
        except (OSError, RuntimeError, ValueError) as error:
            Logger.warning("StudySphere: could not blur popup backdrop: %s", error)
            self._remove_blur_backdrop()
        finally:
            if screenshot_path and os.path.exists(screenshot_path):
                try:
                    os.remove(screenshot_path)
                except OSError as error:
                    Logger.warning(
                        "StudySphere: could not remove popup screenshot: %s", error
                    )

    def _resize_blur_backdrop(self, _window, size):
        if self._blur_backdrop is not None:
            self._blur_backdrop.size = size
            if hasattr(self, "_scrim_rect"):
                self._scrim_rect.size = size

    def _remove_blur_backdrop(self, *_args):
        if self._blur_backdrop is not None:
            Window.unbind(size=self._resize_blur_backdrop)
            Window.remove_widget(self._blur_backdrop)
            self._blur_backdrop = None


class _Swatch(Widget):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.rgba = (1, 1, 1, 1)
        with self.canvas:
            self._line_c = Color(*_PAL["BORDER_COLOR"])
            self._line = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(14)])
            self._c = Color(*self.rgba)
            self._fill = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(13)])
        self.bind(pos=self._u, size=self._u)

    def _u(self, *_):
        self._line.pos, self._line.size = self.pos, self.size
        self._fill.pos = (self.x + dp(1), self.y + dp(1))
        self._fill.size = (self.width - dp(2), self.height - dp(2))

    def set_rgba(self, rgba):
        self._c.rgba = rgba


class HSVColorPicker(BoxLayout):
    """Light, touch-friendly colour picker (hue / saturation / brightness).

    Use `picker.color` (RGBA list) exactly like kivy's ColorPicker.
    """
    color = ListProperty([1, 1, 1, 1])

    def __init__(self, color=(1, 1, 1, 1), **kw):
        kw.setdefault("orientation", "vertical")
        kw.setdefault("spacing", dp(10))
        super().__init__(**kw)
        self._busy = False
        h, s, v = colorsys.rgb_to_hsv(*[float(c) for c in color[:3]])
        self.swatch = _Swatch(size_hint_y=1)
        self.add_widget(self.swatch)
        self.hex_lbl = Label(text="", color=_PAL["TEXT_MUTED"], size_hint_y=None, height=dp(22),
                             font_size="13sp", bold=True)
        self.add_widget(self.hex_lbl)
        self.sliders = {}
        for key, label, val in (("h", "Hue", h), ("s", "Saturation", s), ("v", "Brightness", v)):
            row = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(8))
            lab = Label(text=label, color=_PAL["TEXT_PRIMARY"], size_hint_x=None, width=dp(86),
                        font_size="13sp", halign="left", valign="middle")
            lab.bind(size=lambda i, sz: setattr(i, "text_size", sz))
            sl = Slider(min=0, max=1, value=val, cursor_size=(dp(26), dp(26)), value_track=True,
                        value_track_color=_PAL["ACCENT_PURPLE"], value_track_width=dp(3))
            sl.bind(value=self._changed)
            self.sliders[key] = sl
            row.add_widget(lab)
            row.add_widget(sl)
            self.add_widget(row)
        self._changed()

    def _changed(self, *_):
        r, g, b = colorsys.hsv_to_rgb(self.sliders["h"].value, self.sliders["s"].value,
                                      self.sliders["v"].value)
        self.color = [r, g, b, 1]
        self.swatch.set_rgba((r, g, b, 1))
        self.hex_lbl.text = "#%02X%02X%02X" % (int(r * 255), int(g * 255), int(b * 255))


# ==========================================================================
# storage
# ==========================================================================

"""Persistent storage for StudySphere: bookmarks and page annotations.

Safety rules:
  * Writes are atomic (temp file + os.replace), so a crash cannot leave a
    half-written file.
  * An unreadable file is renamed to ``*.corrupt`` instead of being treated as
    empty and overwritten.
  * Data lives in the per-user data directory (writable on every platform),
    not next to the code. Old files next to the code are migrated once.
"""
import copy
import hashlib
import json
import logging
import os

log = logging.getLogger("studysphere.storage")

MAX_BOOKMARKS = 30

_data_dir_override = None
_annotation_cache = {}  # book_id -> {str(page_index): strokes}


def set_data_dir(path):
    """Override the data directory (used by tests)."""
    global _data_dir_override
    _data_dir_override = path
    _annotation_cache.clear()


def data_dir():
    if _data_dir_override:
        path = _data_dir_override
    else:
        path = None
        try:
            from kivy.app import App
            app = App.get_running_app()
            if app is not None:
                path = app.user_data_dir
        except Exception:
            log.debug("kivy not available, using fallback data dir", exc_info=True)
        if not path:
            path = os.path.join(APP_FOLDER, "user_data")
    os.makedirs(path, exist_ok=True)
    return path


def bookmarks_path():
    return os.path.join(data_dir(), "reader_bookmarks.json")


def annotations_dir():
    path = os.path.join(data_dir(), "annotations")
    os.makedirs(path, exist_ok=True)
    return path


# --------------------------------------------------------------- JSON helpers

def load_json_store(path):
    """Return the stored dict. Corrupt files are set aside, never overwritten."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        return data if isinstance(data, dict) else {}
    except FileNotFoundError:
        return {}
    except (ValueError, OSError):
        log.exception("Could not read %s; keeping a .corrupt copy", path)
        try:
            os.replace(path, path + ".corrupt")
        except OSError:
            log.exception("Could not back up unreadable file %s", path)
        return {}


def save_json_store(path, data):
    """Atomically write ``data``. Returns True on success."""
    tmp = path + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
        return True
    except (OSError, TypeError, ValueError):
        log.exception("Could not save %s", path)
        try:
            os.remove(tmp)
        except OSError:
            pass
        return False


# ------------------------------------------------------------------ bookmarks

def load_bookmarks():
    migrate_legacy_files()
    return load_json_store(bookmarks_path()).get("bookmarks", [])


def save_bookmark(entry):
    """Add or refresh a bookmark for the selected book."""
    migrate_legacy_files()
    data = load_json_store(bookmarks_path())
    bookmarks = [
        item for item in data.get("bookmarks", [])
        if not (
            item.get("class_num") == entry["class_num"]
            and item.get("subject") == entry["subject"]
            and item.get("title") == entry["title"]
        )
    ]
    bookmarks.insert(0, entry)
    data["bookmarks"] = bookmarks[:MAX_BOOKMARKS]
    save_json_store(bookmarks_path(), data)
    return data["bookmarks"]


# ---------------------------------------------------------------- annotations

def _book_id(book_title, class_num, subject):
    raw = f"{class_num}|{subject}|{book_title}"
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:16]


def _book_file(book_id):
    return os.path.join(annotations_dir(), f"{book_id}.json")


def _load_book(book_id):
    if book_id not in _annotation_cache:
        _annotation_cache[book_id] = load_json_store(_book_file(book_id))
    return _annotation_cache[book_id]


def load_page_annotations(book_title, class_num, subject, page_index):
    migrate_legacy_files()
    book = _load_book(_book_id(book_title, class_num, subject))
    return copy.deepcopy(book.get(str(page_index), []))


def save_page_annotations(book_title, class_num, subject, page_index, strokes):
    migrate_legacy_files()
    book_id = _book_id(book_title, class_num, subject)
    book = _load_book(book_id)
    if strokes:
        book[str(page_index)] = copy.deepcopy(strokes)
    else:
        book.pop(str(page_index), None)
    save_json_store(_book_file(book_id), book)


# ------------------------------------------------------------------ migration

_migrated = False


def migrate_legacy_files():
    """One-time import of files that used to live next to the code."""
    global _migrated
    if _migrated:
        return
    _migrated = True
    marker = os.path.join(data_dir(), ".migrated_v1")
    if os.path.exists(marker):
        return
    old_dir = APP_FOLDER  # asset_path() used to put these files here

    old_bookmarks = os.path.join(old_dir, "reader_bookmarks.json")
    if os.path.isfile(old_bookmarks) and not os.path.isfile(bookmarks_path()):
        old = load_json_store(old_bookmarks)
        if old:
            save_json_store(bookmarks_path(), old)

    old_annotations = os.path.join(old_dir, "reader_annotations.json")
    if os.path.isfile(old_annotations):
        old = load_json_store(old_annotations)
        grouped = {}
        for key, strokes in old.items():
            parts = key.split("|")
            if len(parts) != 4:
                continue
            class_num, subject, title, page = parts
            grouped.setdefault(_book_id(title, class_num, subject), {})[page] = strokes
        for book_id, pages in grouped.items():
            if not os.path.isfile(_book_file(book_id)):
                save_json_store(_book_file(book_id), pages)
    try:
        open(marker, "w").close()
    except OSError:
        log.exception("Could not write migration marker")


# ==========================================================================
# text_style
# ==========================================================================

"""Plain-Python data and helpers for StudySphere's Canva-style "Add text" tool.

Nothing in here imports Kivy, so it can be unit tested anywhere
(``python -m unittest discover tests``).
"""

# Keys that make up a text box's *style* (used by "Copy style" / "Paste style").
STYLE_KEYS = (
    "font_family", "font_size", "bold", "italic", "underline", "strikethrough",
    "color", "alignment", "line_spacing", "effect", "script", "list_style",
    "bullet", "wrap_width",
)

# Text effects, in the order the Effects sheet shows them.
EFFECT_TABS = (
    ("Shadows", (("none", "None"), ("drop", "Drop"), ("glow", "Glow"), ("echo", "Echo"))),
    ("Shape", (("none", "None"), ("outline", "Outline"), ("background", "Background"))),
)
TEXT_EFFECTS = ("none", "drop", "glow", "echo", "outline", "background")

# "Default text styles" cards on the Text sheet: (card caption, text that is
# inserted, style values).
DEFAULT_TEXT_STYLES = (
    ("Add a heading", "Add a heading", {"font_size": 30, "bold": True}),
    ("Add a subheading", "Add a subheading", {"font_size": 22, "bold": True}),
    ("Add a little bit of body text", "Add a little bit of body text", {"font_size": 16}),
)

# "Text styles" sheet rows: (name, style values, preview font size).
DOCUMENT_STYLES = (
    ("Title", {"font_size": 36, "bold": True, "italic": False}, 24),
    ("Subtitle", {"font_size": 22, "bold": False, "italic": True}, 18),
    ("Heading", {"font_size": 30, "bold": True, "italic": False}, 22),
    ("Subheading", {"font_size": 22, "bold": True, "italic": False}, 17),
    ("Section header", {"font_size": 16, "bold": True, "italic": False}, 14),
    ("Body", {"font_size": 16, "bold": False, "italic": False}, 14),
)

PLACEHOLDER_TEXT = "Your paragraph text"

MIN_FONT_SIZE = 8
MAX_FONT_SIZE = 96
MIN_LINE_SPACING = 0.8
MAX_LINE_SPACING = 3.0
MIN_WRAP_WIDTH = 0.2
MAX_WRAP_WIDTH = 1.0


def _rgb(hex_value):
    hex_value = hex_value.lstrip("#")
    return tuple(int(hex_value[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (1,)


# The "Default solid colours" grid from Canva's colour sheet: 4 rows x 7.
SOLID_COLORS = (
    ("Black", _rgb("000000")), ("Charcoal", _rgb("545454")),
    ("Dark grey", _rgb("737373")), ("Grey", _rgb("A6A6A6")),
    ("Silver", _rgb("BFBFBF")), ("Light grey", _rgb("D9D9D9")),
    ("White", _rgb("FFFFFF")),

    ("Red", _rgb("FF1616")), ("Coral", _rgb("FF5757")),
    ("Pink", _rgb("FF66C4")), ("Orchid", _rgb("CB6CE6")),
    ("Purple", _rgb("8C52FF")), ("Violet", _rgb("5E17EB")),
    ("Deep violet", _rgb("4B14C8")),

    ("Teal", _rgb("0097B2")), ("Cyan", _rgb("0CC0DF")),
    ("Aqua", _rgb("5CE1E6")), ("Sky blue", _rgb("38B6FF")),
    ("Blue", _rgb("5271FF")), ("Navy", _rgb("004AAD")),
    ("Indigo", _rgb("03189C")),

    ("Green", _rgb("00BF63")), ("Lime", _rgb("7ED957")),
    ("Light lime", _rgb("C1FF72")), ("Yellow", _rgb("FFDE59")),
    ("Amber", _rgb("FFBD59")), ("Orange", _rgb("FF914D")),
    ("Orange red", _rgb("F2692A")),
)

# Quick colours shown in the "Text colours" row when the page has none yet.
QUICK_COLORS = (
    (0.05, 0.05, 0.08, 1), (0.90, 0.18, 0.16, 1), (0.16, 0.42, 0.90, 1),
    (0.13, 0.66, 0.30, 1), (0.58, 0.27, 0.85, 1), (0.96, 0.68, 0.24, 1),
)


def colors_match(first, second, tolerance=0.02):
    """True when two RGB(A) colours are visually the same."""
    return all(abs(a - b) <= tolerance for a, b in zip(first[:3], second[:3]))


def color_name(rgba):
    """Name of the nearest palette colour when it is close enough, otherwise
    the hex code (as Canva shows under "Text colour")."""
    best_name, best_distance = None, 1e9
    for name, value in SOLID_COLORS:
        distance = sum((a - b) ** 2 for a, b in zip(rgba[:3], value[:3])) ** 0.5
        if distance < best_distance:
            best_name, best_distance = name, distance
    if best_distance <= 0.06:
        return best_name
    return "#%02X%02X%02X" % tuple(int(round(max(0, min(1, c)) * 255)) for c in rgba[:3])


def list_style_of(stroke):
    """'none' | 'bullet' | 'number'. Honours the older boolean ``bullet`` key."""
    style = stroke.get("list_style")
    if style in ("none", "bullet", "number"):
        return style
    return "bullet" if stroke.get("bullet", False) else "none"


def format_list_text(text, style):
    """Prefix every line with a bullet or a running number."""
    lines = text.split("\n")
    if style == "bullet":
        return "\n".join("• " + line for line in lines)
    if style == "number":
        return "\n".join(f"{number}. {line}" for number, line in enumerate(lines, 1))
    return text


def clamp(value, low, high):
    return max(low, min(high, value))


def style_of(stroke):
    """Copy only the style keys of a text stroke."""
    return {key: stroke[key] for key in STYLE_KEYS if key in stroke}


def document_colors(strokes, limit=5):
    """Distinct colours already used by text on this page (newest last)."""
    seen = []
    for stroke in strokes:
        if stroke.get("kind") != "text":
            continue
        color = tuple(stroke.get("color", (0.05, 0.05, 0.08, 1)))
        if not any(colors_match(color, other) for other in seen):
            seen.append(color)
    return seen[-limit:]


def document_fonts(strokes, current=None):
    """Fonts already used on this page, current font first."""
    fonts = [current] if current else []
    for stroke in strokes:
        if stroke.get("kind") == "text":
            family = stroke.get("font_family", "Canva Sans")
            if family not in fonts:
                fonts.append(family)
    return fonts


def rects_overlap(first, second):
    """Rectangles are (left, bottom, right, top)."""
    return not (
        first[2] < second[0] or second[2] < first[0]
        or first[3] < second[1] or second[3] < first[1]
    )


def aligned_position(how, left, bottom, right, top, width, height):
    """Top-left corner (x, y) of a ``width`` x ``height`` box aligned to the page.

    The page is (left, bottom, right, top); y grows upwards and a text box is
    anchored by its top-left corner. ``how`` is left/center/right/top/middle/bottom.
    Returns ``(x, y)``; an axis that ``how`` does not touch is ``None``.
    """
    x = y = None
    if how == "left":
        x = left
    elif how == "center":
        x = (left + right - width) / 2
    elif how == "right":
        x = right - width
    elif how == "top":
        y = top
    elif how == "middle":
        y = (bottom + top + height) / 2
    elif how == "bottom":
        y = bottom + height
    return x, y


def shifted_index(index, delta, length):
    """New list position after moving an item ``delta`` places (clamped)."""
    return int(clamp(index + delta, 0, max(0, length - 1)))


def _number_list(values, limit=200000):
    if not isinstance(values, (list, tuple)) or len(values) > limit:
        return None
    out = []
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return None
        out.append(float(value))
    return out


def _colour(value, default):
    if isinstance(value, (list, tuple)) and 3 <= len(value) <= 4 and all(
        isinstance(c, (int, float)) and not isinstance(c, bool) for c in value
    ):
        rgba = [clamp(float(c), 0.0, 1.0) for c in value]
        return rgba + [1.0] * (4 - len(rgba))
    return list(default)


def sanitize_stroke(stroke):
    """Return a safe copy of a saved stroke, or None when it is unusable.

    Annotation files live on disk and may be damaged or edited by hand, so
    anything that is not the expected shape is dropped instead of crashing.
    """
    if not isinstance(stroke, dict):
        return None
    kind = stroke.get("kind")
    clean = dict(stroke)
    if kind in ("draw", "highlight"):
        points = _number_list(stroke.get("points"))
        if points is None or len(points) < 4 or len(points) % 2:
            return None
        clean["points"] = points
        width = stroke.get("width", 3)
        clean["width"] = clamp(float(width), 0.5, 200.0) if isinstance(width, (int, float)) and not isinstance(width, bool) else 3.0
        clean["color"] = _colour(stroke.get("color"), (0, 0, 0, 1))
        return clean
    if kind == "text":
        text = stroke.get("text", "")
        position = _number_list(stroke.get("pos"), 2)
        if not isinstance(text, str) or position is None or len(position) != 2:
            return None
        clean["text"] = text[:5000]
        clean["pos"] = position
        size = stroke.get("font_size", 18)
        clean["font_size"] = int(clamp(size, MIN_FONT_SIZE, MAX_FONT_SIZE)) if isinstance(size, (int, float)) and not isinstance(size, bool) else 18
        clean["color"] = _colour(stroke.get("color"), (0.05, 0.05, 0.08, 1))
        if not isinstance(stroke.get("font_family", ""), str):
            clean["font_family"] = "Canva Sans"
        return clean
    return None


# ==========================================================================
# text_sheets
# ==========================================================================

"""Canva-style "Add text" experience for the StudySphere reader.

Everything here mirrors the Canva phone editor shown in the reference video:

  * a "Text" bottom sheet (search, "Add a text box", default text styles,
    dynamic text) that opens from the Add-text tool,
  * a compact typing bar while the keyboard is up,
  * a scrolling bottom dock (Edit, Font, Text styles, Font size, Colour,
    Format, Advanced, Effects, Layers, Position, More) once a text box is
    selected,
  * one white rounded bottom sheet per dock item, each with a grabber, a
    centred title and a tick, and
  * drawn (not font-glyph) icons so they look the same on every platform.

``app.py`` only creates a :class:`TextToolController` and forwards a few
events to it; the page drawing itself stays in ``AnnotationLayer``.
"""
import copy
import math
import os

from kivy.clock import Clock
from kivy.core.image import Image as CoreImage
from kivy.core.text import Label as CoreLabel
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line, Rectangle, RoundedRectangle
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.slider import Slider
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget

pass  # (merged into this file)

try:  # the custom colour picker is optional
    pass  # (merged into this file)
except Exception:  # pragma: no cover - ui_theme always ships with the app
    HSVColorPicker = None

# Canva colours (the sheets stay white in both app themes, like Canva)
PURPLE = (0.490, 0.165, 0.910, 1)
PURPLE_SOFT = (0.925, 0.890, 0.990, 1)
INK = (0.08, 0.08, 0.10, 1)
MUTED = (0.42, 0.44, 0.52, 1)
BORDER = (0.86, 0.87, 0.91, 1)
SURFACE = (1, 1, 1, 1)
FIELD_BG = (0.94, 0.94, 0.96, 1)
CLEAR = (0, 0, 0, 0)


# --------------------------------------------------------------------------
# Small drawing / widget helpers
# --------------------------------------------------------------------------

def _outline_args(widget, radii):
    if len(radii) == 1:
        return (widget.x, widget.y, widget.width, widget.height, radii[0])
    return (widget.x, widget.y, widget.width, widget.height, *radii)


def paint(widget, fill=None, border=None, radius=12, border_width=1.0):
    """Give ``widget`` a rounded background and outline that follow its size.

    Returns ``{"fill": Color, "border": Color}`` so colours can change later.
    """
    radii = list(radius) if isinstance(radius, (list, tuple)) else [radius]
    with widget.canvas.before:
        fill_color = Color(*(fill or CLEAR))
        fill_rect = RoundedRectangle(pos=widget.pos, size=widget.size, radius=radii)
        border_color = Color(*(border or CLEAR))
        outline = Line(rounded_rectangle=_outline_args(widget, radii), width=border_width)

    def sync(*_args):
        fill_rect.pos = widget.pos
        fill_rect.size = widget.size
        outline.rounded_rectangle = _outline_args(widget, radii)

    widget.bind(pos=sync, size=sync)
    return {"fill": fill_color, "border": border_color}


def make_label(text, size=14, color=INK, bold=False, halign="left", height=None,
               markup=False, **kw):
    """A Label that aligns its text inside its own box."""
    kw.setdefault("size_hint_y", None if height else 1)
    label = Label(
        text=text, font_size=f"{size}sp", color=color, bold=bold,
        halign=halign, valign="middle", markup=markup, **kw
    )
    if height:
        label.height = height
    label.bind(size=lambda inst, value: setattr(inst, "text_size", value))
    return label


def _luminance(rgba):
    return 0.299 * rgba[0] + 0.587 * rgba[1] + 0.114 * rgba[2]


def draw_text_with_effect(texture, x, y, effect, color):
    """Draw the under-layers of a Canva-style text effect for ``texture`` at
    (x, y). Must be called inside ``with canvas:``; the caller then draws the
    text. The colour is reset to the text colour before returning."""
    width, height = texture.size
    size = (width, height)
    red, green, blue = color[0], color[1], color[2]
    alpha = color[3] if len(color) > 3 else 1
    if effect == "drop":
        Color(0, 0, 0, 0.45)
        Rectangle(texture=texture, pos=(x + 3, y - 3), size=size)
    elif effect == "echo":
        for step, strength in ((8, 0.25), (4, 0.5)):
            Color(red, green, blue, strength)
            Rectangle(texture=texture, pos=(x + step, y - step), size=size)
    elif effect == "outline":
        Color(*((0.08, 0.08, 0.10, 1) if _luminance(color) > 0.55 else (1, 1, 1, 1)))
        for dx, dy in (
            (-2, 0), (2, 0), (0, -2), (0, 2),
            (-1.5, -1.5), (1.5, -1.5), (-1.5, 1.5), (1.5, 1.5),
        ):
            Rectangle(texture=texture, pos=(x + dx, y + dy), size=size)
    elif effect == "glow":
        for radius, strength in ((6, 0.08), (4, 0.14), (2, 0.24)):
            Color(red, green, blue, strength)
            for step in range(8):
                angle = step * math.pi / 4
                Rectangle(
                    texture=texture, size=size,
                    pos=(x + radius * math.cos(angle), y + radius * math.sin(angle)),
                )
    elif effect == "background":
        Color(*((0.08, 0.08, 0.10, 1) if _luminance(color) > 0.6 else (1, 0.93, 0.60, 1)))
        RoundedRectangle(pos=(x - 8, y - 4), size=(width + 16, height + 8), radius=[8])
    Color(red, green, blue, alpha)


# --------------------------------------------------------------------------
# Drawn icons
# --------------------------------------------------------------------------

# Lucide icons (https://lucide.dev, ISC licence) rendered as white PNGs in
# Assets/UI_Icons; GlyphIcon tints them with the requested colour.
ICON_FILES = {
    "check": "check", "close": "x", "chevron": "chevron-right", "plus": "plus",
    "minus": "minus", "search": "search", "more": "ellipsis", "trash": "trash",
    "copy": "copy", "duplicate": "copy-plus", "comment": "message-square-plus",
    "keyboard": "keyboard", "effects": "sparkles", "layers": "layers",
    "position": "move", "advanced": "settings-2", "brush": "palette",
    "paste": "clipboard-paste", "drag": "grip", "align_left": "text-align-start",
    "align_center": "text-align-center", "align_right": "text-align-end",
    "align_justify": "text-align-justify", "list_bullet": "list",
    "list_number": "list-ordered", "pen": "pencil", "marker": "paintbrush",
    "highlighter": "highlighter", "eraser": "eraser", "undo": "undo-2",
    "redo": "redo-2", "lock": "lock", "unlock": "lock-open", "text": "type",
}
_ICON_CACHE = {}


def icon_texture(kind):
    """Texture of the named icon, or None when the file is missing."""
    name = ICON_FILES.get(kind)
    if name is None:
        return None
    if name not in _ICON_CACHE:
        try:
            texture = CoreImage(os.path.join(ICON_DIR, name + ".png")).texture
            texture.mag_filter = texture.min_filter = "linear"
        except Exception:  # missing icon file: fall back to the drawn glyph
            texture = None
        _ICON_CACHE[name] = texture
    return _ICON_CACHE[name]



class GlyphIcon(Widget):
    """A small line icon drawn with canvas instructions."""

    def __init__(self, kind="check", color=INK, **kw):
        super().__init__(**kw)
        self.kind = kind
        self.icon_color = tuple(color)
        self.bind(pos=self._draw, size=self._draw)
        self._draw()

    def set_color(self, color):
        self.icon_color = tuple(color)
        self._draw()

    def _draw(self, *_args):
        self.canvas.clear()
        texture = icon_texture(self.kind)
        if texture is not None:
            side = max(1.0, min(self.width, self.height)) * 0.78
            with self.canvas:
                Color(*self.icon_color)
                Rectangle(texture=texture, size=(side, side),
                          pos=(self.center_x - side / 2, self.center_y - side / 2))
            return
        painter = getattr(self, "_draw_" + self.kind, None)
        if painter is None:
            return
        size = max(1.0, min(self.width, self.height))
        center_x, center_y = self.center
        with self.canvas:
            Color(*self.icon_color)
            painter(center_x, center_y, size)

    # s is the icon edge length
    def _draw_check(self, x, y, s):
        Line(points=[x - .28 * s, y - .02 * s, x - .08 * s, y - .22 * s, x + .30 * s, y + .22 * s],
             width=2, cap="round", joint="round")

    def _draw_close(self, x, y, s):
        Line(points=[x - .2 * s, y - .2 * s, x + .2 * s, y + .2 * s], width=1.8, cap="round")
        Line(points=[x - .2 * s, y + .2 * s, x + .2 * s, y - .2 * s], width=1.8, cap="round")

    def _draw_chevron(self, x, y, s):
        Line(points=[x - .08 * s, y + .2 * s, x + .12 * s, y, x - .08 * s, y - .2 * s],
             width=1.6, cap="round", joint="round")

    def _draw_plus(self, x, y, s):
        Line(points=[x - .2 * s, y, x + .2 * s, y], width=1.8, cap="round")
        Line(points=[x, y - .2 * s, x, y + .2 * s], width=1.8, cap="round")

    def _draw_minus(self, x, y, s):
        Line(points=[x - .2 * s, y, x + .2 * s, y], width=1.8, cap="round")

    def _draw_search(self, x, y, s):
        Line(circle=(x - .06 * s, y + .06 * s, .22 * s), width=1.8)
        Line(points=[x + .10 * s, y - .10 * s, x + .30 * s, y - .30 * s], width=1.8, cap="round")

    def _draw_more(self, x, y, s):
        radius = .07 * s
        for offset in (-.26, 0, .26):
            Ellipse(pos=(x + offset * s - radius, y - radius), size=(2 * radius, 2 * radius))

    def _draw_trash(self, x, y, s):
        Line(rounded_rectangle=(x - .18 * s, y - .30 * s, .36 * s, .42 * s, 3), width=1.6)
        Line(points=[x - .27 * s, y + .20 * s, x + .27 * s, y + .20 * s], width=1.6, cap="round")
        Line(points=[x - .08 * s, y + .20 * s, x - .08 * s, y + .29 * s,
                     x + .08 * s, y + .29 * s, x + .08 * s, y + .20 * s], width=1.5)

    def _draw_copy(self, x, y, s):
        Line(rounded_rectangle=(x - .06 * s, y - .06 * s, .32 * s, .34 * s, 3), width=1.6)
        Line(rounded_rectangle=(x - .26 * s, y - .28 * s, .32 * s, .34 * s, 3), width=1.6)

    def _draw_duplicate(self, x, y, s):
        self._draw_copy(x, y, s)
        Line(points=[x - .10 * s, y - .11 * s, x - .10 * s, y - .01 * s], width=1.5, cap="round")
        Line(points=[x - .15 * s, y - .06 * s, x - .05 * s, y - .06 * s], width=1.5, cap="round")

    def _draw_comment(self, x, y, s):
        Line(rounded_rectangle=(x - .28 * s, y - .16 * s, .56 * s, .42 * s, 5), width=1.6)
        Line(points=[x - .14 * s, y - .16 * s, x - .22 * s, y - .30 * s, x - .02 * s, y - .16 * s],
             width=1.6, joint="round")
        Line(points=[x - .08 * s, y + .05 * s, x + .08 * s, y + .05 * s], width=1.5, cap="round")
        Line(points=[x, y - .03 * s, x, y + .13 * s], width=1.5, cap="round")

    def _draw_keyboard(self, x, y, s):
        Line(rounded_rectangle=(x - .36 * s, y - .20 * s, .72 * s, .40 * s, 4), width=1.5)
        radius = .028 * s
        for column in range(5):
            dot_x = x - .24 * s + column * .12 * s
            Ellipse(pos=(dot_x - radius, y + .08 * s - radius), size=(2 * radius, 2 * radius))
        Line(points=[x - .16 * s, y - .09 * s, x + .16 * s, y - .09 * s], width=1.5, cap="round")

    def _draw_effects(self, x, y, s):
        Color(self.icon_color[0], self.icon_color[1], self.icon_color[2], .30)
        RoundedRectangle(pos=(x - .10 * s, y - .32 * s), size=(.38 * s, .38 * s), radius=[4])
        Color(*self.icon_color)
        Line(rounded_rectangle=(x - .28 * s, y - .16 * s, .38 * s, .38 * s, 4), width=1.6)

    def _draw_layers(self, x, y, s):
        Line(points=[x, y + .26 * s, x + .32 * s, y + .10 * s, x, y - .06 * s,
                     x - .32 * s, y + .10 * s, x, y + .26 * s],
             width=1.5, joint="round")
        Line(points=[x - .32 * s, y - .04 * s, x, y - .20 * s, x + .32 * s, y - .04 * s],
             width=1.5, joint="round")
        Line(points=[x - .32 * s, y - .16 * s, x, y - .32 * s, x + .32 * s, y - .16 * s],
             width=1.5, joint="round")

    def _draw_position(self, x, y, s):
        for column in (-.27, .03):
            for row in (-.27, .03):
                Line(rounded_rectangle=(x + column * s, y + row * s, .24 * s, .24 * s, 3), width=1.5)

    def _draw_advanced(self, x, y, s):
        Line(points=[x - .30 * s, y + .26 * s, x + .10 * s, y + .26 * s], width=1.8, cap="round")
        Line(points=[x - .10 * s, y + .26 * s, x - .10 * s, y - .26 * s], width=1.8, cap="round")
        Line(points=[x + .28 * s, y - .24 * s, x + .28 * s, y + .24 * s], width=1.4)
        Line(points=[x + .21 * s, y + .16 * s, x + .28 * s, y + .25 * s, x + .35 * s, y + .16 * s], width=1.4)
        Line(points=[x + .21 * s, y - .16 * s, x + .28 * s, y - .25 * s, x + .35 * s, y - .16 * s], width=1.4)

    def _draw_brush(self, x, y, s):
        Line(rounded_rectangle=(x - .30 * s, y + .05 * s, .50 * s, .22 * s, 3), width=1.5)
        Line(points=[x + .20 * s, y + .16 * s, x + .30 * s, y + .16 * s, x + .30 * s, y - .04 * s,
                     x, y - .04 * s, x, y - .16 * s], width=1.5, joint="round")
        Line(rounded_rectangle=(x - .06 * s, y - .32 * s, .12 * s, .16 * s, 2), width=1.5)

    def _draw_paste(self, x, y, s):
        Line(rounded_rectangle=(x - .24 * s, y - .28 * s, .48 * s, .54 * s, 4), width=1.6)
        Line(rounded_rectangle=(x - .10 * s, y + .19 * s, .20 * s, .13 * s, 2), width=1.5)

    def _draw_drag(self, x, y, s):
        radius = .045 * s
        for column in (-.1, .1):
            for row in (-.2, 0, .2):
                Ellipse(pos=(x + column * s - radius, y + row * s - radius),
                        size=(2 * radius, 2 * radius))

    def _draw_align_left(self, x, y, s):
        self._align_lines(x, y, s, (.5, .34, .5, .26), "left")

    def _draw_align_center(self, x, y, s):
        self._align_lines(x, y, s, (.5, .34, .5, .26), "center")

    def _draw_align_right(self, x, y, s):
        self._align_lines(x, y, s, (.5, .34, .5, .26), "right")

    def _draw_align_justify(self, x, y, s):
        self._align_lines(x, y, s, (.5, .5, .5, .5), "left")

    def _align_lines(self, x, y, s, widths, side):
        for index, width in enumerate(widths):
            line_y = y + (.21 - index * .14) * s
            if side == "left":
                x1 = x - .25 * s
            elif side == "right":
                x1 = x + .25 * s - width * s
            else:
                x1 = x - width * s / 2
            Line(points=[x1, line_y, x1 + width * s, line_y], width=1.6, cap="round")

    def _draw_list_bullet(self, x, y, s):
        radius = .035 * s
        for index in range(3):
            line_y = y + (.18 - index * .18) * s
            Ellipse(pos=(x - .28 * s - radius, line_y - radius), size=(2 * radius, 2 * radius))
            Line(points=[x - .15 * s, line_y, x + .28 * s, line_y], width=1.6, cap="round")

    def _draw_list_number(self, x, y, s):
        for index in range(3):
            line_y = y + (.18 - index * .18) * s
            Line(points=[x - .30 * s, line_y, x - .20 * s, line_y], width=1.6, cap="round")
            Line(points=[x - .10 * s, line_y, x + .28 * s, line_y], width=1.6, cap="round")


class IconTap(ButtonBehavior, GlyphIcon):
    """A tappable drawn icon (dimmed while disabled)."""

    def __init__(self, kind="check", color=INK, **kw):
        super().__init__(kind=kind, color=color, **kw)
        self.bind(disabled=self._dim)

    def _dim(self, _widget, value):
        self.opacity = 0.35 if value else 1


class Tap(ButtonBehavior, BoxLayout):
    """A BoxLayout that can be tapped."""


class Card(ButtonBehavior, BoxLayout):
    """A tappable white card with an outline (rows, style cards, tiles)."""


class ColorDot(ButtonBehavior, Widget):
    """A round colour swatch; a purple ring marks the selected one."""

    def __init__(self, rgba, selected=False, **kw):
        super().__init__(**kw)
        self.rgba = tuple(rgba)
        self.selected = selected
        self.bind(pos=self._draw, size=self._draw)
        self._draw()

    def set_selected(self, selected):
        self.selected = selected
        self._draw()

    def _draw(self, *_args):
        self.canvas.clear()
        diameter = max(8.0, min(self.width, self.height) - 8)
        center_x, center_y = self.center
        half = diameter / 2
        with self.canvas:
            if self.selected:
                Color(*PURPLE)
                Ellipse(pos=(center_x - half - 3, center_y - half - 3), size=(diameter + 6, diameter + 6))
                Color(1, 1, 1, 1)
                Ellipse(pos=(center_x - half - 1.5, center_y - half - 1.5), size=(diameter + 3, diameter + 3))
            Color(*self.rgba)
            Ellipse(pos=(center_x - half, center_y - half), size=(diameter, diameter))
            Color(*BORDER)
            Line(circle=(center_x, center_y, half), width=1)


class RainbowDot(ButtonBehavior, Widget):
    """The rainbow "+" button that opens the custom colour picker."""

    COLORS = (
        (0.98, 0.20, 0.25, 1), (1, 0.62, 0.16, 1), (0.98, 0.86, 0.18, 1),
        (0.20, 0.72, 0.42, 1), (0.20, 0.48, 0.95, 1), (0.60, 0.28, 0.88, 1),
    )

    def __init__(self, **kw):
        super().__init__(**kw)
        self.bind(pos=self._draw, size=self._draw)
        self._draw()

    def _draw(self, *_args):
        self.canvas.clear()
        diameter = max(8.0, min(self.width, self.height) - 8)
        center_x, center_y = self.center
        half = diameter / 2
        with self.canvas:
            for index, color in enumerate(self.COLORS):
                Color(*color)
                Ellipse(pos=(center_x - half, center_y - half), size=(diameter, diameter),
                        angle_start=index * 60, angle_end=(index + 1) * 60)
            Color(1, 1, 1, 1)
            inner = diameter * 0.62
            Ellipse(pos=(center_x - inner / 2, center_y - inner / 2), size=(inner, inner))
            Color(*INK)
            reach = inner * 0.26
            Line(points=[center_x - reach, center_y, center_x + reach, center_y], width=1.6, cap="round")
            Line(points=[center_x, center_y - reach, center_x, center_y + reach], width=1.6, cap="round")


class ChipButton(ButtonBehavior, Label):
    """Rounded toggle (B / I / U / S / aA): light purple while active."""

    def __init__(self, text, active=False, **kw):
        kw.setdefault("markup", True)
        super().__init__(text=text, font_size="16sp", halign="center", valign="middle",
                         color=INK, **kw)
        self.bind(size=lambda inst, value: setattr(inst, "text_size", value))
        self._style = paint(self, fill=SURFACE, border=BORDER, radius=10)
        self.active = False
        self.set_active(active)

    def set_active(self, active):
        self.active = bool(active)
        self._style["fill"].rgba = PURPLE_SOFT if self.active else SURFACE
        self._style["border"].rgba = PURPLE if self.active else BORDER
        self.color = PURPLE if self.active else INK


class PillButton(ButtonBehavior, Label):
    """Rounded button: purple (filled) or white with an outline."""

    def __init__(self, text, filled=True, radius=10, **kw):
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", 46)
        super().__init__(
            text=text, bold=True, font_size="15sp",
            color=(1, 1, 1, 1) if filled else INK,
            halign="center", valign="middle", **kw
        )
        self.bind(size=lambda inst, value: setattr(inst, "text_size", value))
        paint(self, fill=PURPLE if filled else SURFACE,
              border=None if filled else BORDER, radius=radius)


class SearchField(BoxLayout):
    """Rounded search box with a magnifier, like Canva's font search."""

    def __init__(self, hint, on_text, **kw):
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", 44)
        super().__init__(orientation="horizontal", padding=(12, 0, 8, 0), spacing=8, **kw)
        paint(self, fill=SURFACE, border=BORDER, radius=12)
        self.add_widget(GlyphIcon(kind="search", color=MUTED, size_hint=(None, 1), width=22))
        self.input = TextInput(
            hint_text=hint, multiline=False, font_size="14sp",
            background_normal="", background_active="", background_color=CLEAR,
            foreground_color=INK, hint_text_color=MUTED, cursor_color=PURPLE,
            padding=[0, 12, 0, 12],
        )
        self.input.bind(text=lambda _input, value: on_text(value))
        self.add_widget(self.input)


class Stepper(BoxLayout):
    """The "- 18 +" value box next to a slider."""

    def __init__(self, text, on_minus, on_plus, **kw):
        kw.setdefault("size_hint", (None, None))
        kw.setdefault("size", (126, 42))
        super().__init__(orientation="horizontal", **kw)
        paint(self, fill=SURFACE, border=BORDER, radius=10)
        minus = IconTap(kind="minus", size_hint=(None, 1), width=38)
        plus = IconTap(kind="plus", size_hint=(None, 1), width=38)
        self.value = make_label(text, 15, INK, bold=True, halign="center")
        minus.bind(on_release=lambda *_: on_minus())
        plus.bind(on_release=lambda *_: on_plus())
        for child in (minus, self.value, plus):
            self.add_widget(child)

    def set_text(self, text):
        self.value.text = text


class LiveSlider(Slider):
    """Slider that reports when a drag starts and ends (for one undo step)."""

    def __init__(self, on_begin=None, on_end=None, **kw):
        kw.setdefault("value_track", True)
        kw.setdefault("value_track_color", PURPLE)
        kw.setdefault("value_track_width", 3)
        kw.setdefault("cursor_size", (24, 24))
        super().__init__(**kw)
        self._on_begin = on_begin
        self._on_end = on_end

    def on_touch_down(self, touch):
        if self.disabled or not self.collide_point(*touch.pos):
            return False
        if self._on_begin:
            self._on_begin()
        return super().on_touch_down(touch)

    def on_touch_up(self, touch):
        grabbed = touch.grab_current is self
        result = super().on_touch_up(touch)
        if grabbed and self._on_end:
            self._on_end()
        return result


class Segment(ButtonBehavior, BoxLayout):
    """One option inside a :class:`Segmented` control."""

    def __init__(self, icon=None, text="", **kw):
        super().__init__(orientation="vertical", **kw)
        self._style = paint(self, fill=CLEAR, border=None, radius=10)
        if icon:
            self.add_widget(GlyphIcon(kind=icon, color=INK))
        else:
            self.add_widget(make_label(text, 14, INK, halign="center", markup=True))

    def set_active(self, active):
        self._style["fill"].rgba = SURFACE if active else CLEAR
        self._style["border"].rgba = BORDER if active else CLEAR


class Segmented(BoxLayout):
    """Canva-style segmented control (alignment, text position, layer tabs)."""

    def __init__(self, options, selected, on_pick, **kw):
        kw.setdefault("size_hint_y", None)
        kw.setdefault("height", 46)
        super().__init__(orientation="horizontal", padding=3, spacing=2, **kw)
        paint(self, fill=FIELD_BG, radius=12)
        self._segments = {}
        for key, icon, text in options:
            segment = Segment(icon=icon, text=text)
            segment.bind(on_release=lambda _seg, value=key: on_pick(value))
            self._segments[key] = segment
            self.add_widget(segment)
        self.select(selected)

    def select(self, key):
        for name, segment in self._segments.items():
            segment.set_active(name == key)


class EffectPreview(Widget):
    """The "Ag" tile on the Effects sheet, drawn with the real effect."""

    def __init__(self, effect, selected=False, **kw):
        super().__init__(**kw)
        self.effect = effect
        self.selected = selected
        self.bind(pos=self._draw, size=self._draw)
        self._draw()

    def set_selected(self, selected):
        self.selected = selected
        self._draw()

    def _draw(self, *_args):
        self.canvas.clear()
        if self.width < 4 or self.height < 4:
            return
        with self.canvas:
            Color(*SURFACE)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[12])
            Color(*(PURPLE if self.selected else BORDER))
            Line(rounded_rectangle=(self.x, self.y, self.width, self.height, 12),
                 width=1.8 if self.selected else 1)
            label = CoreLabel(text="Ag", font_size=30, bold=True)
            label.refresh()
            texture = label.texture
            if texture is None:
                return
            text_x = self.center_x - texture.size[0] / 2
            text_y = self.center_y - texture.size[1] / 2
            draw_text_with_effect(texture, text_x, text_y, self.effect, PURPLE)
            Rectangle(texture=texture, pos=(text_x, text_y), size=texture.size)


class ColorGlyph(BoxLayout):
    """The "A" with a colour bar underneath used by Colour buttons."""

    def __init__(self, **kw):
        super().__init__(orientation="vertical", padding=(0, 2, 0, 2), spacing=2, **kw)
        self.add_widget(make_label("A", 20, INK, bold=True, halign="center"))
        self.bar = Widget(size_hint=(None, None), size=(22, 4))
        holder = AnchorLayout(anchor_x="center", size_hint_y=None, height=5)
        with self.bar.canvas:
            self._bar_color = Color(*INK)
            self._bar_rect = RoundedRectangle(pos=self.bar.pos, size=self.bar.size, radius=[2])
        self.bar.bind(pos=self._sync_bar, size=self._sync_bar)
        holder.add_widget(self.bar)
        self.add_widget(holder)

    def _sync_bar(self, *_args):
        self._bar_rect.pos = self.bar.pos
        self._bar_rect.size = self.bar.size

    def set_color(self, rgba):
        self._bar_color.rgba = tuple(rgba)


# --------------------------------------------------------------------------
# Sheets, dock and typing bar
# --------------------------------------------------------------------------

class CanvaSheet(BoxLayout):
    """White bottom sheet: grabber, centred title (+ optional subtitle), tick."""

    HEADER_HEIGHT = 52

    def __init__(self, title="", height=360, close_icon="check", subtitle="",
                 header=True, on_close=None, **kw):
        super().__init__(orientation="vertical", size_hint=(1, None), height=height, **kw)
        self.on_close = on_close
        self._has_header = header
        self._grab_start = None
        paint(self, fill=SURFACE, border=BORDER, radius=[22, 22, 0, 0])

        grabber_row = AnchorLayout(anchor_x="center", anchor_y="center", size_hint_y=None, height=16)
        grabber = Widget(size_hint=(None, None), size=(40, 4))
        paint(grabber, fill=(0.80, 0.80, 0.84, 1), radius=2)
        grabber_row.add_widget(grabber)
        self.add_widget(grabber_row)

        self._title = None
        self._subtitle = None
        if header:
            bar = BoxLayout(orientation="horizontal", size_hint_y=None,
                            height=self.HEADER_HEIGHT - 16, padding=(16, 0, 10, 0))
            bar.add_widget(Widget(size_hint=(None, 1), width=36))
            column = BoxLayout(orientation="vertical")
            self._title = make_label(title, 16, INK, bold=True, halign="center")
            self._subtitle = make_label(subtitle, 12, MUTED, halign="center",
                                        height=16 if subtitle else 0)
            column.add_widget(self._title)
            column.add_widget(self._subtitle)
            bar.add_widget(column)
            self.close_button = IconTap(kind=close_icon, size_hint=(None, 1), width=36)
            self.close_button.bind(on_release=lambda *_: self._close())
            bar.add_widget(self.close_button)
            self.add_widget(bar)

        scroll = ScrollView(do_scroll_x=False, bar_width=3, size_hint=(1, 1))
        self.content = BoxLayout(
            orientation="vertical", size_hint_y=None, spacing=10,
            padding=(16, 4, 16, 18),
        )
        self.content.bind(minimum_height=self.content.setter("height"))
        scroll.add_widget(self.content)
        self.add_widget(scroll)

    def add(self, widget):
        self.content.add_widget(widget)

    def set_subtitle(self, text):
        if self._subtitle is not None:
            self._subtitle.text = text
            self._subtitle.height = 16 if text else 0

    def _close(self):
        if self.on_close:
            self.on_close()

    # Swallow every touch inside the sheet; drag the grabber/title down to close.
    def on_touch_down(self, touch):
        if not self.collide_point(*touch.pos):
            return False
        band = self.HEADER_HEIGHT if self._has_header else 22
        if touch.y > self.top - band and touch.x < self.right - 56:
            self._grab_start = touch.y
            touch.grab(self)
            return True
        super().on_touch_down(touch)
        return True

    def on_touch_move(self, touch):
        if touch.grab_current is self:
            if self._grab_start is not None and self._grab_start - touch.y > 60:
                self._grab_start = None
                touch.ungrab(self)
                self._close()
            return True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if touch.grab_current is self:
            touch.ungrab(self)
            self._grab_start = None
            return True
        return super().on_touch_up(touch)


class DockCell(ButtonBehavior, BoxLayout):
    """One icon + caption in the bottom dock."""

    def __init__(self, key, caption, icon, **kw):
        super().__init__(orientation="vertical", size_hint=(None, 1), width=66,
                         padding=(0, 6, 0, 3), spacing=1, **kw)
        self.key = key
        holder = AnchorLayout(anchor_x="center", anchor_y="center")
        icon.size_hint = (None, None)
        icon.size = (32, 30)
        holder.add_widget(icon)
        self.add_widget(holder)
        self.add_widget(make_label(caption, 11, INK, halign="center", height=16))


def _text_glyph(text, size=19, **kw):
    return Label(text=text, font_size=f"{size}sp", color=INK, markup=True, **kw)


class BottomHost(BoxLayout):
    """Transparent strip that holds a floating bar at the bottom of the screen."""

    def __init__(self, child, height=76, **kw):
        super().__init__(orientation="vertical", size_hint=(1, None), height=height,
                         padding=(8, 6, 8, 6), **kw)
        self.add_widget(child)


class TextDock(BoxLayout):
    """Scrolling bottom dock of the selected text box (with a round tick)."""

    ITEMS = (
        ("edit", "Edit"), ("font", "Font"), ("styles", "Text styles"),
        ("size", "Font size"), ("color", "Colour"), ("format", "Format"),
        ("advanced", "Advanced"), ("effects", "Effects"), ("layers", "Layers"),
        ("position", "Position"), ("more", "More"),
    )
    # dock items that change the text box itself (dimmed when it is locked)
    EDITING = ("edit", "font", "styles", "size", "color", "format", "advanced",
               "effects", "position")

    def __init__(self, on_item, on_done, **kw):
        super().__init__(orientation="horizontal", size_hint=(1, 1),
                         padding=(6, 2, 8, 2), spacing=6, **kw)
        paint(self, fill=SURFACE, border=BORDER, radius=18)
        self.color_glyph = ColorGlyph()
        scroll = ScrollView(do_scroll_x=True, do_scroll_y=False, bar_width=0)
        row = BoxLayout(orientation="horizontal", size_hint_x=None)
        row.bind(minimum_width=row.setter("width"))
        self.cells = {}
        for key, caption in self.ITEMS:
            cell = DockCell(key, caption, self._icon_for(key))
            cell.bind(on_release=lambda _cell, value=key: on_item(value))
            self.cells[key] = cell
            row.add_widget(cell)
        scroll.add_widget(row)
        self.add_widget(scroll)
        done = IconTap(kind="check", size_hint=(None, None), size=(42, 42))
        paint(done, fill=FIELD_BG, radius=21)
        done.bind(on_release=lambda *_: on_done())
        holder = AnchorLayout(size_hint=(None, 1), width=44)
        holder.add_widget(done)
        self.add_widget(holder)

    def _icon_for(self, key):
        if key == "color":
            return self.color_glyph
        if key == "font":
            return _text_glyph("Ff", 20, italic=True)
        if key == "styles":
            return _text_glyph("H", 21, bold=True)
        if key == "size":
            return _text_glyph("[size=12sp]A[/size][size=21sp]A[/size]", 19)
        if key == "format":
            return _text_glyph("B", 21, bold=True)
        return GlyphIcon(kind={
            "edit": "keyboard", "advanced": "advanced", "effects": "effects",
            "layers": "layers", "position": "position", "more": "more",
        }[key])

    def sync(self, stroke):
        locked = stroke.get("locked", False)
        self.color_glyph.set_color(stroke.get("color", INK))
        for key, cell in self.cells.items():
            cell.opacity = 0.35 if (locked and key in self.EDITING) else 1


class TypingBar(BoxLayout):
    """Compact bar shown above the keyboard: colour, font, size, B I U, tick."""

    def __init__(self, on_color, on_font, on_size, on_toggle, on_done, **kw):
        super().__init__(orientation="horizontal", size_hint=(1, 1),
                         padding=(8, 4, 8, 4), spacing=6, **kw)
        paint(self, fill=SURFACE, border=BORDER, radius=18)
        color_tap = Tap(orientation="vertical", size_hint=(None, 1), width=44)
        self.color_glyph = ColorGlyph()
        color_tap.add_widget(self.color_glyph)
        color_tap.bind(on_release=lambda *_: on_color())
        self.add_widget(color_tap)

        font_tap = Tap(orientation="horizontal", size_hint=(1, 1))
        self.font_label = make_label("Font", 14, INK, halign="center", shorten=True,
                                     shorten_from="right")
        font_tap.add_widget(self.font_label)
        font_tap.bind(on_release=lambda *_: on_font())
        self.add_widget(font_tap)

        size_tap = Tap(orientation="horizontal", size_hint=(None, 1), width=62)
        self.size_label = make_label("18 pt", 14, INK, halign="center")
        size_tap.add_widget(self.size_label)
        size_tap.bind(on_release=lambda *_: on_size())
        self.add_widget(size_tap)

        self.chips = {}
        for key, caption, flags in (
            ("bold", "B", {"bold": True}),
            ("italic", "I", {"italic": True}),
            ("underline", "[u]U[/u]", {}),
        ):
            chip = ChipButton(caption, size_hint=(None, 1), width=38, **flags)
            chip.bind(on_release=lambda _chip, value=key: on_toggle(value))
            self.chips[key] = chip
            self.add_widget(chip)

        done = IconTap(kind="check", size_hint=(None, None), size=(38, 38))
        paint(done, fill=FIELD_BG, radius=19)
        done.bind(on_release=lambda *_: on_done())
        holder = AnchorLayout(size_hint=(None, 1), width=40)
        holder.add_widget(done)
        self.add_widget(holder)

    def sync(self, stroke):
        self.color_glyph.set_color(stroke.get("color", INK))
        self.font_label.text = stroke.get("font_family", "Canva Sans")
        self.size_label.text = f"{int(stroke.get('font_size', 18))} pt"
        for key, chip in self.chips.items():
            chip.set_active(stroke.get(key, False))


class _Scrim(Widget):
    """Invisible catcher behind the Text sheet: tapping the page closes it."""

    def __init__(self, on_tap, **kw):
        super().__init__(size_hint=(1, 1), **kw)
        self._on_tap = on_tap

    def on_touch_down(self, touch):
        if not self.collide_point(*touch.pos):
            return False
        self._on_tap()
        return True


# --------------------------------------------------------------------------
# Controller
# --------------------------------------------------------------------------

class TextToolController:
    """Owns the Canva-style text UI of one :class:`ReaderScreen`.

    States: ``None`` (idle) | ``"menu"`` (Text sheet) | ``"typing"`` (keyboard
    up) | ``"dock"`` (text selected) | ``"panel"`` (a dock sheet is open).
    """

    PANEL_BACK = {"custom_color": "color"}

    def __init__(self, reader, fonts, resolve_font):
        self.reader = reader
        self.fonts = tuple(fonts)
        self.resolve_font = resolve_font
        self._mode = None
        self._menu = None
        self._scrim = None
        self._dock = None
        self._dock_host = None
        self._typing = None
        self._typing_host = None
        self._sheet = None
        self._panel_key = None
        self._active_stroke = None
        self._clipboard = None
        self._style_clipboard = None
        self._layers_filter = "all"
        try:
            Window.bind(keyboard_height=self._on_keyboard_height)
        except Exception:  # not every window provider exposes the keyboard
            pass

    # ------------------------------------------------------------ plumbing
    @property
    def ann(self):
        return self.reader.annotation

    def is_active(self):
        return self._mode in ("typing", "dock", "panel")

    def _keyboard_height(self):
        try:
            return max(0.0, float(getattr(Window, "keyboard_height", 0) or 0))
        except (TypeError, ValueError):
            return 0.0

    def _on_keyboard_height(self, _window, height):
        for widget in (self._dock_host, self._typing_host, self._sheet, self._menu):
            if widget is not None:
                widget.y = max(0.0, float(height or 0))

    def _mount(self, widget):
        widget.skip_theme = True  # keep the sheets white when the app theme changes
        widget.x = 0
        widget.y = self._keyboard_height()
        self.reader.add_widget(widget)

    @staticmethod
    def _unmount(widget):
        if widget is not None and widget.parent is not None:
            widget.parent.remove_widget(widget)

    def _clear_dock(self):
        self._unmount(self._dock_host)
        self._dock = self._dock_host = None

    def _clear_typing(self):
        self._unmount(self._typing_host)
        self._typing = self._typing_host = None

    def _clear_sheet(self):
        self._unmount(self._sheet)
        self._sheet = None

    def _selected_index(self):
        ann = self.ann
        index = ann._selected_text_index
        if index is None or not 0 <= index < len(ann.strokes):
            return None
        return index if ann.strokes[index].get("kind") == "text" else None

    def _selected_stroke(self):
        index = self._selected_index()
        return None if index is None else self.ann.strokes[index]

    def _track(self, stroke):
        self._active_stroke = stroke

    def _apply(self, changes):
        """Apply a discrete change (one undo step)."""
        if self._selected_stroke() is None:
            return
        self.reader._update_selected_text(changes)

    def _sheet_height(self, size):
        full = max(320.0, float(self.reader.height or Window.height or 700))
        pixels = size * full if size <= 1 else size
        return max(170.0, min(pixels, 0.66 * full))

    def _new_sheet(self, title, size, icon="check", subtitle=""):
        return CanvaSheet(title=title, height=self._sheet_height(size),
                          close_icon=icon, subtitle=subtitle, on_close=self.close_panel)

    # ----------------------------------------------------------- Text sheet
    def toggle_menu(self):
        if self._menu is not None:
            self.close_menu()
        else:
            self.open_menu()

    def open_menu(self):
        if self.is_active():
            return
        self.close_menu()
        self._mode = "menu"
        self._scrim = _Scrim(self.close_menu)
        self._scrim.skip_theme = True
        self.reader.add_widget(self._scrim)

        sheet = CanvaSheet(height=self._sheet_height(0.68), header=False,
                           on_close=self.close_menu)
        body = BoxLayout(orientation="vertical", size_hint_y=None, spacing=10)
        body.bind(minimum_height=body.setter("height"))
        sheet.add(SearchField("Search fonts and combinations",
                              on_text=lambda query: self._fill_menu_body(body, query)))
        add_button = PillButton("T    Add a text box")
        add_button.bind(on_release=lambda *_: self.add_text_box())
        sheet.add(add_button)
        sheet.add(body)
        self._fill_menu_body(body, "")
        self._menu = sheet
        self._mount(sheet)

    def close_menu(self):
        self._unmount(self._menu)
        self._unmount(self._scrim)
        self._menu = self._scrim = None
        if self._mode == "menu":
            self._mode = None

    def _fill_menu_body(self, body, query):
        body.clear_widgets()
        query = (query or "").strip().lower()
        if query:
            matches = [name for name in self.fonts if query in name.lower()]
            if not matches:
                body.add_widget(make_label("No fonts found", 14, MUTED, height=44))
            for name in matches:
                row = Card(orientation="horizontal", size_hint_y=None, height=48,
                           padding=(14, 0, 14, 0))
                paint(row, fill=SURFACE, border=BORDER, radius=10)
                row.add_widget(make_label(name, 17, INK, font_name=self.resolve_font(name)))
                row.bind(on_release=lambda _row, font=name: self.add_text_box(font_family=font))
                body.add_widget(row)
            return
        body.add_widget(make_label("Default text styles", 14, INK, bold=True, height=26))
        for caption, text, style in DEFAULT_TEXT_STYLES:
            card = Card(orientation="vertical", size_hint_y=None,
                        height=60 if style.get("font_size", 16) > 24 else 48,
                        padding=(14, 0, 14, 0))
            paint(card, fill=SURFACE, border=BORDER, radius=10)
            preview = min(26, style.get("font_size", 16) * 0.85)
            card.add_widget(make_label(caption, preview, INK, bold=style.get("bold", False)))
            card.bind(on_release=lambda _card, value=text, values=style:
                      self.add_text_box(text=value, **values))
            body.add_widget(card)
        body.add_widget(make_label("Dynamic text", 14, INK, bold=True, height=30))
        page_card = Card(orientation="horizontal", size_hint_y=None, height=66,
                         padding=(10, 8, 14, 8), spacing=12)
        paint(page_card, fill=SURFACE, border=BORDER, radius=10)
        tile = BoxLayout(size_hint=(None, 1), width=50)
        paint(tile, fill=(0.55, 0.20, 0.32, 1), radius=8)
        tile.add_widget(make_label("1", 18, (1, 1, 1, 1), bold=True, halign="center"))
        page_card.add_widget(tile)
        page_card.add_widget(make_label("Page numbers", 15, INK))
        page_card.bind(on_release=lambda *_: self.add_page_number())
        body.add_widget(page_card)

    # -------------------------------------------------------- creating text
    def add_text_box(self, text=PLACEHOLDER_TEXT, select=True, **style):
        """Create a text box in the middle of the page and start typing."""
        self.close_menu()
        self.ann.set_mode("text")
        index = self.ann.add_text_stroke(text, **style)
        if index is None:
            return
        self._track(self.ann.strokes[index])
        self._clear_sheet()
        self._clear_dock()
        self._clear_typing()
        self._mode = "dock"
        self.reader._update_toolbar_state()
        self.reader._show_text_context(index, focus=True)
        if select:
            Clock.schedule_once(self._select_placeholder, 0.15)
        Clock.schedule_once(self._ensure_bar, 0.3)

    def add_page_number(self):
        self.add_text_box(text=str(self.reader.page_index + 1), select=False,
                          font_size=16)

    def _select_placeholder(self, *_args):
        overlay = self.reader.text_edit_overlay
        if overlay.focus and overlay.text:
            overlay.select_all()

    def _ensure_bar(self, *_args):
        """Safety net: make sure some bar is showing once a text box exists."""
        if self._mode not in ("typing", "dock") or self._selected_stroke() is None:
            return
        if self.reader.text_edit_overlay.focus:
            if self._typing is None:
                self.show_typing()
        elif self._dock is None:
            self.show_dock()

    # ------------------------------------------------------ dock and typing
    def show_dock(self):
        stroke = self._selected_stroke()
        if stroke is None:
            return
        self._mode = "dock"
        self._clear_sheet()
        self._panel_key = None
        self._clear_typing()
        if self._dock is None:
            self._dock = TextDock(self._on_dock_item, self._done)
            self._dock_host = BottomHost(self._dock)
            self._mount(self._dock_host)
        self._dock.sync(stroke)

    def show_typing(self):
        stroke = self._selected_stroke()
        if stroke is None:
            return
        self._mode = "typing"
        self._clear_sheet()
        self._panel_key = None
        self._clear_dock()
        if self._typing is None:
            self._typing = TypingBar(
                on_color=lambda: self.open_panel("color"),
                on_font=lambda: self.open_panel("font"),
                on_size=lambda: self.open_panel("size"),
                on_toggle=self._toggle_style,
                on_done=self._done,
            )
            self._typing_host = BottomHost(self._typing, height=64)
            self._mount(self._typing_host)
        self._typing.sync(stroke)

    def _toggle_style(self, key):
        stroke = self._selected_stroke()
        if stroke is None:
            return
        self._apply({key: not stroke.get(key, False)})
        if self._typing is not None and self._selected_stroke() is not None:
            self._typing.sync(self._selected_stroke())

    def _on_dock_item(self, key):
        if key == "edit":
            self._start_editing()
        else:
            self.open_panel(key)

    def _start_editing(self):
        stroke = self._selected_stroke()
        if stroke is None or stroke.get("locked", False):
            return
        self._mode = "dock"
        self.reader.text_edit_overlay.focus = True
        Clock.schedule_once(self._ensure_bar, 0.25)

    def _done(self):
        self.reader._finish_text_editing()

    # -------------------------------------------------- reader notifications
    def on_edit_focus(self, focused):
        """The page's text input gained or lost the keyboard."""
        if self._mode not in ("typing", "dock") or self._selected_stroke() is None:
            return
        if focused:
            self.show_typing()
        else:
            self.show_dock()

    def on_selection(self, index):
        """A text box was selected (or re-selected after a drag)."""
        ann = self.ann
        if not 0 <= index < len(ann.strokes) or ann.strokes[index].get("kind") != "text":
            return
        self._track(ann.strokes[index])
        if self._mode == "menu":
            self.close_menu()
        if self._mode == "panel":
            self._refresh_panel()
        elif self._mode == "typing" and self.reader.text_edit_overlay.focus:
            if self._typing is not None:
                self._typing.sync(ann.strokes[index])
        else:
            self.show_dock()

    def refresh(self):
        """The selected text changed elsewhere: update the visible bar."""
        stroke = self._selected_stroke()
        if stroke is None:
            return
        if self._dock is not None:
            self._dock.sync(stroke)
        if self._typing is not None:
            self._typing.sync(stroke)

    def exit(self, discard_empty=True):
        """Close all text UI. An empty text box is thrown away, like Canva
        (``discard_empty=False`` only closes the UI, e.g. while changing page)."""
        self._mode = None
        self.close_menu()
        self._clear_dock()
        self._clear_typing()
        self._clear_sheet()
        self._panel_key = None
        stroke, self._active_stroke = self._active_stroke, None
        if stroke is None or not discard_empty:
            return
        ann = self.ann
        for index, candidate in enumerate(ann.strokes):
            if candidate is stroke:
                if candidate.get("kind") == "text" and not str(candidate.get("text", "")).strip():
                    ann.delete_text_stroke(index)
                break

    # ---------------------------------------------------------------- panels
    def open_panel(self, key):
        stroke = self._selected_stroke()
        if stroke is None:
            return
        if stroke.get("locked", False) and key not in ("more", "layers"):
            return
        self._mode = "panel"  # first: focus callbacks are ignored from now on
        overlay = self.reader.text_edit_overlay
        if overlay.focus:
            overlay.focus = False
        self._clear_typing()
        self._clear_dock()
        self._build_panel(key)

    def close_panel(self):
        back = self.PANEL_BACK.get(self._panel_key)
        if back and self._selected_stroke() is not None:
            self._build_panel(back)
            return
        self._clear_sheet()
        self._panel_key = None
        if self._selected_stroke() is None:
            self.reader._finish_text_editing()  # the box was deleted
        else:
            self.show_dock()

    def _refresh_panel(self):
        if self._selected_stroke() is None:
            self.close_panel()
        elif self._panel_key:
            self._build_panel(self._panel_key)

    def _build_panel(self, key):
        builders = {
            "font": self._panel_font, "styles": self._panel_styles,
            "size": self._panel_size, "color": self._panel_color,
            "custom_color": self._panel_custom_color, "format": self._panel_format,
            "advanced": self._panel_advanced, "effects": self._panel_effects,
            "position": self._panel_position, "layers": self._panel_layers,
            "more": self._panel_more,
        }
        builder = builders.get(key)
        if builder is None or self._selected_stroke() is None:
            return
        self._clear_sheet()
        self._panel_key = key
        self._sheet = builder()
        self._mount(self._sheet)

    # -- Font ---------------------------------------------------------------
    def _panel_font(self):
        sheet = self._new_sheet("Font", 0.56)
        current = self._selected_stroke().get("font_family", "Canva Sans")
        body = BoxLayout(orientation="vertical", size_hint_y=None, spacing=6)
        body.bind(minimum_height=body.setter("height"))
        state = {"query": ""}

        def pick(name):
            self._apply({"font_family": name})
            rebuild()

        def rebuild():
            body.clear_widgets()
            stroke = self._selected_stroke()
            active = stroke.get("font_family", "Canva Sans") if stroke else current
            query = state["query"].strip().lower()
            on_page = document_fonts(self.ann.strokes, active)
            used = [name for name in on_page if query in name.lower()]
            rest = [name for name in self.fonts
                    if name not in on_page and query in name.lower()]
            if not used and not rest:
                body.add_widget(make_label("No fonts match your search", 14, MUTED, height=44))
            for title, names in (("Document fonts", used), ("Recommended fonts", rest)):
                if names:
                    body.add_widget(make_label(title, 14, INK, bold=True, height=30))
                for name in names:
                    body.add_widget(self._font_row(name, name == active, pick))

        def on_search(text):
            state["query"] = text
            rebuild()

        sheet.add(SearchField("Try 'Arial' or 'Georgia'", on_search))
        sheet.add(body)
        rebuild()
        return sheet

    def _font_row(self, name, active, on_pick):
        row = Card(orientation="horizontal", size_hint_y=None, height=46, padding=(12, 0, 10, 0))
        paint(row, fill=PURPLE_SOFT if active else SURFACE,
              border=PURPLE if active else BORDER, radius=10)
        row.add_widget(make_label(name, 17, PURPLE if active else INK,
                                  font_name=self.resolve_font(name)))
        row.add_widget(GlyphIcon(kind="check" if active else "chevron",
                                 color=PURPLE if active else MUTED,
                                 size_hint=(None, 1), width=24))
        row.bind(on_release=lambda *_: on_pick(name))
        return row

    # -- Text styles ----------------------------------------------------------
    def _panel_styles(self):
        sheet = self._new_sheet("Text styles", 0.5)
        sheet.add(make_label("Document styles", 14, INK, bold=True, height=28))
        for name, values, preview_size in DOCUMENT_STYLES:
            row = Card(orientation="horizontal", size_hint_y=None,
                       height=max(46, preview_size + 24), padding=(14, 0, 10, 0))
            paint(row, fill=SURFACE, border=BORDER, radius=10)
            row.add_widget(make_label(name, preview_size, INK, bold=values.get("bold", False),
                                      italic=values.get("italic", False)))
            row.add_widget(GlyphIcon(kind="chevron", color=MUTED, size_hint=(None, 1), width=24))
            row.bind(on_release=lambda _row, style=values: self._apply(dict(style)))
            sheet.add(row)
        return sheet

    # -- slider + stepper rows (Font size, spacing, width) ------------------
    def _slider_row(self, sheet, title, key, low, high, step, current, fmt):
        state = {"snapshot": None, "busy": False}
        stepper = Stepper(fmt(current), lambda: nudge(-step), lambda: nudge(step))

        def begin():
            state["snapshot"] = self.ann.begin_live_edit()

        def changed(_slider, value):
            value = round(value / step) * step
            stepper.set_text(fmt(value))
            index = self._selected_index()
            if state["busy"] or state["snapshot"] is None or index is None:
                return
            self.ann.live_update_text_stroke(index, {key: value})
            self.reader._refresh_text_context_toolbar()

        def end():
            if state["snapshot"] is not None:
                self.ann.commit_live_edit(state["snapshot"])
            state["snapshot"] = None
            self.reader._refresh_text_context_toolbar()

        slider = LiveSlider(on_begin=begin, on_end=end, min=low, max=high,
                            value=current, step=step)
        slider.bind(value=changed)

        def nudge(delta):
            stroke = self._selected_stroke()
            if stroke is None:
                return
            value = clamp(round((stroke.get(key, current) + delta) / step) * step, low, high)
            self._apply({key: value})
            state["busy"] = True
            slider.value = value
            state["busy"] = False
            stepper.set_text(fmt(value))

        sheet.add(make_label(title, 13, MUTED, height=24))
        row = BoxLayout(orientation="horizontal", size_hint_y=None, height=48, spacing=12)
        row.add_widget(slider)
        row.add_widget(stepper)
        sheet.add(row)

    def _panel_size(self):
        sheet = self._new_sheet("Font size", 210)
        current = int(self._selected_stroke().get("font_size", 18))
        self._slider_row(sheet, "Font size", "font_size", MIN_FONT_SIZE, MAX_FONT_SIZE,
                         1, current, lambda v: str(int(round(v))))
        return sheet

    # -- Colour ---------------------------------------------------------------
    def _panel_color(self):
        stroke = self._selected_stroke()
        current = tuple(stroke.get("color", (0.05, 0.05, 0.08, 1)))
        sheet = self._new_sheet("Text colour", 0.6, subtitle=color_name(current))
        dots = []

        def pick(rgba):
            self._apply({"color": list(rgba)})
            chosen = self._selected_stroke()
            now = tuple(chosen.get("color", rgba)) if chosen else tuple(rgba)
            sheet.set_subtitle(color_name(now))
            for value, dot in dots:
                dot.set_selected(colors_match(value, now))

        def add_dot(parent, rgba):
            dot = ColorDot(rgba, selected=colors_match(rgba, current), size_hint=(1, 1))
            dot.bind(on_release=lambda *_: pick(rgba))
            dots.append((rgba, dot))
            parent.add_widget(dot)

        sheet.add(make_label("Text colours", 14, INK, bold=True, height=28))
        quick = GridLayout(cols=7, size_hint_y=None, height=46, spacing=6)
        if HSVColorPicker is not None:
            rainbow = RainbowDot(size_hint=(1, 1))
            rainbow.bind(on_release=lambda *_: self._build_panel("custom_color"))
            quick.add_widget(rainbow)
        used = document_colors(self.ann.strokes) or list(QUICK_COLORS)
        for rgba in used[:6]:
            add_dot(quick, rgba)
        sheet.add(quick)

        sheet.add(make_label("Default solid colours", 14, INK, bold=True, height=34))
        rows = (len(SOLID_COLORS) + 6) // 7
        grid = GridLayout(cols=7, size_hint_y=None, height=rows * 50, spacing=6,
                          row_default_height=44, row_force_default=True)
        for _name, rgba in SOLID_COLORS:
            add_dot(grid, rgba)
        sheet.add(grid)
        return sheet

    def _panel_custom_color(self):
        sheet = self._new_sheet("Custom colour", 400)
        stroke = self._selected_stroke()
        start = tuple(stroke.get("color", (0.05, 0.05, 0.08, 1)))
        snapshot = self.ann.begin_live_edit()
        picker = HSVColorPicker(color=start, size_hint_y=None, height=310)

        def changed(_picker, value):
            index = self._selected_index()
            if index is not None:
                self.ann.live_update_text_stroke(index, {"color": list(value)})
                self.reader._refresh_text_context_toolbar()

        def finish():
            self.ann.commit_live_edit(snapshot)
            self.close_panel()

        picker.bind(color=changed)
        sheet.on_close = finish
        sheet.add(picker)
        return sheet

    # -- Format ---------------------------------------------------------------
    def _panel_format(self):
        sheet = self._new_sheet("Format", 330)
        stroke = self._selected_stroke()
        chips = {}

        def refresh():
            current = self._selected_stroke()
            if current is None:
                return
            for name, chip in chips.items():
                chip.set_active(current.get("case", 0) != 0 if name == "case"
                                else current.get(name, False))

        def toggle(key):
            current = self._selected_stroke()
            if current is not None:
                self._apply({key: not current.get(key, False)})
            refresh()

        def change_case():
            self.reader._change_selected_text_case()
            refresh()

        row = BoxLayout(orientation="horizontal", size_hint_y=None, height=46, spacing=8)
        for key, caption, flags in (
            ("bold", "B", {"bold": True}), ("italic", "I", {"italic": True}),
            ("underline", "[u]U[/u]", {}), ("strikethrough", "[s]S[/s]", {}),
            ("case", "aA", {}),
        ):
            chip = ChipButton(caption, **flags)
            if key == "case":
                chip.bind(on_release=lambda *_: change_case())
            else:
                chip.bind(on_release=lambda _chip, value=key: toggle(value))
            chips[key] = chip
            row.add_widget(chip)
        sheet.add(row)
        refresh()

        align = Segmented(
            [("left", "align_left", ""), ("center", "align_center", ""),
             ("right", "align_right", ""), ("justify", "align_justify", "")],
            stroke.get("alignment", "left"),
            lambda value: (self._apply({"alignment": value}), align.select(value)),
        )
        sheet.add(align)

        lists = BoxLayout(orientation="horizontal", size_hint_y=None, height=46, spacing=10)
        list_cards = {}

        def paint_lists():
            current = self._selected_stroke()
            active = list_style_of(current) if current else "none"
            for style, (icon, style_paint) in list_cards.items():
                on = active == style
                style_paint["fill"].rgba = PURPLE_SOFT if on else SURFACE
                style_paint["border"].rgba = PURPLE if on else BORDER
                icon.set_color(PURPLE if on else INK)

        def set_list(style):
            current = self._selected_stroke()
            if current is None:
                return
            new_style = "none" if list_style_of(current) == style else style
            self._apply({"list_style": new_style, "bullet": new_style == "bullet"})
            paint_lists()

        for style, kind in (("bullet", "list_bullet"), ("number", "list_number")):
            card = Card(orientation="vertical")
            style_paint = paint(card, fill=SURFACE, border=BORDER, radius=10)
            icon = GlyphIcon(kind=kind, color=INK)
            card.add_widget(icon)
            card.bind(on_release=lambda _card, value=style: set_list(value))
            list_cards[style] = (icon, style_paint)
            lists.add_widget(card)
        sheet.add(lists)
        paint_lists()
        return sheet

    # -- Advanced -------------------------------------------------------------
    def _panel_advanced(self):
        sheet = self._new_sheet("Advanced settings", 0.52)
        stroke = self._selected_stroke()
        sheet.add(make_label("Spacing", 14, INK, bold=True, height=28))
        self._slider_row(sheet, "Line spacing", "line_spacing", MIN_LINE_SPACING,
                         MAX_LINE_SPACING, 0.1, float(stroke.get("line_spacing", 1.0)),
                         lambda v: f"{v:.1f}")
        self._slider_row(sheet, "Text box width", "wrap_width", MIN_WRAP_WIDTH,
                         MAX_WRAP_WIDTH, 0.05, float(stroke.get("wrap_width", 0.8)),
                         lambda v: f"{int(round(v * 100))}%")
        sheet.add(make_label("Formatting", 14, INK, bold=True, height=34))
        sheet.add(make_label("Text position", 13, MUTED, height=22))
        position = Segmented(
            [("normal", None, "Normal"), ("sup", None, "A[sup]2[/sup]"),
             ("sub", None, "A[sub]2[/sub]")],
            stroke.get("script", "normal"),
            lambda value: (self._apply({"script": value}), position.select(value)),
        )
        sheet.add(position)
        return sheet

    # -- Effects --------------------------------------------------------------
    def _panel_effects(self):
        sheet = self._new_sheet("Effects", 330)
        current = self._selected_stroke().get("effect", "none")
        tiles = {}
        tab_chips = []
        tile_row = BoxLayout(orientation="horizontal", size_hint_y=None, height=112, spacing=12)

        def pick(key):
            self._apply({"effect": key})
            for name, tile in tiles.items():
                tile.preview.set_selected(name == key)

        def show_tab(index):
            for number, chip in enumerate(tab_chips):
                chip.set_active(number == index)
            tile_row.clear_widgets()
            tiles.clear()
            stroke = self._selected_stroke()
            active = stroke.get("effect", "none") if stroke else current
            for key, caption in EFFECT_TABS[index][1]:
                tile = Card(orientation="vertical", size_hint=(None, 1), width=80, spacing=4)
                tile.preview = EffectPreview(key, selected=(key == active), size_hint=(1, 1))
                tile.add_widget(tile.preview)
                tile.add_widget(make_label(caption, 12, INK, halign="center", height=18))
                tile.bind(on_release=lambda _tile, value=key: pick(value))
                tiles[key] = tile
                tile_row.add_widget(tile)

        tabs = BoxLayout(orientation="horizontal", size_hint_y=None, height=38, spacing=8)
        for number, (title, _effects) in enumerate(EFFECT_TABS):
            chip = ChipButton(title, size_hint=(None, 1), width=96)
            chip.bind(on_release=lambda _chip, value=number: show_tab(value))
            tab_chips.append(chip)
            tabs.add_widget(chip)
        sheet.add(tile_row)
        sheet.add(tabs)
        show_tab(1 if current in ("outline", "background") else 0)
        return sheet

    # -- Position ---------------------------------------------------------------
    def _panel_position(self):
        sheet = self._new_sheet("Position", 0.56)

        def grid(items, cols):
            rows = (len(items) + cols - 1) // cols
            container = GridLayout(cols=cols, size_hint_y=None, height=rows * 50, spacing=8,
                                   row_default_height=42, row_force_default=True)
            for caption, action in items:
                button = PillButton(caption, filled=False, height=42)
                button.bind(on_release=lambda _button, callback=action: callback())
                container.add_widget(button)
            return container

        def reorder(delta):
            index = self._selected_index()
            if index is not None:
                self.ann.shift_text_stroke_order(index, delta)
                self.reader._refresh_text_context_toolbar()

        def align(how):
            index = self._selected_index()
            if index is not None:
                self.ann.align_text_stroke(index, how)
                self.reader._refresh_text_context_toolbar()

        sheet.add(make_label("Arrange", 14, INK, bold=True, height=28))
        sheet.add(grid([("Forward", lambda: reorder(1)), ("Backward", lambda: reorder(-1)),
                        ("To front", lambda: reorder(10 ** 6)),
                        ("To back", lambda: reorder(-10 ** 6))], 2))
        sheet.add(make_label("Align to page", 14, INK, bold=True, height=34))
        sheet.add(grid([("Left", lambda: align("left")), ("Center", lambda: align("center")),
                        ("Right", lambda: align("right")), ("Top", lambda: align("top")),
                        ("Middle", lambda: align("middle")), ("Bottom", lambda: align("bottom"))], 3))
        sheet.add(make_label("Rotate", 14, INK, bold=True, height=34))
        sheet.add(grid([("-15°", lambda: self.reader._rotate_selected_text(-15)),
                        ("+15°", lambda: self.reader._rotate_selected_text(15))], 2))
        return sheet

    # -- Layers -----------------------------------------------------------------
    def _stroke_rect(self, stroke):
        left, top = self.ann._to_widget_point(stroke.get("pos", [0.0, 0.0]))
        width, height = self.ann._text_dimensions(stroke)
        return (left, top - height, left + width, top)

    def _panel_layers(self):
        sheet = self._new_sheet("Layers", 0.58, icon="close")
        ann = self.ann
        selected = self._selected_stroke()
        selected_rect = self._stroke_rect(selected) if selected else None

        def pick_tab(key):
            self._layers_filter = key
            self._build_panel("layers")

        sheet.add(Segmented([("all", None, "All"), ("overlap", None, "Overlapping")],
                            self._layers_filter, pick_tab))

        shown = 0
        for index in range(len(ann.strokes) - 1, -1, -1):
            stroke = ann.strokes[index]
            if stroke.get("kind") != "text":
                continue
            if self._layers_filter == "overlap" and (
                stroke is selected
                or selected_rect is None
                or not rects_overlap(self._stroke_rect(stroke), selected_rect)
            ):
                continue
            shown += 1
            color = tuple(stroke.get("color", INK))
            light_text = _luminance(color) > 0.8
            row = Card(orientation="horizontal", size_hint_y=None, height=50,
                       padding=(10, 0, 12, 0), spacing=10)
            paint(row, fill=(0.20, 0.20, 0.24, 1) if light_text else (0.91, 0.91, 0.93, 1),
                  border=PURPLE if stroke is selected else None, radius=10, border_width=1.8)
            row.add_widget(GlyphIcon(kind="drag", color=MUTED, size_hint=(None, 1), width=22))
            preview = (str(stroke.get("text", "")).split("\n")[0] or " ")[:40]
            row.add_widget(make_label(preview, 15, color, bold=stroke.get("bold", False),
                                      italic=stroke.get("italic", False)))
            row.bind(on_release=lambda _row, value=index: self._select_layer(value))
            sheet.add(row)
        if not shown:
            sheet.add(make_label("No overlapping layers", 14, MUTED, height=44, halign="center"))
        return sheet

    def _select_layer(self, index):
        ann = self.ann
        if not 0 <= index < len(ann.strokes) or ann.strokes[index].get("kind") != "text":
            return
        ann._selected_text_index = index
        ann._redraw()
        self._track(ann.strokes[index])
        self.reader._show_text_context(index)
        self._build_panel("layers")

    # -- More -------------------------------------------------------------------
    def _panel_more(self):
        sheet = self._new_sheet("Text", 0.6, icon="close")
        stroke = self._selected_stroke()
        locked = stroke.get("locked", False)

        actions = GridLayout(cols=5, size_hint_y=None, height=78, spacing=4)
        for caption, kind, callback in (
            ("Copy", "copy", self._copy), ("Copy style", "brush", self._copy_style),
            ("Paste", "paste", self._paste), ("Duplicate", "duplicate", self._duplicate),
            ("Delete", "trash", self._delete),
        ):
            tile = Tap(orientation="vertical", padding=(0, 8, 0, 2), spacing=2)
            tile.add_widget(GlyphIcon(kind=kind, color=INK))
            tile.add_widget(make_label(caption, 11, INK, halign="center", height=16))
            tile.bind(on_release=lambda _tile, action=callback: action())
            if locked and caption in ("Paste", "Duplicate"):
                tile.opacity = 0.35
            actions.add_widget(tile)
        sheet.add(actions)

        def row(caption, kind, callback, chevron=False):
            entry = Tap(orientation="horizontal", size_hint_y=None, height=48, spacing=12)
            entry.add_widget(GlyphIcon(kind=kind, color=INK, size_hint=(None, 1), width=26)
                             if kind else Widget(size_hint=(None, 1), width=26))
            entry.add_widget(make_label(caption, 15, INK))
            if chevron:
                entry.add_widget(GlyphIcon(kind="chevron", color=MUTED,
                                           size_hint=(None, 1), width=24))
            entry.bind(on_release=lambda *_: callback())
            sheet.add(entry)

        row("Layer", "layers", lambda: self.open_panel("layers"), chevron=True)
        row("Align to page", "position", lambda: self.open_panel("position"), chevron=True)
        if self._style_clipboard:
            row("Paste style", "brush", self._paste_style)
        row("Comment", "comment", self.reader._open_selected_comment)
        row("Unlock" if locked else "Lock", None, self._toggle_lock)
        return sheet

    def _copy(self):
        stroke = self._selected_stroke()
        if stroke is not None:
            self._clipboard = copy.deepcopy(stroke)

    def _copy_style(self):
        stroke = self._selected_stroke()
        if stroke is not None:
            self._style_clipboard = style_of(stroke)
            self._build_panel("more")

    def _paste(self):
        stroke = self._selected_stroke()
        if self._clipboard is None or stroke is None or stroke.get("locked", False):
            return
        index = self.ann.paste_text_stroke(self._clipboard)
        if index is not None:
            self._track(self.ann.strokes[index])
            self.reader._show_text_context(index)
            self._build_panel("more")

    def _paste_style(self):
        if self._style_clipboard:
            self._apply(copy.deepcopy(self._style_clipboard))
            self._build_panel("more")

    def _duplicate(self):
        stroke = self._selected_stroke()
        if stroke is None or stroke.get("locked", False):
            return
        self.reader._duplicate_selected_text()
        index = self._selected_index()
        if index is not None:
            self._track(self.ann.strokes[index])
            self._build_panel("more")

    def _delete(self):
        self.reader._delete_selected_text()
        if self._selected_stroke() is None:
            self.close_panel()

    def _toggle_lock(self):
        self.reader._toggle_selected_text_lock()
        if self._selected_stroke() is not None:
            self._build_panel("more")


# ==========================================================================
# draw_style
# ==========================================================================

"""Pure-Python data for the Canva-style Draw bar (no Kivy, unit-tested)."""

# key -> AnnotationLayer mode, caption, thickness range / default, default transparency
BRUSHES = {
    "pen": {"label": "Pen", "mode": "draw", "min": 1, "max": 12, "size": 3, "opacity": 1.0},
    "marker": {"label": "Marker", "mode": "draw", "min": 6, "max": 30, "size": 12, "opacity": 1.0},
    "highlighter": {"label": "Highlighter", "mode": "highlight", "min": 10, "max": 48,
                    "size": 22, "opacity": 0.4},
    "eraser": {"label": "Eraser", "mode": "erase", "min": 6, "max": 60, "size": 20, "opacity": 1.0},
}
BRUSH_ORDER = ("pen", "marker", "highlighter", "eraser")

PALETTE = (
    (0.05, 0.05, 0.08, 1), (0.90, 0.18, 0.16, 1), (0.98, 0.55, 0.12, 1),
    (1.00, 0.85, 0.15, 1), (0.13, 0.66, 0.30, 1), (0.16, 0.42, 0.90, 1),
    (0.58, 0.27, 0.85, 1), (1.00, 0.40, 0.70, 1),
)


def clamp_size(value, brush):
    spec = BRUSHES[brush]
    return int(max(spec["min"], min(spec["max"], round(value))))


def brush_stroke_color(rgb, opacity, brush):
    """RGBA used for new strokes. The eraser has no colour; every other brush
    keeps the chosen transparency (Canva's "Transparency" slider)."""
    alpha = 1.0 if brush == "eraser" else max(0.1, min(1.0, float(opacity)))
    return (rgb[0], rgb[1], rgb[2], alpha)


# ==========================================================================
# draw_bar
# ==========================================================================

"""Canva-style Draw bar (Pen, Marker, Highlighter, Eraser) for the reader.

Canva's Draw tool (https://www.canva.com/help/draw-in-canva/) offers a Pen,
Marker, Highlighter and Eraser, a colour, and thickness / transparency
sliders, and you leave it with a tick. This module reproduces that as one
compact bar docked under the page, so the page stays visible while drawing.

``DrawToolController`` only configures ``AnnotationLayer`` (mode, colour,
width) -- strokes are still created, saved and undone by the layer itself.
"""
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.widget import Widget

pass  # (merged into this file)
pass  # (merged into this file)

try:
    pass  # (merged into this file)
except Exception:  # pragma: no cover
    HSVColorPicker = None


class BrushIcon(GlyphIcon):
    """Lucide pencil / paintbrush / highlighter / eraser / undo / redo icons."""


class BrushIconTap(ButtonBehavior, BrushIcon):
    def __init__(self, kind="pen", color=INK, **kw):
        super().__init__(kind=kind, color=color, **kw)
        self.bind(state=lambda *_: self.set_color(self._shade()))

    def _shade(self):
        return PURPLE if self.state == "down" else self.icon_color


class BrushCell(ButtonBehavior, BoxLayout):
    """Icon + caption; purple outline while the brush is selected."""

    def __init__(self, key, **kw):
        super().__init__(orientation="vertical", padding=(0, 4, 0, 2), spacing=0, **kw)
        self.key = key
        self._style = paint(self, fill=(1, 1, 1, 1), border=None, radius=12)
        holder = AnchorLayout(anchor_x="center", anchor_y="center")
        self.icon = BrushIcon(kind=key, size_hint=(None, None), size=(30, 28))
        holder.add_widget(self.icon)
        self.add_widget(holder)
        self.add_widget(make_label(BRUSHES[key]["label"], 11, INK, halign="center", height=15))
        self.set_selected(False)

    def set_selected(self, selected):
        self._style["fill"].rgba = PURPLE_SOFT if selected else (1, 1, 1, 1)
        self._style["border"].rgba = PURPLE if selected else (0, 0, 0, 0)
        self.icon.set_color(PURPLE if selected else INK)


class _SliderRow(BoxLayout):
    def __init__(self, caption, low, high, value, on_value, unit="", **kw):
        super().__init__(orientation="horizontal", size_hint_y=None, height=34, spacing=8, **kw)
        self._unit = unit
        self.add_widget(make_label(caption, 12, MUTED, height=34, size_hint_x=None, width=78))
        self.slider = LiveSlider(min=low, max=high, value=value, size_hint_x=1)
        self.value_label = make_label("", 12, INK, bold=True, halign="right", height=34,
                                      size_hint_x=None, width=46)
        self.slider.bind(value=self._changed)
        self._callback = on_value
        self.add_widget(self.slider)
        self.add_widget(self.value_label)
        self._show(value)

    def _show(self, value):
        shown = int(round(value * 100)) if self._unit == "%" else int(round(value))
        self.value_label.text = f"{shown}{self._unit}"

    def _changed(self, _slider, value):
        self._show(value)
        self._callback(value)

    def set_range(self, low, high, value):
        self.slider.min, self.slider.max = low, high
        self.slider.value = value
        self._show(self.slider.value)


class DrawBar(BoxLayout):
    """The bar itself: header (undo/redo/clear/tick), brushes, colours, sliders."""

    def __init__(self, controller, **kw):
        super().__init__(orientation="vertical", size_hint=(1, None), height=250,
                         padding=(14, 6, 14, 8), spacing=6, **kw)
        self.controller = controller
        paint(self, fill=(1, 1, 1, 1), border=BORDER, radius=[20, 20, 0, 0])
        self.skip_theme = True

        header = BoxLayout(orientation="horizontal", size_hint_y=None, height=36, spacing=4)
        self.undo = BrushIconTap(kind="undo", size_hint=(None, 1), width=40)
        self.redo = BrushIconTap(kind="redo", size_hint=(None, 1), width=40)
        self.trash = IconTap(kind="trash", size_hint=(None, 1), width=40)
        self.undo.bind(on_release=lambda *_: controller.reader.annotation.undo())
        self.redo.bind(on_release=lambda *_: controller.reader.annotation.redo())
        self.trash.bind(on_release=lambda *_: controller.confirm_clear())
        for widget in (self.undo, self.redo, self.trash):
            header.add_widget(widget)
        self.title = make_label("Draw", 15, INK, bold=True, halign="center")
        header.add_widget(self.title)
        tick = IconTap(kind="check", color=PURPLE, size_hint=(None, 1), width=40)
        tick.bind(on_release=lambda *_: controller.close())
        header.add_widget(tick)
        self.add_widget(header)

        brushes = BoxLayout(orientation="horizontal", size_hint_y=None, height=56, spacing=8)
        self.cells = {}
        for key in BRUSH_ORDER:
            cell = BrushCell(key)
            cell.bind(on_release=lambda _c, k=key: controller.select_brush(k))
            self.cells[key] = cell
            brushes.add_widget(cell)
        self.add_widget(brushes)

        self.colors_row = BoxLayout(orientation="horizontal", size_hint_y=None, height=38, spacing=2)
        self.dots = []
        for rgba in PALETTE:
            dot = ColorDot(rgba, size_hint=(1, 1))
            dot.bind(on_release=lambda d: controller.pick_color(d.rgba))
            self.dots.append(dot)
            self.colors_row.add_widget(dot)
        rainbow = RainbowDot(size_hint=(1, 1))
        rainbow.bind(on_release=lambda *_: controller.open_custom_color())
        self.colors_row.add_widget(rainbow)
        self.add_widget(self.colors_row)

        self.size_row = _SliderRow("Thickness", 1, 20, 4, controller.set_size, unit="px")
        self.opacity_row = _SliderRow("Transparency", 0.1, 1.0, 1.0, controller.set_opacity, unit="%")
        self.add_widget(self.size_row)
        self.add_widget(self.opacity_row)
        self.add_widget(Widget(size_hint_y=1))

    def show_brush(self, key, settings):
        brush = BRUSHES[key]
        for name, cell in self.cells.items():
            cell.set_selected(name == key)
        erasing = key == "eraser"
        self.colors_row.opacity = 0 if erasing else 1
        self.colors_row.disabled = erasing
        self.opacity_row.opacity = 0 if erasing else 1
        self.opacity_row.disabled = erasing
        self.size_row.set_range(brush["min"], brush["max"], settings["size"])
        self.opacity_row.set_range(0.1, 1.0, settings["opacity"])
        for dot in self.dots:
            dot.set_selected(
                not erasing and all(abs(a - b) < 0.02 for a, b in zip(dot.rgba[:3], settings["color"][:3]))
            )
        self.title.text = brush["label"]

    def show_history(self, can_undo, can_redo, has_strokes):
        for widget, enabled in ((self.undo, can_undo), (self.redo, can_redo), (self.trash, has_strokes)):
            widget.disabled = not enabled
            widget.opacity = 1 if enabled else 0.3


class DrawToolController:
    """Owns the Draw bar of one ReaderScreen. Pen, Marker and Highlighter share
    the same colour; each brush remembers its own thickness and transparency."""

    def __init__(self, reader):
        self.reader = reader
        self.bar = None
        self.brush = None
        self.settings = {
            key: {"size": b["size"], "opacity": b["opacity"], "color": PALETTE[0] if key != "highlighter" else PALETTE[3]}
            for key, b in BRUSHES.items()
        }

    # -- lifecycle
    def is_active(self):
        return self.bar is not None

    def open(self, brush="pen"):
        reader = self.reader
        if reader.text_tool.is_active() or reader.annotation.mode == "text":
            reader._finish_text_editing()
        reader.text_tool.close_menu()
        if self.bar is None:
            self.bar = DrawBar(self)
            reader.root_layout.add_widget(self.bar, index=0)
            reader.annotation.on_history_change = self._history_changed
        self.select_brush(brush)

    def close(self):
        reader = self.reader
        if self.bar is not None:
            if self.bar.parent is not None:
                self.bar.parent.remove_widget(self.bar)
            self.bar = None
        reader.annotation.on_history_change = reader._update_history_controls
        reader.annotation.set_mode(None)
        reader._update_toolbar_state()

    # -- brush / colour / sliders
    def select_brush(self, key):
        self.brush = key
        brush = BRUSHES[key]
        settings = self.settings[key]
        annotation = self.reader.annotation
        annotation.highlight_scale = 1
        mode = brush["mode"]
        annotation.set_mode(mode, color=brush_stroke_color(settings["color"], settings["opacity"], key),
                            width=clamp_size(settings["size"], key))
        self.bar.show_brush(key, settings)
        self._history_changed()
        self.reader._update_toolbar_state()

    def _apply(self):
        settings = self.settings[self.brush]
        annotation = self.reader.annotation
        annotation.active_color = brush_stroke_color(settings["color"], settings["opacity"], self.brush)
        annotation.active_width = clamp_size(settings["size"], self.brush)

    def pick_color(self, rgba):
        # one colour for all painting brushes, like Canva's shared colour chip
        for key in ("pen", "marker", "highlighter"):
            self.settings[key]["color"] = tuple(rgba[:3]) + (1,)
        self.bar.show_brush(self.brush, self.settings[self.brush])
        self._apply()

    def set_size(self, value):
        if self.brush:
            self.settings[self.brush]["size"] = clamp_size(value, self.brush)
            self._apply()

    def set_opacity(self, value):
        if self.brush and self.brush != "eraser":
            self.settings[self.brush]["opacity"] = max(0.1, min(1.0, float(value)))
            self._apply()

    def open_custom_color(self):
        if HSVColorPicker is None:
            return
        from kivy.uix.popup import Popup
        picker = HSVColorPicker(color=self.settings[self.brush]["color"])
        content = BoxLayout(orientation="vertical", spacing=8, padding=10)
        content.add_widget(picker)
        use = PillButton("Use colour")
        content.add_widget(use)
        popup = Popup(title="Choose a colour", content=content, size_hint=(0.88, 0.8))
        use.bind(on_release=lambda *_: (self.pick_color(tuple(picker.color)), popup.dismiss()))
        popup.open()

    # -- history / clear
    def _history_changed(self):
        annotation = self.reader.annotation
        if self.bar is not None:
            self.bar.show_history(bool(annotation._undo_stack), bool(annotation._redo_stack),
                                  bool(annotation.strokes))
        self.reader._update_history_controls()

    def confirm_clear(self):
        self.reader._confirm_clear_annotations()


# ==========================================================================
# zoom_pill
# ==========================================================================

"""Canva-style zoom pill (minus, percentage, plus) for the reader.

Canva's editor shows the same control at the corner of the canvas: tap - / +
to step the zoom, tap the percentage to fit the page again.
"""
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.label import Label

pass  # (merged into this file)

ZOOM_STEP = 0.25
ZOOM_MIN = 1.0
ZOOM_MAX = 4.0


def stepped_zoom(current, direction):
    """Next zoom level, snapped to quarter steps and clamped to 100%-400%."""
    snapped = round(current / ZOOM_STEP) * ZOOM_STEP
    return max(ZOOM_MIN, min(ZOOM_MAX, snapped + direction * ZOOM_STEP))


class ZoomPill(BoxLayout):
    def __init__(self, get_scale, set_scale, **kw):
        super().__init__(orientation="horizontal", size_hint=(None, None),
                         size=(142, 40), padding=(4, 2), spacing=0, **kw)
        self.skip_theme = True
        self._get, self._set = get_scale, set_scale
        paint(self, fill=(1, 1, 1, 0.96), border=(0.84, 0.85, 0.9, 1), radius=20)
        self.minus = IconTap(kind="minus", size_hint=(None, 1), width=40)
        self.plus = IconTap(kind="plus", size_hint=(None, 1), width=40)
        self.label = _Percent(text="100%")
        self.minus.bind(on_release=lambda *_: self._set(stepped_zoom(self._get(), -1)))
        self.plus.bind(on_release=lambda *_: self._set(stepped_zoom(self._get(), 1)))
        self.label.bind(on_release=lambda *_: self._set(1.0))
        for widget in (self.minus, self.label, self.plus):
            self.add_widget(widget)
        self.refresh()

    def refresh(self):
        scale = self._get()
        self.label.text = f"{int(round(scale * 100))}%"
        self.minus.disabled = scale <= ZOOM_MIN + 0.001
        self.plus.disabled = scale >= ZOOM_MAX - 0.001


class _Percent(ButtonBehavior, Label):
    def __init__(self, **kw):
        super().__init__(color=INK, bold=True, font_size="14sp", **kw)


# ==========================================================================
# app
# ==========================================================================

from kivy.app import App
from kivy.logger import Logger
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner, SpinnerOption
from kivy.uix.image import Image
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.textinput import TextInput
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.widget import Widget
from kivy.uix.dropdown import DropDown
Popup = ThemedPopup  # (alias kept from the old import)
_popup_palette = palette  # (alias kept from the old import)
_set_popup_palette = set_palette  # (alias kept from the old import)
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.slider import Slider
from kivy.graphics import Color, RoundedRectangle, Ellipse, Line, Rectangle, PushMatrix, PopMatrix, Scale, Rotate, Translate
from kivy.uix.stencilview import StencilView
from kivy.graphics.texture import Texture
from kivy.core.text import Label as CoreLabel
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import cm, dp
from kivy.utils import escape_markup
pass  # (merged into this file)
pass  # (merged into this file)
pass  # (merged into this file)
pass  # (merged into this file)
pass  # (merged into this file)
import colorsys
import copy
import hashlib
import json
import http.client
import math
import os
import re
import shutil
import sys
import tempfile
import threading
import urllib.error
import urllib.parse
import urllib.request

# --- Optional dependency: PyMuPDF renders PDF pages into images -------------
# Install with:  pip install pymupdf
def _android_pdf_backend():
    """PDF pages on Android, drawn by the phone's own android.graphics.pdf.PdfRenderer.

    PyMuPDF cannot be built into the Android app, so on a phone this small
    stand-in offers the few PyMuPDF calls the app uses: open(), page_count,
    document[index].get_pixmap(matrix=...).save(path), get_toc() and Matrix.
    Returns None when not running on Android.
    """
    try:
        from kivy.utils import platform as _kivy_platform
        if _kivy_platform != "android":
            return None
        from jnius import autoclass
        _File = autoclass("java.io.File")
        _FileOutputStream = autoclass("java.io.FileOutputStream")
        _ParcelFileDescriptor = autoclass("android.os.ParcelFileDescriptor")
        _PdfRenderer = autoclass("android.graphics.pdf.PdfRenderer")
        _Bitmap = autoclass("android.graphics.Bitmap")
        _BitmapConfig = autoclass("android.graphics.Bitmap$Config")
        _CompressFormat = autoclass("android.graphics.Bitmap$CompressFormat")
    except Exception as error:
        Logger.warning(f"StudySphere: Android PDF renderer unavailable ({error})")
        return None

    import threading
    render_lock = threading.Lock()      # PdfRenderer allows one open page at a time
    MAX_SIDE = 2400                     # keeps one page bitmap well inside phone memory

    class Matrix:
        def __init__(self, a=1.0, *_rest):
            self.scale = float(a) or 1.0

    class Pixmap:
        def __init__(self, bitmap):
            self._bitmap = bitmap
            self.width = bitmap.getWidth()
            self.height = bitmap.getHeight()

        def save(self, path):
            stream = _FileOutputStream(str(path))
            try:
                self._bitmap.compress(_CompressFormat.PNG, 100, stream)
                stream.flush()
            finally:
                stream.close()
                self._bitmap.recycle()

    class Page:
        def __init__(self, document, index):
            self._document = document
            self._index = int(index)

        def get_pixmap(self, matrix=None, alpha=False, **_ignored):
            scale = matrix.scale if matrix is not None else 1.0
            with render_lock:
                page = self._document._renderer.openPage(self._index)
                try:
                    width = max(1, int(page.getWidth() * scale))
                    height = max(1, int(page.getHeight() * scale))
                    longest = max(width, height)
                    if longest > MAX_SIDE:
                        width = max(1, width * MAX_SIDE // longest)
                        height = max(1, height * MAX_SIDE // longest)
                    bitmap = _Bitmap.createBitmap(width, height, _BitmapConfig.ARGB_8888)
                    bitmap.eraseColor(-1)                       # white paper
                    page.render(bitmap, None, None, 1)          # RENDER_MODE_FOR_DISPLAY
                finally:
                    page.close()
            return Pixmap(bitmap)

    class Document:
        def __init__(self, path):
            self._descriptor = _ParcelFileDescriptor.open(_File(str(path)), 0x10000000)  # read only
            try:
                self._renderer = _PdfRenderer(self._descriptor)
            except Exception:
                self._descriptor.close()
                raise
            self.page_count = self._renderer.getPageCount()

        def __len__(self):
            return self.page_count

        def __getitem__(self, index):
            return Page(self, index)

        load_page = __getitem__

        def get_toc(self, simple=True):
            return []                    # Android's renderer does not expose bookmarks

        def close(self):
            renderer, self._renderer = getattr(self, "_renderer", None), None
            if renderer is not None:
                with render_lock:
                    renderer.close()     # also closes the file descriptor

        def __enter__(self):
            return self

        def __exit__(self, *_exc):
            self.close()

    class Backend:
        pass

    Backend.Matrix = Matrix
    Backend.open = staticmethod(Document)
    return Backend


try:
    import fitz  # PyMuPDF
    HAS_FITZ = True
except Exception:
    fitz = _android_pdf_backend()
    HAS_FITZ = fitz is not None
    if not HAS_FITZ:
        Logger.warning("StudySphere: PyMuPDF (pymupdf) is not installed; PDF reading is disabled")

APP_FOLDER = os.path.dirname(os.path.abspath(__file__))
BOARD_ICON_SIZE = 68
# Segoe UI Symbol on Windows; Kivy's built-in Roboto everywhere else (an empty
# font name crashes Label on Android/Linux).
BREADCRUMB_FONT = "C:\\Windows\\Fonts\\seguisym.ttf" if os.path.isfile("C:\\Windows\\Fonts\\seguisym.ttf") else "Roboto"

PAGE_BG = (0.04, 0.08, 0.13, 1)
CARD_BG = (0.10, 0.17, 0.23, 1)
BUTTON_BG = (0.12, 0.24, 0.30, 1)
TEXT_PRIMARY = (0.96, 0.98, 0.97, 1)
TEXT_MUTED = (0.68, 0.78, 0.78, 1)
ACCENT_TEAL = (0.08, 0.70, 0.65, 1)
ACCENT_CORAL = (0.95, 0.40, 0.32, 1)
ACCENT_AMBER = (0.96, 0.68, 0.24, 1)
PAGE_INPUT_BG = (0.16, 0.26, 0.31, 1)
SIDEBAR_BG = (0.05, 0.09, 0.13, 0.97)
BORDER_COLOR = (0.24, 0.38, 0.42, 1)

THEME_PALETTES = {
    "Canva": {
        "PAGE_BG": (0.945, 0.949, 0.965, 1),
        "CARD_BG": (1.0, 1.0, 1.0, 1),
        "BUTTON_BG": (0.933, 0.941, 0.988, 1),
        "TEXT_PRIMARY": (0.059, 0.063, 0.082, 1),
        "TEXT_MUTED": (0.42, 0.44, 0.52, 1),
        "ACCENT_TEAL": (0.0, 0.769, 0.800, 1),
        "ACCENT_CORAL": (1.0, 0.341, 0.341, 1),
        "ACCENT_AMBER": (1.0, 0.741, 0.349, 1),
        "PAGE_INPUT_BG": (0.925, 0.933, 0.969, 1),
        "SIDEBAR_BG": (1.0, 1.0, 1.0, 0.98),
        "BORDER_COLOR": (0.86, 0.87, 0.92, 1),
    },
    "Dark": {
        "PAGE_BG": (0.04, 0.08, 0.13, 1),
        "CARD_BG": (0.10, 0.17, 0.23, 1),
        "BUTTON_BG": (0.12, 0.24, 0.30, 1),
        "TEXT_PRIMARY": (0.96, 0.98, 0.97, 1),
        "TEXT_MUTED": (0.68, 0.78, 0.78, 1),
        "ACCENT_TEAL": (0.08, 0.70, 0.65, 1),
        "ACCENT_CORAL": (0.95, 0.40, 0.32, 1),
        "ACCENT_AMBER": (0.96, 0.68, 0.24, 1),
        "PAGE_INPUT_BG": (0.16, 0.26, 0.31, 1),
        "SIDEBAR_BG": (0.05, 0.09, 0.13, 0.97),
        "BORDER_COLOR": (0.24, 0.38, 0.42, 1),
    },
}
CURRENT_THEME = "Dark"


def apply_color_theme(theme_name, root_widget, extra_roots=()):
    """Update palette colors on existing widgets and canvas instructions."""
    global PAGE_BG, CARD_BG, BUTTON_BG, TEXT_PRIMARY, TEXT_MUTED
    global ACCENT_TEAL, ACCENT_CORAL, ACCENT_AMBER
    global PAGE_INPUT_BG, SIDEBAR_BG, BORDER_COLOR, CURRENT_THEME

    if theme_name not in THEME_PALETTES:
        raise ValueError(f"Unsupported color theme: {theme_name}")

    new_palette = THEME_PALETTES[theme_name]
    palette_names = tuple(new_palette)
    old_palette = {
        name: globals()[name]
        for name in palette_names
    }
    color_map = {
        tuple(old_palette[key]): tuple(new_palette[key])
        for key in palette_names
    }
    color_map.update({
        (0.08, 0.08, 0.08, 1): tuple(new_palette["CARD_BG"]),
        (0.22, 0.22, 0.22, 1): tuple(new_palette["BUTTON_BG"]),
        (0.15, 0.21, 0.28, 1): tuple(new_palette["BUTTON_BG"]),
    })
    for name, color in new_palette.items():
        globals()[name] = color
    CURRENT_THEME = theme_name
    _set_popup_palette(new_palette)

    def update_instructions(instructions):
        for instruction in getattr(instructions, "children", ()):
            if isinstance(instruction, Color):
                rgba = tuple(round(component, 5) for component in instruction.rgba)
                replacement = color_map.get(rgba)
                if replacement is not None:
                    instruction.rgba = replacement
            else:
                update_instructions(instruction)

    visited = set()

    def update_widget(widget):
        if id(widget) in visited:
            return
        visited.add(id(widget))
        if getattr(widget, "skip_theme", False):
            return

        if isinstance(widget, Image):
            source = getattr(widget, "source", "")
            if source and os.path.normcase(os.path.abspath(source)).startswith(
                os.path.normcase(os.path.abspath(ICON_DIR)) + os.sep
            ):
                widget.color = tuple(new_palette["TEXT_PRIMARY"])

        for attribute in (
            "background_color", "color", "foreground_color", "cursor_color",
            "title_color", "separator_color",
        ):
            value = getattr(widget, attribute, None)
            if value is not None:
                normalized = tuple(round(component, 5) for component in value)
                replacement = color_map.get(normalized)
                if (
                    attribute == "color"
                    and normalized == (1, 1, 1, 1)
                    and not isinstance(widget, Image)
                ):
                    replacement = tuple(new_palette["TEXT_PRIMARY"])
                if replacement is not None:
                    setattr(widget, attribute, replacement)

        for canvas_name in ("canvas", "canvas_before", "canvas_after"):
            canvas = getattr(widget, canvas_name, None)
            if canvas is not None:
                update_instructions(canvas)
        for child in getattr(widget, "children", ()):
            update_widget(child)

    for root in (root_widget, *extra_roots):
        if root is not None:
            update_widget(root)
    Window.clearcolor = PAGE_BG


def open_alert_popup(title, message, button_text="OK", size_hint=(0.82, 0.38)):
    content = BoxLayout(orientation='vertical', spacing=10, padding=12)
    label = Label(
        text=message,
        color=TEXT_PRIMARY,
        halign='center',
        valign='middle'
    )
    label.bind(size=label.setter('text_size'))
    content.add_widget(label)

    close_button = RoundedActionButton(
        text=button_text,
        size_hint=(1, None),
        height=dp(50),
        corner_radius=dp(25),
        custom_background=True,
        background_color=ACCENT_TEAL,
        color=(1, 1, 1, 1),
        bold=True
    )
    content.add_widget(close_button)

    popup = Popup(title=title, content=content, size_hint=size_hint)
    close_button.bind(on_release=lambda *_: popup.dismiss())
    popup.open()
    return popup


class ThemedSpinnerOption(SpinnerOption):
    """Dropdown row that follows the app theme (Kivy's default row is black)."""

    def __init__(self, **kwargs):
        kwargs['background_normal'] = ''
        kwargs['background_down'] = ''
        kwargs['background_color'] = CARD_BG
        kwargs['color'] = TEXT_PRIMARY
        super().__init__(**kwargs)


class ThemedSpinner(Spinner):
    def __init__(self, **kwargs):
        kwargs.setdefault('option_cls', ThemedSpinnerOption)
        super().__init__(**kwargs)


def asset_path(*path_parts):
    """Resolve bundled images on Windows, macOS, Android, and iOS."""
    return os.path.join(APP_FOLDER, *path_parts)


# ---------------------------------------------------------------------------
# Hindi (Devanagari) text: Kivy's default font has no Hindi letters, so Hindi
# chapter names would show as boxes. Any Label/Button whose text contains
# Devanagari switches to the bundled StudySphere Hindi font (Noto Sans
# Devanagari + Latin) and asks the text renderer to shape it as Devanagari.
# ---------------------------------------------------------------------------
def _find_hindi_font(filename):
    # Looked for in Assets/Fonts/ first, then Assets/Books/Fonts/ (where the
    # book download puts it, next to the Class folders).
    for folder in (("Assets", "Fonts"), ("Assets", "Books", "Fonts")):
        path = os.path.join(APP_FOLDER, *folder, filename)
        if os.path.isfile(path):
            return path
    books = os.path.join(APP_FOLDER, "Assets", "Books")
    for root, _dirs, files in os.walk(books):
        if filename in files:
            return os.path.join(root, filename)
        if root.count(os.sep) - books.count(os.sep) >= 2:
            _dirs[:] = []
    return os.path.join(APP_FOLDER, "Assets", "Fonts", filename)


HINDI_FONT_REGULAR = _find_hindi_font("StudySphereHindi-Regular.ttf")
HINDI_FONT_BOLD = _find_hindi_font("StudySphereHindi-Bold.ttf")
_DEVANAGARI_RE = re.compile("[\u0900-\u097F]")


def _apply_hindi_font(label, *_args):
    if getattr(label, "_ss_hindi_busy", False):
        return
    label._ss_hindi_busy = True
    try:
        text = label.text if isinstance(label.text, str) else ""
        if text and _DEVANAGARI_RE.search(text) and os.path.isfile(HINDI_FONT_REGULAR):
            wanted = HINDI_FONT_BOLD if (getattr(label, "bold", False)
                                         and os.path.isfile(HINDI_FONT_BOLD)) else HINDI_FONT_REGULAR
            if label.font_name not in (HINDI_FONT_REGULAR, HINDI_FONT_BOLD):
                label._ss_font_before_hindi = label.font_name
            if label.font_name != wanted:
                label.font_name = wanted
            try:
                label.font_script_name = "Deva"   # needs Kivy >= 2.2 with HarfBuzz
            except Exception:
                pass
        elif getattr(label, "_ss_font_before_hindi", None):
            label.font_name = label._ss_font_before_hindi
            label._ss_font_before_hindi = None
            try:
                label.font_script_name = "Zyyy"
            except Exception:
                pass
    finally:
        label._ss_hindi_busy = False


def _install_hindi_font_support():
    if getattr(Label, "_ss_hindi_installed", False):
        return
    original_init = Label.__init__

    def __init__(self, **kwargs):
        original_init(self, **kwargs)
        self.fbind("text", _apply_hindi_font, self)
        self.fbind("font_name", _apply_hindi_font, self)
        _apply_hindi_font(self)

    Label.__init__ = __init__
    Label._ss_hindi_installed = True


_install_hindi_font_support()


ICON_DIR = os.path.join(APP_FOLDER, "Assets", "UI_Icons")
ICON_WHITE = (1, 1, 1, 1)


CARD_ICON_DIR = os.path.join(APP_FOLDER, "Assets", "Card_Icons")

# Colourful flat illustrations (Microsoft Fluent Emoji, MIT licence).
_SUBJECT_ICON_WORDS = (
    ("maths", ("math", "ganit", "ganita", "riyazi")),
    ("english", ("english",)),
    ("hindi", ("hindi",)),
    ("sanskrit", ("sanskrit",)),
    ("urdu", ("urdu",)),
    ("physics", ("physics",)),
    ("chemistry", ("chemistry",)),
    ("biology", ("biology", "biotech")),
    ("social", ("social", "world around")),
    ("evs", ("environment", "evs")),
    ("history", ("history",)),
    ("geography", ("geography",)),
    ("politics", ("political", "civics")),
    ("economics", ("economics",)),
    ("business", ("business",)),
    ("accounts", ("account",)),
    ("psychology", ("psychology",)),
    ("sociology", ("sociology",)),
    ("computer", ("computer", "informatics", "coding")),
    ("arts", ("art", "craft", "design", "kriti")),
    ("music", ("music", "sangeet")),
    ("sports", ("physical", "sport", "yoga", "khel")),
    ("health", ("health", "well being")),
    ("vocational", ("vocational", "skill")),
    ("home", ("home science",)),
    ("science", ("science", "vigyan")),
)


def card_icon_for_subject(subject_name):
    """Path of the coloured card icon that best fits a subject name."""
    lowered = subject_name.lower()
    key = "default"
    for icon_key, words in _SUBJECT_ICON_WORDS:
        if any(word in lowered for word in words):
            key = icon_key
            break
    return os.path.join(CARD_ICON_DIR, key + ".png")


def icon_path(name):
    """Path to a UI icon in Assets/UI_Icons (all icons are white PNGs)."""
    return os.path.join(ICON_DIR, name + ".png")


SOUND_DIR = os.path.join(APP_FOLDER, "Assets", "Sounds")
_SOUND_CACHE = {}
SOUND_ENABLED = True


def play_ui_sound(name):
    """Play a short interface sound. Silently does nothing if the file is absent."""
    if not SOUND_ENABLED:
        return
    try:
        from kivy.core.audio import SoundLoader
    except Exception:
        Logger.debug("StudySphere: ignored error", exc_info=True)
        return
    if name not in _SOUND_CACHE:
        sound = None
        for extension in (".wav", ".mp3", ".ogg"):
            candidate = os.path.join(SOUND_DIR, name + extension)
            if os.path.isfile(candidate):
                try:
                    sound = SoundLoader.load(candidate)
                except Exception:
                    Logger.debug("StudySphere: ignored error", exc_info=True)
                    sound = None
                break
        _SOUND_CACHE[name] = sound
    sound = _SOUND_CACHE.get(name)
    if sound:
        try:
            sound.stop()
            sound.play()
        except Exception:
            Logger.debug("StudySphere: ignored error", exc_info=True)
            pass


# Used only to confirm the device is online before "downloading" bundled chapters.
# Point this at your own server if you do not want to depend on Google.
MAX_CHAPTER_DOWNLOAD_BYTES = 300 * 1024 * 1024  # refuse anything bigger than this
CONNECTIVITY_CHECK_URL = os.environ.get(
    "STUDYSPHERE_CONNECTIVITY_URL", "https://www.google.com/generate_204"
)

# Per-user cache folder (private on shared computers).
PAGE_CACHE_DIR = os.path.join(
    tempfile.gettempdir(),
    f"education_app_pages_{os.getuid() if hasattr(os, 'getuid') else 'user'}",
)


def refresh_saved_chapter(saved_path, source_path):
    """Keep a saved (downloaded) chapter in step with the PDF bundled in the app.

    A saved copy is opened instead of the bundled file, so when the bundled
    PDF is replaced by a newer one the old copy would keep showing. If the two
    files differ, the saved copy is replaced. Returns True when it was replaced.
    """
    try:
        if not (saved_path and source_path):
            return False
        if os.path.normcase(os.path.realpath(saved_path)) == os.path.normcase(os.path.realpath(source_path)):
            return False
        source = os.stat(source_path)
        saved = os.stat(saved_path)
        if source.st_size == saved.st_size:
            if int(source.st_mtime) == int(saved.st_mtime):
                return False                      # same stamp: already checked
            import filecmp
            if filecmp.cmp(saved_path, source_path, shallow=False):
                # Same contents: copy the time stamp so this is checked only once.
                os.utime(saved_path, (source.st_atime, source.st_mtime))
                return False
        temporary_path = saved_path + ".refresh"
        shutil.copyfile(source_path, temporary_path)
        os.utime(temporary_path, (source.st_atime, source.st_mtime))
        os.replace(temporary_path, saved_path)
        Logger.info(f"StudySphere: refreshed saved chapter {os.path.basename(saved_path)}")
        return True
    except OSError as error:
        Logger.warning(f"StudySphere: could not refresh saved chapter ({error})")
        return False


def page_cache_path(pdf_path, page_index, zoom):
    """Stable cache filename for one rendered page at one zoom level."""
    os.makedirs(PAGE_CACHE_DIR, mode=0o700, exist_ok=True)
    try:
        info = os.stat(pdf_path)
        stamp = f"{info.st_mtime_ns}|{info.st_size}"
    except OSError:
        stamp = ""
    # mtime/size are part of the key so a replaced PDF never shows stale pages.
    key = f"{os.path.abspath(pdf_path)}|{stamp}|{page_index}|{zoom:.2f}"
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()[:32]
    return os.path.join(PAGE_CACHE_DIR, f"{digest}.png")


def prune_page_cache(max_age_days=14):
    """Delete cached page renders that have not been touched recently."""
    import time
    cutoff = time.time() - max_age_days * 86400
    try:
        names = os.listdir(PAGE_CACHE_DIR)
    except OSError:
        return
    for name in names:
        path = os.path.join(PAGE_CACHE_DIR, name)
        try:
            if os.path.getmtime(path) < cutoff:
                os.remove(path)
        except OSError:
            Logger.debug("StudySphere: could not prune %s", path, exc_info=True)


class SimplePageView(FloatLayout):
    """Display textbook pages and slide between adjacent Canva-style pages."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.image = Image(allow_stretch=True, keep_ratio=True,
                           size_hint=(1, 1), pos_hint={"x": 0, "y": 0})
        self.add_widget(self.image)

    def set_page(self, source):
        for child in tuple(self.children):
            Animation.cancel_all(child)
        self.clear_widgets()
        self.image.source = source or ""
        self.image.size_hint = (1, 1)
        self.image.pos_hint = {"x": 0, "y": 0}
        self.image.reload()
        self.add_widget(self.image)

    def transition_to(self, source, direction=1):
        """Slide the next/previous page across the canvas like Canva pages."""
        if not source:
            self.set_page(source)
            return
        if len(self.children) > 1 or self.width <= 0:
            self.set_page(self.image.source)
        if not self.image.source:
            self.set_page(source)
            return

        outgoing = self.image
        Animation.cancel_all(outgoing)
        outgoing.size_hint = (None, None)
        outgoing.pos_hint = {}
        outgoing.pos = self.pos
        outgoing.size = self.size

        incoming = Image(
            source=source, allow_stretch=True, keep_ratio=True,
            size_hint=(None, None), size=self.size,
            pos=(self.x + self.width * direction, self.y),
        )
        incoming.pos_hint = {}
        incoming.reload()
        self.add_widget(incoming, index=len(self.children))
        self.image = incoming

        Animation(
            x=self.x - self.width * direction, duration=0.24,
            transition="out_quad",
        ).start(outgoing)

        finish = Animation(x=self.x, duration=0.24, transition="out_quad")

        def settle(*_args):
            if incoming.parent is not self:
                return
            self.clear_widgets()
            incoming.size_hint = (1, 1)
            incoming.pos_hint = {"x": 0, "y": 0}
            self.add_widget(incoming)

        finish.bind(on_complete=settle)
        finish.start(incoming)

def display_board_name(board_name):
    return "IB" if board_name == "International Baccalaureate (IB)" else board_name


def context_path(board="Board", class_name="Class", subject="Subject", resource="Resource"):
    # The heavy arrow needs Segoe UI Symbol (Windows); Roboto has no such glyph,
    # so Android/Linux use a plain chevron instead of showing empty boxes.
    sep = "➔" if BREADCRUMB_FONT != "Roboto" else " › "
    return sep.join((board, class_name, subject, resource))


def show_context(label, text):
    Animation.cancel_all(label, 'opacity')
    label.text = text
    label.bold = True
    label.opacity = 0.55
    if BREADCRUMB_FONT:
        label.font_name = BREADCRUMB_FONT
    label.halign = 'center'
    Animation(opacity=1, duration=0.6).start(label)


def resolve_board_icon_path(filename):
    """Return the path of a board icon in Assets/Board_Icons, or "" if it is missing."""
    path = asset_path("Assets", "Board_Icons", filename)
    if os.path.isfile(path):
        return path
    Logger.warning("StudySphere: board icon not found: %s", path)
    return ""


CBSE_DATA = {

    1: ["Maths", "English", "Hindi"],

    2: ["Maths", "English", "Hindi"],

    3: [
        "Mathematics",
        "English",
        "Hindi",
        "The World Around Us",
        "Arts",
        "Physical Education and Well Being"
    ],

    4: [
        "Mathematics",
        "English",
        "Hindi",
        "The World Around Us",
        "Arts",
        "Physical Education and Well Being"
    ],

    5: [
        "Mathematics",
        "English",
        "Hindi",
        "The World Around Us",
        "Arts",
        "Physical Education and Well Being"
    ],

    6: [
        "Mathematics",
        "Science",
        "Social Science",
        "English",
        "Hindi",
        "Sanskrit",
        "Arts",
        "Physical Education and Well Being",
        "Vocational Education"
    ],

    7: [
        "Mathematics",
        "Science",
        "Social Science",
        "English",
        "Hindi",
        "Sanskrit",
        "Arts",
        "Physical Education and Well Being",
        "Vocational Education"
    ],

    8: [
        "Mathematics",
        "Science",
        "Social Science",
        "English",
        "Hindi",
        "Sanskrit",
        "Arts",
        "Physical Education and Well Being",
        "Vocational Education"
    ],

    9: [
        "Mathematics",
        "Science",
        "Social Science",
        "English",
        "Hindi",
        "Sanskrit",
        "Arts",
        "Physical Education and Well Being",
        "ICT",
        "Skill Education"
    ],

    10: [
        "Mathematics",
        "Science",
        "Social Science",
        "English",
        "Hindi",
        "Sanskrit",
        "Health and Physical Education"
    ],

    11: [
        "Mathematics",
        "Physics",
        "Chemistry",
        "Biology",
        "English",
        "Hindi",
        "Sanskrit",
        "Accountancy",
        "Economics",
        "Business Studies",
        "History",
        "Geography",
        "Political Science",
        "Psychology",
        "Sociology",
        "Computer Science",
        "Fine Art",
        "Health and Physical Education",
        "Biotechnology"
    ],

    12: [
        "Mathematics",
        "Physics",
        "Chemistry",
        "Biology",
        "English",
        "Hindi",
        "Sanskrit",
        "Accountancy",
        "Economics",
        "Business Studies",
        "History",
        "Geography",
        "Political Science",
        "Psychology",
        "Sociology",
        "Home Science",
        "Computer Science",
        "Fine Art"
    ]

}


BOOKS_BY_CLASS = {

    class_num: {

        subject: [{"title": f"{subject} Book", "image": ""}]

        for subject in subjects

    }

    for class_num, subjects in CBSE_DATA.items()

}

MRIDANG_CLASS1_DIR = asset_path("Assets", "Books", "Class 1", "Class 1 English Mridang")
MRIDANG_CLASS1_PDF_NAME = "Mridang_Class_1_English.pdf"


def _discover_page_images(prefix="page_", directory=None):
    """Find page_001.png / page_001.jpg / ... inside the book's own folder, in order."""
    directory = directory or MRIDANG_CLASS1_DIR
    pattern = re.compile(rf"^{re.escape(prefix)}(\d+)\.(png|jpg|jpeg)$", re.IGNORECASE)
    found = []
    try:
        for filename in os.listdir(directory):
            match = pattern.match(filename)
            if match:
                found.append((int(match.group(1)), os.path.join(directory, filename)))
    except FileNotFoundError:
        return []
    return [path for _, path in sorted(found)]


# ---------------------------------------------------------------------------
# Classes 1-12: every current NCERT textbook (English and Hindi medium, plus
# the Sanskrit subject books). Subjects are listed in order of importance and
# each entry is (book title, language). Each title matches its folder name in
# Assets/Books/Class N/<Subject - Title>/ (or Class N.1, Class N.2 ...), so when
# the folder is present the real book (cover + chapters) replaces the
# placeholder card; when it is missing the card still shows in the app.
# ---------------------------------------------------------------------------
PRIMARY_CATALOG = {
    1: {
        "Maths": [
            ("Joyful Mathematics (English)", "English"),
            ("Joyful Mathematics (Hindi)", "Hindi"),
        ],
        "English": [
            ("Mridang", "English"),
        ],
        "Hindi": [
            ("Sarangi", "Hindi"),
        ],
    },
    2: {
        "Maths": [
            ("Joyful Mathematics (English)", "English"),
            ("Joyful Mathematics (Hindi)", "Hindi"),
        ],
        "English": [
            ("Mridang", "English"),
        ],
        "Hindi": [
            ("Sarangi", "Hindi"),
        ],
    },
    3: {
        "Mathematics": [
            ("Maths Mela", "English"),
            ("Ganit Mela", "Hindi"),
        ],
        "English": [
            ("Santoor", "English"),
        ],
        "Hindi": [
            ("Veena", "Hindi"),
        ],
        "The World Around Us": [
            ("Our Wondrous World", "English"),
            ("Hamara Adbhut Sansar", "Hindi"),
        ],
        "Arts": [
            ("Bansuri I", "English"),
            ("Bansuri I (Hindi)", "Hindi"),
        ],
        "Physical Education and Well Being": [
            ("Khel Yoga", "English"),
            ("Khel Yoga (Hindi)", "Hindi"),
        ],
    },
    4: {
        "Mathematics": [
            ("Maths Mela", "English"),
            ("Ganit Mela", "Hindi"),
        ],
        "English": [
            ("Santoor", "English"),
        ],
        "Hindi": [
            ("Veena", "Hindi"),
        ],
        "The World Around Us": [
            ("Our Wondrous World", "English"),
            ("Hamara Adbhut Sansar", "Hindi"),
        ],
        "Arts": [
            ("Bansuri", "English"),
            ("Bansuri (Hindi)", "Hindi"),
        ],
        "Physical Education and Well Being": [
            ("Khel Yoga", "English"),
            ("Khel Yoga (Hindi)", "Hindi"),
        ],
    },
    5: {
        "Mathematics": [
            ("Maths Mela", "English"),
            ("Ganit Mela", "Hindi"),
        ],
        "English": [
            ("Santoor", "English"),
        ],
        "Hindi": [
            ("Veena", "Hindi"),
        ],
        "The World Around Us": [
            ("Our Wondrous World", "English"),
            ("Hamara Adbhut Sansar", "Hindi"),
        ],
        "Arts": [
            ("Bansuri", "English"),
            ("Bansuri (Hindi)", "Hindi"),
        ],
        "Physical Education and Well Being": [
            ("Khel Yoga", "English"),
        ],
    },
    6: {
        "Mathematics": [
            ("Ganita Prakash", "English"),
            ("Ganita Prakash (Hindi)", "Hindi"),
        ],
        "Science": [
            ("Curiosity", "English"),
            ("Jigyasa", "Hindi"),
        ],
        "English": [
            ("Poorvi", "English"),
        ],
        "Hindi": [
            ("Malhar", "Hindi"),
        ],
        "Social Science": [
            ("Exploring Society India and Beyond", "English"),
            ("Samaj ka Adhyayan Bharat aur Uske Aage", "Hindi"),
        ],
        "Sanskrit": [
            ("Deepakam", "Sanskrit"),
        ],
        "Arts": [
            ("Kriti I", "English"),
            ("Kriti I (Hindi)", "Hindi"),
        ],
        "Physical Education and Well Being": [
            ("Khel Yatra", "English"),
            ("Khel Yatra (Hindi)", "Hindi"),
        ],
        "Vocational Education": [
            ("Kaushal Bodh", "English"),
            ("Kaushal Bodh (Hindi)", "Hindi"),
        ],
    },
    7: {
        "Mathematics": [
            ("Ganita Prakash Part I", "English"),
            ("Ganita Prakash Part I (Hindi)", "Hindi"),
            ("Ganita Prakash Part II", "English"),
            ("Ganita Prakash Part II (Hindi)", "Hindi"),
        ],
        "Science": [
            ("Curiosity", "English"),
            ("Jigyasa", "Hindi"),
        ],
        "English": [
            ("Poorvi", "English"),
        ],
        "Hindi": [
            ("Malhar", "Hindi"),
        ],
        "Social Science": [
            ("Exploring Society India and Beyond Part I", "English"),
            ("Samaj ka Adhyayan Bharat aur Uske Aage Part I", "Hindi"),
            ("Exploring Society India and Beyond Part II", "English"),
            ("Samaj ka Adhyayan Bharat aur Uske Aage Part II", "Hindi"),
        ],
        "Sanskrit": [
            ("Deepakam", "Sanskrit"),
        ],
        "Arts": [
            ("Kriti II", "English"),
            ("Kriti II (Hindi)", "Hindi"),
        ],
        "Physical Education and Well Being": [
            ("Khel Yatra", "English"),
            ("Khel Yatra (Hindi)", "Hindi"),
        ],
        "Vocational Education": [
            ("Kaushal Bodh", "English"),
            ("Kaushal Bodh (Hindi)", "Hindi"),
        ],
    },
    8: {
        "Mathematics": [
            ("Ganita Prakash Part I", "English"),
            ("Ganita Prakash Part I (Hindi)", "Hindi"),
            ("Ganita Prakash Part II", "English"),
            ("Ganita Prakash Part II (Hindi)", "Hindi"),
        ],
        "Science": [
            ("Curiosity", "English"),
            ("Jigyasa", "Hindi"),
        ],
        "English": [
            ("Poorvi", "English"),
        ],
        "Hindi": [
            ("Malhar", "Hindi"),
        ],
        "Social Science": [
            ("Exploring Society India and Beyond Part I", "English"),
            ("Samaj ka Adhyayan Bharat aur Uske Aage Part I", "Hindi"),
            ("Exploring Society India and Beyond Part II", "English"),
        ],
        "Sanskrit": [
            ("Deepakam", "Sanskrit"),
        ],
        "Arts": [
            ("Kriti III", "English"),
            ("Kriti III (Hindi)", "Hindi"),
        ],
        "Physical Education and Well Being": [
            ("Khel Yatra", "English"),
            ("Khel Yatra (Hindi)", "Hindi"),
        ],
        "Vocational Education": [
            ("Kaushal Bodh", "English"),
            ("Kaushal Bodh (Hindi)", "Hindi"),
        ],
    },
    9: {
        "Mathematics": [
            ("Ganita Manjari Part I", "English"),
            ("Ganita Manjari Part I (Hindi)", "Hindi"),
            ("Ganita Manjari Part II", "English"),
        ],
        "Science": [
            ("Exploration", "English"),
            ("Anveshan", "Hindi"),
        ],
        "English": [
            ("Kaveri", "English"),
        ],
        "Hindi": [
            ("Ganga", "Hindi"),
        ],
        "Social Science": [
            ("Understanding Society India and Beyond Part I", "English"),
            ("Understanding Society India and Beyond Part II", "English"),
        ],
        "Sanskrit": [
            ("Sharada", "Sanskrit"),
            ("Rishikulya", "Sanskrit"),
        ],
        "Arts": [
            ("Madhurima", "English"),
        ],
        "Physical Education and Well Being": [
            ("Khel Praveen", "English"),
        ],
        "Skill Education": [
            ("Kaushal Vikas", "English"),
        ],
    },
    10: {
        "Mathematics": [
            ("Mathematics", "English"),
            ("Ganit", "Hindi"),
        ],
        "Science": [
            ("Science", "English"),
            ("Vigyan", "Hindi"),
        ],
        "English": [
            ("First Flight", "English"),
            ("Footprints without Feet", "English"),
            ("Words and Expressions 2", "English"),
        ],
        "Hindi": [
            ("Kshitij Part 2", "Hindi"),
            ("Sparsh Part 2", "Hindi"),
            ("Sanchayan Part 2", "Hindi"),
            ("Kritika Part 2", "Hindi"),
        ],
        "Social Science": [
            ("Contemporary India II", "English"),
            ("Understanding Economic Development", "English"),
            ("India and the Contemporary World II", "English"),
            ("Democratic Politics II", "English"),
            ("Samkalin Bharat II", "Hindi"),
            ("Arthik Vikas ki Samajh", "Hindi"),
            ("Bharat aur Samkalin Vishva II", "Hindi"),
            ("Loktantrik Rajniti II", "Hindi"),
        ],
        "Sanskrit": [
            ("Shemushi Part 2", "Sanskrit"),
            ("Vyakaranavithi", "Sanskrit"),
            ("Abhyaswaan Bhav II", "Sanskrit"),
        ],
        "Health and Physical Education": [
            ("Health and Physical Education", "English"),
        ],
    },
    11: {
        "Physics": [
            ("Physics Part I", "English"),
            ("Bhautiki Part I", "Hindi"),
            ("Physics Part II", "English"),
            ("Bhautiki Part II", "Hindi"),
        ],
        "Chemistry": [
            ("Chemistry Part I", "English"),
            ("Rasayan Vigyan Part I", "Hindi"),
            ("Chemistry Part II", "English"),
            ("Rasayan Vigyan Part II", "Hindi"),
        ],
        "Mathematics": [
            ("Mathematics", "English"),
            ("Ganit", "Hindi"),
        ],
        "Biology": [
            ("Biology", "English"),
            ("Jeev Vigyan", "Hindi"),
        ],
        "English": [
            ("Woven Words", "English"),
            ("Hornbill", "English"),
            ("Snapshots", "English"),
        ],
        "Hindi": [
            ("Antra Part 1", "Hindi"),
            ("Aroh Part 1", "Hindi"),
            ("Vitan Part 1", "Hindi"),
            ("Antral Part 1", "Hindi"),
            ("Abhivyakti aur Madhyam", "Hindi"),
        ],
        "Accountancy": [
            ("Financial Accounting Part I", "English"),
            ("Lekhashastra Part I", "Hindi"),
            ("Accountancy Part II", "English"),
            ("Lekhashastra Part II", "Hindi"),
        ],
        "Business Studies": [
            ("Business Studies", "English"),
            ("Vyavsay Adhyayan", "Hindi"),
        ],
        "Economics": [
            ("Indian Economic Development", "English"),
            ("Statistics for Economics", "English"),
            ("Sankhyiki", "Hindi"),
            ("Bharatiya Arthvyavastha ka Vikas", "Hindi"),
        ],
        "Computer Science": [
            ("Computer Science", "English"),
        ],
        "Informatics Practices": [
            ("Informatics Practices", "English"),
        ],
        "History": [
            ("Themes in World History", "English"),
            ("Vishva Itihas ke Kuch Vishay", "Hindi"),
        ],
        "Geography": [
            ("Fundamentals of Physical Geography", "English"),
            ("India Physical Environment", "English"),
            ("Bhautik Bhugol ke Mool Siddhant", "Hindi"),
            ("Bharat Bhautik Paryavaran", "Hindi"),
            ("Practical Work in Geography Part I", "English"),
            ("Bhugol mein Prayogatmak Karya Part I", "Hindi"),
        ],
        "Political Science": [
            ("Political Theory", "English"),
            ("Indian Constitution at Work", "English"),
            ("Rajniti Siddhant", "Hindi"),
            ("Bharat ka Samvidhan Siddhant aur Vyavhar", "Hindi"),
        ],
        "Psychology": [
            ("Introduction to Psychology", "English"),
            ("Manovigyan", "Hindi"),
        ],
        "Sociology": [
            ("Introducing Sociology", "English"),
            ("Understanding Society", "English"),
            ("Samajshastra Parichay", "Hindi"),
            ("Samaj ka Bodh", "Hindi"),
        ],
        "Home Science": [
            ("Human Ecology and Family Sciences Part I", "English"),
            ("Manav Paristhitiki evam Parivar Vigyan Part I", "Hindi"),
            ("Human Ecology and Family Sciences Part II", "English"),
            ("Manav Paristhitiki evam Parivar Vigyan Part II", "Hindi"),
        ],
        "Biotechnology": [
            ("Biotechnology", "English"),
        ],
        "Sanskrit": [
            ("Bhaswati Part 1", "Sanskrit"),
            ("Shashwati Part 1", "Sanskrit"),
            ("Sanskrit Sahitya Parichay", "Sanskrit"),
        ],
        "Health and Physical Education": [
            ("Health and Physical Education", "English"),
        ],
        "Fine Art": [
            ("An Introduction to Indian Art Part I", "English"),
            ("Bharatiya Kala ka Parichay Part I", "Hindi"),
        ],
        "Music": [
            ("Tabla evam Pakhawaj", "Hindi"),
            ("Hindustani Sangeet Gayan evam Vadan", "Hindi"),
        ],
        "Creative Writing and Translation": [
            ("Srijan Part 1", "Hindi"),
        ],
        "Knowledge Traditions and Practices of India": [
            ("Knowledge Traditions and Practices of India", "English"),
        ],
    },
    12: {
        "Physics": [
            ("Physics Part I", "English"),
            ("Bhautiki Part I", "Hindi"),
            ("Physics Part II", "English"),
            ("Bhautiki Part II", "Hindi"),
        ],
        "Chemistry": [
            ("Chemistry Part I", "English"),
            ("Rasayan Vigyan Part I", "Hindi"),
            ("Chemistry Part II", "English"),
            ("Rasayan Vigyan Part II", "Hindi"),
        ],
        "Mathematics": [
            ("Mathematics Part I", "English"),
            ("Ganit Part I", "Hindi"),
            ("Mathematics Part II", "English"),
            ("Ganit Part II", "Hindi"),
        ],
        "Biology": [
            ("Biology", "English"),
            ("Jeev Vigyan", "Hindi"),
        ],
        "English": [
            ("Kaleidoscope", "English"),
            ("Flamingo", "English"),
            ("Vistas", "English"),
        ],
        "Hindi": [
            ("Antra Part 2", "Hindi"),
            ("Aroh Part 2", "Hindi"),
            ("Vitan Part 2", "Hindi"),
            ("Antral Part 2", "Hindi"),
        ],
        "Accountancy": [
            ("Computerised Accounting System", "English"),
            ("Accountancy Part I", "English"),
            ("Lekhashastra Part I", "Hindi"),
            ("Accountancy Part II", "English"),
            ("Lekhashastra Part II", "Hindi"),
        ],
        "Business Studies": [
            ("Business Studies Part I", "English"),
            ("Vyavsay Adhyayan Part I", "Hindi"),
            ("Business Studies Part II", "English"),
            ("Vyavsay Adhyayan Part II", "Hindi"),
        ],
        "Economics": [
            ("Introductory Microeconomics", "English"),
            ("Introductory Macroeconomics", "English"),
            ("Vyashti Arthashastra", "Hindi"),
            ("Samashti Arthashastra Ek Parichay", "Hindi"),
        ],
        "Computer Science": [
            ("Computer Science", "English"),
        ],
        "Informatics Practices": [
            ("Informatics Practices", "English"),
        ],
        "History": [
            ("Themes in Indian History Part I", "English"),
            ("Bharatiya Itihas ke Kuch Vishay Part I", "Hindi"),
            ("Themes in Indian History Part II", "English"),
            ("Bharatiya Itihas ke Kuch Vishay Part II", "Hindi"),
            ("Themes in Indian History Part III", "English"),
            ("Bharatiya Itihas ke Kuch Vishay Part III", "Hindi"),
        ],
        "Geography": [
            ("Fundamentals of Human Geography", "English"),
            ("India People and Economy", "English"),
            ("Manav Bhugol ke Mool Siddhant", "Hindi"),
            ("Bharat Log aur Arthvyavastha", "Hindi"),
            ("Practical Work in Geography Part II", "English"),
            ("Bhugol mein Prayogatmak Karya Part II", "Hindi"),
        ],
        "Political Science": [
            ("Contemporary World Politics", "English"),
            ("Politics in India since Independence", "English"),
            ("Samkalin Vishva Rajniti", "Hindi"),
            ("Swatantra Bharat mein Rajniti", "Hindi"),
        ],
        "Psychology": [
            ("Psychology", "English"),
            ("Manovigyan", "Hindi"),
        ],
        "Sociology": [
            ("Indian Society", "English"),
            ("Social Change and Development in India", "English"),
            ("Bharatiya Samaj", "Hindi"),
            ("Bharat mein Samajik Parivartan aur Vikas", "Hindi"),
        ],
        "Home Science": [
            ("Human Ecology and Family Sciences Part I", "English"),
            ("Manav Paristhitiki evam Parivar Vigyan Part I", "English"),
            ("Human Ecology and Family Sciences Part II", "English"),
            ("Manav Paristhitiki evam Parivar Vigyan Part II", "English"),
        ],
        "Biotechnology": [
            ("Biotechnology", "English"),
        ],
        "Sanskrit": [
            ("Bhaswati Part 2", "Sanskrit"),
            ("Shashwati Part 2", "Sanskrit"),
        ],
        "Fine Art": [
            ("An Introduction to Indian Art Part II", "English"),
            ("Bharatiya Kala ka Itihas Part II", "Hindi"),
        ],
        "Music": [
            ("Tabla evam Pakhawaj", "Hindi"),
            ("Hindustani Sangeet Gayan evam Vadan", "Hindi"),
        ],
        "Creative Writing and Translation": [
            ("Srijan Part 2", "Hindi"),
        ],
    },
}

BOOKS_BY_CLASS[6]["Hindi"] = [
    {"title": "Deepakam", "image": ""}
]

BOOKS_BY_CLASS[6]["English"] = [
    {"title": "Poorvi", "image": ""}
]

BOOKS_BY_CLASS[6]["Mathematics"] = [
    {"title": "Ganita Prakash", "image": ""}
]

BOOKS_BY_CLASS[6]["Social Science"] = [
    {"title": "Exploring Society: India and Beyond", "image": ""}
]

BOOKS_BY_CLASS[6]["Sanskrit"] = [
    {"title": "Deepakam", "image": ""}
]

BOOKS_BY_CLASS[6]["Science"] = [
    {"title": "Curiosity", "image": ""}
]

BOOKS_BY_CLASS[6]["Arts"] = [
    {"title": "Kriti-I", "image": ""}
]

BOOKS_BY_CLASS[6]["Physical Education and Well Being"] = [
    {"title": "Khel Yatra", "image": ""}
]

BOOKS_BY_CLASS[6]["Vocational Education"] = [
    {"title": "Kaushal Bodh", "image": ""}
]

BOOKS_BY_CLASS[7]["Hindi"] = [
    {"title": "Malhar", "image": ""}
]

BOOKS_BY_CLASS[7]["English"] = [
    {"title": "Poorvi", "image": ""}
]

BOOKS_BY_CLASS[7]["Mathematics"] = [
    {"title": "Ganita Prakash", "image": ""}
]

BOOKS_BY_CLASS[7]["Social Science"] = [
    {"title": "Exploring Society: India and Beyond Part I", "image": ""},
    {"title": "Exploring Society: India and Beyond Part II", "image": ""}
]

BOOKS_BY_CLASS[7]["Sanskrit"] = [
    {"title": "Deepakam", "image": ""}
]

BOOKS_BY_CLASS[7]["Science"] = [
    {"title": "Curiosity", "image": ""}
]

BOOKS_BY_CLASS[7]["Arts"] = [
    {"title": "Kriti-I", "image": ""}
]

BOOKS_BY_CLASS[7]["Physical Education and Well Being"] = [
    {"title": "Khel Yatra", "image": ""}
]

BOOKS_BY_CLASS[7]["Vocational Education"] = [
    {"title": "Kaushal Bodh", "image": ""}
]

BOOKS_BY_CLASS[8]["Hindi"] = [
    {"title": "Malhar", "image": ""}
]

BOOKS_BY_CLASS[8]["English"] = [
    {"title": "Poorvi", "image": ""}
]

BOOKS_BY_CLASS[8]["Mathematics"] = [
    {"title": "Ganita Prakash Part I", "image": ""}
]

BOOKS_BY_CLASS[8]["Social Science"] = [
    {"title": "Exploring Society: India and Beyond", "image": ""}
]

BOOKS_BY_CLASS[8]["Sanskrit"] = [
    {"title": "Deepakam", "image": ""}
]

BOOKS_BY_CLASS[8]["Science"] = [
    {"title": "Curiosity", "image": ""}
]

BOOKS_BY_CLASS[8]["Arts"] = [
    {"title": "Kriti", "image": ""}
]

BOOKS_BY_CLASS[8]["Physical Education and Well Being"] = [
    {"title": "Khel Yatra", "image": ""}
]

BOOKS_BY_CLASS[8]["Vocational Education"] = [
    {"title": "Kaushal Bodh", "image": ""}
]


def apply_primary_catalog():
    """The catalog above is the list of subjects and books the app shows.
    Applied after the older hand-written entries so it always wins."""
    for class_num, subjects in PRIMARY_CATALOG.items():
        CBSE_DATA[class_num] = list(subjects)
        BOOKS_BY_CLASS[class_num] = {
            subject: [
                {"title": title, "image": "", "language": language}
                for title, language in books
            ]
            for subject, books in subjects.items()
        }


apply_primary_catalog()


def discover_asset_books():
    """Merge books downloaded into Assets/Books PDF with the built-in catalog.

    Kept for anyone still using the older Assets/Books PDF/Class N/Book Covers
    + PDF layout. It is a no-op if that folder doesn't exist -- the real
    library layout used by this project (Assets/Books/Class N/<Book Folder>/) is
    handled by discover_library_books() below.
    """
    for class_num, subjects in CBSE_DATA.items():
        cover_dir = asset_path("Assets", "Books PDF", f"Class {class_num}", "Book Covers")
        pdf_dir = asset_path("Assets", "Books PDF", f"Class {class_num}", "PDF")
        if not os.path.isdir(cover_dir):
            continue

        for filename in sorted(os.listdir(cover_dir)):
            if not filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                continue
            stem = os.path.splitext(filename)[0]
            if " - " not in stem:
                continue
            raw_subject, raw_title = stem.split(" - ", 1)
            subject = raw_subject.strip()
            if class_num in (1, 2) and subject.lower() == "mathematics":
                subject = "Maths"
            if subject.lower().startswith("class "):
                continue
            if subject not in subjects:
                subjects.append(subject)
                BOOKS_BY_CLASS.setdefault(class_num, {})[subject] = []
            title = raw_title.strip().replace("-", " ")
            image_path = os.path.join(cover_dir, filename)
            pdf_path = ""
            if os.path.isdir(pdf_dir):
                matching_pdfs = [
                    os.path.join(pdf_dir, pdf_name)
                    for pdf_name in os.listdir(pdf_dir)
                    if pdf_name.lower().startswith(stem.lower())
                    and pdf_name.lower().endswith(".pdf")
                ]
                pdf_path = sorted(matching_pdfs)[0] if matching_pdfs else ""
            BOOKS_BY_CLASS.setdefault(class_num, {}).setdefault(subject, [])
            BOOKS_BY_CLASS[class_num][subject] = [
                book for book in BOOKS_BY_CLASS[class_num][subject]
                if book.get("title", "").lower() != title.lower()
            ]
            BOOKS_BY_CLASS[class_num][subject].append({
                "title": title,
                "image": image_path,
                "pdf": pdf_path,
            })


LANGUAGE_WORDS = {"english", "hindi", "sanskrit", "urdu"}


def _guess_subject_name(word):
    if word.lower() in ("maths", "mathematics", "math"):
        return "Maths"
    return word


def _label_chapter_files(pdf_files, book_path):
    """Turn a folder of standalone, unbookmarked chapter PDFs into a readable,
    ordered (title, path) list -- front-matter/preface files (named like
    '...ps.pdf') first, then 'Chapter 1', 'Chapter 2', ... in filename order.
    """
    named = []
    for filename in pdf_files:
        match = re.match(r"^(\d+)\s*-\s*(.+)\.pdf$", os.path.basename(filename), re.IGNORECASE)
        if match:
            named.append((int(match.group(1)), match.group(2).strip(), filename))
    if named and len(named) == len(pdf_files):
        # "03 - The Chapter Name.pdf" files made by tools/build_library.py
        return [
            ("Front Matter" if number == 0 else f"{number}. {name}",
             os.path.join(book_path, filename))
            for number, name, filename in sorted(named)
        ]
    front_matter = sorted(f for f in pdf_files if re.search(r"ps\.pdf$", f, re.IGNORECASE))
    numbered = sorted(f for f in pdf_files if f not in front_matter)
    chapters = [("Front Matter", os.path.join(book_path, f)) for f in front_matter]
    chapters += [
        (f"Chapter {i}", os.path.join(book_path, f))
        for i, f in enumerate(numbered, start=1)
    ]
    return chapters


def _book_details(book_path, chapter_files, class_num, subject):
    """Numbers shown on a book's card and on each chapter card.

    Uses book.json (written by tools/build_library.py, includes page counts)
    and falls back to file sizes when it is missing.
    """
    info = {}
    total_pages = 0
    total_mb = 0.0
    manifest_chapters = {}
    try:
        with open(os.path.join(book_path, "book.json"), encoding="utf-8") as handle:
            for chapter in json.load(handle).get("chapters", []):
                manifest_chapters[chapter.get("file", "")] = chapter
    except (OSError, ValueError):
        pass
    for chapter_title, path in chapter_files:
        entry = manifest_chapters.get(os.path.basename(path), {})
        pages = int(entry.get("pages", 0) or 0)
        try:
            size_mb = float(entry.get("size_mb")) if "size_mb" in entry else os.path.getsize(path) / 1048576
        except (OSError, TypeError, ValueError):
            size_mb = 0.0
        total_pages += pages
        total_mb += size_mb
        parts = []
        if pages:
            parts.append(f"{pages} page{'s' if pages != 1 else ''}")
        if size_mb:
            parts.append(f"{size_mb:.1f} MB")
        info[chapter_title] = " · ".join(parts)
    count = len([t for t, _ in chapter_files if t != "Front Matter"])
    summary = [f"{count} chapter{'s' if count != 1 else ''}"]
    if total_pages:
        summary.append(f"{total_pages} pages")
    summary.append(f"{total_mb:.0f} MB")
    return {
        "chapter_details": info,
        "details": " · ".join(summary),
        "meta": f"Class {class_num} · {subject}",
        "_total_pages": total_pages,
        "_total_mb": total_mb,
    }


def _merge_split_book(existing, new_entry):
    """A big book can be split over two download parts ("Class 7.2" and
    "Class 7.3" both holding "Physical Education and Well Being - Khel Yatra").
    Join the chapters of both halves into one book card instead of letting
    the second half replace the first."""
    files = {}
    for chapter_title, path in existing.get("chapter_files", []) + new_entry.get("chapter_files", []):
        files.setdefault(os.path.basename(path), (chapter_title, path))
    merged = [files[name] for name in sorted(files)]
    details = dict(existing.get("chapter_details", {}))
    details.update(new_entry.get("chapter_details", {}))
    total_pages = existing.get("_total_pages", 0) + new_entry.get("_total_pages", 0)
    total_mb = existing.get("_total_mb", 0.0) + new_entry.get("_total_mb", 0.0)
    count = len([t for t, _ in merged if t != "Front Matter"])
    summary = [f"{count} chapter{'s' if count != 1 else ''}"]
    if total_pages:
        summary.append(f"{total_pages} pages")
    summary.append(f"{total_mb:.0f} MB")
    result = dict(existing)
    for key in ("image", "language"):
        if not result.get(key) and new_entry.get(key):
            result[key] = new_entry[key]
    result.update({
        "chapter_files": merged,
        "pdf": merged[0][1],
        "chapter_details": details,
        "details": " · ".join(summary),
        "_total_pages": total_pages,
        "_total_mb": total_mb,
    })
    return result


HIDDEN_BOOK_LANGUAGES = ("urdu",)
HIDDEN_BOOK_TITLES = {"riyazimela", "hamarihairatangezduniya", "shahnai", "sitar", "sitaar"}


def _title_key(title):
    """'Joyful-Mathematics (English)' and 'joyful mathematics english' match."""
    return re.sub(r"[^0-9a-z\u0900-\u097f]+", "", (title or "").lower())


def _is_hidden_book(subject, title):
    """Only English and Hindi books are shown; Urdu-medium folders are skipped."""
    words = f"{subject} {title}".lower()
    return (any(lang in words for lang in HIDDEN_BOOK_LANGUAGES)
            or _title_key(title) in HIDDEN_BOOK_TITLES)


def _catalog_subject(class_num, subject):
    """Use the subject name the catalog already has for this class, so a
    'Mathematics - ...' folder lands under 'Maths' in Class 1 and under
    'Mathematics' in Class 3 instead of creating a second maths subject."""
    maths = ("maths", "mathematics", "math")
    for existing in CBSE_DATA.get(class_num, []):
        if existing.lower() == subject.lower():
            return existing
        if subject.lower() in maths and existing.lower() in maths:
            return existing
    return subject


def _find_class_folders(books_root):
    """Every 'Class N' folder under Assets/Books, as (N, path).

    Class folders are normally pasted straight into Assets/Books (several
    parts of one class may be named "Class 3.1", "Class 3.2", ...), but a whole
    extracted download folder (e.g. Assets/Books/StudySphere_Books_1_of_8/
    Class 3/...) works too: up to three folder levels are searched, and the
    same class spread over several download folders is merged.
    """
    found = []

    def walk(folder, depth):
        try:
            names = sorted(os.listdir(folder))
        except OSError:
            return
        for name in names:
            path = os.path.join(folder, name)
            if not os.path.isdir(path):
                continue
            # "Class 3", and also "Class 3.1", "Class 3.2", "Class 3 (2)",
            # "Class 3 - 2", "Class 3 part 2" -> all are Class 3 and are merged.
            match = re.match(
                r"^class\s*(\d+)(?:\s*(?:[._-]|part)\s*\d+|\s*\(\d+\))?$",
                name.strip(), re.IGNORECASE)
            if match:
                found.append((int(match.group(1)), path))
            elif depth < 3 and name.lower() not in ("fonts", "__macosx"):
                walk(path, depth + 1)

    walk(books_root, 1)
    return sorted(found)


def discover_library_books():
    """Scan the project's Assets/Books/Class N/<Book Folder>/ layout.

    Each book folder is expected to contain a cover image (any filename with
    "cover" in it) plus either:
      - a single merged PDF next to a "*JPG Pages" folder of pre-rendered
        page images (the format used for Class 1 English / Mridang), or
      - several standalone chapter PDFs with no merged file or bookmarks
        (the format currently used for the Maths books), exposed as
        `chapter_files` so ChapterScreen can list them directly.
    """
    books_root = asset_path("Assets", "Books")
    if not os.path.isdir(books_root):
        return

    # The first time a (class, subject) pair is touched by a real folder on
    # disk, wipe out whatever placeholder entry the hand-written catalog put
    # there -- otherwise a broken placeholder card (pointing at an image that
    # was never shipped) keeps showing up next to the real book.
    cleared_subjects = set()

    for class_num, class_path in _find_class_folders(books_root):

        for book_dir in sorted(os.listdir(class_path)):
            book_path = os.path.join(class_path, book_dir)
            if not os.path.isdir(book_path):
                continue

            prefix = f"class {class_num} "
            remainder = book_dir[len(prefix):] if book_dir.lower().startswith(prefix) else book_dir
            if " - " in remainder:
                # "Science - Curiosity": subject and book title are explicit.
                raw_subject, raw_title = remainder.split(" - ", 1)
                subject = _guess_subject_name(raw_subject.strip())
                title = raw_title.strip() or subject
            else:
                words = remainder.split()
                if not words:
                    continue
                subject = _guess_subject_name(words[0])
                title_words = words[1:]
                language = ""
                if title_words and title_words[-1].lower() in LANGUAGE_WORDS:
                    language = title_words[-1]
                    title_words = title_words[:-1]
                title = " ".join(title_words) or subject
                if language:
                    title = f"{title} ({language})"

            if _is_hidden_book(subject, title):
                continue
            subject = _catalog_subject(class_num, subject)

            try:
                entries = os.listdir(book_path)
            except OSError:
                continue

            cover_name = next(
                (f for f in entries if "cover" in f.lower()
                 and f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))),
                None
            )
            image_path = os.path.join(book_path, cover_name) if cover_name else ""

            page_dir_name = next(
                (f for f in entries if os.path.isdir(os.path.join(book_path, f))
                 and "jpg pages" in f.lower()),
                None
            )
            pdf_files = [f for f in entries if f.lower().endswith(".pdf")]
            # Also accept one folder per chapter: "03 - Name/03 - Name.pdf".
            for entry_name in sorted(entries):
                sub_path = os.path.join(book_path, entry_name)
                if os.path.isdir(sub_path) and "jpg pages" not in entry_name.lower():
                    try:
                        pdf_files += [
                            os.path.join(entry_name, f) for f in sorted(os.listdir(sub_path))
                            if f.lower().endswith(".pdf")
                        ]
                    except OSError:
                        continue

            book_entry = {"title": title, "image": image_path}
            try:
                with open(os.path.join(book_path, "book.json"), encoding="utf-8") as handle:
                    manifest_language = json.load(handle).get("language")
                if manifest_language:
                    book_entry["language"] = manifest_language
            except (OSError, ValueError):
                pass

            if page_dir_name:
                page_dir_path = os.path.join(book_path, page_dir_name)
                pages = _discover_page_images(directory=page_dir_path)
                merged_pdf = max(
                    pdf_files,
                    key=lambda f: os.path.getsize(os.path.join(book_path, f)),
                    default=None,
                )
                book_entry["pages"] = pages
                book_entry["pdf"] = os.path.join(book_path, merged_pdf) if merged_pdf else ""
            elif pdf_files:
                chapter_files = _label_chapter_files(pdf_files, book_path)
                if not chapter_files:
                    continue
                book_entry["chapter_files"] = chapter_files
                book_entry["pdf"] = chapter_files[0][1]
                book_entry.update(_book_details(book_path, chapter_files, class_num, subject))
            else:
                continue

            subjects = CBSE_DATA.setdefault(class_num, [])
            if subject not in subjects:
                subjects.append(subject)
            subject_books = BOOKS_BY_CLASS.setdefault(class_num, {}).setdefault(subject, [])
            key = (class_num, subject)
            if class_num not in PRIMARY_CATALOG and key not in cleared_subjects:
                # Classes 6+: the hand-written entries are generic placeholders.
                subject_books.clear()
                cleared_subjects.add(key)
            # Replace the catalog card with the same title in place (keeps the
            # catalog order); books the catalog doesn't list are added at the end.
            for index, existing in enumerate(subject_books):
                if _title_key(existing.get("title")) == _title_key(title):
                    if existing.get("chapter_files") and book_entry.get("chapter_files"):
                        subject_books[index] = _merge_split_book(existing, book_entry)
                        break
                    if existing.get("language"):
                        book_entry.setdefault("language", existing["language"])
                    subject_books[index] = book_entry
                    break
            else:
                subject_books.append(book_entry)


def discover_solution_books():
    """Attach chapter-wise solution PDFs from Assets/CBSE Solutions.

    Same layout as Assets/Books: "Class 6.1/Mathematics - Ganita Prakash/
    01 - Patterns in Mathematics.pdf". The book folder name must match the
    book's folder in Assets/Books; the PDFs are shown when the
    "TextBook Solutions" card is opened.
    """
    solutions_root = asset_path("Assets", "CBSE Solutions")
    if not os.path.isdir(solutions_root):
        return
    for class_num, class_path in _find_class_folders(solutions_root):
        try:
            book_dirs = sorted(os.listdir(class_path))
        except OSError:
            continue
        for book_dir in book_dirs:
            book_path = os.path.join(class_path, book_dir)
            if not os.path.isdir(book_path) or " - " not in book_dir:
                continue
            raw_subject, raw_title = book_dir.split(" - ", 1)
            subject = _catalog_subject(class_num, _guess_subject_name(raw_subject.strip()))
            title = raw_title.strip()
            try:
                pdf_files = [f for f in os.listdir(book_path) if f.lower().endswith(".pdf")]
            except OSError:
                continue
            solution_files = _label_chapter_files(pdf_files, book_path)
            if not solution_files:
                continue
            for book in BOOKS_BY_CLASS.get(class_num, {}).get(subject, []):
                if _title_key(book.get("title")) == _title_key(title):
                    merged = {os.path.basename(path): (name, path)
                              for name, path in book.get("solution_files", [])}
                    for name, path in solution_files:
                        merged.setdefault(os.path.basename(path), (name, path))
                    book["solution_files"] = [merged[key] for key in sorted(merged)]
                    break


def solution_view(book):
    """The book card used under "TextBook Solutions": same cover, but its
    chapter list is the solution PDFs."""
    files = book.get("solution_files", [])
    count = len(files)
    return dict(
        book,
        title=f"{book.get('title', 'Book')} – Solutions",
        chapter_files=files,
        pdf=files[0][1] if files else "",
        pages=[],
        chapter_details={},
        details=f"{count} chapter solution{'s' if count != 1 else ''}",
    )


# ---------------------------------------------------------------------------
# Web resources (TextBook Solutions online, Previous 10 Years Question Papers).
# The sites are opened INSIDE the app in an in-app browser tab (Android Chrome
# Custom Tab), which shows the real website and its address. Nothing is
# downloaded or copied into the app. Links live in Assets/web_resources.json.
# ---------------------------------------------------------------------------
WEB_RESOURCES_FILE = os.path.join(APP_FOLDER, "Assets", "web_resources.json")
PREVIOUS_PAPERS_CARD = "Previous 10 Years Papers"
_ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII",
          8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII"}

_DEFAULT_WEB_RESOURCES = {
    "textbook_solutions": {
        "note": "Solutions open on the official website inside the app.",
        "links": [
            {"title": "NCERT Exemplar Problems & Answers",
             "description": "Official NCERT practice books with answers",
             "url": "https://ncert.nic.in/exemplar-problems.php",
             "classes": [6, 7, 8, 9, 10, 11, 12]},
            {"title": "DIKSHA – Textbook explanations",
             "description": "Govt. of India: solved examples & videos",
             "url": "https://diksha.gov.in/explore"},
        ],
    },
    "previous_papers": {
        "boards": ["CBSE"],
        "classes": [10, 12],
        "note": "CBSE holds board exams only for Class 10 and Class 12.",
        "links": [
            {"title": "Board Question Papers – last 10 years",
             "description": "Official CBSE archive, year-wise",
             "url": "https://www.cbse.gov.in/cbsenew/question-paper.html"},
            {"title": "Sample Paper & Marking Scheme 2026-27",
             "description": "Official papers with answers",
             "url": "https://cbseacademic.nic.in/SQP_CLASS{class_roman}_2026-27.html"},
        ],
    },
}


def load_web_resources():
    try:
        with open(WEB_RESOURCES_FILE, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        if isinstance(data, dict):
            return data
    except (OSError, ValueError) as error:
        Logger.warning(f"StudySphere: using built-in web links ({error})")
    return _DEFAULT_WEB_RESOURCES


def _class_number(class_num):
    try:
        return int(float(class_num))
    except (TypeError, ValueError):
        return None


def web_section(key):
    section = load_web_resources().get(key)
    return section if isinstance(section, dict) else _DEFAULT_WEB_RESOURCES.get(key, {})


def web_links_for(key, class_num, subject=""):
    """Links of one section for this class, placeholders filled in.
    Only https:// links are returned."""
    number = _class_number(class_num)
    links = []
    for link in web_section(key).get("links", []):
        if not isinstance(link, dict):
            continue
        classes = link.get("classes")
        if classes and number not in classes:
            continue
        url = str(link.get("url", "")).strip()
        try:
            url = url.format(class_num=number or "",
                             class_roman=_ROMAN.get(number, ""),
                             subject=subject or "")
        except (KeyError, IndexError, ValueError):
            pass
        if not url.lower().startswith("https://"):
            continue
        links.append(dict(link, url=url))
    return links


def previous_papers_available(board, class_num):
    section = web_section("previous_papers")
    boards = section.get("boards")
    if boards and display_board_name(board or "") not in boards:
        return False
    classes = section.get("classes")
    return not classes or _class_number(class_num) in classes


# ---------------------------------------------------------------------------
# In-app web view. On Android the website is drawn INSIDE StudySphere's own
# window (android.webkit.WebView) with a "Back to StudySphere" bar on top - no
# browser app or browser tab is opened. Question-paper PDFs/ZIPs tapped on the
# website are downloaded and opened in StudySphere's own PDF reader.
# ---------------------------------------------------------------------------
from kivy.clock import mainthread

_WEBVIEW = {}                       # live Android views + listeners (kept alive)
_WEB_FILE_HANDLER = [None]          # set by WebLinksScreen: handler(url, mimetype)
MAX_WEB_DOWNLOAD_BYTES = 150 * 1024 * 1024


def set_web_file_handler(handler):
    _WEB_FILE_HANDLER[0] = handler


def web_view_is_open():
    return bool(_WEBVIEW.get("root"))


def _android_web_classes():
    """Java listener classes, created once (only importable on Android)."""
    if "classes" in _WEBVIEW:
        return _WEBVIEW["classes"]
    from jnius import PythonJavaClass, java_method

    class ClickListener(PythonJavaClass):
        __javainterfaces__ = ["android/view/View$OnClickListener"]
        __javacontext__ = "app"

        def __init__(self, callback):
            super().__init__()
            self.callback = callback

        @java_method("(Landroid/view/View;)V")
        def onClick(self, _view):
            self.callback()

    class KeyListener(PythonJavaClass):
        __javainterfaces__ = ["android/view/View$OnKeyListener"]
        __javacontext__ = "app"

        def __init__(self, callback):
            super().__init__()
            self.callback = callback

        @java_method("(Landroid/view/View;ILandroid/view/KeyEvent;)Z")
        def onKey(self, _view, key_code, event):
            if key_code != 4:                     # KEYCODE_BACK
                return False
            if event.getAction() == 1:            # ACTION_UP
                self.callback()
            return True

    class DownloadListener(PythonJavaClass):
        __javainterfaces__ = ["android/webkit/DownloadListener"]
        __javacontext__ = "app"

        def __init__(self, callback):
            super().__init__()
            self.callback = callback

        @java_method("(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;J)V")
        def onDownloadStart(self, url, _agent, _disposition, mimetype, _length):
            self.callback(url, mimetype)

    _WEBVIEW["classes"] = (ClickListener, KeyListener, DownloadListener)
    return _WEBVIEW["classes"]


def _android_close_web_view():
    from jnius import cast
    root = _WEBVIEW.pop("root", None)
    web = _WEBVIEW.pop("web", None)
    for key in ("click", "keys", "download"):
        _WEBVIEW.pop(key, None)
    if web is not None:
        try:
            web.stopLoading()
            web.destroy()
        except Exception:
            pass
    if root is not None and root.getParent() is not None:
        cast("android.view.ViewGroup", root.getParent()).removeView(root)


def _android_back():
    web = _WEBVIEW.get("web")
    if web is not None and web.canGoBack():
        web.goBack()
    else:
        _android_close_web_view()


@mainthread
def _deliver_web_file(url, mimetype):
    if callable(_WEB_FILE_HANDLER[0]):
        _WEB_FILE_HANDLER[0](url, mimetype or "")


def _android_open_web_view(url, title):
    from jnius import autoclass
    from android.runnable import run_on_ui_thread

    ClickListener, KeyListener, DownloadListener = _android_web_classes()

    def on_download(file_url, mimetype):
        _android_close_web_view()               # back to the app's own screens
        _deliver_web_file(file_url, mimetype)

    @run_on_ui_thread
    def build():
        if web_view_is_open():
            _android_close_web_view()
        activity = autoclass("org.kivy.android.PythonActivity").mActivity
        LinearLayout = autoclass("android.widget.LinearLayout")
        LayoutParams = autoclass("android.widget.LinearLayout$LayoutParams")
        ViewGroupParams = autoclass("android.view.ViewGroup$LayoutParams")
        AndroidColor = autoclass("android.graphics.Color")
        Button = autoclass("android.widget.Button")
        TextView = autoclass("android.widget.TextView")
        WebView = autoclass("android.webkit.WebView")
        WebViewClient = autoclass("android.webkit.WebViewClient")

        root = LinearLayout(activity)
        root.setOrientation(LinearLayout.VERTICAL)
        root.setBackgroundColor(AndroidColor.WHITE)

        bar = LinearLayout(activity)
        bar.setOrientation(LinearLayout.HORIZONTAL)
        bar.setBackgroundColor(AndroidColor.parseColor("#0E7C86"))
        bar.setGravity(16)                       # Gravity.CENTER_VERTICAL
        bar.setPadding(12, 8, 24, 8)

        click = ClickListener(_android_close_web_view)   # Android calls this on the UI thread
        back = Button(activity)
        back.setText("‹  StudySphere")
        back.setAllCaps(False)
        back.setOnClickListener(click)

        caption = TextView(activity)
        caption.setText(f"{title}\n{urllib.parse.urlparse(url).netloc}")
        caption.setTextColor(AndroidColor.WHITE)
        caption.setMaxLines(2)
        caption.setPadding(20, 0, 0, 0)

        bar.addView(back, LayoutParams(-2, -2))
        bar.addView(caption, LayoutParams(0, -2, 1.0))

        web = WebView(activity)
        settings = web.getSettings()
        settings.setJavaScriptEnabled(True)
        settings.setDomStorageEnabled(True)
        settings.setLoadWithOverviewMode(True)
        settings.setUseWideViewPort(True)
        settings.setBuiltInZoomControls(True)
        settings.setDisplayZoomControls(False)
        web.setWebViewClient(WebViewClient())      # keep every page inside the app
        download = DownloadListener(on_download)
        web.setDownloadListener(download)
        keys = KeyListener(_android_back)
        web.setOnKeyListener(keys)
        web.setFocusable(True)
        web.setFocusableInTouchMode(True)

        root.addView(bar, LayoutParams(-1, -2))
        root.addView(web, LayoutParams(-1, 0, 1.0))
        activity.addContentView(root, ViewGroupParams(-1, -1))
        web.requestFocus()
        web.loadUrl(url)
        _WEBVIEW.update(root=root, web=web, click=click, keys=keys, download=download)

    build()


def _desktop_web_view(url, title):
    """Desktop preview: an app-owned window via pywebview (pip install pywebview)."""
    try:
        import webview  # noqa: F401  (only checks that pywebview is installed)
    except ImportError:
        return False
    script = ("import sys, webview; "
              "webview.create_window(sys.argv[2], sys.argv[1], width=420, height=820); "
              "webview.start()")
    import subprocess
    subprocess.Popen([sys.executable, "-c", script, url, f"StudySphere – {title}"])
    return True


def open_in_app_browser(url, title="StudySphere"):
    """Show a website inside StudySphere. Returns False if it cannot be shown."""
    if not str(url).lower().startswith("https://"):
        return False
    from kivy.utils import platform as kivy_platform
    try:
        if kivy_platform == "android":
            _android_open_web_view(url, title)
            return True
        if _desktop_web_view(url, title):
            return True
    except Exception as error:
        Logger.error(f"StudySphere: in-app web view failed ({error})")
        return False
    Logger.warning("StudySphere: pywebview not installed - using the system browser on desktop")
    import webbrowser
    return bool(webbrowser.open(url))


def _on_android_back_key(_window, key, *_args):
    """Kivy-side back key while the web view is showing (safety net)."""
    if key == 27 and web_view_is_open():
        from android.runnable import run_on_ui_thread
        run_on_ui_thread(_android_back)()
        return True
    return False


def download_web_file(url, folder):
    """Download a PDF/ZIP linked from a website into `folder`.
    Returns the list of PDF paths (ZIPs are unpacked). Runs in a thread."""
    parsed = urllib.parse.urlparse(url)
    candidates = [url]
    if parsed.scheme == "http":           # many CBSE links are plain http
        candidates = [urllib.parse.urlunparse(parsed._replace(scheme="https")), url]
    last_error = None
    for candidate in candidates:
        try:
            request = urllib.request.Request(candidate, headers={"User-Agent": "Mozilla/5.0 StudySphere"})
            with urllib.request.urlopen(request, timeout=30) as response:
                data = bytearray()
                while True:
                    block = response.read(1 << 16)
                    if not block:
                        break
                    data.extend(block)
                    if len(data) > MAX_WEB_DOWNLOAD_BYTES:
                        raise ValueError("The file is too large.")
            break
        except (urllib.error.URLError, OSError, ValueError, http.client.HTTPException) as error:
            last_error = error
    else:
        raise last_error or OSError("Download failed")

    os.makedirs(folder, exist_ok=True)
    name = os.path.basename(urllib.parse.unquote(parsed.path)) or "paper"
    name = re.sub(r'[\\/:*?"<>|]+', "_", name)[:80]
    if bytes(data[:5]) == b"%PDF-":
        if not name.lower().endswith(".pdf"):
            name += ".pdf"
        path = os.path.join(folder, name)
        with open(path, "wb") as handle:
            handle.write(data)
        return [path]
    if bytes(data[:2]) == b"PK":
        import zipfile
        target = os.path.join(folder, os.path.splitext(name)[0])
        os.makedirs(target, exist_ok=True)
        pdfs = []
        with zipfile.ZipFile(io.BytesIO(bytes(data))) as archive:
            for member in archive.infolist():
                if member.is_dir() or not member.filename.lower().endswith(".pdf"):
                    continue
                safe = re.sub(r'[\\/:*?"<>|]+', "_", os.path.basename(member.filename))[:120]
                path = os.path.join(target, safe)
                with archive.open(member) as source, open(path, "wb") as handle:
                    shutil.copyfileobj(source, handle)
                pdfs.append(path)
        if not pdfs:
            raise ValueError("The ZIP file has no PDF question papers in it.")
        return sorted(pdfs)
    raise ValueError("This link is not a PDF or ZIP file.")


discover_asset_books()
discover_library_books()
discover_solution_books()


def attach_class_one_mridang_pages():
    """Attach the converted Mridang page sequence to the Class 1 book."""
    pages = _discover_page_images(directory=os.path.join(MRIDANG_CLASS1_DIR, "English JPG Pages"))
    if not pages:
        return

    for book in BOOKS_BY_CLASS.get(1, {}).get("English", []):
        if book.get("chapter_files"):
            continue  # the chapter-wise "English - Mridang" folder is used instead
        if book.get("title", "").lower() == "mridang":
            cover_path = os.path.join(MRIDANG_CLASS1_DIR, "Book Cover.jpg")
            if os.path.isfile(cover_path):
                book["image"] = cover_path
            book["pdf"] = os.path.join(MRIDANG_CLASS1_DIR, MRIDANG_CLASS1_PDF_NAME)
            book["pages"] = pages
            break


attach_class_one_mridang_pages()


def discover_asset_subjects():
    for class_num in CBSE_DATA:
        cover_dir = asset_path("Assets", "Books PDF", f"Class {class_num}", "Book Covers")
        if not os.path.isdir(cover_dir):
            continue
        discovered_subjects = []
        for filename in os.listdir(cover_dir):
            if not filename.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                continue
            stem = os.path.splitext(filename)[0]
            if " - " not in stem:
                continue
            subject = stem.split(" - ", 1)[0].strip()
            if class_num in (1, 2) and subject.lower() == "mathematics":
                subject = "Maths"
            if subject.lower().startswith("class "):
                continue
            if subject not in discovered_subjects:
                discovered_subjects.append(subject)
        CBSE_DATA[class_num] = list(dict.fromkeys(
            CBSE_DATA[class_num] + discovered_subjects
        ))
        for subject in discovered_subjects:
            BOOKS_BY_CLASS.setdefault(class_num, {}).setdefault(subject, [])


discover_asset_subjects()


def remove_empty_subjects():
    for class_num, subjects in CBSE_DATA.items():
        BOOKS_BY_CLASS.setdefault(class_num, {})
        for subject in subjects:
            BOOKS_BY_CLASS[class_num].setdefault(subject, [])


remove_empty_subjects()

LANGUAGE_NAMES = (
    "Assamese", "Bengali", "Bodo", "Dogri", "English", "Gujarati",
    "Hindi", "Kannada", "Kashmiri", "Konkani", "Maithili", "Malayalam",
    "Manipuri", "Marathi", "Nepali", "Odia", "Oriya", "Punjabi",
    "Sanskrit", "Santhali", "Sindhi", "Tamil", "Telugu", "Urdu",
)

LANGUAGE_PRIORITY = (
    "English", "Hindi", "Bengali", "Marathi", "Telugu", "Tamil",
    "Gujarati", "Urdu", "Kannada", "Odia", "Oriya", "Malayalam",
    "Punjabi", "Assamese", "Maithili", "Sanskrit", "Nepali", "Sindhi",
    "Konkani", "Dogri", "Manipuri", "Bodo", "Santhali", "Kashmiri",
)


def book_language(book, subject):
    if book.get("language"):
        return book["language"]
    title = book.get("title", "")
    lowered_title = title.lower()
    for language in LANGUAGE_NAMES:
        if language.lower() in lowered_title:
            return language
    return {
        "English": "English",
        "Hindi": "Hindi",
        "Sanskrit": "Sanskrit",
        "Urdu": "Urdu",
    }.get(subject, "English")


def generate_distinct_colors(count, offset=0):
    colors = []
    for index in range(offset, offset + count):
        hue = (index * 0.61803398875) % 1.0
        saturation = 0.72 + ((index % 3) * 0.06)
        lightness = 0.46 + ((index % 2) * 0.05)
        red, green, blue = colorsys.hls_to_rgb(hue, lightness, saturation)
        colors.append((red, green, blue, 1.0))
    return colors


class VectorBadgeWidget(AnchorLayout):
    def __init__(self, circle_color, icon_type="number", badge_text="", draw_circle=True, **kwargs):
        super().__init__(anchor_x='center', anchor_y='center', **kwargs)
        self.size_hint = (None, None)
        self.size = (54, 54)
        self.circle_color = circle_color
        self.icon_type = icon_type
        self.badge_text = badge_text
        self.draw_circle = draw_circle

        if self.icon_type in ["number", "text"]:

            font_sz = '18sp'

            if len(badge_text) >= 4:

                font_sz = '11sp'

            elif len(badge_text) == 3:

                font_sz = '13sp'


            label = Label(

                text=str(badge_text),

                font_size=font_sz,

                bold=True,

                color=(1, 1, 1, 1),

                halign='center',

                valign='middle'

            )

            self.add_widget(label)


        self.bind(pos=self._redraw, size=self._redraw)


    def _redraw(self, *args):

        self.canvas.before.clear()

        self.canvas.after.clear()


        cx, cy = self.center_x, self.center_y

        r = 27

        if not self.draw_circle:
            self.canvas.before.clear()

        circle_rgba = self.circle_color if self.draw_circle else (0, 0, 0, 0)

        with self.canvas.before:

            Color(*circle_rgba)

            Ellipse(pos=(cx - r, cy - r), size=(54, 54))


        with self.canvas.after:

            Color(1, 1, 1, 0.95)


            if self.icon_type == "CBSE":

                Line(points=[cx, cy + 9, cx - 13, cy + 6, cx - 13, cy - 8, cx, cy - 4, cx, cy + 9], width=2.2)

                Line(points=[cx, cy + 9, cx + 13, cy + 6, cx + 13, cy - 8, cx, cy - 4], width=2.2)

                Line(points=[cx - 9, cy + 2, cx - 3, cy + 1], width=1.2)

                Line(points=[cx - 9, cy - 2, cx - 3, cy - 3], width=1.2)

                Line(points=[cx + 3, cy + 1, cx + 9, cy + 2], width=1.2)

                Line(points=[cx + 3, cy - 3, cx + 9, cy - 2], width=1.2)


            elif self.icon_type == "ICSE":

                Line(points=[cx, cy + 10, cx + 14, cy + 3, cx, cy - 4, cx - 14, cy + 3], close=True, width=2)

                Line(points=[cx - 7, cy - 1, cx - 7, cy - 8, cx + 7, cy - 8, cx + 7, cy - 1], width=2)

                Line(points=[cx + 14, cy + 3, cx + 16, cy - 6], width=2)


            elif self.icon_type == "State Board":

                Line(points=[cx - 14, cy + 2, cx, cy + 12, cx + 14, cy + 2], close=True, width=2)

                Line(points=[cx - 10, cy + 2, cx - 10, cy - 10], width=2)

                Line(points=[cx, cy + 2, cx, cy - 10], width=2)

                Line(points=[cx + 10, cy + 2, cx + 10, cy - 10], width=2)

                Line(points=[cx - 14, cy - 10, cx + 14, cy - 10], width=2)


            elif self.icon_type == "International Baccalaureate":

                Line(ellipse=(cx - 12, cy - 12, 24, 24), width=2)

                Line(ellipse=(cx - 6, cy - 12, 12, 24), width=1.5)

                Line(points=[cx - 12, cy, cx + 12, cy], width=1.5)

            elif self.icon_type == "NIOS":

                Line(points=[cx - 15, cy + 3, cx, cy + 11, cx + 15, cy + 3, cx, cy - 5, cx - 15, cy + 3], width=2.2)

                Line(points=[cx, cy - 5, cx, cy - 11], width=1.8)

                Line(points=[cx - 11, cy - 11, cx, cy - 7, cx + 11, cy - 11, cx + 11, cy - 2, cx, cy + 1, cx - 11, cy - 2, cx - 11, cy - 11], width=1.8)


class OptionCard(ButtonBehavior, BoxLayout):

    def __init__(self, title_text, circle_color, icon_type="number", badge_text="", on_click=None,
                 icon_source="", icon_size=BOARD_ICON_SIZE, card_height=140,
                 card_color=None, draw_circle=True, icon_tint=None, **kwargs):

        super().__init__(**kwargs)

        self.orientation = 'vertical'

        self.padding = [10, 12, 10, 12]

        self.spacing = 5

        self.title_text = title_text
        self.on_click_callback = on_click
        card_color = CARD_BG if card_color is None else card_color

       

        self.size_hint_y = None

        self.height = card_height


        with self.canvas.before:

            Color(*card_color)

            self.bg_rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[14])

        self.bind(pos=self._update_rect, size=self._update_rect)


        top_box = AnchorLayout(anchor_x='center', anchor_y='center', size_hint_y=0.55)

        use_image = bool(icon_source) and os.path.isfile(icon_source)

        if use_image:
            icon_image = Image(
                source=icon_source,
                size_hint=(None, None),
                size=(icon_size, icon_size),
                allow_stretch=True,
                keep_ratio=True,
                fit_mode='contain',
                **({"color": icon_tint} if icon_tint else {})
            )
            if icon_tint:
                # Colourful icon on a soft round tint of the same colour.
                disc_size = icon_size + 26
                holder = AnchorLayout(size_hint=(None, None), size=(disc_size, disc_size))
                with holder.canvas.before:
                    Color(icon_tint[0], icon_tint[1], icon_tint[2], 0.16)
                    disc = Ellipse(pos=holder.pos, size=holder.size)
                holder.bind(
                    pos=lambda w, v, d=disc: setattr(d, 'pos', v),
                    size=lambda w, v, d=disc: setattr(d, 'size', v),
                )
                holder.add_widget(icon_image)
                top_box.add_widget(holder)
            else:
                top_box.add_widget(icon_image)
        else:
            if draw_circle:
                badge = VectorBadgeWidget(
                    circle_color=circle_color,
                    icon_type=icon_type,
                    badge_text=badge_text
                )
                top_box.add_widget(badge)
            else:
                top_box.add_widget(Label(
                    text=badge_text or "",
                    font_size='20sp',
                    bold=True,
                    color=TEXT_PRIMARY,
                    halign='center',
                    valign='middle'
                ))

        self.add_widget(top_box)


        bottom_box = AnchorLayout(anchor_x='center', anchor_y='center', size_hint_y=0.45)

        self.title_label = Label(

            text=self.title_text,

            font_size='14sp',

            bold=True,

            color=TEXT_PRIMARY,

            halign='center',

            valign='middle'

        )

        self.title_label.bind(size=self.title_label.setter('text_size'))

        bottom_box.add_widget(self.title_label)

        self.add_widget(bottom_box)


    def on_release(self):

        play_ui_sound("click")

        if self.on_click_callback:

            self.on_click_callback(self)


    def _update_rect(self, instance, value):

        self.bg_rect.pos = instance.pos

        self.bg_rect.size = instance.size


class TTButton(Button):
    """A plain button used for reader controls."""
    pass


class HistoryButton(TTButton):
    """A compact undo/redo button showing the Lucide undo / redo icon."""

    def __init__(self, direction, **kwargs):
        super().__init__(**kwargs)
        self._direction = direction
        self._icon = Image(
            source=icon_path("undo-2" if direction == 'undo' else "redo-2"),
            color=self.color, allow_stretch=True, keep_ratio=True,
            mipmap=True, size_hint=(None, None),
        )
        self.add_widget(self._icon)
        self.bind(pos=self._sync_history_icon, size=self._sync_history_icon,
                  color=self._sync_history_icon_color)
        self._sync_history_icon()

    def _sync_history_icon(self, *_args):
        side = min(self.height * 0.62, 26)
        self._icon.size = (side, side)
        self._icon.center = self.center

    def _sync_history_icon_color(self, _instance, color):
        self._icon.color = color


class RoundedActionButton(TTButton):
    """A compact rounded action button for the reader toolbar."""

    def __init__(self, **kwargs):
        corner_radius = kwargs.pop('corner_radius', dp(12))
        custom_background = kwargs.pop('custom_background', False)
        custom_fill_color = kwargs.get('background_color', BUTTON_BG)
        kwargs['background_normal'] = ''
        kwargs['background_down'] = ''
        kwargs['border'] = (0, 0, 0, 0)
        if custom_background:
            kwargs['background_color'] = (0, 0, 0, 0)
        super().__init__(**kwargs)
        self.corner_radius = corner_radius
        with self.canvas.before:
            self._button_color = Color(*(
                custom_fill_color if custom_background else self.background_color
            ))
            self._button_bg = RoundedRectangle(
                pos=self.pos, size=self.size, radius=[self.corner_radius]
            )
        self.bind(
            pos=self._sync_button_bg,
            size=self._sync_button_bg,
        )
        if custom_background:
            self._custom_background = True
        else:
            self._custom_background = False
            self.bind(background_color=self._sync_button_color)

    def _sync_button_bg(self, *_args):
        self._button_bg.pos = self.pos
        self._button_bg.size = self.size
        self._button_bg.radius = [min(self.corner_radius, self.height / 2)]

    def _sync_button_color(self, _instance, color):
        self._button_color.rgba = color

    def set_custom_fill_color(self, color):
        if self._custom_background:
            self._button_color.rgba = color


class ColorSquareButton(Button):
    """Square color preview with an RGB label."""

    def __init__(self, **kwargs):
        kwargs.setdefault('text', 'RGB')
        kwargs.setdefault('size_hint', (None, None))
        kwargs.setdefault('size', (64, 64))
        kwargs.setdefault('background_normal', '')
        kwargs.setdefault('background_down', '')
        super().__init__(**kwargs)
        with self.canvas.before:
            self._preview_color = Color(*self.background_color)
            self._preview_rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[8])
        self.bind(
            pos=self._sync_preview,
            size=self._sync_preview,
            background_color=self._sync_preview_color,
        )
        self._sync_preview_color(self, self.background_color)

    def _sync_preview(self, *_args):
        self._preview_rect.pos = self.pos
        self._preview_rect.size = self.size

    def _sync_preview_color(self, _instance, color):
        self._preview_color.rgba = color
        brightness = color[0] * 0.299 + color[1] * 0.587 + color[2] * 0.114
        self.color = (0.05, 0.05, 0.05, 1) if brightness > 0.55 else (1, 1, 1, 1)


class ColorSpectrum(Widget):
    """Interactive hue/saturation field with a movable selection marker."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.hue = 0.58
        self.saturation = 0.68
        self.on_color = None
        texture = Texture.create(size=(256, 256), colorfmt='rgb')
        pixels = bytearray()
        for y in range(256):
            saturation = y / 255
            for x in range(256):
                red, green, blue = colorsys.hsv_to_rgb(x / 255, saturation, 1)
                pixels.extend((round(red * 255), round(green * 255), round(blue * 255)))
        texture.blit_buffer(bytes(pixels), colorfmt='rgb', bufferfmt='ubyte')
        texture.flip_vertical()
        self.texture = texture
        with self.canvas.before:
            Color(1, 1, 1, 1)
            self._spectrum_rect = Rectangle(texture=texture, pos=self.pos, size=self.size)
        with self.canvas.after:
            Color(0.25, 0.25, 0.25, 1)
            self._marker_outline = Ellipse(size=(18, 18))
            Color(1, 1, 1, 1)
            self._marker = Ellipse(size=(14, 14))
        self.bind(pos=self._sync, size=self._sync)
        self._sync()

    def _sync(self, *_args):
        self._spectrum_rect.pos = self.pos
        self._spectrum_rect.size = self.size
        x = self.x + self.hue * self.width
        y = self.y + self.saturation * self.height
        self._marker_outline.pos = (x - 9, y - 9)
        self._marker.pos = (x - 7, y - 7)

    def _select(self, x, y):
        if self.width <= 0 or self.height <= 0:
            return
        self.hue = max(0, min(1, (x - self.x) / self.width))
        self.saturation = max(0, min(1, (y - self.y) / self.height))
        self._sync()
        if self.on_color:
            self.on_color()

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            self._select(*touch.pos)
            touch.grab(self)
            return True
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if touch.grab_current is self:
            self._select(*touch.pos)
            return True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if touch.grab_current is self:
            touch.ungrab(self)
            return True
        return super().on_touch_up(touch)


class ColorValueStrip(Widget):
    """Vertical brightness slider tinted with the selected hue."""

    MIN_VALUE = 0.18

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.hue = 0.58
        self.value = 1.0
        self.on_color = None
        self.bind(pos=self._redraw, size=self._redraw)
        self._redraw()

    def _redraw(self, *_args):
        self.canvas.clear()
        with self.canvas:
            steps = 24
            for index in range(steps):
                value = self.MIN_VALUE + (1 - self.MIN_VALUE) * (index + 1) / steps
                Color(*colorsys.hsv_to_rgb(self.hue, 1, value))
                Rectangle(
                    pos=(self.x, self.y + self.height * index / steps),
                    size=(self.width, self.height / steps + 1),
                )
            Color(0.22, 0.22, 0.22, 1)
            Ellipse(
                pos=(
                    self.center_x - 8,
                    self.y + max(
                        0, (self.value - self.MIN_VALUE) / (1 - self.MIN_VALUE)
                    ) * self.height - 8,
                ),
                size=(16, 16),
            )
            Color(1, 1, 1, 1)
            Ellipse(
                pos=(
                    self.center_x - 5,
                    self.y + max(
                        0, (self.value - self.MIN_VALUE) / (1 - self.MIN_VALUE)
                    ) * self.height - 5,
                ),
                size=(10, 10),
            )

    def _select(self, y):
        if self.height <= 0:
            return
        fraction = max(0, min(1, (y - self.y) / self.height))
        self.value = self.MIN_VALUE + fraction * (1 - self.MIN_VALUE)
        self._redraw()
        if self.on_color:
            self.on_color()

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            self._select(touch.y)
            touch.grab(self)
            return True
        return super().on_touch_down(touch)

    def on_touch_move(self, touch):
        if touch.grab_current is self:
            self._select(touch.y)
            return True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if touch.grab_current is self:
            touch.ungrab(self)
            return True
        return super().on_touch_up(touch)


class IconButton(Button):
    """A borderless icon button with brief dim-on-press feedback."""

    def __init__(self, icon_name, icon_scale=0.86, **kwargs):
        kwargs.setdefault('background_normal', '')
        kwargs.setdefault('background_down', '')
        kwargs.setdefault('background_color', (0, 0, 0, 0))  # clear: only the icon shows
        super().__init__(**kwargs)
        self._icon_scale = icon_scale
        self._icon = Image(
            source=icon_path(icon_name), color=ICON_WHITE,
            allow_stretch=True, keep_ratio=True, mipmap=True,
            size_hint=(None, None)
        )
        self.add_widget(self._icon)
        self.bind(pos=self._place_icon, size=self._place_icon,
                 disabled=self._refresh_icon_opacity, state=self._refresh_icon_opacity)
        self._place_icon()

    def _place_icon(self, *_args):
        side = min(self.width, self.height) * self._icon_scale
        self._icon.size = (side, side)
        self._icon.center = self.center

    def _refresh_icon_opacity(self, *_args):
        if self.disabled:
            self._icon.opacity = 0.35
        elif self.state == 'down':
            self._icon.opacity = 0.55
        else:
            self._icon.opacity = 1


class RoundedBackButton(Button):
    """Round back control with a drawn chevron and optional theme-aware colors.

    Looks right on the gradient header and is easy to hit on phones (44dp target).
    """

    def __init__(self, solid=False, theme_aware=False, **kwargs):
        kwargs['text'] = ''
        kwargs.setdefault('size_hint', (None, None))
        kwargs.setdefault('width', 44)
        kwargs.setdefault('height', 44)
        kwargs['background_normal'] = ''
        kwargs['background_down'] = ''
        kwargs['background_color'] = (0, 0, 0, 0)
        super().__init__(**kwargs)
        self.solid = solid
        self.theme_aware = theme_aware
        chevron_color = TEXT_PRIMARY if theme_aware else (0.999, 0.999, 0.999, 1)
        pill_color = (
            BUTTON_BG if theme_aware
            else ACCENT_TEAL if solid
            else (0.999, 0.999, 0.999, 0.26)
        )
        with self.canvas.before:
            self._pill_color = Color(*pill_color)
            self.bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[22])
        with self.canvas.after:
            Color(*chevron_color)
            self._chevron = Line(points=[0, 0, 0, 0, 0, 0], width=2.2, cap='round', joint='round')
        self.bind(pos=self._sync_back, size=self._sync_back, state=self._press_back)
        self._sync_back()

    def _sync_back(self, *_args):
        self.bg.pos, self.bg.size = self.pos, self.size
        self.bg.radius = [min(self.width, self.height) / 2]
        r = min(self.width, self.height) * 0.17
        cx, cy = self.center_x + r * 0.35, self.center_y
        self._chevron.points = [cx + r * 0.5, cy + r * 1.1, cx - r * 0.7, cy, cx + r * 0.5, cy - r * 1.1]

    def _press_back(self, *_args):
        if self.theme_aware:
            self._pill_color.a = 0.82 if self.state == 'down' else 1
        elif self.solid:
            self._pill_color.a = 0.78 if self.state == 'down' else 1
        else:
            self._pill_color.a = 0.42 if self.state == 'down' else 0.26


HEADER_TEXT_RAW = (0.999, 0.999, 0.999, 1)

CANVA_CYAN = (0.0, 0.769, 0.800, 1)
CANVA_PURPLE = (0.490, 0.165, 0.910, 1)
HEADER_TEXT = (0.999, 0.999, 0.999, 1)   # not exactly white: theme switching leaves it alone


def canva_gradient_texture():
    tex = Texture.create(size=(2, 1), colorfmt="rgba")
    buf = bytes(int(c * 255) for c in (CANVA_CYAN + CANVA_PURPLE))
    tex.blit_buffer(buf, colorfmt="rgba", bufferfmt="ubyte")
    tex.mag_filter = "linear"
    tex.min_filter = "linear"
    return tex


def add_gradient_background(widget, radius=18):
    """Paint the Canva cyan -> violet gradient behind a widget."""
    tex = canva_gradient_texture()
    with widget.canvas.before:
        Color(1, 1, 1, 1)
        rect = RoundedRectangle(pos=widget.pos, size=widget.size, radius=[radius], texture=tex)
    widget.bind(pos=lambda i, v: setattr(rect, "pos", v), size=lambda i, v: setattr(rect, "size", v))
    return rect


class ScreenHeader(BoxLayout):
    """Standard header: compact rounded back button, centered title, spacer to balance layout."""

    def __init__(self, title, on_back=None, height=58, right_widget=None, **kwargs):
        kwargs.setdefault('padding', [8, 0, 8, 0])
        super().__init__(orientation='horizontal', size_hint_y=None, height=height, spacing=12, **kwargs)
        add_gradient_background(self)

        if callable(on_back):
            back_btn = RoundedBackButton()
            back_btn.bind(on_release=on_back)
            back_wrap = AnchorLayout(size_hint=(None, 1), width=48)   # keeps it vertically centred
            back_wrap.add_widget(back_btn)
            self.add_widget(back_wrap)
        else:
            self.add_widget(BoxLayout(size_hint_x=None, width=48))

        self.title_label = Label(
            text=title,
            bold=True,
            color=HEADER_TEXT,
            font_size='22sp',
            halign='center',
            valign='middle',
            size_hint_x=1,
            shorten=True,
            shorten_from='right'
        )
        self.title_label.bind(size=self.title_label.setter('text_size'))
        self.add_widget(self.title_label)

        if right_widget is not None:
            right_wrap = AnchorLayout(size_hint=(None, 1), width=max(48, right_widget.width))
            right_wrap.add_widget(right_widget)
            self.add_widget(right_wrap)
        else:
            self.add_widget(BoxLayout(size_hint_x=None, width=48))


class GeometricNavButton(ButtonBehavior, BoxLayout):

    ICONS = {'home': 'home', 'bookmark': 'bookmark', 'more': 'more'}

    def __init__(self, label_text, icon_type, selected=False, on_click=None, **kwargs):
        super().__init__(orientation='vertical', spacing=2, padding=[4, 4, 4, 2], **kwargs)
        self.icon_type = icon_type
        self.selected = selected
        self.on_click = on_click
        self.size_hint_y = 1
        self.label_color = ACCENT_TEAL if selected else TEXT_PRIMARY

        with self.canvas.before:
            Color(*BUTTON_BG[:3], 1 if selected else 0)
            self.active_shape = RoundedRectangle(pos=self.pos, size=self.size, radius=[28])

        icon_box = AnchorLayout(anchor_x='center', anchor_y='center', size_hint_y=1)
        icon_box.add_widget(Image(
            source=icon_path(self.ICONS.get(icon_type, 'more')), color=ICON_WHITE,
            allow_stretch=True, keep_ratio=True, mipmap=True,
            size_hint=(None, None), size=(26, 26)
        ))
        self.add_widget(icon_box)

        self.label = Label(text=label_text, font_size='13sp', bold=True,
                           color=self.label_color, size_hint_y=None, height=22)
        self.add_widget(self.label)
        self.bind(pos=self._redraw, size=self._redraw)
        self.bind(on_release=self._trigger)

    def _redraw(self, *args):
        self.active_shape.pos = self.pos
        self.active_shape.size = self.size

    def _trigger(self, *_args):
        if callable(self.on_click):
            self.on_click(self)


class BottomNavigationBar(BoxLayout):
    """Home / Bookmarks / More tab bar. Pass on_home / on_bookmarks / on_more
    callables to wire up real actions -- each receives the tapped button."""

    def __init__(self, on_home=None, on_bookmarks=None, on_more=None,
                selected='home', **kwargs):
        super().__init__(orientation='horizontal', spacing=4, padding=[6, 5, 6, 5], **kwargs)
        self.size_hint_y = None
        self.height = 76

        with self.canvas.before:
            Color(*CARD_BG)
            self.bg_rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[38])
            Color(*BUTTON_BG)
            self.border = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, 38), width=1)
        self.bind(pos=self._update_shape, size=self._update_shape)

        self.home_item = GeometricNavButton('Home', 'home', selected=(selected == 'home'), on_click=on_home)
        self.bookmarks_item = GeometricNavButton('Bookmarks', 'bookmark', selected=(selected == 'bookmarks'), on_click=on_bookmarks)
        self.more_item = GeometricNavButton('More', 'more', selected=(selected == 'more'), on_click=on_more)

        self.add_widget(self.home_item)
        self.add_widget(self.bookmarks_item)
        self.add_widget(self.more_item)

    def _update_shape(self, instance, value):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
        self.border.rounded_rectangle = (self.x, self.y, self.width, self.height, 38)

class BoardScreen(Screen):

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        root = BoxLayout(orientation='vertical', padding=[20, 12, 20, 12], spacing=12)

       

        with root.canvas.before:

            Color(*PAGE_BG)

            self.bg = RoundedRectangle(pos=root.pos, size=root.size)

        root.bind(pos=lambda inst, val: setattr(self.bg, 'pos', val),

                  size=lambda inst, val: setattr(self.bg, 'size', val))


        top_bar = ScreenHeader("Select your Board")
        root.add_widget(top_bar)

        board_context = Label(
            text=context_path(),
            font_name=BREADCRUMB_FONT,
            font_size='16sp',
            bold=True,
            color=TEXT_MUTED,
            size_hint_y=None,
            height=28,
            halign='center',
            valign='middle'
        )
        board_context.bind(size=board_context.setter('text_size'))
        root.add_widget(board_context)

        self.boards_scroll = ScrollView()
        scroll = self.boards_scroll

        grid = GridLayout(cols=2, spacing=8, size_hint_y=None, size_hint_x=1)

        grid.bind(minimum_height=grid.setter('height'))


        boards = [

            ("CBSE", "CBSE"),

            ("ICSE", "ICSE"),

            ("State Board", "State Board"),

            ("NIOS", "NIOS"),

            ("International Baccalaureate (IB)", "International Baccalaureate")

        ]


        palette = generate_distinct_colors(len(boards), offset=0)

        palette[2] = (0.12, 0.62, 0.48, 1.0)

        palette[4] = (0.96, 0.58, 0.12, 1.0)

        board_icons = {
            "CBSE": resolve_board_icon_path("CBSE.png"),
            "ICSE": resolve_board_icon_path("ICSE.png"),
            "State Board": resolve_board_icon_path("STATE BOARD.png"),
            "NIOS": resolve_board_icon_path("NIOS.png"),
            "International Baccalaureate (IB)": resolve_board_icon_path("IB.png"),
        }


        for idx, (board_name, icon_key) in enumerate(boards):

            card = OptionCard(

                title_text=board_name,

                circle_color=palette[idx],

                icon_type=icon_key,

                icon_source=board_icons[board_name],

                icon_size=96 if board_name == "ICSE" else BOARD_ICON_SIZE,

                card_height=108,

                on_click=self.select_board

            )

            grid.add_widget(card)


        scroll.add_widget(grid)

        root.add_widget(scroll)

        root.add_widget(BottomNavigationBar(
            selected='home',
            on_home=lambda *_: self._scroll_to_top(),
            on_bookmarks=lambda *_: self._open_bookmarks_popup(),
            on_more=lambda *_: self._open_more_popup(),
        ))

        self.add_widget(root)


    def _scroll_to_top(self):
        Animation.cancel_all(self.boards_scroll, 'scroll_y')
        Animation(scroll_y=1, duration=0.25).start(self.boards_scroll)

    def _open_bookmarks_popup(self):
        content = BoxLayout(orientation='vertical', spacing=8, padding=10)
        bookmarks = load_bookmarks()

        if not bookmarks:
            message = Label(
                text="No bookmarks saved yet.\nOpen a book and tap Bookmark to save your place.",
                color=TEXT_MUTED, halign='center', valign='middle'
            )
            message.bind(size=message.setter('text_size'))
            content.add_widget(message)
        else:
            list_scroll = ScrollView()
            rows = BoxLayout(orientation='vertical', size_hint_y=None, spacing=6)
            rows.bind(minimum_height=rows.setter('height'))
            for entry in bookmarks:
                label_text = f"{entry.get('title', 'Book')}  \u00b7  p.{entry.get('page_index', 0) + 1}"
                row = Button(
                    text=label_text, size_hint_y=None, height=44, background_normal='',
                    background_color=BUTTON_BG, color=TEXT_PRIMARY, bold=True,
                    font_size='14sp', halign='left', valign='middle'
                )
                row.bind(size=lambda inst, val: setattr(inst, 'text_size', (val[0] - 16, None)))
                row.bind(on_release=lambda _b, e=entry: (popup.dismiss(), self._open_bookmark(e)))
                rows.add_widget(row)
            list_scroll.add_widget(rows)
            content.add_widget(list_scroll)

        close_btn = TTButton(
            text="Close", size_hint_y=None, height=44,
            background_normal='', background_color=ACCENT_TEAL, color=(0, 0, 0, 1), bold=True
        )
        content.add_widget(close_btn)

        popup = Popup(title="Bookmarks", content=content, size_hint=(0.85, 0.75))
        close_btn.bind(on_release=lambda *_: popup.dismiss())
        popup.open()

    def _open_more_popup(self):
        version = "1.0"
        try:
            with open(asset_path("packaging", "buildozer.spec"), "r", encoding="utf-8", errors="ignore") as handle:
                for line in handle:
                    if line.strip().lower().startswith("version"):
                        version = line.split("=", 1)[1].strip()
                        break
        except Exception:
            Logger.debug("StudySphere: ignored error", exc_info=True)
            pass

        content = BoxLayout(orientation='vertical', spacing=10, padding=14)
        content.add_widget(Label(
            text="StudySphere", font_size='20sp', bold=True, color=TEXT_PRIMARY,
            size_hint_y=None, height=30
        ))
        content.add_widget(Label(
            text=f"Version {version}", color=TEXT_MUTED, size_hint_y=None, height=22
        ))
        description = Label(
            text="A CBSE / ICSE / State Board / NIOS / IB textbook reader.",
            color=TEXT_MUTED, halign='center', valign='middle'
        )
        description.bind(size=description.setter('text_size'))
        content.add_widget(description)

        theme_row = BoxLayout(
            orientation='horizontal',
            spacing=10,
            size_hint_y=None,
            height=46
        )
        palette_icon = Label(
            text="◉",
            color=TEXT_MUTED,
            font_size='21sp',
            size_hint_x=None,
            width=30,
            halign='center',
            valign='middle'
        )
        theme_row.add_widget(palette_icon)
        theme_row.add_widget(Label(
            text="Color mode",
            color=TEXT_PRIMARY,
            halign='left',
            valign='middle'
        ))
        theme_value = Button(
            text="Light (Canva)" if CURRENT_THEME == "Canva" else "Dark",
            size_hint=(None, None),
            width=132,
            height=42,
            background_normal='',
            background_color=BUTTON_BG,
            color=TEXT_PRIMARY,
            bold=True
        )

        def _toggle_theme(btn):
            new_theme = "Dark" if CURRENT_THEME == "Canva" else "Canva"
            App.get_running_app().set_color_theme(new_theme, extra_roots=(popup,))
            btn.text = "Light (Canva)" if new_theme == "Canva" else "Dark"
        theme_value.bind(on_release=_toggle_theme)
        theme_row.add_widget(theme_value)
        content.add_widget(theme_row)

        close_btn = TTButton(
            text="Close", size_hint_y=None, height=44,
            background_normal='', background_color=ACCENT_TEAL, color=(0, 0, 0, 1), bold=True
        )
        content.add_widget(close_btn)

        popup = Popup(title="More", content=content, size_hint=(0.8, 0.55))
        close_btn.bind(on_release=lambda *_: popup.dismiss())
        popup.open()

    def select_board(self, card_instance):
        App.get_running_app().selected_board = card_instance.title_text
        class_screen = self.manager.get_screen('choose_class')
        show_context(
            class_screen.context_label,
            context_path(display_board_name(card_instance.title_text))
        )
        self.manager.transition.direction = 'left'
        self.manager.current = 'choose_class'

    def _open_bookmark(self, entry):
        book = find_book_by_title(entry.get("class_num"), entry.get("subject"), entry.get("title"))
        if not book:
            return
        reader = self.manager.get_screen('reader')
        reader.load_pdf(
            book,
            entry.get("class_num"),
            entry.get("subject"),
            start_page=entry.get("page_index", 0),
            chapter_title=entry.get("chapter_title", ""),
            back_screen='choose_board'
        )
        self.manager.transition.direction = 'left'
        self.manager.current = 'reader'


class ClassScreen(Screen):

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        root = BoxLayout(orientation='vertical', padding=20, spacing=15)

       

        with root.canvas.before:

            Color(*PAGE_BG)

            self.bg = RoundedRectangle(pos=root.pos, size=root.size)

        root.bind(pos=lambda inst, val: setattr(self.bg, 'pos', val),

                  size=lambda inst, val: setattr(self.bg, 'size', val))


        top_bar = ScreenHeader("Select your Class", self._go_back)
        root.add_widget(top_bar)
        self.header_label = top_bar.title_label

        self.context_label = Label(
            text=context_path(),
            font_name=BREADCRUMB_FONT,
            font_size='16sp',
            bold=True,
            color=TEXT_MUTED,
            size_hint_y=None,
            height=28,
            halign='left',
            valign='middle',
            opacity=1
        )
        self.context_label.bind(size=self.context_label.setter('text_size'))
        root.add_widget(self.context_label)


        scroll = ScrollView()

        grid = GridLayout(cols=2, spacing=15, size_hint_y=None)

        grid.bind(minimum_height=grid.setter('height'))


        palette = generate_distinct_colors(12, offset=4)


        for class_num in range(1, 13):

            card = OptionCard(

                title_text=f"Class {class_num}",

                circle_color=palette[class_num - 1],

                icon_type="number",

                badge_text=str(class_num),

                on_click=self.select_class

            )

            grid.add_widget(card)


        scroll.add_widget(grid)

        root.add_widget(scroll)

        self.add_widget(root)


    def select_class(self, card_instance):

        class_num = int(card_instance.title_text.split(" ")[1])

        show_context(
            self.context_label,
            context_path(display_board_name(App.get_running_app().selected_board))
        )
        subject_screen = self.manager.get_screen('choose_subject')

        subject_screen.load_class_subjects(class_num)

        self.manager.transition.direction = 'left'
        self.manager.current = 'choose_subject'

    def _go_back(self, *_args):
        self.manager.transition.direction = 'right'
        self.manager.current = 'choose_board'


class SubjectScreen(Screen):

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        self.current_class_num = None

        self.root_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

       

        with self.root_layout.canvas.before:

            Color(*PAGE_BG)

            self.bg = RoundedRectangle(pos=self.root_layout.pos, size=self.root_layout.size)
        self.root_layout.bind(pos=lambda inst, val: setattr(self.bg, 'pos', val),

                              size=lambda inst, val: setattr(self.bg, 'size', val))


        top_bar = ScreenHeader("Select your Subject", self._go_back)
        self.header_label = top_bar.title_label
        self.root_layout.add_widget(top_bar)


        self.context_label = Label(
            text="",
            font_name=BREADCRUMB_FONT,
            font_size='16sp',
            bold=True,
            color=TEXT_MUTED,
            size_hint_y=None,
            height=42,
            halign='left',
            valign='middle'
        )
        self.context_label.bind(size=self.context_label.setter('text_size'))
        self.root_layout.add_widget(self.context_label)

        self.scroll = ScrollView()

        self.grid = GridLayout(cols=2, spacing=15, size_hint_y=None)

        self.grid.bind(minimum_height=self.grid.setter('height'))

        self.scroll.add_widget(self.grid)

        self.root_layout.add_widget(self.scroll)


        self.add_widget(self.root_layout)


    def load_class_subjects(self, class_num):

        self.current_class_num = class_num

        self.header_label.text = "Select your Subject"
        show_context(
            self.context_label,
            context_path(
                display_board_name(App.get_running_app().selected_board),
                f"Class {class_num}"
            )
        )

        self.grid.clear_widgets()


        subjects = CBSE_DATA.get(class_num, [])

        palette = generate_distinct_colors(len(subjects), offset=16)


        for idx, subject_title in enumerate(subjects):

            words = subject_title.split()

            badge_abbr = "".join([w[0].upper() for w in words if w[0].isalnum()])[:3] if len(words) > 1 else subject_title[:3].upper()


            card = OptionCard(

                title_text=subject_title,

                circle_color=palette[idx],

                icon_type="text",

                badge_text=badge_abbr,

                on_click=self.open_subject,

                icon_source=card_icon_for_subject(subject_title),

                icon_size=60,

            )

            self.grid.add_widget(card)

    def open_subject(self, card_instance):

        resource_screen = self.manager.get_screen('choose_resource')

        resource_screen.load_resource_context(self.current_class_num, card_instance.title_text)

        self.manager.transition.direction = 'left'
        self.manager.current = 'choose_resource'

    def _go_back(self, *_args):
        self.manager.transition.direction = 'right'
        self.manager.current = 'choose_class'


class ResourceTypeScreen(Screen):

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        self.current_class_num = None

        self.current_subject = None

        self.root_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        with self.root_layout.canvas.before:

            Color(*PAGE_BG)

            self.bg = RoundedRectangle(pos=self.root_layout.pos, size=self.root_layout.size)

        self.root_layout.bind(pos=lambda inst, val: setattr(self.bg, 'pos', val),

                             size=lambda inst, val: setattr(self.bg, 'size', val))

        top_bar = ScreenHeader("Study Resources", self._go_back)
        self.header_label = top_bar.title_label
        self.root_layout.add_widget(top_bar)

        self.context_label = Label(
            text="",
            font_name=BREADCRUMB_FONT,
            font_size='16sp',
            bold=True,
            color=TEXT_MUTED,
            size_hint_y=None,
            height=56,
            halign='left',
            valign='middle'
        )
        self.context_label.bind(size=self.context_label.setter('text_size'))
        self.root_layout.add_widget(self.context_label)

        self.scroll = ScrollView()

        self.grid = GridLayout(cols=2, spacing=15, size_hint_y=None)

        self.grid.bind(minimum_height=self.grid.setter('height'))

        self.scroll.add_widget(self.grid)

        self.root_layout.add_widget(self.scroll)

        self.add_widget(self.root_layout)


    def load_resource_context(self, class_num, subject_name):

        self.current_class_num = class_num

        self.current_subject = subject_name

        self.header_label.text = "Study Resources"
        show_context(
            self.context_label,
            context_path(
                display_board_name(App.get_running_app().selected_board),
                f"Class {class_num}",
                subject_name
            )
        )

        self.grid.clear_widgets()

        # Syllabus (the book index for this class) is offered for every class.
        resource_cards = ["Syllabus"] + [
            "TextBook Solutions",
            "Quick Summary",
            "Question bank",
        ]
        # Board-exam papers only exist for CBSE Class 10 and 12.
        if previous_papers_available(App.get_running_app().selected_board, class_num):
            resource_cards.append(PREVIOUS_PAPERS_CARD)

        palette = generate_distinct_colors(len(resource_cards), offset=8)
        resource_icons = {
            "Syllabus": "resource_syllabus",
            "TextBook Solutions": "resource_solutions",
            "Quick Summary": "resource_summary",
            "Question bank": "resource_questions",
            PREVIOUS_PAPERS_CARD: "resource_papers",
        }

        for idx, resource_name in enumerate(resource_cards):

            card = OptionCard(

                title_text=resource_name,

                circle_color=palette[idx],

                icon_type="text",

                badge_text=resource_name[:2].upper(),

                on_click=self.open_resource,

                draw_circle=False,

                icon_source=os.path.join(CARD_ICON_DIR, resource_icons.get(resource_name, "default") + ".png"),

                icon_size=64,

            )

            self.grid.add_widget(card)


    def open_resource(self, card_instance):

        book_screen = self.manager.get_screen('book_detail')
        if card_instance.title_text == "Syllabus":
            book_screen.load_book_index(self.current_class_num, self.current_subject)
            self.manager.transition.direction = 'left'
            self.manager.current = 'book_detail'
            return

        title = card_instance.title_text
        if title == PREVIOUS_PAPERS_CARD:
            self._open_web_links("previous_papers", title)
            return
        if title == "TextBook Solutions" and not any(
            book.get("solution_files")
            for book in BOOKS_BY_CLASS.get(self.current_class_num, {}).get(self.current_subject, [])
        ):
            # No StudySphere solutions bundled for this subject yet:
            # send the student to the official website inside the app.
            self._open_web_links("textbook_solutions", title)
            return

        App.get_running_app().selected_resource_type = card_instance.title_text

        book_screen.load_book(self.current_class_num, self.current_subject)

        self.manager.transition.direction = 'left'
        self.manager.current = 'book_detail'

    def _open_web_links(self, section_key, title):
        links_screen = self.manager.get_screen('web_links')
        links_screen.load_links(
            title,
            self.current_class_num,
            self.current_subject,
            web_links_for(section_key, self.current_class_num, self.current_subject),
            web_section(section_key).get("note", ""),
        )
        self.manager.transition.direction = 'left'
        self.manager.current = 'web_links'

    def _go_back(self, *_args):
        self.manager.transition.direction = 'right'
        self.manager.current = 'choose_subject'


class WebLinksScreen(Screen):
    """List of websites (solutions, question papers). Tapping "Open" shows the
    site in the in-app browser tab, so students never leave StudySphere."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.root_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        with self.root_layout.canvas.before:
            Color(*PAGE_BG)
            self.bg = RoundedRectangle(pos=self.root_layout.pos, size=self.root_layout.size)
        self.root_layout.bind(pos=lambda inst, val: setattr(self.bg, 'pos', val),
                              size=lambda inst, val: setattr(self.bg, 'size', val))

        top_bar = ScreenHeader("Study Resources", self._go_back)
        self.header_label = top_bar.title_label
        self.root_layout.add_widget(top_bar)

        self.context_label = Label(
            text="", font_name=BREADCRUMB_FONT, font_size='16sp', bold=True,
            color=TEXT_MUTED, size_hint_y=None, height=56,
            halign='left', valign='middle',
        )
        self.context_label.bind(size=self.context_label.setter('text_size'))
        self.root_layout.add_widget(self.context_label)

        self.scroll = ScrollView(bar_width=5)
        self.list_layout = BoxLayout(orientation='vertical', spacing=10, size_hint_y=None)
        self.list_layout.bind(minimum_height=self.list_layout.setter('height'))
        self.scroll.add_widget(self.list_layout)
        self.root_layout.add_widget(self.scroll)
        self.add_widget(self.root_layout)
        self._context = (None, "", "")
        self._busy = None
        set_web_file_handler(self._on_web_file)
        Window.bind(on_keyboard=_on_android_back_key)

    def _note(self, text, height=52):
        note = Label(text=text, font_size='14sp', color=TEXT_MUTED,
                     halign='left', valign='middle', size_hint_y=None, height=height)
        note.bind(size=note.setter('text_size'))
        return note

    def load_links(self, title, class_num, subject, links, note=""):
        self._context = (class_num, subject, title)
        # Short header so it fits on phones; the breadcrumb keeps the full name.
        self.header_label.text = {PREVIOUS_PAPERS_CARD: "Question Papers"}.get(title, title)
        show_context(
            self.context_label,
            context_path(
                display_board_name(App.get_running_app().selected_board),
                f"Class {class_num}", subject, title,
            ),
        )
        self.list_layout.clear_widgets()
        if note:
            self.list_layout.add_widget(self._note(note))
        if not links:
            self.list_layout.add_widget(self._note(
                "No websites added for this class yet.\n"
                "Add them in Assets/web_resources.json.", height=72))
            return
        for link in links:
            host = link["url"].split("/")[2]
            details = link.get("description", "")
            details = f"{details}  ·  {host}" if details else host
            self.list_layout.add_widget(ContentsChapterCard(
                link.get("title", host), "Open",
                lambda url=link["url"], name=link.get("title", host): self._open(url, name),
                details=details,
            ))
        self.list_layout.add_widget(self._note(
            "Opens the official website inside StudySphere. Internet needed.", height=40))

    def _open(self, url, title="StudySphere"):
        if not open_in_app_browser(url, title):
            open_alert_popup("Can't open link",
                             "This website could not be opened. Check your internet connection.")

    # --- papers tapped on the website: download, then open in our reader ---
    def _on_web_file(self, url, _mimetype):
        if self._busy is not None:
            return
        self._busy = ThemedPopup(
            title="Downloading…",
            content=Label(text="Getting the question paper.\nPlease wait…",
                          halign='center', color=TEXT_PRIMARY),
            size_hint=(0.8, 0.28), auto_dismiss=False,
        )
        self._busy.open()
        folder = os.path.join(data_dir(), "web_papers")

        def work():
            try:
                files, error = download_web_file(url, folder), None
            except Exception as problem:  # network / file errors
                files, error = [], str(problem)
            Clock.schedule_once(lambda _dt: self._downloaded(files, error))

        threading.Thread(target=work, daemon=True).start()

    def _downloaded(self, files, error):
        if self._busy is not None:
            self._busy.dismiss()
            self._busy = None
        if error or not files:
            open_alert_popup("Download failed", error or "Nothing to open.")
            return
        if len(files) == 1:
            self.open_paper(files[0])
            return
        self.show_files(files)

    def show_files(self, files):
        class_num, subject, title = self._context
        self.list_layout.clear_widgets()
        self.list_layout.add_widget(self._note(f"{len(files)} papers downloaded. Tap one to read it."))
        for path in files:
            name = os.path.splitext(os.path.basename(path))[0]
            self.list_layout.add_widget(ContentsChapterCard(
                name, "Open", lambda p=path: self.open_paper(p)))
        self.manager.current = 'web_links'

    def open_paper(self, path):
        class_num, subject, title = self._context
        name = os.path.splitext(os.path.basename(path))[0]
        reader = self.manager.get_screen('reader')
        reader.load_pdf({"title": name, "pages": []}, class_num, subject,
                        chapter_title=name, pdf_override=path, back_screen='web_links')
        self.manager.transition.direction = 'left'
        self.manager.current = 'reader'

    def _go_back(self, *_args):
        self.manager.transition.direction = 'right'
        self.manager.current = 'choose_resource'


class SubjectTab(Button):

    def __init__(self, selected=False, **kwargs):

        super().__init__(background_normal='', background_color=(0, 0, 0, 0), **kwargs)

        self.selected = selected

        self.size_hint_y = None
        self.height = 44

        self.bold = True

        self.font_size = '15sp'

        self.color = TEXT_PRIMARY if selected else TEXT_MUTED


        with self.canvas.before:

            self.fill_color = Color(*(ACCENT_TEAL if selected else CARD_BG))

            self.fill = RoundedRectangle(pos=self.pos, size=self.size, radius=[22])

        with self.canvas.after:

            self.border_color = Color(*(ACCENT_AMBER if selected else BORDER_COLOR))

            self.border_line = Line(rounded_rectangle=(self.x, self.y, self.width, self.height, 22), width=1.4)

        self.bind(pos=self._update_shape, size=self._update_shape)


    def _update_shape(self, instance, value):

        self.fill.pos = self.pos

        self.fill.size = self.size

        self.border_line.rounded_rectangle = (self.x, self.y, self.width, self.height, 22)


class BookCard(ButtonBehavior, BoxLayout):
    """Rounded, fully clickable book card that opens the book contents."""

    def __init__(self, book, on_click=None, **kwargs):

        super().__init__(orientation='vertical', spacing=0, padding=0, **kwargs)

        self.on_click_callback = on_click

        self.size_hint = (None, None)

        self.size = (160, 340)

        self.book = book


        with self.canvas.before:

            Color(*CARD_BG)

            self.bg_rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[18])

        self.bind(pos=self._update_rect, size=self._update_rect)


        image_path = book.get('image', '')
        cover_frame = AnchorLayout(size_hint_y=None, height=205)
        with cover_frame.canvas.before:
            Color(*CARD_BG)
            cover_frame.bg_rect = RoundedRectangle(
                pos=cover_frame.pos,
                size=cover_frame.size,
                radius=[18, 18, 0, 0]
            )
        cover_frame.bind(
            pos=lambda instance, value: setattr(cover_frame.bg_rect, 'pos', value),
            size=lambda instance, value: setattr(cover_frame.bg_rect, 'size', value)
        )
        if image_path and os.path.isfile(image_path):
            cover_frame.add_widget(Image(
                source=image_path,
                size_hint=(1, 1),
                allow_stretch=True,
                keep_ratio=True
            ))
        else:
            cover_frame.add_widget(Label(
                text=book.get('title', 'Book'),
                color=TEXT_PRIMARY,
                bold=True,
                halign='center',
                valign='middle',
                padding=[8, 8]
            ))
            cover_frame.children[0].bind(size=cover_frame.children[0].setter('text_size'))
        self.add_widget(cover_frame)


        title = Label(

            text=book.get('title', 'Untitled Book'),

            font_size='14sp',

            bold=True,

            color=TEXT_PRIMARY,

            halign='center',

            valign='middle',

            padding=[8, 4]

        )

        title.bind(size=title.setter('text_size'))

        self.add_widget(title)

        detail_lines = [line for line in (book.get('meta', ''), book.get('details', '')) if line]
        if detail_lines:
            details = Label(
                text="\n".join(detail_lines), font_size='11sp', color=TEXT_MUTED,
                halign='center', valign='top', size_hint_y=None, height=34,
                padding=[6, 0],
            )
            details.bind(size=details.setter('text_size'))
            self.add_widget(details)

    def on_release(self):

        play_ui_sound("open")

        if self.on_click_callback:

            self.on_click_callback(self.book)


    def _update_rect(self, instance, value):

        self.bg_rect.pos = instance.pos

        self.bg_rect.size = instance.size


class BookDetailScreen(Screen):

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        self.current_class_num = None

        self.current_subject = None

        self.subjects = []

        self.from_book_index = False
        self.index_subject_filter = None

        self.root_layout = BoxLayout(orientation='vertical', padding=[20, 18, 20, 20], spacing=12)


        with self.root_layout.canvas.before:

            Color(*PAGE_BG)

            self.bg = RoundedRectangle(pos=self.root_layout.pos, size=self.root_layout.size)

        self.root_layout.bind(pos=lambda inst, val: setattr(self.bg, 'pos', val),

                              size=lambda inst, val: setattr(self.bg, 'size', val))


        top_bar = ScreenHeader("Select your Book", self._go_back, height=48)
        self.title_label = top_bar.title_label
        self.root_layout.add_widget(top_bar)


        self.context_label = Label(
            text=context_path(),
            font_name=BREADCRUMB_FONT,
            font_size='16sp',
            bold=True,
            color=TEXT_MUTED,
            size_hint_y=None,
            height=28,
            halign='center',
            valign='middle'
        )
        self.context_label.bind(size=self.context_label.setter('text_size'))
        self.root_layout.add_widget(self.context_label)

        self.subject_label = Label(

            text="English",

            font_size='24sp',

            bold=True,

            size_hint_y=None,

            height=38,

            halign='left',

            valign='middle'

        )

        self.subject_label.bind(size=self.subject_label.setter('text_size'))

        self.root_layout.add_widget(self.subject_label)


        self.subject_scroll = ScrollView(

            do_scroll_y=False,

            do_scroll_x=True,

            size_hint_y=None,

            height=55,

            bar_width=5

        )

        self.subject_row = GridLayout(rows=1, spacing=14, size_hint=(None, 1), padding=[4, 5])

        self.subject_row.bind(minimum_width=self.subject_row.setter('width'))

        self.subject_scroll.add_widget(self.subject_row)

        self.root_layout.add_widget(self.subject_scroll)

        self.language_spinner = ThemedSpinner(
            text="All languages",
            values=("All languages",),
            size_hint_y=None,
            height=42,
            background_normal='',
            background_color=BUTTON_BG,
            color=TEXT_PRIMARY,
        )
        self.language_spinner.bind(text=self.on_language_change)
        self.root_layout.add_widget(self.language_spinner)


        self.book_scroll = ScrollView(do_scroll_y=True, bar_width=5)

        self.book_grid = GridLayout(cols=2, spacing=18, padding=[2, 5], size_hint_y=None)

        self.book_grid.bind(minimum_height=self.book_grid.setter('height'))

        self.book_scroll.add_widget(self.book_grid)

        self.root_layout.add_widget(self.book_scroll)

        self.add_widget(self.root_layout)


    def load_book(self, class_num, subject_name):

        self.current_class_num = class_num

        self.subjects = CBSE_DATA.get(class_num, [])
        self.from_book_index = False

        resource_type = getattr(App.get_running_app(), 'selected_resource_type', None)

        if resource_type:
            self.title_label.text = f"{resource_type}"
            show_context(
                self.context_label,
                context_path(
                    display_board_name(App.get_running_app().selected_board),
                    f"Class {class_num}",
                    subject_name,
                    resource_type
                )
            )

        self.select_subject(subject_name)

    def load_book_index(self, class_num, subject_name):
        self.current_class_num = class_num
        self.subjects = CBSE_DATA.get(class_num, [])
        self.current_subject = subject_name
        self.from_book_index = True

        self.title_label.text = "Syllabus"
        show_context(
            self.context_label,
            context_path(
                display_board_name(App.get_running_app().selected_board),
                f"Class {class_num}",
                "Syllabus"
            )
        )
        self.subject_label.text = subject_name
        self.subject_scroll.height = 55
        self.subject_scroll.opacity = 1
        self.language_spinner.height = 0
        self.language_spinner.opacity = 0
        self.language_spinner.text = "All languages"
        self.index_subject_filter = subject_name
        self._render_book_index_subjects()
        self.render_books()

    def _render_book_index_subjects(self):
        self.subject_row.clear_widgets()
        for subject in self.subjects:
            subject_button = SubjectTab(
                text=subject,
                size_hint=(None, None),
                width=max(105, len(subject) * 10 + 35),
                selected=subject == self.index_subject_filter,
            )
            subject_button.bind(
                on_release=lambda _button, name=subject:
                    self.select_book_index_subject(name)
            )
            self.subject_row.add_widget(subject_button)

    def select_book_index_subject(self, subject_name):
        self.index_subject_filter = subject_name
        self.subject_label.text = subject_name
        self._render_book_index_subjects()
        self.render_books()


    def select_subject(self, subject_name):

        self.current_subject = subject_name
        self.from_book_index = False
        self.index_subject_filter = None
        self.subject_scroll.height = 55
        self.subject_scroll.opacity = 1
        self.language_spinner.height = 42
        self.language_spinner.opacity = 1

        self.subject_label.text = subject_name

        self.subject_row.clear_widgets()


        for subject in self.subjects:

            subject_button = SubjectTab(

                text=subject,

                size_hint=(None, None),

                width=max(105, len(subject) * 10 + 35),

                selected=subject == subject_name

            )

            subject_button.bind(on_release=lambda button, name=subject: self.select_subject(name))

            self.subject_row.add_widget(subject_button)


        languages = set({
            book_language(book, subject_name)
            for book in BOOKS_BY_CLASS.get(self.current_class_num, {}).get(subject_name, [])
        })
        ordered_languages = [
            language for language in LANGUAGE_PRIORITY if language in languages
        ]
        ordered_languages.extend(sorted(languages - set(ordered_languages)))
        self.language_spinner.values = tuple(["All languages"] + ordered_languages)
        self.language_spinner.text = "All languages"
        self.render_books()

    def on_language_change(self, spinner, language):
        if self.current_subject:
            self.render_books()

    def render_books(self):
        self.book_grid.clear_widgets()
        if self.from_book_index:
            subjects = (
                [self.index_subject_filter]
                if self.index_subject_filter
                else self.subjects
            )
            books = [
                dict(book, subject=subject)
                for subject in subjects
                for book in BOOKS_BY_CLASS.get(self.current_class_num, {}).get(subject, [])
            ]
        else:
            books = BOOKS_BY_CLASS.get(self.current_class_num, {}).get(self.current_subject, [])
            resource_type = getattr(App.get_running_app(), 'selected_resource_type', None)
            if resource_type == "TextBook Solutions":
                books = [solution_view(book) for book in books if book.get("solution_files")]
                if not books:
                    self.book_grid.cols = 1
                    note = Label(
                        text="No solutions added yet for this subject.\n"
                             "Paste the solution class folders into Assets/CBSE Solutions.",
                        font_size='16sp', bold=True, color=TEXT_MUTED,
                        halign='left', valign='middle', size_hint_y=None, height=72,
                    )
                    note.bind(size=note.setter('text_size'))
                    self.book_grid.add_widget(note)
                    return
        selected_language = self.language_spinner.text
        if selected_language != "All languages":
            books = [
                book for book in books
                if book_language(book, book.get("subject", self.current_subject))
                == selected_language
            ]
        if books:
            self.book_grid.cols = 2
            for book in books:
                self.book_grid.add_widget(BookCard(
                    book,
                    on_click=self.open_book
                ))
            return
        self.book_grid.cols = 1
        subject_placeholder = Label(
            text=f"No books available in {selected_language}",
            font_size='18sp',
            bold=True,
            color=TEXT_MUTED,
            halign='left',
            valign='middle',
            size_hint_y=None,
            height=48
        )
        subject_placeholder.bind(size=subject_placeholder.setter('text_size'))
        self.book_grid.add_widget(subject_placeholder)


    def open_book(self, book):
        sources = [
            book.get("pdf", ""),
            *(path for _title, path in book.get("chapter_files", [])),
            *book.get("pages", []),
        ]
        if not any(path and os.path.isfile(path) for path in sources):
            self._show_book_message(
                "Book unavailable",
                "The book files could not be found in the app assets."
            )
            return

        chapters = self.manager.get_screen('chapters')
        chapters.load_book(
            book,
            self.current_class_num,
            book.get("subject", self.current_subject)
        )

        self.manager.transition.direction = 'left'
        self.manager.current = 'chapters'

    def _show_book_message(self, title, message):
        open_alert_popup(title, message)


    def _go_back(self, *_args):
        self.manager.transition.direction = 'right'
        self.manager.current = 'choose_resource'


def chapter_action_color(action_text):
    return (
        (0.08, 0.62, 0.20, 1)
        if action_text.lower() == "open"
        else (0.12, 0.38, 0.82, 1)
    )


class ContentsChapterCard(BoxLayout):
    """Theme-aware chapter card with separate Open and Download actions."""

    def __init__(
        self, title, action_text, on_action, on_delete=None, details="", **kwargs
    ):
        super().__init__(
            orientation='vertical', spacing=7, padding=[12, 8], **kwargs
        )
        self.card_color = CARD_BG
        self.muted_text = TEXT_PRIMARY
        self.size_hint_y = None
        self.height = (120 if callable(on_delete) else 112) + (18 if details else 0)
        with self.canvas.before:
            Color(*self.card_color)
            self.bg_rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[18])
        self.bind(
            pos=lambda instance, value: setattr(self.bg_rect, 'pos', value),
            size=lambda instance, value: setattr(self.bg_rect, 'size', value)
        )

        title_row = BoxLayout(
            orientation='horizontal', spacing=6,
            size_hint_y=None, height=26,
        )
        title_label = Label(
            text=title, font_size='15sp', bold=True,
            color=self.muted_text, halign='left', valign='middle',
            shorten=True, shorten_from='right',
        )
        title_label.bind(size=title_label.setter('text_size'))
        title_row.add_widget(title_label)
        if callable(on_delete):
            delete_button = Button(
                text="×", size_hint_x=None, width=30,
                background_normal='', background_down='',
                background_color=(0, 0, 0, 0),
                color=ACCENT_CORAL, font_size='20sp', bold=True,
            )
            delete_button.bind(on_release=lambda *_: on_delete())
            title_row.add_widget(delete_button)
        self.add_widget(title_row)
        if details:
            detail_label = Label(
                text=details, font_size='12sp', color=TEXT_MUTED,
                halign='left', valign='middle', size_hint_y=None, height=16,
                shorten=True, shorten_from='right',
            )
            detail_label.bind(size=detail_label.setter('text_size'))
            self.add_widget(detail_label)

        self.action_button = RoundedActionButton(
            text=action_text,
            size_hint_y=None,
            height=dp(44),
            corner_radius=dp(22),
            background_color=chapter_action_color(action_text),
            custom_background=True,
            color=(0.999, 0.999, 0.999, 1),
            font_size='15sp',
            bold=True,
            disabled=not callable(on_action),
        )
        self.action_button.skip_theme = True
        self._action_callback = on_action
        if callable(on_action):
            self.action_button.bind(on_release=self._on_action)
        self.add_widget(self.action_button)

    def set_action(self, text, callback):
        self.action_button.text = text
        self.action_button.set_custom_fill_color(chapter_action_color(text))
        self.action_button.disabled = not callable(callback)
        self.action_button.unbind(on_release=self._on_action)
        self._action_callback = callback
        if callable(callback):
            self.action_button.bind(on_release=self._on_action)

    def _on_action(self, *_args):
        if callable(getattr(self, "_action_callback", None)):
            self._action_callback()


class ChapterScreen(Screen):
    """Book contents page with direct access to bundled chapter PDFs."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.book = {}
        self.class_num = None
        self.subject_name = ""
        self.chapters = []
        self._chapter_paths = None
        self._chapter_cards = []
        self._chapter_download_in_progress = False
        self._source_chapter_titles = set()

        self.root_layout = BoxLayout(orientation='vertical', spacing=0)
        with self.root_layout.canvas.before:
            Color(*PAGE_BG)
            self.bg = RoundedRectangle(pos=self.root_layout.pos, size=self.root_layout.size)
        self.root_layout.bind(
            pos=lambda inst, val: setattr(self.bg, 'pos', val),
            size=lambda inst, val: setattr(self.bg, 'size', val)
        )

        self.root_layout.add_widget(
            ScreenHeader("Chapters", self._go_back)
        )

        self.scroll = ScrollView(bar_width=5)
        self.contents_layout = BoxLayout(
            orientation='vertical', spacing=9, padding=[10, 4, 10, 14],
            size_hint_y=None
        )
        self.contents_layout.bind(
            minimum_height=self.contents_layout.setter('height')
        )

        self.cover_frame = AnchorLayout(size_hint_y=None)
        self.cover_image = Image(
            size_hint=(0.72, 0.96),
            allow_stretch=True,
            keep_ratio=True
        )
        self.cover_frame.add_widget(self.cover_image)
        self.contents_layout.add_widget(self.cover_frame)
        self._resize_cover_frame(Window, Window.size)  # bound in on_pre_enter

        self.book_title_label = Label(
            text="Textbook",
            font_size='29sp',
            bold=True,
            color=TEXT_PRIMARY,
            size_hint_y=None,
            height=66,
            halign='center',
            valign='middle'
        )
        self.book_title_label.bind(
            size=self.book_title_label.setter('text_size')
        )
        self.contents_layout.add_widget(self.book_title_label)

        self.list_layout = BoxLayout(orientation='vertical', spacing=12,
                                     padding=[0, 4], size_hint_y=None)
        self.list_layout.bind(minimum_height=self.list_layout.setter('height'))
        self.contents_layout.add_widget(self.list_layout)
        self.scroll.add_widget(self.contents_layout)
        self.root_layout.add_widget(self.scroll)
        self.add_widget(self.root_layout)

    def on_pre_enter(self, *args):
        Window.bind(size=self._resize_cover_frame)
        self._resize_cover_frame(Window, Window.size)

    def on_leave(self, *args):
        Window.unbind(size=self._resize_cover_frame)

    def _resize_cover_frame(self, _window, size):
        self.cover_frame.height = max(230, min(size[1] * 0.37, 390))

    def _go_home(self, *_args):
        self.manager.transition.direction = 'right'
        self.manager.current = 'choose_board'
        self.manager.get_screen('choose_board')._scroll_to_top()

    def _open_bookmarks(self, *_args):
        self.manager.get_screen('choose_board')._open_bookmarks_popup()

    def _open_more(self, *_args):
        self.manager.get_screen('choose_board')._open_more_popup()

    def load_book(self, book, class_num, subject_name):
        self.book = book or {}
        self.class_num = class_num
        self.subject_name = subject_name
        title = self.book.get("title", "Textbook")
        self.book_title_label.text = title
        self.cover_image.source = self.book.get("image", "")
        self.cover_image.reload()

        chapter_files = self.book.get("chapter_files")
        if chapter_files:
            # Standalone chapter PDFs with no bookmarks/merge: each entry is
            # its own file, so "page 1" always means the start of that file.
            self._chapter_paths = {chapter_title: path for chapter_title, path in chapter_files}
            self.chapters = [(chapter_title, 1) for chapter_title, _ in chapter_files]
        else:
            self._chapter_paths = None
            self.chapters = self._read_contents(self.book.get("pdf", ""))
            if not self.chapters and self.book.get("chapter_downloads"):
                self.chapters = [
                    (chapter_title, 1)
                    for chapter_title in self.book["chapter_downloads"]
                ]
            if not self.chapters:
                self.chapters = [("Read from the beginning", 1)]
        self._source_chapter_titles = {
            title for title, _page in self.chapters
        }
        self._include_managed_chapters()
        self.render_chapters()

    def _managed_chapter_directory(self):
        safe_book = re.sub(r"[^A-Za-z0-9._-]+", "_", self.book.get("title", "book"))
        app = App.get_running_app()
        data_dir = app.user_data_dir if app else os.path.join(APP_FOLDER, "Downloads")
        return os.path.join(
            data_dir, "chapter_downloads", f"class_{self.class_num}", safe_book
        )

    def _include_managed_chapters(self):
        directory = self._managed_chapter_directory()
        if not os.path.isdir(directory):
            return
        known_titles = {title.casefold() for title, _page in self.chapters}
        for filename in sorted(os.listdir(directory), key=str.casefold):
            if not filename.lower().endswith(".pdf"):
                continue
            title = os.path.splitext(filename)[0]
            if title.casefold() in known_titles:
                continue
            if self._chapter_paths is None:
                self._chapter_paths = {}
            self._chapter_paths[title] = os.path.join(directory, filename)
            self.chapters.append((title, 1))
            known_titles.add(title.casefold())

    def _chapter_download_spec(self, chapter_title):
        downloads = self.book.get("chapter_downloads", {})
        spec = downloads.get(chapter_title) if isinstance(downloads, dict) else None
        if isinstance(spec, str):
            return spec, ""
        if isinstance(spec, dict):
            return spec.get("url", ""), spec.get("path", "")
        return "", ""

    def _downloaded_chapter_path(self, chapter_title):
        safe_chapter = re.sub(r"[^A-Za-z0-9._-]+", "_", chapter_title)
        return os.path.join(self._managed_chapter_directory(), f"{safe_chapter}.pdf")

    def _is_managed_chapter_path(self, path):
        directory = os.path.normcase(os.path.realpath(self._managed_chapter_directory()))
        target = os.path.normcase(os.path.realpath(path))
        try:
            return os.path.commonpath((directory, target)) == directory
        except ValueError:
            return False

    def _confirm_delete_chapter(self, chapter_title, path):
        if not self._is_managed_chapter_path(path):
            open_alert_popup(
                "Cannot delete chapter",
                "Only chapters added or downloaded by this app can be deleted here."
            )
            return

        content = BoxLayout(
            orientation='vertical', spacing=dp(16),
            padding=(dp(12), dp(14), dp(12), dp(8)),
        )
        message = Label(
            text=f"Delete the saved chapter “{chapter_title}”?",
            color=TEXT_PRIMARY, halign='center', valign='middle',
            font_size='17sp', bold=True,
        )
        message.bind(size=message.setter('text_size'))
        content.add_widget(message)
        actions = BoxLayout(
            size_hint_y=None, height=dp(52), spacing=dp(12)
        )
        cancel_button = RoundedActionButton(
            text="Cancel", corner_radius=dp(26), custom_background=True,
            background_color=_popup_palette()["BUTTON_BG"],
            color=TEXT_PRIMARY, bold=True,
        )
        delete_button = RoundedActionButton(
            text="Delete", corner_radius=dp(26), custom_background=True,
            background_color=(0.93, 0.26, 0.30, 1),
            color=(1, 1, 1, 1), bold=True,
        )
        actions.add_widget(cancel_button)
        actions.add_widget(delete_button)
        content.add_widget(actions)
        popup = Popup(
            title="Delete saved chapter", content=content,
            size_hint=(0.88, None), height=dp(250), title_size='18sp',
            separator_color=ACCENT_CORAL,
            blur_background=True,
        )
        cancel_button.bind(on_release=popup.dismiss)

        def delete_file(*_button_args):
            try:
                os.remove(path)
            except OSError as error:
                open_alert_popup("Could not delete chapter", str(error))
                return
            if chapter_title not in self._source_chapter_titles:
                self.chapters = [
                    (title, page) for title, page in self.chapters
                    if title != chapter_title
                ]
            if (
                self._chapter_paths
                and self._chapter_paths.get(chapter_title) == path
            ):
                self._chapter_paths.pop(chapter_title, None)
            popup.dismiss()
            self.render_chapters()

        delete_button.bind(on_release=delete_file)
        popup.open()

    def _begin_chapter_download(self, chapter_title, url, destination, card, source_path=""):
        if self._chapter_download_in_progress:
            return

        if not url and not (source_path and os.path.isfile(source_path)):
            open_alert_popup(
                "Download unavailable",
                "No online download or local chapter file is available."
            )
            return

        if url:
            parsed_url = urllib.parse.urlparse(url)
            if parsed_url.scheme != "https" or not parsed_url.netloc:
                open_alert_popup(
                    "Download unavailable",
                    "Only secure (https) chapter downloads are allowed."
                )
                return

        self._chapter_download_in_progress = True
        card.set_action("Downloading...", None)
        self._set_chapter_download_controls()

        def download():
            temporary_path = ""
            try:
                os.makedirs(os.path.dirname(destination), exist_ok=True)
                with tempfile.NamedTemporaryFile(
                    mode="wb", dir=os.path.dirname(destination),
                    suffix=".download", delete=False
                ) as temporary_file:
                    temporary_path = temporary_file.name
                    if url:
                        with urllib.request.urlopen(url, timeout=20) as response:
                            if urllib.parse.urlparse(response.geturl()).scheme != "https":
                                raise ValueError("The download was redirected to an insecure address.")
                            copied = 0
                            while True:
                                block = response.read(1 << 16)
                                if not block:
                                    break
                                copied += len(block)
                                if copied > MAX_CHAPTER_DOWNLOAD_BYTES:
                                    raise ValueError("The chapter file is larger than allowed.")
                                temporary_file.write(block)
                    else:
                        # Bundled chapters are only made available for offline
                        # reading after the user explicitly downloads them online.
                        with urllib.request.urlopen(
                            CONNECTIVITY_CHECK_URL, timeout=8
                        ) as response:
                            if response.status < 200 or response.status >= 400:
                                raise OSError("An active internet connection is required to download.")
                        with open(source_path, "rb") as source_file:
                            shutil.copyfileobj(source_file, temporary_file)
                        bundled_stamp = os.stat(source_path)
                with open(temporary_path, "rb") as downloaded_file:
                    if downloaded_file.read(5) != b"%PDF-":
                        raise ValueError("The server response is not a valid PDF file.")
                os.replace(temporary_path, destination)
                temporary_path = ""
                if not url:
                    # Same time stamp as the bundled file (see refresh_saved_chapter).
                    os.utime(destination, (bundled_stamp.st_atime, bundled_stamp.st_mtime))
                Clock.schedule_once(
                    lambda _dt: self._finish_chapter_download(
                        chapter_title, destination, card, None
                    )
                )
            except (urllib.error.URLError, OSError, ValueError, http.client.HTTPException) as error:
                if temporary_path and os.path.isfile(temporary_path):
                    try:
                        os.remove(temporary_path)
                    except OSError as cleanup_error:
                        error = OSError(f"{error}; temporary-file cleanup failed: {cleanup_error}")
                Clock.schedule_once(
                    lambda _dt, message=str(error): self._finish_chapter_download(
                        chapter_title, destination, card, message
                    )
                )

        threading.Thread(target=download, daemon=True).start()

    def _set_chapter_download_controls(self):
        for chapter_card in self._chapter_cards:
            chapter_card.action_button.disabled = (
                self._chapter_download_in_progress
                or not callable(chapter_card._action_callback)
            )

    def _finish_chapter_download(self, chapter_title, destination, card, error):
        self._chapter_download_in_progress = False
        if error:
            url, _configured_path = self._chapter_download_spec(chapter_title)
            card.set_action(
                "Download",
                lambda: self._begin_chapter_download(
                    chapter_title, url, destination, card,
                    getattr(card, "download_source_path", "")
                )
            )
            self._set_chapter_download_controls()
            open_alert_popup("Download failed", error)
            return

        card.chapter_source = destination
        self.render_chapters()

    def _read_contents(self, pdf_path):
        """Return a list of (title, page_number) pairs for the top level TOC."""
        if not pdf_path or not os.path.isfile(pdf_path) or not HAS_FITZ:
            return []
        try:
            with fitz.open(pdf_path) as document:
                toc = document.get_toc(simple=True) or []
                page_total = document.page_count
        except Exception:
            Logger.debug("StudySphere: ignored error", exc_info=True)
            return []

        chapters = []
        for entry in toc:
            try:
                level, title, page_number = entry[0], entry[1], entry[2]
            except (ValueError, IndexError):
                continue
            if level != 1:
                continue
            title = " ".join(str(title).split())
            page_number = max(1, min(int(page_number), page_total))
            if title:
                chapters.append((title, page_number))

        # Some NCERT PDFs nest everything one level deeper; fall back to level 2.
        if not chapters:
            for entry in toc:
                if len(entry) >= 3 and entry[0] == 2:
                    title = " ".join(str(entry[1]).split())
                    page_number = max(1, min(int(entry[2]), page_total))
                    if title:
                        chapters.append((title, page_number))
        return chapters

    def render_chapters(self):
        self.list_layout.clear_widgets()
        self._chapter_cards = []
        for title, page_number in self.chapters:
            chapter_source = (self._chapter_paths or {}).get(title, "")
            url, configured_path = self._chapter_download_spec(title)
            downloaded_path = (
                os.path.abspath(configured_path)
                if configured_path else self._downloaded_chapter_path(title)
            )
            if os.path.isfile(downloaded_path):
                # A chapter bundled in the app may have been updated since it
                # was saved: bring the saved copy up to date before opening it.
                if not url and chapter_source and os.path.isfile(chapter_source):
                    refresh_saved_chapter(downloaded_path, chapter_source)
                chapter_source = downloaded_path

            # Files bundled with the app are sources for downloading, but do
            # not count as user-downloaded chapters. Only a saved copy gets Open.
            has_local_file = bool(chapter_source and os.path.isfile(chapter_source)
                                  and self._is_managed_chapter_path(chapter_source))
            card = ContentsChapterCard(
                title,
                action_text="Open" if has_local_file else "Download",
                on_action=None,
                details=(self.book.get("chapter_details") or {}).get(title, ""),
                on_delete=(
                    lambda chapter_title=title, path=chapter_source:
                    self._confirm_delete_chapter(chapter_title, path)
                ) if (
                    chapter_source and os.path.isfile(chapter_source)
                    and self._is_managed_chapter_path(chapter_source)
                ) else None,
            )
            card.chapter_title = title
            card.page_number = page_number
            card.chapter_source = chapter_source
            card.download_source_path = next((path for path in (
                (self._chapter_paths or {}).get(title, ""),
                self.book.get("pdf", ""),
            ) if path and os.path.isfile(path)), "")
            if has_local_file:
                card.set_action(
                    "Open",
                    lambda chapter_title=title, start_page=page_number,
                    source=chapter_source:
                    self.open_chapter(chapter_title, start_page, source)
                )
            else:
                card.set_action(
                    "Download",
                    lambda chapter_title=title, download_url=url,
                    destination=downloaded_path, chapter_card=card,
                    source=card.download_source_path:
                    self._begin_chapter_download(
                        chapter_title, download_url, destination, chapter_card, source
                    )
                )
            self._chapter_cards.append(card)
            self.list_layout.add_widget(card)
        self._set_chapter_download_controls()

    def open_chapter(self, chapter_title, page_number, chapter_source=""):
        reader = self.manager.get_screen('reader')
        reader_book = dict(self.book)
        if chapter_source:
            reader_book["pages"] = []
        pdf_override = chapter_source or reader_book.get("pdf", "")
        start_page = (
            max(0, page_number - 1)
            if chapter_source and not self.book.get("chapter_files") else 0
        )
        reader.load_pdf(
            reader_book,
            self.class_num,
            self.subject_name,
            start_page=start_page,
            chapter_title=chapter_title,
            pdf_override=pdf_override,
            back_screen='chapters',
        )
        self.manager.transition.direction = 'left'
        self.manager.current = 'reader'

    def _go_back(self, *_args):
        self.manager.transition.direction = 'right'
        self.manager.current = 'book_detail'


# ============================================================================
# Reader screen support: bookmarks, saved annotations, and chapter outlines
# ============================================================================

# Bookmarks and annotations are stored by storage.py in the per-user data folder.

HIGHLIGHT_COLORS = [
    ("Yellow", (1.0, 0.92, 0.23, 0.38)),
    ("Green", (0.30, 0.85, 0.39, 0.38)),
    ("Pink", (1.0, 0.41, 0.71, 0.38)),
    ("Blue", (0.30, 0.69, 1.0, 0.38)),
    ("Orange", (1.0, 0.60, 0.20, 0.38)),
]

DRAW_COLORS = [
    ("Black", (0.05, 0.05, 0.08, 1)),
    ("Red", (0.90, 0.18, 0.16, 1)),
    ("Blue", (0.16, 0.42, 0.90, 1)),
    ("Green", (0.13, 0.66, 0.30, 1)),
    ("Purple", (0.58, 0.27, 0.85, 1)),
]

TEXT_COLORS = [
    ("White", (0.96, 0.98, 0.97, 1)),
    ("Black", (0.05, 0.05, 0.08, 1)),
    ("Red", (0.90, 0.18, 0.16, 1)),
    ("Blue", (0.16, 0.42, 0.90, 1)),
    ("Amber", (0.96, 0.68, 0.24, 1)),
]

FONT_SIZES = [14, 18, 22, 28, 34, 42]
TEXT_FONT_FAMILIES = (
    "Canva Sans", "Arial", "Segoe UI", "Verdana", "Trebuchet MS",
    "Georgia", "Times New Roman", "Palatino Linotype", "Comic Sans MS",
    "Impact", "Courier New", "Monospace",
)
TEXT_STYLE_PRESETS = {
    "Normal Text": {"font_size": 18, "bold": False, "italic": False},
    "Word: Heading 1": {"font_size": 28, "bold": True, "italic": False},
    "Word: Heading 2": {"font_size": 22, "bold": True, "italic": False},
    "Word: Heading 3": {"font_size": 18, "bold": True, "italic": False},
    "Word: Title": {"font_size": 32, "bold": True, "italic": False},
    "Word: Subtitle": {"font_size": 20, "bold": False, "italic": True},
    "Word: Quote": {"font_size": 16, "bold": False, "italic": True},
    "Excel: Cell Data": {"font_size": 14, "bold": False, "italic": False},
    "Excel: Summary/Total": {"font_size": 15, "bold": True, "italic": False},
    "Excel: Code/Monospace": {
        "font_size": 14, "bold": False, "italic": False,
        "font_family": "Monospace",
    },
}


def matching_text_style_preset(stroke):
    defaults = {
        "font_size": 18,
        "bold": False,
        "italic": False,
        "font_family": "Sans",
    }
    for preset, values in sorted(
        TEXT_STYLE_PRESETS.items(),
        key=lambda item: len(item[1]),
        reverse=True,
    ):
        if all(stroke.get(key, defaults.get(key)) == value for key, value in values.items()):
            return preset
    return "Custom"


def resolve_text_font(font_family):
    windows_fonts = os.path.join(
        os.environ.get("WINDIR", "C:\\Windows"), "Fonts"
    )
    sans_fallback = (
        "/system/fonts/Roboto-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    )
    serif_fallback = (
        "/system/fonts/NotoSerif-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    )
    mono_fallback = (
        "/system/fonts/DroidSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    )
    font_files = {
        "Canva Sans": (os.path.join(windows_fonts, "arial.ttf"), *sans_fallback),
        "Arial": (os.path.join(windows_fonts, "arial.ttf"), *sans_fallback),
        "Sans": (os.path.join(windows_fonts, "arial.ttf"), *sans_fallback),
        "Segoe UI": (os.path.join(windows_fonts, "segoeui.ttf"), *sans_fallback),
        "Verdana": (os.path.join(windows_fonts, "verdana.ttf"), *sans_fallback),
        "Trebuchet MS": (os.path.join(windows_fonts, "trebuc.ttf"), *sans_fallback),
        "Georgia": (os.path.join(windows_fonts, "georgia.ttf"), *serif_fallback),
        "Serif": (os.path.join(windows_fonts, "georgia.ttf"), *serif_fallback),
        "Times New Roman": (os.path.join(windows_fonts, "times.ttf"), *serif_fallback),
        "Palatino Linotype": (os.path.join(windows_fonts, "pala.ttf"), *serif_fallback),
        "Comic Sans MS": (os.path.join(windows_fonts, "comic.ttf"), *sans_fallback),
        "Impact": (os.path.join(windows_fonts, "impact.ttf"), *sans_fallback),
        "Courier New": (os.path.join(windows_fonts, "cour.ttf"), *mono_fallback),
        "Monospace": (os.path.join(windows_fonts, "consola.ttf"), *mono_fallback),
    }
    return next(
        (path for path in font_files.get(font_family, ()) if os.path.isfile(path)),
        "Roboto",
    )


def find_book_by_title(class_num, subject, title):
    for book in BOOKS_BY_CLASS.get(class_num, {}).get(subject, []):
        if book.get("title", "") == title:
            return book
    return None


def read_pdf_outline(pdf_path, page_count):
    """Top-level TOC entries as (title, page_number). Falls back to evenly
    spaced page markers when the PDF has no bookmarks of its own."""
    chapters = []
    if pdf_path and os.path.isfile(pdf_path) and HAS_FITZ:
        try:
            with fitz.open(pdf_path) as document:
                toc = document.get_toc(simple=True) or []
            for entry in toc:
                try:
                    level, title, page_number = entry[0], entry[1], entry[2]
                except (ValueError, IndexError):
                    continue
                if level != 1:
                    continue
                title = " ".join(str(title).split())
                if title:
                    chapters.append((title, max(1, min(int(page_number), page_count or 1))))
        except Exception:
            Logger.debug("StudySphere: ignored error", exc_info=True)
            chapters = []
    if not chapters and page_count:
        step = max(1, page_count // 12)
        for start in range(1, page_count + 1, step):
            chapters.append((f"Page {start}", start))
    return chapters


class AnnotationLayer(Widget):
    """Transparent overlay on top of a page image for highlighting, freehand
    drawing, and placed text notes. Strokes are stored as normalised (0-1)
    coordinates so they still line up if the page is resized."""

    skip_theme = True  # user-chosen stroke colours must never be remapped by theme switching

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.mode = None  # None | 'draw' | 'highlight' | 'text'
        self.active_color = (0.05, 0.05, 0.08, 1)
        self.active_width = 3
        self.highlight_scale = 6
        self.strokes = []
        self._undo_stack = []
        self._redo_stack = []
        self._live_line = None
        self._live_points = []
        self._live_padding = 0
        self._erase_changed = False
        self._erase_snapshot = None
        self._moving_text_index = None
        self._text_drag_start = None
        self._text_drag_position = None
        self._text_drag_size = None
        self._text_drag_snapshot = None
        self._text_drag_changed = False
        self._resizing_text = False
        self._text_resize_start_y = None
        self._text_resize_font_size = None
        self._selected_text_index = None
        self._editing_text_index = None
        self._locked_text_selection = False
        self.on_change = None
        self.on_history_change = None
        self.on_text_selected = None
        self.on_text_deselected = None
        self.page_bounds_getter = None
        self.bind(pos=self._redraw, size=self._redraw)

    def _live_width(self):
        """Pen width in pixels. The old highlight tool multiplied by 6; the
        Canva draw bar sets ``highlight_scale`` to 1 and passes real sizes."""
        return self.active_width if self.mode == 'draw' else self.active_width * self.highlight_scale

    def set_mode(self, mode, color=None, width=None):
        self.mode = mode
        if mode != 'text':
            self._selected_text_index = None
        if color is not None:
            self.active_color = color
        if width is not None:
            self.active_width = width
        self._redraw()

    def load_strokes(self, strokes):
        # Saved files may be damaged or edited by hand: keep only valid strokes.
        self.strokes = [
            clean for clean in (sanitize_stroke(stroke) for stroke in (strokes or []))
            if clean is not None
        ]
        self._selected_text_index = None
        self._undo_stack.clear()
        self._redo_stack.clear()
        self._redraw()
        self._notify_history_change()

    def _record_undo(self, snapshot=None):
        self._undo_stack.append(copy.deepcopy(self.strokes if snapshot is None else snapshot))
        self._redo_stack.clear()
        self._notify_history_change()

    def _notify_history_change(self):
        if self.on_history_change:
            self.on_history_change()

    def undo(self):
        if not self._undo_stack:
            return
        self._redo_stack.append(copy.deepcopy(self.strokes))
        self.strokes = self._undo_stack.pop()
        self._selected_text_index = None
        self._redraw()
        self._notify_history_change()
        if self.on_change:
            self.on_change()

    def redo(self):
        if not self._redo_stack:
            return
        self._undo_stack.append(copy.deepcopy(self.strokes))
        self.strokes = self._redo_stack.pop()
        self._selected_text_index = None
        self._redraw()
        self._notify_history_change()
        if self.on_change:
            self.on_change()

    def _redraw(self, *_args):
        self.canvas.clear()
        self._migrate_legacy()
        with self.canvas:
            # Canva shows its fine purple page frame only while you edit.
            if self.mode is not None:
                left, bottom, right, top = self._page_bounds()
                Color(*CANVA_PURPLE)
                Line(rectangle=(left, bottom, right - left, top - bottom), width=1.15)
            for stroke in self.strokes:
                Color(*stroke.get("color", (0, 0, 0, 1)))
                if stroke.get("kind") == "text":
                    self._draw_text(stroke)
                else:
                    points = self._to_widget_points(stroke.get("points", []))
                    if len(points) >= 4:
                        Line(points=points, width=stroke.get("width", 3), cap='round', joint='round')
            if (
                self.mode == 'text'
                and self._selected_text_index is not None
                and self._selected_text_index < len(self.strokes)
            ):
                selected = self.strokes[self._selected_text_index]
                if selected.get("kind") == "text":
                    left, top = self._to_widget_point(selected["pos"])
                    text_width, text_height = self._text_dimensions(selected)
                    center = (left + text_width / 2, top - text_height / 2)
                    corners = [
                        (left, top),
                        (left + text_width, top),
                        (left + text_width, top - text_height),
                        (left, top - text_height),
                    ]
                    corners = [
                        self._rotate_point(point, center, selected.get("rotation", 0))
                        for point in corners
                    ]
                    Color(0.55, 0.22, 1, 1)
                    selection_points = [
                        coordinate
                        for point in (*corners, corners[0])
                        for coordinate in point
                    ]
                    Line(points=selection_points, width=1.6)
                    handles = [
                        *corners,
                        (
                            (corners[0][0] + corners[3][0]) / 2,
                            (corners[0][1] + corners[3][1]) / 2,
                        ),
                        (
                            (corners[1][0] + corners[2][0]) / 2,
                            (corners[1][1] + corners[2][1]) / 2,
                        ),
                    ]
                    Color(0.72, 0.73, 0.77, 1)
                    for handle_x, handle_y in handles:
                        Ellipse(pos=(handle_x - 7, handle_y - 7), size=(14, 14))
                    Color(1, 1, 1, 1)
                    for handle_x, handle_y in handles:
                        Ellipse(pos=(handle_x - 5.5, handle_y - 5.5), size=(11, 11))

                    bottom_center = (
                        (corners[2][0] + corners[3][0]) / 2,
                        (corners[2][1] + corners[3][1]) / 2,
                    )
                    rotate_center = (bottom_center[0], bottom_center[1] - 58)
                    Color(0.72, 0.73, 0.77, 1)
                    Ellipse(
                        pos=(rotate_center[0] - 14, rotate_center[1] - 14),
                        size=(28, 28),
                    )
                    Color(1, 1, 1, 1)
                    Ellipse(
                        pos=(rotate_center[0] - 12, rotate_center[1] - 12),
                        size=(24, 24),
                    )
                    rotate_label = CoreLabel(
                        text="\u21bb", font_size=18, color=(0.25, 0.25, 0.28, 1),
                    )
                    rotate_label.refresh()
                    Rectangle(
                        texture=rotate_label.texture,
                        pos=(
                            rotate_center[0] - rotate_label.texture.size[0] / 2,
                            rotate_center[1] - rotate_label.texture.size[1] / 2,
                        ),
                        size=rotate_label.texture.size,
                    )

                    right_top_x, right_top_y = corners[1]
                    if selected.get("comment"):
                        Ellipse(pos=(right_top_x - 4, right_top_y - 4), size=(10, 10))

    @staticmethod
    def _rotate_point(point, origin, angle):
        radians = math.radians(angle)
        dx, dy = point[0] - origin[0], point[1] - origin[1]
        return (
            origin[0] + dx * math.cos(radians) - dy * math.sin(radians),
            origin[1] + dx * math.sin(radians) + dy * math.cos(radians),
        )

    def _draw_text(self, stroke):
        label = self._create_text_label(stroke)
        label.refresh()
        texture = label.texture
        x, y = self._to_widget_point(stroke.get("pos", [0.0, 0.0]))
        if stroke.get("rotation", 0):
            PushMatrix()
            Rotate(
                angle=stroke["rotation"],
                origin=(x + texture.size[0] / 2, y - texture.size[1] / 2),
            )
        effect = stroke.get("effect", "none")
        if effect != "none":
            draw_text_with_effect(
                texture, x, y - texture.size[1], effect,
                stroke.get("color", (0, 0, 0, 1)),
            )
        Rectangle(texture=texture, pos=(x, y - texture.size[1]), size=texture.size)
        if stroke.get("rotation", 0):
            PopMatrix()

    def _create_text_label(self, stroke):
        text = stroke.get("text", "") or " "  # an empty box still needs a texture
        list_style = list_style_of(stroke)
        if list_style != "none":
            text = format_list_text(text, list_style)
        markup = escape_markup(text)
        script = stroke.get("script", "normal")
        if script == "sup":
            markup = f"[sup]{markup}[/sup]"
        elif script == "sub":
            markup = f"[sub]{markup}[/sub]"
        if stroke.get("bold", False):
            markup = f"[b]{markup}[/b]"
        if stroke.get("italic", False):
            markup = f"[i]{markup}[/i]"
        if stroke.get("underline", False):
            markup = f"[u]{markup}[/u]"
        if stroke.get("strikethrough", False):
            markup = f"[s]{markup}[/s]"
        return CoreLabel(
            text=markup,
            font_size=stroke.get("font_size", 22),
            font_name=resolve_text_font(stroke.get("font_family", "Sans")),
            markup=True,
            halign=stroke.get("alignment", "left"),
            line_height=stroke.get("line_spacing", 1.0),
            text_size=(self._frame()[2] * stroke.get("wrap_width", 0.8), None),
        )

    def _text_dimensions(self, stroke):
        label = self._create_text_label(stroke)
        label.refresh()
        width, height = label.texture.size
        return max(40, width), max(24, height)

    # Annotations are stored relative to the *page* (0-1 across the page
    # image), not to the stage. Showing or hiding a toolbar therefore never
    # shifts a stroke away from the words it was drawn on.
    def _frame(self):
        left, bottom, right, top = self._page_bounds()
        return left, bottom, max(1.0, right - left), max(1.0, top - bottom)

    def _to_widget_points(self, norm_points):
        left, bottom, width, height = self._frame()
        pts = []
        for nx, ny in zip(norm_points[0::2], norm_points[1::2]):
            pts.extend([left + nx * width, bottom + ny * height])
        return pts

    def _to_widget_point(self, norm_point):
        left, bottom, width, height = self._frame()
        nx, ny = norm_point
        return left + nx * width, bottom + ny * height

    def _to_norm(self, x, y):
        left, bottom, width, height = self._frame()
        return (x - left) / width, (y - bottom) / height

    def _page_ready(self):
        left, bottom, right, top = self._page_bounds()
        return right - left > 20 and top - bottom > 20 and self.width > 20 and self.height > 20

    def _migrate_legacy(self):
        """Older saves were relative to the whole stage; re-express them
        relative to the page (once, as soon as the page has a size)."""
        legacy = [s for s in self.strokes if not s.get("page_rel")]
        if not legacy or not self._page_ready():
            return
        for stroke in legacy:
            if stroke.get("kind") == "text":
                x, y = self.x + stroke["pos"][0] * self.width, self.y + stroke["pos"][1] * self.height
                stroke["pos"] = list(self._to_norm(x, y))
            else:
                points = stroke.get("points", [])
                converted = []
                for nx, ny in zip(points[0::2], points[1::2]):
                    converted.extend(self._to_norm(self.x + nx * self.width, self.y + ny * self.height))
                stroke["points"] = converted
            stroke["page_rel"] = True

    def _page_bounds(self):
        if self.page_bounds_getter is None:
            return self.x, self.y, self.right, self.top
        return self.page_bounds_getter()

    def _inside_page(self, x, y):
        left, bottom, right, top = self._page_bounds()
        return left <= x <= right and bottom <= y <= top

    def _clamp_to_page(self, x, y, padding=0):
        left, bottom, right, top = self._page_bounds()
        center_x = (left + right) / 2
        center_y = (bottom + top) / 2
        left = min(left + padding, center_x)
        right = max(right - padding, center_x)
        bottom = min(bottom + padding, center_y)
        top = max(top - padding, center_y)
        return max(left, min(x, right)), max(bottom, min(y, top))


    def update_text_stroke(self, index, values, snapshot=None):
        if not 0 <= index < len(self.strokes) or self.strokes[index].get("kind") != "text":
            return
        self._record_undo(snapshot)
        self.strokes[index].update(copy.deepcopy(values))
        self._redraw()
        if self.on_change:
            self.on_change()

    def add_text_stroke(self, text, **style):
        """Create a text box centred on the page, select it, return its index."""
        left, bottom, right, top = self._page_bounds()
        if right <= left or top <= bottom:
            return None
        stroke = {
            "kind": "text", "text": text, "pos": [0.0, 0.0],
            "color": [0.05, 0.05, 0.08, 1], "font_family": "Canva Sans",
            "font_size": 18, "bold": False, "italic": False, "alignment": "left",
            "wrap_width": 0.8, "page_rel": True,
        }
        stroke.update(copy.deepcopy(style))
        stroke["page_rel"] = True
        text_width, text_height = self._text_dimensions(stroke)
        x, y = self._clamp_to_page(
            (left + right - text_width) / 2, (bottom + top + text_height) / 2
        )
        stroke["pos"] = list(self._to_norm(x, y))
        self._record_undo()
        self.strokes.append(stroke)
        self._selected_text_index = len(self.strokes) - 1
        self._redraw()
        if self.on_change:
            self.on_change()
        return self._selected_text_index

    def paste_text_stroke(self, source):
        """Insert a copy of ``source`` slightly offset from the original."""
        if not isinstance(source, dict) or source.get("kind") != "text":
            return None
        duplicate = copy.deepcopy(source)
        duplicate["pos"] = [
            min(1.0, duplicate.get("pos", [0.0, 0.0])[0] + 0.03),
            max(0.0, duplicate.get("pos", [0.0, 0.0])[1] - 0.03),
        ]
        duplicate["locked"] = False
        self._record_undo()
        self.strokes.append(duplicate)
        self._selected_text_index = len(self.strokes) - 1
        self._redraw()
        if self.on_change:
            self.on_change()
        return self._selected_text_index

    def begin_live_edit(self):
        """Snapshot for slider drags: many live updates become one undo step."""
        return copy.deepcopy(self.strokes)

    def live_update_text_stroke(self, index, values):
        if not 0 <= index < len(self.strokes) or self.strokes[index].get("kind") != "text":
            return
        self.strokes[index].update(copy.deepcopy(values))
        self._redraw()

    def commit_live_edit(self, snapshot):
        if snapshot is None or snapshot == self.strokes:
            return
        self._record_undo(snapshot)
        if self.on_change:
            self.on_change()

    def shift_text_stroke_order(self, index, delta):
        if not 0 <= index < len(self.strokes) or self.strokes[index].get("kind") != "text":
            return
        target = shifted_index(index, delta, len(self.strokes))
        if target == index:
            return
        self._record_undo()
        stroke = self.strokes.pop(index)
        self.strokes.insert(target, stroke)
        self._selected_text_index = target
        self._redraw()
        if self.on_change:
            self.on_change()

    def align_text_stroke(self, index, how):
        if not 0 <= index < len(self.strokes) or self.strokes[index].get("kind") != "text":
            return
        stroke = self.strokes[index]
        left, bottom, right, top = self._page_bounds()
        if right <= left or top <= bottom:
            return
        width, height = self._text_dimensions(stroke)
        new_x, new_y = aligned_position(how, left, bottom, right, top, width, height)
        current_x, current_y = self._to_widget_point(stroke.get("pos", [0.0, 0.0]))
        nx, ny = self._to_norm(
            current_x if new_x is None else new_x,
            current_y if new_y is None else new_y,
        )
        if [nx, ny] == stroke.get("pos"):
            return
        self._record_undo()
        stroke["pos"] = [nx, ny]
        self._redraw()
        if self.on_change:
            self.on_change()

    def duplicate_text_stroke(self, index):
        if not 0 <= index < len(self.strokes) or self.strokes[index].get("kind") != "text":
            return
        self._record_undo()
        duplicate = copy.deepcopy(self.strokes[index])
        duplicate["pos"] = [
            min(1.0, duplicate["pos"][0] + 0.03),
            max(0.0, duplicate["pos"][1] - 0.03),
        ]
        duplicate["locked"] = False
        self.strokes.append(duplicate)
        self._selected_text_index = len(self.strokes) - 1
        self._redraw()
        if self.on_change:
            self.on_change()

    def delete_text_stroke(self, index):
        if not 0 <= index < len(self.strokes) or self.strokes[index].get("kind") != "text":
            return
        self._record_undo()
        self.strokes.pop(index)
        self._selected_text_index = None
        self._redraw()
        if self.on_change:
            self.on_change()

    def reorder_text_stroke(self, index, to_front):
        if not 0 <= index < len(self.strokes) or self.strokes[index].get("kind") != "text":
            return
        target = len(self.strokes) - 1 if to_front else 0
        if index == target:
            return
        self._record_undo()
        stroke = self.strokes.pop(index)
        self.strokes.insert(target, stroke)
        self._selected_text_index = target
        self._redraw()
        if self.on_change:
            self.on_change()

    def clear_strokes(self):
        if not self.strokes:
            return
        self._record_undo()
        self.strokes.clear()
        self._selected_text_index = None
        self._redraw()
        if self.on_change:
            self.on_change()

    def _erase_at(self, x, y):
        eraser_radius = max(4, self.active_width / 2)
        remaining = []
        removed = False
        for stroke in self.strokes:
            stroke_radius = eraser_radius + max(0, stroke.get("width", 0)) / 2
            if self._stroke_near_point(stroke, x, y, stroke_radius):
                removed = True
            else:
                remaining.append(stroke)
        if removed:
            self.strokes = remaining
            self._redraw()
            self._erase_changed = True

    def _stroke_near_point(self, stroke, x, y, radius):
        if stroke.get("kind") == "text":
            left, top = self._to_widget_point(stroke.get("pos", [0.0, 0.0]))
            text_width, text_height = self._text_dimensions(stroke)
            center = (left + text_width / 2, top - text_height / 2)
            x, y = self._rotate_point((x, y), center, -stroke.get("rotation", 0))
            return (
                left - radius <= x <= left + text_width + radius
                and top - text_height - radius <= y <= top + radius
            )

        points = self._to_widget_points(stroke.get("points", []))
        if len(points) < 2:
            return False
        if len(points) == 2:
            return math.hypot(x - points[0], y - points[1]) <= radius
        for index in range(0, len(points) - 2, 2):
            x1, y1 = points[index], points[index + 1]
            x2, y2 = points[index + 2], points[index + 3]
            dx, dy = x2 - x1, y2 - y1
            segment_length_squared = dx * dx + dy * dy
            if segment_length_squared:
                fraction = max(
                    0, min(1, ((x - x1) * dx + (y - y1) * dy) / segment_length_squared)
                )
                closest_x = x1 + fraction * dx
                closest_y = y1 + fraction * dy
            else:
                closest_x, closest_y = x1, y1
            if math.hypot(x - closest_x, y - closest_y) <= radius:
                return True
        return False

    # ------------------------------------------------------------- touch

    def on_touch_down(self, touch):
        if not self.collide_point(*touch.pos) or not self._inside_page(*touch.pos):
            return False
        if self.mode == 'text':
            if (
                self._selected_text_index is not None
                and self._selected_text_index < len(self.strokes)
            ):
                selected = self.strokes[self._selected_text_index]
                if selected.get("kind") == "text":
                    left, top = self._to_widget_point(selected["pos"])
                    text_width, text_height = self._text_dimensions(selected)
                    handle = self._rotate_point(
                        (left + text_width, top - text_height),
                        (left + text_width / 2, top - text_height / 2),
                        selected.get("rotation", 0),
                    )
                    handle_x, handle_y = handle
                    if (
                        not selected.get("locked", False)
                        and math.hypot(touch.x - handle_x, touch.y - handle_y) <= 14
                    ):
                        self._moving_text_index = self._selected_text_index
                        self._text_drag_snapshot = copy.deepcopy(self.strokes)
                        self._text_drag_changed = False
                        self._resizing_text = True
                        self._text_resize_start_y = touch.y
                        self._text_resize_font_size = selected.get("font_size", 22)
                        touch.grab(self)
                        return True
            for index in range(len(self.strokes) - 1, -1, -1):
                stroke = self.strokes[index]
                if (
                    stroke.get("kind") == "text"
                    and self._stroke_near_point(stroke, touch.x, touch.y, 0)
                ):
                    self._selected_text_index = index
                    self._moving_text_index = index
                    self._locked_text_selection = stroke.get("locked", False)
                    self._text_drag_start = touch.pos
                    self._text_drag_position = list(stroke["pos"])
                    self._text_drag_size = self._text_dimensions(stroke)
                    self._text_drag_snapshot = copy.deepcopy(self.strokes)
                    self._text_drag_changed = False
                    self._redraw()
                    touch.grab(self)
                    return True
            self._selected_text_index = None
            self._redraw()
            if self.on_text_deselected:
                self.on_text_deselected()
            return True
        if self.mode in ('draw', 'highlight', 'erase'):
            touch.grab(self)
            self._erase_changed = False
            if self.mode == 'erase':
                self._erase_snapshot = copy.deepcopy(self.strokes)
                self._erase_at(touch.x, touch.y)
                return True
            stroke_width = self._live_width()
            self._live_padding = stroke_width / 2
            self._live_points = list(
                self._clamp_to_page(touch.x, touch.y, self._live_padding)
            )
            width = self._live_width()
            with self.canvas:
                Color(*self.active_color)
                self._live_line = Line(points=self._live_points, width=width, cap='round', joint='round')
            return True
        return False

    def on_touch_move(self, touch):
        if touch.grab_current is not self:
            return False
        if self._moving_text_index is not None:
            if self._locked_text_selection:
                return True
            stroke = self.strokes[self._moving_text_index]
            if self._resizing_text:
                font_size = max(
                    8,
                    min(
                        96,
                        round(self._text_resize_font_size + (self._text_resize_start_y - touch.y) / 2),
                    ),
                )
                if stroke["font_size"] != font_size:
                    stroke["font_size"] = font_size
                    self._text_drag_changed = True
                    self._redraw()
                return True
            start_x, start_y = self._text_drag_start
            start_nx, start_ny = self._text_drag_position
            frame_left, frame_bottom, frame_width, frame_height = self._frame()
            x = frame_left + start_nx * frame_width + touch.x - start_x
            y = frame_bottom + start_ny * frame_height + touch.y - start_y
            page_left, page_bottom, page_right, page_top = self._page_bounds()
            text_width, text_height = self._text_drag_size
            min_x, max_x = page_left, page_right - text_width
            min_y, max_y = page_bottom + text_height, page_top
            if max_x < min_x:
                min_x = max_x = (page_left + page_right - text_width) / 2
            if max_y < min_y:
                min_y = max_y = (page_bottom + page_top + text_height) / 2
            x = max(min_x, min(x, max_x))
            y = max(min_y, min(y, max_y))
            nx, ny = self._to_norm(x, y)
            if stroke["pos"] != [nx, ny]:
                stroke["pos"] = [nx, ny]
                self._text_drag_changed = True
                self._redraw()
            return True
        if self.mode == 'erase':
            x, y = self._clamp_to_page(touch.x, touch.y, self._live_padding)
            self._erase_at(x, y)
            return True
        x, y = self._clamp_to_page(touch.x, touch.y)
        self._live_points.extend([x, y])
        if self._live_line is not None:
            self._live_line.points = self._live_points
        return True

    def on_touch_up(self, touch):
        if touch.grab_current is not self:
            return False
        touch.ungrab(self)
        if self._moving_text_index is not None:
            if self._text_drag_changed:
                self._record_undo(self._text_drag_snapshot)
                if self.on_change:
                    self.on_change()
            if self.on_text_selected:
                self.on_text_selected(self._moving_text_index)
            self._moving_text_index = None
            self._text_drag_start = None
            self._text_drag_position = None
            self._text_drag_size = None
            self._text_drag_snapshot = None
            self._text_drag_changed = False
            self._resizing_text = False
            self._text_resize_start_y = None
            self._text_resize_font_size = None
            self._locked_text_selection = False
            return True
        if self.mode == 'erase':
            if self._erase_changed:
                self._record_undo(self._erase_snapshot)
                if self.on_change:
                    self.on_change()
            self._erase_changed = False
            self._erase_snapshot = None
            return True
        if self._live_line is not None and len(self._live_points) >= 4:
            width = self._live_width()
            norm_points = []
            for i in range(0, len(self._live_points), 2):
                nx, ny = self._to_norm(self._live_points[i], self._live_points[i + 1])
                norm_points.extend([nx, ny])
            self._record_undo()
            self.strokes.append({
                "kind": self.mode,
                "color": list(self.active_color),
                "width": width,
                "points": norm_points,
                "page_rel": True,
            })
            if self.on_change:
                self.on_change()
        self._live_line = None
        self._live_points = []
        self._live_padding = 0
        return True


class PinchZoomStage(StencilView, FloatLayout):
    """Hosts the page image + annotation overlay. Handles two-finger pinch
    zoom and one-finger swipe-to-turn-page when no annotation tool is armed."""

    def __init__(self, reader_screen, **kwargs):
        super().__init__(**kwargs)
        self.reader_screen = reader_screen
        self._touch_points = {}
        self._swipe_start = None
        self._pinch_start_distance = None
        self._pinch_start_scale = 1.0
        self._dismissed_sidebar_touches = set()

    def on_touch_down(self, touch):
        if not self.collide_point(*touch.pos):
            return False
        button = getattr(touch, "button", "")
        if button in ("scrollup", "scrolldown"):
            # Mouse wheel zooms, like Canva on a laptop.
            self.reader_screen.zoom_step(1 if button == "scrollup" else -1)
            return True
        if getattr(touch, "device", "") == "mouse" and button in ("right", "middle"):
            return True  # right-click would leave a stuck multitouch dot
        if self.reader_screen.sidebar_panel.parent:
            self.reader_screen._close_sidebar()
            self._dismissed_sidebar_touches.add(touch.uid)
            touch.grab(self)
            return True
        if self.reader_screen.annotation.mode in ('draw', 'highlight', 'erase', 'text'):
            return self.reader_screen.annotation.on_touch_down(touch)
        self._touch_points[touch.uid] = touch.pos
        if len(self._touch_points) == 1:
            self._swipe_start = touch.pos
        elif len(self._touch_points) >= 2:
            self._swipe_start = None
            pts = list(self._touch_points.values())[:2]
            self._pinch_start_distance = math.hypot(pts[0][0] - pts[1][0], pts[0][1] - pts[1][1])
            self._pinch_start_scale = self.reader_screen.live_scale
        touch.grab(self)
        return True

    def on_touch_move(self, touch):
        if touch.grab_current is not self:
            return False
        if touch.uid in self._dismissed_sidebar_touches:
            return True
        previous = self._touch_points.get(touch.uid, touch.pos)
        self._touch_points[touch.uid] = touch.pos
        if len(self._touch_points) < 2:
            self._pinch_start_distance = None  # a lifted finger ends the pinch
        if self.reader_screen.live_scale > 1.001 and not self._pinch_start_distance:
            # One finger drags the zoomed page, like Canva.
            self.reader_screen.pan_zoom(touch.pos[0] - previous[0], touch.pos[1] - previous[1])
            return True
        if len(self._touch_points) >= 2 and self._pinch_start_distance:
            pts = list(self._touch_points.values())[:2]
            distance = math.hypot(pts[0][0] - pts[1][0], pts[0][1] - pts[1][1])
            if distance > 0:
                ratio = distance / self._pinch_start_distance
                new_scale = max(1.0, min(4.0, self._pinch_start_scale * ratio))
                self.reader_screen.set_live_scale(new_scale)
        return True

    def on_touch_up(self, touch):
        if touch.grab_current is not self:
            return False
        touch.ungrab(self)
        if touch.uid in self._dismissed_sidebar_touches:
            self._dismissed_sidebar_touches.remove(touch.uid)
            return True
        end_pos = touch.pos
        self._touch_points.pop(touch.uid, None)
        if self._swipe_start and not self._touch_points:
            dx = end_pos[0] - self._swipe_start[0]
            dy = end_pos[1] - self._swipe_start[1]
            if self.reader_screen.live_scale > 1.001:
                pass  # dragging pans the zoomed page; it never turns it
            elif abs(dx) > 60 and abs(dx) > abs(dy) * 1.5:
                self.reader_screen.turn_page(1 if dx < 0 else -1)
            elif abs(dx) < 12 and abs(dy) < 12:
                self.reader_screen.select_text_at(end_pos)
        if not self._touch_points:
            self._swipe_start = None
            self._pinch_start_distance = None
        return True


PAGE_DOTS_H = 26


class PageDotsPill(Widget):
    """Canva-style page indicator: a small pill of dots, current one long."""
    MAX_DOTS = 4

    def __init__(self, **kwargs):
        super().__init__(size_hint=(None, None), size=(76, 20), **kwargs)
        self._index, self._count = 0, 0
        self.bind(pos=lambda *_: self._draw(), size=lambda *_: self._draw())

    def update(self, index, count):
        self._index, self._count = index, count
        self.opacity = 1 if count > 1 else 0
        self._draw()

    def _draw(self):
        self.canvas.clear()
        n = min(self.MAX_DOTS, self._count)
        if n < 2:
            return
        # Window of dots follows the current page.
        pos = min(n - 1, max(0, self._index if self._index < n - 1 else n - 1))
        if self._index == 0:
            pos = 0
        elif self._index >= self._count - 1:
            pos = n - 1
        else:
            pos = min(n - 2, max(1, self._index))
        small, big, gap, pad = 7, 20, 7, 12
        total = pad * 2 + (n - 1) * small + big + (n - 1) * gap
        self.width = total
        with self.canvas:
            Color(0.90, 0.91, 0.94, 1)
            RoundedRectangle(pos=self.pos, size=(total, self.height), radius=[self.height / 2])
            x = self.x + pad
            cy = self.center_y - small / 2
            for i in range(n):
                if i == pos:
                    Color(0.45, 0.47, 0.53, 1)
                    RoundedRectangle(pos=(x, cy), size=(big, small), radius=[small / 2])
                    x += big + gap
                else:
                    Color(0.72, 0.74, 0.79, 1)
                    Ellipse(pos=(x, cy), size=(small, small))
                    x += small + gap


class ReaderScreen(Screen):
    """Final page of the flow: renders the selected textbook PDF page by page.

    Rendering is done by PyMuPDF (`pip install pymupdf`). If PyMuPDF is not
    installed, or the PDF file is missing, the screen degrades gracefully and
    offers to open the file in the system PDF viewer instead of crashing.
    """

    READER_BUTTON_WIDTH = 40
    READER_ICON_SCALE = 0.55

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.book = {}
        self.pdf_path = ""
        self.page_paths = []
        self.doc = None
        self.page_count = 0
        self.page_index = 0
        self.live_scale = 1.0
        self.zoom_pan = [0.0, 0.0]
        self.immersive = False  # True while in distraction-free fullscreen
        self.class_num = None
        self.subject_name = ""
        self.chapter_title = ""
        self.back_screen = 'book_detail'
        self.draw_width = 4
        self.erase_width = 15
        self.draw_opacity = 1.0
        self.draw_color = DRAW_COLORS[0][1]
        self.highlight_width = 3

        self.root_layout = BoxLayout(orientation='vertical', padding=0, spacing=4)
        with self.root_layout.canvas.before:
            Color(*PAGE_BG)
            self.bg = RoundedRectangle(pos=self.root_layout.pos, size=self.root_layout.size)
        self.root_layout.bind(
            pos=lambda inst, val: setattr(self.bg, 'pos', val),
            size=lambda inst, val: setattr(self.bg, 'size', val)
        )

        # Keep the controls at their original left, center, and right positions,
        # with each control's visual center aligned on the same row.
        top_bar = BoxLayout(orientation='horizontal', size_hint_y=None, height=52)

        self.back_btn = RoundedBackButton(size_hint=(None, None), width=42, height=42)
        self.back_btn.bind(on_release=self._go_back)

        left_controls = BoxLayout(
            orientation='horizontal', size_hint=(None, 1), spacing=12,
            width=42
        )
        left_controls.add_widget(self.back_btn)
        left_placeholder = AnchorLayout(anchor_x='left', anchor_y='center', size_hint_x=1)
        left_placeholder.add_widget(left_controls)
        top_bar.add_widget(left_placeholder)

        home_wrap = AnchorLayout(anchor_x='center', anchor_y='center', size_hint_x=1)
        self.home_wrap = home_wrap
        self.home_btn = IconButton(
            'home', icon_scale=self.READER_ICON_SCALE,
            size_hint=(None, 1), width=self.READER_BUTTON_WIDTH
        )
        self.home_btn.bind(on_release=self._go_home)
        top_bar.add_widget(home_wrap)

        self.right_cluster = AnchorLayout(anchor_x='right', anchor_y='center', size_hint_x=1)
        self.fullscreen_btn = IconButton(
            'fullscreen', icon_scale=self.READER_ICON_SCALE,
            size_hint=(None, None), size=(42, 42)
        )
        self.fullscreen_btn.bind(on_release=self._toggle_fullscreen)

        self.right_cluster.add_widget(self.fullscreen_btn)
        top_bar.add_widget(self.right_cluster)

        self.top_bar = top_bar
        self.root_layout.add_widget(top_bar)

        # ---- breadcrumb ------------------------------------------------
        self.title_label = Label(
            text="Reader", font_size='18sp', bold=True, halign='center', valign='middle',
            size_hint_y=None, height=22, shorten=True, shorten_from='right'
        )
        self.title_label.bind(size=self.title_label.setter('text_size'))
        self.root_layout.add_widget(self.title_label)

        # ---- centered reader toolbar -----------------------------------
        tool_bar = AnchorLayout(size_hint_y=None, height=44)
        tool_controls = BoxLayout(
            orientation='horizontal', size_hint=(None, 1),
            width=4 * self.READER_BUTTON_WIDTH + 2 * 40 + 6 * 8,
            spacing=8
        )
        self.tool_controls = tool_controls
        tool_bar.add_widget(tool_controls)

        tool_controls.add_widget(self.home_btn)

        self.highlight_btn = IconButton(
            'highlighter', icon_scale=self.READER_ICON_SCALE,
            size_hint=(None, 1), width=self.READER_BUTTON_WIDTH
        )
        self.highlight_btn.bind(on_release=lambda *_: self.draw_tool.open('highlighter'))
        tool_controls.add_widget(self.highlight_btn)

        self.add_text_btn = IconButton(
            'add_text', icon_scale=self.READER_ICON_SCALE,
            size_hint=(None, 1), width=self.READER_BUTTON_WIDTH,
        )
        tool_controls.add_widget(self.add_text_btn)

        self.draw_btn = IconButton(
            'draw', icon_scale=self.READER_ICON_SCALE,
            size_hint=(None, 1), width=self.READER_BUTTON_WIDTH
        )
        tool_controls.add_widget(self.draw_btn)

        self.undo_btn = HistoryButton(
            'undo', text="",
            size_hint=(None, 1), width=40,
            background_normal='', background_color=BUTTON_BG, color=TEXT_PRIMARY,
            font_size='11sp', opacity=0.35, disabled=True
        )
        self.undo_btn.bind(on_release=lambda *_: self.annotation.undo())
        tool_controls.add_widget(self.undo_btn)

        self.redo_btn = HistoryButton(
            'redo', text="",
            size_hint=(None, 1), width=40,
            background_normal='', background_color=BUTTON_BG, color=TEXT_PRIMARY,
            font_size='11sp', opacity=0.35, disabled=True
        )
        self.redo_btn.bind(on_release=lambda *_: self.annotation.redo())
        tool_controls.add_widget(self.redo_btn)

        self.bookmark_btn = IconButton(
            'bookmark', icon_scale=self.READER_ICON_SCALE,
            size_hint=(None, None), size=(36, 42),
        )
        self.bookmark_btn.bind(on_release=lambda *_: self._add_bookmark())

        for button in (
            self.home_btn, self.fullscreen_btn, self.highlight_btn,
            self.add_text_btn, self.draw_btn, self.bookmark_btn
        ):
            button.background_normal = ''
            button.background_down = ''
            button.background_color = BUTTON_BG

        self.tool_bar = tool_bar
        self.root_layout.add_widget(tool_bar)

        # The color swatch menu is the primary drawing action, matching Canva.
        # Draw and Highlight both open the Canva-style Draw bar (Pen / Marker /
        # Highlighter / Eraser); self.draw_tool is created with the text tool.
        self.draw_btn.bind(on_release=lambda *_: self.draw_tool.open('pen'))

        # ---- Canva-style page-dots pill, between the page and the toolbar --
        bottom_bar = AnchorLayout(
            anchor_x='center', anchor_y='center',
            size_hint_y=None, height=PAGE_DOTS_H,
        )
        self.bottom_bar = bottom_bar
        self.page_dots = PageDotsPill()
        bottom_bar.add_widget(self.page_dots)
        self.root_layout.add_widget(bottom_bar)

        # ---- page surface ------------------------------------------------
        self.page_area = AnchorLayout(anchor_x='center', anchor_y='center')
        with self.page_area.canvas.before:
            Color(*PAGE_BG)
            self.page_bg = RoundedRectangle(pos=self.page_area.pos, size=self.page_area.size, radius=[14])
        self.page_area.bind(
            pos=lambda inst, val: setattr(self.page_bg, 'pos', val),
            size=lambda inst, val: setattr(self.page_bg, 'size', val)
        )

        self.viewer = SimplePageView(size_hint=(1, 1))

        # Live pinch-zoom scale, wrapped around the whole viewer subtree.
        with self.viewer.canvas.before:
            PushMatrix()
            self._zoom_pan_instr = Translate(0, 0)
            self._zoom_scale_instr = Scale(1, 1, 1)
        with self.viewer.canvas.after:
            PopMatrix()
        self.viewer.bind(pos=self._sync_scale_origin, size=self._sync_scale_origin)

        self.annotation = AnnotationLayer(size_hint=(1, 1))
        self.annotation.on_text_selected = self._open_selected_text_options
        self.annotation.on_text_deselected = self._finish_text_editing
        self.annotation.on_change = self._on_annotations_changed
        self.annotation.on_history_change = self._update_history_controls
        self.annotation.page_bounds_getter = self._visible_page_bounds

        self.page_stage = PinchZoomStage(self, size_hint=(1, 1))
        self.page_stage.add_widget(self.viewer)
        self.page_stage.add_widget(self.annotation)
        self._build_text_context_toolbar()
        # Canva-style text tool: Text sheet, typing bar, dock and sheets.
        self.text_tool = TextToolController(self, TEXT_FONT_FAMILIES, resolve_text_font)
        self.add_text_btn.bind(on_release=lambda *_: self._open_text_menu())
        self.draw_tool = DrawToolController(self)
        # Redraw annotations whenever the page image is re-fitted.
        self.viewer.image.bind(norm_image_size=lambda *_: self.annotation._redraw())

        self.status_label = Label(
            text="", font_size='16sp', bold=True, color=TEXT_MUTED, halign='center', valign='middle'
        )
        self.status_label.bind(size=self.status_label.setter('text_size'))

        self.page_area.add_widget(self.page_stage)
        self.root_layout.add_widget(self.page_area)

        self.add_widget(self.root_layout)


        # ---- left chapter sidebar (added/removed on demand, overlays root) -
        self.sidebar_panel = BoxLayout(
            orientation='vertical', size_hint=(None, 1), width=250,
            pos_hint={'x': 0, 'y': 0}, padding=[10, 10, 10, 10], spacing=8
        )
        with self.sidebar_panel.canvas.before:
            Color(*SIDEBAR_BG)
            self._sidebar_bg = RoundedRectangle(pos=self.sidebar_panel.pos, size=self.sidebar_panel.size)
        self.sidebar_panel.bind(
            pos=lambda inst, val: setattr(self._sidebar_bg, 'pos', val),
            size=lambda inst, val: setattr(self._sidebar_bg, 'size', val)
        )

        sidebar_header = BoxLayout(size_hint_y=None, height=40)
        sidebar_header.add_widget(Label(text="PDF", bold=True, color=TEXT_PRIMARY, font_size='17sp'))
        close_sidebar_btn = TTButton(
            text="\u2715", size_hint=(None, 1), width=36, background_normal='',
            background_color=BUTTON_BG, color=TEXT_PRIMARY, bold=True
        )
        close_sidebar_btn.bind(on_release=lambda *_: self._close_sidebar())
        sidebar_header.add_widget(close_sidebar_btn)
        self.sidebar_panel.add_widget(sidebar_header)

        sidebar_scroll = ScrollView()
        self.sidebar_list = BoxLayout(orientation='vertical', size_hint_y=None, spacing=4)
        self.sidebar_list.bind(minimum_height=self.sidebar_list.setter('height'))
        sidebar_scroll.add_widget(self.sidebar_list)
        self.sidebar_panel.add_widget(sidebar_scroll)

        self._nav_widgets = (
            self.highlight_btn, self.add_text_btn, self.draw_btn, self.bookmark_btn
        )
        self._apply_canva_layout()

    def _apply_canva_layout(self):
        """Re-arrange the reader like the Canva phone editor (mobile first):

        gradient top bar -> page "canvas" -> page thumbnails -> bottom toolbar
        with an icon + caption for every tool (scrolls sideways on small phones).
        The same widgets and callbacks are reused, so every feature keeps working.
        """
        self._toolbar_h = 74
        self.root_layout.clear_widgets()
        self.root_layout.spacing = 0
        self.tool_controls.clear_widgets()
        self.right_cluster.clear_widgets()

        # ---- gradient top bar: back | title | home + fullscreen -------------
        header = BoxLayout(orientation='horizontal', size_hint_y=None, height=58,
                           padding=[8, 0, 8, 0], spacing=6)
        add_gradient_background(header, radius=0)
        header.skip_theme = True          # keep white icons on the gradient

        back = RoundedBackButton()
        self.back_btn = back
        back.bind(on_release=self._go_back)
        back_wrap = AnchorLayout(size_hint=(None, 1), width=46)
        back_wrap.add_widget(back)
        header.add_widget(back_wrap)

        self.title_label.size_hint = (1, 1)
        self.title_label.color = HEADER_TEXT
        self.title_label.font_size = '16sp'
        header.add_widget(self.title_label)

        # Undo and redo live beside the reader title, as in the upper Canva
        # editing controls, and no longer take up space in the bottom dock.
        for history_button in (self.undo_btn, self.redo_btn):
            history_button.size_hint = (None, None)
            history_button.size = (36, 42)
            history_button.background_normal = ''
            history_button.background_down = ''
            history_button.background_color = (0, 0, 0, 0)
            history_button.color = (1, 1, 1, 1)
            history_button.opacity = 0.35 if history_button.disabled else 1
            history_wrap = AnchorLayout(size_hint=(None, 1), width=36)
            history_wrap.add_widget(history_button)
            header.add_widget(history_wrap)

        self.bookmark_btn.size_hint = (None, None)
        self.bookmark_btn.size = (36, 42)
        self.bookmark_btn.background_color = (0, 0, 0, 0)
        bookmark_wrap = AnchorLayout(size_hint=(None, 1), width=40)
        bookmark_wrap.add_widget(self.bookmark_btn)
        header.add_widget(bookmark_wrap)

        for btn in (self.home_btn, self.fullscreen_btn):
            btn.size_hint = (None, None)
            btn.size = (42, 42)
            btn.background_color = (0, 0, 0, 0)
            wrap = AnchorLayout(size_hint=(None, 1), width=44)
            wrap.add_widget(btn)
            header.add_widget(wrap)
        self.top_bar = header
        self.canva_bar = header

        # ---- bottom Canva-style toolbar -------------------------------------
        bar = BoxLayout(
            size_hint_y=None, height=self._toolbar_h,
            padding=(5, 1, 5, 3),
        )
        with bar.canvas.before:
            Color(*CARD_BG)
            bar_bg = RoundedRectangle(pos=bar.pos, size=bar.size, radius=[18])
            Color(*BORDER_COLOR)
            bar_line = Line(
                rounded_rectangle=(bar.x, bar.y, bar.width, bar.height, 18),
                width=1,
            )

        def sync_bar(*_):
            bar_bg.pos, bar_bg.size = bar.pos, bar.size
            bar_line.rounded_rectangle = (bar.x, bar.y, bar.width, bar.height, 18)
        bar.bind(pos=sync_bar, size=sync_bar)

        scroller = ScrollView(do_scroll_x=True, do_scroll_y=False, bar_width=0)
        row = BoxLayout(size_hint_x=None, padding=[6, 0, 6, 0], spacing=2)
        row.bind(minimum_width=row.setter('width'))

        def tool_cell(widget, caption, width=66):
            cell = BoxLayout(orientation='vertical', size_hint=(None, 1), width=width,
                             padding=[0, 8, 0, 3], spacing=2)
            holder = AnchorLayout()
            widget.size_hint = (None, None)
            widget.size = (52, 38)
            holder.add_widget(widget)
            cell.add_widget(holder)
            cell.add_widget(Label(text=caption, font_size='11sp', color=TEXT_PRIMARY,
                                  size_hint_y=None, height=16))
            row.add_widget(cell)

        # Canva's mobile editor gives its main "Text" action a filled purple
        # rounded button; Draw and Highlight stay as plain icons.
        self.add_text_btn.background_color = (0, 0, 0, 0)
        self.add_text_btn.skip_theme = True
        tool_cell(self.add_text_btn, "Text", 72)
        text_holder = row.children[0].children[-1]
        with text_holder.canvas.before:
            Color(*CANVA_PURPLE)
            text_pill = RoundedRectangle(radius=[19])

        def place_text_pill(*_):
            text_pill.size = (52, 38)
            text_pill.pos = (text_holder.center_x - 26, text_holder.center_y - 19)
        text_holder.bind(pos=place_text_pill, size=place_text_pill)
        place_text_pill()
        tool_cell(self.draw_btn, "Draw", 72)
        tool_cell(self.highlight_btn, "Highlight", 72)
        scroller.add_widget(row)
        bar.add_widget(scroller)
        self.tool_bar = bar

        # ---- page navigation row + page "canvas" -----------------------------
        self.page_area.padding = [10, 8, 10, 4]
        self.root_layout.add_widget(header)
        self.root_layout.add_widget(self.page_area)
        self.root_layout.add_widget(self.bottom_bar)
        self.root_layout.add_widget(bar)

    # ------------------------------------------------------------- lifecycle

    def on_pre_enter(self, *args):
        Window.bind(on_key_down=self._on_key_down)

    def on_leave(self, *args):
        Window.unbind(on_key_down=self._on_key_down)
        if self.draw_tool.is_active():
            self.draw_tool.close()
        if self.annotation.mode == 'text':
            self._finish_text_editing()
        self._flush_annotation_save()
        self._close_sidebar()
        self._close_document()

    def _on_key_down(self, window, key, scancode, codepoint, modifiers):
        if (
            self.annotation.mode is not None
            or self.text_edit_overlay.focus
            or self.text_tool.is_active()
        ):
            return False  # arrows move the caret / must not flip the page mid-edit
        if key in (275, 281):
            self.turn_page(1)
            return True
        if key in (276, 280):
            self.turn_page(-1)
            return True
        return False

    def _close_document(self):
        if self.doc is not None:
            try:
                self.doc.close()
            except Exception:
                Logger.debug("StudySphere: ignored error", exc_info=True)
                pass
        self.doc = None

    # ------------------------------------------------------------- loading

    def load_pdf(
        self, book, class_num, subject_name, start_page=0, chapter_title="",
        pdf_override=None, back_screen='book_detail'
    ):
        if self.annotation.mode == 'text':
            self._finish_text_editing()
        if self.draw_tool.is_active():
            self.draw_tool.close()
        self._close_document()
        self._close_sidebar()
        self.annotation.set_mode(None)

        self.book = book or {}
        # pdf_override lets ChapterScreen point at one specific chapter file
        # for books stored as several standalone PDFs (no merged file/bookmarks).
        self.pdf_path = pdf_override or (self.book.get("pdf", "") or "")
        self.page_paths = [
            page_path for page_path in self.book.get("pages", [])
            if os.path.isfile(page_path)
        ]
        self.class_num = class_num
        self.subject_name = subject_name
        self.chapter_title = chapter_title
        self.back_screen = back_screen
        self.page_index = max(0, int(start_page))
        title = self.book.get("title", "Textbook")
        self.title_label.text = chapter_title or title
        if not self.pdf_path and not self.page_paths:
            self._show_status(
                "This book is not downloaded yet.\n\n"
                f"Paste its folder into:\nAssets/Books/Class {class_num}/\n"
                f"(for example \"{subject_name} - {title}\")."
            )
            return

        if self.page_paths:
            self.page_count = len(self.page_paths)
            self._show_viewer()
            self.render_page()
            return

        if not self.pdf_path or not os.path.isfile(self.pdf_path):
            self._show_status("The PDF file for this book was not found.")
            return

        if not HAS_FITZ:
            self._show_status(
                "PyMuPDF is not installed, so pages cannot be shown inside the app.\n\n"
                "Run:  pip install pymupdf"
            )
            return

        try:
            self.doc = fitz.open(self.pdf_path)
            self.page_count = self.doc.page_count
        except Exception as error:
            self._show_status(f"Could not open this PDF.\n\n{error}")
            return

        self._show_viewer()
        self.render_page()

    def _show_status(self, message):
        self.page_area.clear_widgets()
        self.status_label.text = message
        self.page_area.add_widget(self.status_label)
        self.page_count = 0
        for widget in self._nav_widgets:
            widget.disabled = True

    def _show_viewer(self):
        self.page_area.clear_widgets()
        self.page_area.add_widget(self.page_stage)
        for widget in self._nav_widgets:
            widget.disabled = False
        self._refresh_page_strip()

    def _page_thumbnail_path(self, index):
        if self.page_paths:
            return self.page_paths[index]
        thumbnail_path = page_cache_path(self.pdf_path, index, 0.24)
        if not os.path.isfile(thumbnail_path):
            try:
                pixmap = self.doc[index].get_pixmap(
                    matrix=fitz.Matrix(0.38, 0.38), alpha=False,
                )
                pixmap.save(thumbnail_path)
            except Exception:
                Logger.debug("StudySphere: ignored error", exc_info=True)
                return ""
        return thumbnail_path

    def _refresh_page_strip(self):
        dots = getattr(self, "page_dots", None)
        if dots is not None:
            dots.update(self.page_index, self.page_count)

    def _open_thumbnail_page(self, page_index):
        if page_index == self.page_index:
            return
        if self.annotation.mode == 'text':
            self._finish_text_editing()
        direction = 1 if page_index > self.page_index else -1
        self.page_index = page_index
        self.render_page(slide_direction=direction)

    # ------------------------------------------------------------ rendering

    def render_page(self, slide_direction=0):
        if self.page_count == 0 or (self.doc is None and not self.page_paths):
            return

        self.page_index = max(0, min(self.page_index, self.page_count - 1))
        if self.page_paths:
            cache_file = self.page_paths[self.page_index]
        else:
            zoom = 1.0
            cache_file = page_cache_path(self.pdf_path, self.page_index, zoom)

            if not os.path.exists(cache_file):
                try:
                    page = self.doc[self.page_index]
                    matrix = fitz.Matrix(zoom * 1.6, zoom * 1.6)
                    pixmap = page.get_pixmap(matrix=matrix, alpha=False)
                    pixmap.save(cache_file)
                except Exception as error:
                    self._show_status(f"Could not render page {self.page_index + 1}.\n\n{error}")
                    return

        if slide_direction:
            self.viewer.transition_to(cache_file, direction=slide_direction)
        else:
            self.viewer.set_page(cache_file)

        self.set_live_scale(1.0)
        self._refresh_page_strip()

        self.text_tool.exit(discard_empty=False)
        self.annotation.set_mode(None)
        self._flush_annotation_save()
        self.annotation.load_strokes(load_page_annotations(
            self.book.get("title", ""), self.class_num, self.subject_name, self.page_index
        ))
        self._update_toolbar_state()

    def turn_page(self, step):
        if self.doc is None and not self.page_paths:
            return
        target = self.page_index + step
        if target < 0 or target >= self.page_count:
            return
        if self.annotation.mode == 'text':
            self._finish_text_editing()
        self.page_index = target
        self.render_page(slide_direction=1 if step > 0 else -1)

    def _go_back(self, *_args):
        if self.immersive:
            self._set_immersive(False)
        self._close_sidebar()
        self.manager.transition.direction = 'right'
        self.manager.current = self.back_screen

    # ------------------------------------------------------- pinch zoom

    def _sync_scale_origin(self, *_args):
        self._zoom_scale_instr.origin = self.viewer.center

    def _visible_page_bounds(self):
        image = getattr(self.viewer, "image", None)
        if image is None or not image.source:
            return self.page_stage.center_x, self.page_stage.center_y, self.page_stage.center_x, self.page_stage.center_y

        image_width, image_height = image.norm_image_size
        if image_width <= 0 or image_height <= 0:
            return self.page_stage.center_x, self.page_stage.center_y, self.page_stage.center_x, self.page_stage.center_y

        scale = self.live_scale
        width = image_width * scale
        height = image_height * scale
        center_x, center_y = self.viewer.center
        left = max(self.page_stage.x, center_x - width / 2)
        bottom = max(self.page_stage.y, center_y - height / 2)
        right = min(self.page_stage.right, center_x + width / 2)
        top = min(self.page_stage.top, center_y + height / 2)
        return left, bottom, max(left, right), max(bottom, top)

    def set_live_scale(self, value):
        self.live_scale = value
        # Annotations are not scaled with the page image, so hide them while
        # zoomed in rather than show them out of place.
        self.annotation.opacity = 1 if value <= 1.001 else 0
        self._zoom_scale_instr.x = value
        self._zoom_scale_instr.y = value
        self._zoom_scale_instr.origin = self.viewer.center
        self.pan_zoom(0, 0)

    def zoom_step(self, direction):
        self.set_live_scale(stepped_zoom(self.live_scale, direction))

    def pan_zoom(self, dx, dy):
        """Drag the zoomed page (kept inside the page area); reset at 100%."""
        scale = self.live_scale
        if scale <= 1.001:
            self.zoom_pan = [0.0, 0.0]
        else:
            limit_x = (scale - 1) * self.viewer.width / 2
            limit_y = (scale - 1) * self.viewer.height / 2
            self.zoom_pan = [
                max(-limit_x, min(limit_x, self.zoom_pan[0] + dx)),
                max(-limit_y, min(limit_y, self.zoom_pan[1] + dy)),
            ]
        self._zoom_pan_instr.xy = self.zoom_pan

    # ------------------------------------------------------------- home

    def _go_home(self, *_args):
        if self.immersive:
            self._set_immersive(False)
        self.manager.transition.direction = 'right'
        self.manager.current = 'choose_board'

    # ---------------------------------------------------------- fullscreen

    def _toggle_fullscreen(self, *_args):
        self._set_immersive(not self.immersive)

    def _set_immersive(self, on):
        """Hide every reader control except the back button in fullscreen."""
        self.immersive = on
        try:
            Window.fullscreen = on
        except Exception:
            Logger.debug("StudySphere: ignored error", exc_info=True)
            pass  # not every platform allows toggling real window fullscreen

        # Collapse (rather than just hide) the rows that surround the page,
        # so the page image actually grows to fill the freed-up space.
        self.title_label.height = 0 if on else 22
        self.title_label.opacity = 0 if on else 1
        self.tool_bar.height = 0 if on else self._toolbar_h
        self.tool_bar.opacity = 0 if on else 1
        self.tool_bar.disabled = on
        self.bottom_bar.height = 0 if on else PAGE_DOTS_H
        self.bottom_bar.opacity = 0 if on else 1
        self.bottom_bar.disabled = on
        self.home_btn.opacity = 0 if on else 1
        self.home_btn.disabled = on
        self.fullscreen_btn.opacity = 0 if on else 1
        self.fullscreen_btn.disabled = on
        if on:
            self._close_sidebar()

    # ------------------------------------------------------------- sidebar

    def _toggle_sidebar(self, *_args):
        if self.sidebar_panel.parent:
            self._close_sidebar()
        else:
            self._open_sidebar()

    def _open_sidebar(self):
        self._populate_sidebar()
        if not self.sidebar_panel.parent:
            self.add_widget(self.sidebar_panel)

    def _close_sidebar(self):
        if self.sidebar_panel.parent:
            self.remove_widget(self.sidebar_panel)

    def _populate_sidebar(self):
        self.sidebar_list.clear_widgets()
        chapters = read_pdf_outline(self.pdf_path, self.page_count)
        if not chapters:
            message = Label(
                text="No chapter bookmarks in this book.", font_size='13sp', color=TEXT_MUTED,
                size_hint_y=None, height=60, halign='center', valign='middle'
            )
            message.bind(size=message.setter('text_size'))
            self.sidebar_list.add_widget(message)
            return
        for title, page_number in chapters:
            btn = Button(
                text=title, size_hint_y=None, height=44, background_normal='',
                background_color=CARD_BG, color=TEXT_PRIMARY, halign='left', valign='middle',
                font_size='14sp'
            )
            btn.bind(size=lambda inst, val: setattr(inst, 'text_size', (val[0] - 16, None)))
            btn.bind(on_release=lambda _b, p=page_number: self._jump_from_sidebar(p))
            self.sidebar_list.add_widget(btn)

    def _jump_from_sidebar(self, page_number):
        self._close_sidebar()
        self.page_index = max(0, min(int(page_number) - 1, self.page_count - 1))
        self.render_page()

    # -------------------------------------------------------- color pickers

    def _build_color_dropdown(self, base_colors, on_pick):
        """Create Canva's floating horizontal swatch palette and custom picker."""
        has_size = base_colors is HIGHLIGHT_COLORS
        has_settings = base_colors is DRAW_COLORS
        palette_width = len(base_colors) * 44 + 54 + (56 if has_size else 0) + (48 if has_settings else 0) + 18
        dropdown = DropDown(auto_width=False, width=palette_width)
        dropdown.container.cols = len(base_colors) + 1 + int(has_size) + int(has_settings)
        dropdown.container.spacing = 2
        dropdown.container.padding = (4, 4)

        if has_size:
            size_btn = Button(
                text=f"{self.highlight_width}px", size_hint=(None, None),
                size=(54, 44), background_normal='', background_down='',
                background_color=(0.95, 0.94, 0.98, 1), color=CANVA_PURPLE,
                bold=True, font_size='11sp',
            )
            def open_size_picker(*_events):
                slider = Slider(min=1, max=10, step=1, value=self.highlight_width)
                value = Label(text=f"{self.highlight_width}px", size_hint_y=None, height=24)
                slider.bind(value=lambda _slider, v: setattr(value, 'text', f"{int(v)}px"))
                panel = BoxLayout(orientation='vertical', spacing=8, padding=12)
                panel.add_widget(value)
                panel.add_widget(slider)
                apply = Button(
                    text="Apply", size_hint_y=None, height=42,
                    background_normal='', background_color=CANVA_PURPLE,
                    color=(1, 1, 1, 1), bold=True,
                )
                panel.add_widget(apply)
                size_popup = Popup(title="Highlight size", content=panel, size_hint=(0.82, 0.3))
                def set_size(*_):
                    self.highlight_width = int(round(slider.value))
                    size_btn.text = f"{self.highlight_width}px"
                    if self.annotation.mode == 'highlight':
                        self.annotation.set_mode('highlight', width=self.highlight_width)
                    size_popup.dismiss()
                apply.bind(on_release=set_size)
                size_popup.open()
            size_btn.bind(on_release=open_size_picker)
            dropdown.add_widget(size_btn)

        for name, color in base_colors:
            swatch = Button(
                text="", size_hint=(None, None), size=(44, 44),
                background_normal='', background_down='',
                background_color=(1, 1, 1, 1),
            )
            with swatch.canvas.after:
                Color(*BORDER_COLOR)
                border_disc = Ellipse(pos=(swatch.x + 7, swatch.y + 7), size=(30, 30))
                Color(*color)
                disc = Ellipse(pos=(swatch.x + 8, swatch.y + 8), size=(28, 28))
            def place_disc(widget, _value, ellipse=disc, outline=border_disc):
                outline.pos = (widget.x + 7, widget.y + 7)
                ellipse.pos = (widget.x + 8, widget.y + 8)
            swatch.bind(pos=place_disc, size=place_disc)
            swatch.bind(on_release=lambda _b, c=color: (on_pick(c), dropdown.dismiss()))
            dropdown.add_widget(swatch)

        if has_settings:
            settings_btn = Button(
                text="•••", size_hint=(None, None), size=(48, 44),
                background_normal='', background_down='',
                background_color=(0.95, 0.94, 0.98, 1), color=CANVA_PURPLE,
                bold=True, font_size='14sp',
            )
            settings_btn.bind(on_release=lambda *_: (dropdown.dismiss(), self._open_draw_settings()))
            dropdown.add_widget(settings_btn)

        add_btn = TTButton(
            text="+", size_hint=(None, None), size=(54, 44),
            background_normal='', background_down='',
            background_color=(0.95, 0.94, 0.98, 1),
            color=CANVA_PURPLE, bold=True, font_size='24sp',
        )

        def _open_picker(_btn):
            dropdown.dismiss()
            picker = HSVColorPicker(color=(1, 1, 1, 1))
            content = BoxLayout(orientation='vertical', spacing=8, padding=10)
            content.add_widget(picker)
            confirm_btn = Button(
                text="Use colour", size_hint_y=None, height=44, background_normal='',
                background_color=CANVA_PURPLE, color=(1, 1, 1, 1), bold=True
            )
            content.add_widget(confirm_btn)
            popup = Popup(title="Choose a colour", content=content, size_hint=(0.85, 0.85))
            confirm_btn.bind(on_release=lambda *_: (on_pick(tuple(picker.color)), popup.dismiss()))
            popup.open()

        add_btn.bind(on_release=_open_picker)
        dropdown.add_widget(add_btn)
        return dropdown

    # ------------------------------------------------------- annotation UI

    def _activate_highlight(self, color):
        self.annotation.set_mode(
            'highlight',
            color=(color[0], color[1], color[2], 0.35),
            width=self.highlight_width,
        )
        self._update_toolbar_state()

    def _activate_draw(self, color):
        self.draw_color = (color[0], color[1], color[2], 1)
        self.annotation.set_mode(
            'draw',
            color=(*self.draw_color[:3], self.draw_opacity),
            width=self.draw_width,
        )
        self._update_toolbar_state()

    def _open_draw_settings(self, *_args):
        background = (0.96, 0.96, 0.96, 1)
        text_color = (0.12, 0.12, 0.12, 1)
        rgb = [round(component * 255) for component in self.draw_color[:3]]
        initial_hsv = colorsys.rgb_to_hsv(*(component / 255 for component in rgb))
        spectrum = ColorSpectrum()
        spectrum.hue = initial_hsv[0]
        spectrum.saturation = initial_hsv[1]
        value_strip = ColorValueStrip()
        value_strip.hue = initial_hsv[0]
        value_strip.value = initial_hsv[2]
        spectrum._sync()
        value_strip._redraw()

        root = BoxLayout(orientation='vertical', spacing=0, padding=0)
        with root.canvas.before:
            Color(*background)
            root_bg = Rectangle(pos=root.pos, size=root.size)
        root.bind(
            pos=lambda _widget, value: setattr(root_bg, 'pos', value),
            size=lambda _widget, value: setattr(root_bg, 'size', value),
        )
        main = BoxLayout(
            orientation='vertical', size_hint_y=None,
            padding=[16, 10, 16, 10], spacing=8,
        )
        main.bind(minimum_height=main.setter('height'))
        with main.canvas.before:
            Color(*background)
            main_bg = Rectangle(pos=main.pos, size=main.size)
        main.bind(
            pos=lambda _widget, value: setattr(main_bg, 'pos', value),
            size=lambda _widget, value: setattr(main_bg, 'size', value),
        )
        color_palette = BoxLayout(
            orientation='vertical', size_hint_y=None, padding=[0, cm(1.5), 0, 0],
            spacing=cm(1),
        )
        color_palette.bind(minimum_height=color_palette.setter('height'))
        color_row = BoxLayout(orientation='horizontal', spacing=12, size_hint_y=None, height=224)
        spectrum.size_hint = (1, 1)
        color_row.add_widget(spectrum)
        preview = ColorSquareButton(
            text="", size_hint=(None, 1), width=44,
            background_color=(*self.draw_color[:3], 1),
        )
        color_row.add_widget(preview)
        value_strip.size_hint = (None, 1)
        value_strip.width = 18
        color_row.add_widget(value_strip)

        side = BoxLayout(
            orientation='vertical', size_hint_x=None, width=172,
            padding=[0, 0, 0, cm(0.8)], spacing=4,
        )
        hex_input = TextInput(
            text="#" + "".join(f"{channel:02X}" for channel in rgb),
            multiline=False, size_hint_y=None, height=30, font_size='12sp',
            background_normal='', background_color=(1, 1, 1, 1),
            foreground_color=text_color, cursor_color=ACCENT_TEAL, padding=[7, 5, 7, 4],
        )
        side.add_widget(hex_input)
        mode_spinner = ThemedSpinner(
            text="RGB", values=("RGB",), size_hint_y=None, height=30,
            background_normal='', background_color=(1, 1, 1, 1),
            color=text_color, font_size='12sp',
        )
        side.add_widget(mode_spinner)
        channel_inputs = []
        for label_text, index in (("Red", 0), ("Green", 1), ("Blue", 2)):
            channel_row = BoxLayout(size_hint_y=None, height=32, spacing=6)
            field = TextInput(
                text=str(rgb[index]), input_filter='int', multiline=False,
                size_hint_x=None, width=76, halign='center',
                background_normal='atlas://data/images/defaulttheme/textinput',
                background_active='atlas://data/images/defaulttheme/textinput_active',
                background_color=(1, 1, 1, 1),
                foreground_color=(0, 0, 0, 1), cursor_color=ACCENT_TEAL,
                padding=[5, 5, 5, 4], font_size='14sp',
            )
            channel_row.add_widget(field)
            channel_row.add_widget(Label(
                text=label_text, size_hint_x=None, width=56, color=(0, 0, 0, 1),
                font_size='13sp', bold=True, halign='left'
            ))
            side.add_widget(channel_row)
            channel_inputs.append(field)
        color_row.add_widget(side)
        color_palette.add_widget(color_row)

        syncing = {"active": False}

        def update_from_rgb():
            color = tuple(channel / 255 for channel in rgb)
            hue, saturation, value = colorsys.rgb_to_hsv(*color)
            syncing["active"] = True
            spectrum.hue = hue
            spectrum.saturation = saturation
            value_strip.hue = hue
            value_strip.value = value
            spectrum._sync()
            value_strip._redraw()
            preview.background_color = (*color, 1)
            hex_input.text = "#" + "".join(f"{channel:02X}" for channel in rgb)
            for field, channel in zip(channel_inputs, rgb):
                field.text = str(channel)
            syncing["active"] = False

        def update_from_field():
            if syncing["active"]:
                return
            rgb[:] = [
                min(255, int(field.text)) if field.text.isdigit() else 0
                for field in channel_inputs
            ]
            update_from_rgb()

        def update_from_hex(*_args):
            value = hex_input.text.strip().lstrip("#")
            if len(value) == 6 and all(char in "0123456789abcdefABCDEF" for char in value):
                rgb[:] = [int(value[index:index + 2], 16) for index in (0, 2, 4)]
                update_from_rgb()

        def update_from_spectrum(*_args):
            value_strip.hue = spectrum.hue
            value_strip._redraw()
            color = colorsys.hsv_to_rgb(spectrum.hue, spectrum.saturation, value_strip.value)
            rgb[:] = [round(component * 255) for component in color]
            update_from_rgb()

        def update_from_value(*_args):
            color = colorsys.hsv_to_rgb(spectrum.hue, spectrum.saturation, value_strip.value)
            rgb[:] = [round(component * 255) for component in color]
            update_from_rgb()

        spectrum.on_color = update_from_spectrum
        value_strip.on_color = update_from_value
        for field in channel_inputs:
            field.bind(on_text_validate=lambda *_: update_from_field())
            field.bind(focus=lambda _field, focused: None if focused else update_from_field())
        hex_input.bind(on_text_validate=update_from_hex)
        hex_input.bind(focus=lambda _field, focused: None if focused else update_from_hex())

        palette_row = BoxLayout(orientation='horizontal', size_hint_y=None, height=124)
        basic_section = BoxLayout(orientation='vertical', spacing=4)
        basic_section.add_widget(Label(
            text="Basic colors", size_hint_y=None, height=20, color=text_color,
            font_size='12sp', halign='left'
        ))
        basic_colors = [
            colorsys.hsv_to_rgb(hue / 12, saturation, brightness)
            for saturation, brightness in ((0.48, 1.0), (0.78, 0.88), (0.58, 0.62), (0.72, 0.38))
            for hue in range(12)
        ]
        basic_grid = GridLayout(
            cols=12, spacing=4, size_hint_y=None, height=4 * 20 + 3 * 4,
            row_default_height=20, row_force_default=True,
        )
        for color in basic_colors:
            swatch = ColorSquareButton(
                text="", size_hint=(1, None), height=20,
                background_color=(*color, 1),
            )
            swatch.bind(on_release=lambda _button, value=color: (
                rgb.__setitem__(slice(None), [round(component * 255) for component in value]),
                update_from_rgb(),
            ))
            basic_grid.add_widget(swatch)
        basic_section.add_widget(basic_grid)
        palette_row.add_widget(basic_section)
        color_palette.add_widget(palette_row)
        main.add_widget(color_palette)

        tools_row = BoxLayout(size_hint_y=None, height=36, spacing=8)
        brush_size = Slider(min=1, max=15, value=self.draw_width, step=1)
        eraser_size = Slider(min=1, max=15, value=self.erase_width, step=1)
        brush_value = Label(
            text=str(round(brush_size.value)), size_hint_x=None, width=24,
            color=text_color, font_size='11sp'
        )
        eraser_value = Label(
            text=str(round(eraser_size.value)), size_hint_x=None, width=24,
            color=text_color, font_size='11sp'
        )
        brush_size.bind(value=lambda _slider, value: setattr(brush_value, 'text', str(round(value))))
        eraser_size.bind(value=lambda _slider, value: setattr(eraser_value, 'text', str(round(value))))
        tools_row.add_widget(Label(text="Brush", size_hint_x=None, width=42, color=text_color, font_size='11sp'))
        tools_row.add_widget(brush_size)
        tools_row.add_widget(brush_value)
        tools_row.add_widget(Label(text="Erase", size_hint_x=None, width=42, color=text_color, font_size='11sp'))
        tools_row.add_widget(eraser_size)
        tools_row.add_widget(eraser_value)
        main.add_widget(tools_row)

        intensity_row = BoxLayout(size_hint_y=None, height=36, spacing=8)
        intensity_row.add_widget(Label(
            text="Color intensity", size_hint_x=None, width=92,
            color=text_color, font_size='11sp'
        ))
        opacity_slider = Slider(min=0.15, max=1, value=self.draw_opacity, step=0.05)
        opacity_value = Label(
            text=f"{round(self.draw_opacity * 100)}%", size_hint_x=None,
            width=38, color=text_color, font_size='11sp'
        )
        opacity_slider.bind(
            value=lambda _slider, value: setattr(opacity_value, 'text', f"{round(value * 100)}%")
        )
        intensity_row.add_widget(opacity_slider)
        intensity_row.add_widget(opacity_value)
        main.add_widget(intensity_row)

        tools_actions = BoxLayout(size_hint_y=None, height=36, spacing=6)
        with tools_actions.canvas.before:
            Color(*background)
            actions_bg = Rectangle(pos=tools_actions.pos, size=tools_actions.size)
        tools_actions.bind(
            pos=lambda _widget, value: setattr(actions_bg, 'pos', value),
            size=lambda _widget, value: setattr(actions_bg, 'size', value),
        )
        brush_btn = RoundedActionButton(
            text="Brush mode", size_hint_x=None, width=84,
            background_color=CANVA_PURPLE, color=(1, 1, 1, 1), font_size='11sp'
        )
        eraser_btn = RoundedActionButton(
            text="Eraser", size_hint_x=None, width=62,
            background_color=BUTTON_BG, color=TEXT_PRIMARY, font_size='11sp'
        )
        clear_btn = RoundedActionButton(
            text="Clear", size_hint_x=None, width=48,
            background_color=ACCENT_CORAL, color=TEXT_PRIMARY, font_size='11sp'
        )
        cancel_btn = RoundedActionButton(
            text="Cancel", size_hint_x=None, width=66,
            background_color=(1, 1, 1, 1), color=text_color,
        )
        ok_btn = RoundedActionButton(
            text="OK", size_hint_x=None, width=66,
            background_color=CANVA_PURPLE, color=(1, 1, 1, 1),
        )
        tools_actions.add_widget(brush_btn)
        tools_actions.add_widget(eraser_btn)
        tools_actions.add_widget(clear_btn)
        tools_actions.add_widget(Widget())
        tools_actions.add_widget(cancel_btn)
        tools_actions.add_widget(ok_btn)

        root.add_widget(main)
        root.add_widget(tools_actions)

        popup = Popup(
            title="Edit colors", title_color=text_color, title_size='18sp',
            content=root, size_hint=(0.96, 0.94),
            background_color=(0.96, 0.96, 0.96, 1),
            separator_height=0,
        )

        def apply_settings(*_events):
            self.draw_width = round(brush_size.value)
            self.erase_width = round(eraser_size.value)
            self.draw_opacity = opacity_slider.value
            self._activate_draw(tuple(channel / 255 for channel in rgb))
            popup.dismiss()

        def activate_eraser(*_events):
            self.erase_width = round(eraser_size.value)
            self.draw_width = round(brush_size.value)
            self.draw_opacity = opacity_slider.value
            self._activate_eraser()
            popup.dismiss()

        def activate_brush(*_events):
            apply_settings()

        def confirm_clear(*_events):
            popup.dismiss()
            self._confirm_clear_annotations()

        ok_btn.bind(on_release=apply_settings)
        cancel_btn.bind(on_release=popup.dismiss)
        brush_btn.bind(on_release=activate_brush)
        eraser_btn.bind(on_release=activate_eraser)
        clear_btn.bind(on_release=confirm_clear)
        popup.open()

    def _activate_eraser(self, *_args):
        self.annotation.set_mode('erase', width=self.erase_width)
        self._update_toolbar_state()

    def _confirm_clear_annotations(self, *_args):
        confirm_content = BoxLayout(orientation='vertical', spacing=12, padding=14)
        confirm_content.add_widget(Label(
            text="Delete all annotations on this page?",
            color=TEXT_PRIMARY, halign='center', valign='middle'
        ))
        confirm_actions = BoxLayout(size_hint_y=None, height=42, spacing=8)
        cancel_btn = RoundedActionButton(
            text="Cancel", background_color=BUTTON_BG, color=TEXT_PRIMARY
        )
        delete_btn = RoundedActionButton(
            text="Delete everything", background_color=ACCENT_CORAL,
            color=TEXT_PRIMARY, bold=True
        )
        confirm_actions.add_widget(cancel_btn)
        confirm_actions.add_widget(delete_btn)
        confirm_content.add_widget(confirm_actions)
        confirm_popup = Popup(
            title="Clear page annotations", content=confirm_content,
            size_hint=(0.82, 0.32), background_color=PAGE_BG,
            separator_color=ACCENT_CORAL
        )
        cancel_btn.bind(on_release=confirm_popup.dismiss)

        def delete_annotations(*_args):
            self.annotation.clear_strokes()
            if self.draw_tool.is_active():
                self.draw_tool._history_changed()  # stay in the Draw bar, like Canva
            else:
                self.annotation.set_mode(None)
                self._update_toolbar_state()
            confirm_popup.dismiss()

        delete_btn.bind(on_release=delete_annotations)
        confirm_popup.open()


    def _build_text_context_toolbar(self):
        self.text_context_toolbar = BoxLayout(
            orientation='vertical', size_hint=(None, None),
            width=620, height=84, spacing=3, padding=4,
            opacity=0, disabled=True,
        )
        with self.text_context_toolbar.canvas.before:
            self._text_context_color = Color(*CARD_BG)
            self._text_context_background = RoundedRectangle(
                pos=self.text_context_toolbar.pos,
                size=self.text_context_toolbar.size,
                radius=[8],
            )
        self.text_context_toolbar.bind(
            pos=lambda _widget, value: setattr(self._text_context_background, 'pos', value),
            size=lambda _widget, value: setattr(self._text_context_background, 'size', value),
        )

        font_row = BoxLayout(
            orientation='horizontal', size_hint_y=None, height=34, spacing=4,
            size_hint_x=None, width=660,
        )
        self.text_font_spinner = ThemedSpinner(
            text="Canva Sans", values=TEXT_FONT_FAMILIES,
            size_hint=(None, 1), width=96,
        )
        font_row.add_widget(self.text_font_spinner)
        self.text_style_preset_spinner = ThemedSpinner(
            text="Custom", values=("Custom", *TEXT_STYLE_PRESETS),
            size_hint=(None, 1), width=132,
        )
        font_row.add_widget(self.text_style_preset_spinner)
        self.text_size_minus = RoundedActionButton(
            text="\u2212", size_hint=(None, 1), width=30,
            background_color=BUTTON_BG, color=TEXT_PRIMARY,
        )
        self.text_size_value = Label(
            text="18", size_hint=(None, 1), width=30, color=TEXT_PRIMARY,
        )
        self.text_size_plus = RoundedActionButton(
            text="+", size_hint=(None, 1), width=30,
            background_color=BUTTON_BG, color=TEXT_PRIMARY,
        )
        font_row.add_widget(self.text_size_minus)
        font_row.add_widget(self.text_size_value)
        font_row.add_widget(self.text_size_plus)
        self.text_color_button = RoundedActionButton(
            text="A", size_hint=(None, 1), width=34,
            background_color=BUTTON_BG, color=TEXT_PRIMARY, bold=True,
        )
        font_row.add_widget(self.text_color_button)
        self.text_style_toggles = {}
        for key, caption, kwargs in (
            ("bold", "B", {"bold": True}),
            ("italic", "I", {"italic": True}),
            ("underline", "U", {}),
            ("strikethrough", "S", {}),
        ):
            toggle = ToggleButton(
                text=caption, size_hint=(None, 1), width=32,
                background_normal='', background_down='',
                background_color=BUTTON_BG, color=TEXT_PRIMARY, **kwargs,
            )
            self.text_style_toggles[key] = toggle
            font_row.add_widget(toggle)
        self.text_bullet_toggle = ToggleButton(
            text="\u2022 List", size_hint=(None, 1), width=54,
            background_normal='', background_down='',
            background_color=BUTTON_BG, color=TEXT_PRIMARY,
        )
        font_row.add_widget(self.text_bullet_toggle)
        self.text_alignment_button = RoundedActionButton(
            text="Align: Left", size_hint=(None, 1), width=78,
            background_color=BUTTON_BG, color=TEXT_PRIMARY,
            font_size='11sp',
        )
        font_row.add_widget(self.text_alignment_button)
        self.text_spacing_spinner = ThemedSpinner(
            text="1.0", values=("1.0", "1.2", "1.5", "2.0"),
            size_hint=(None, 1), width=62,
        )
        font_row.add_widget(self.text_spacing_spinner)
        font_scroll = ScrollView(
            size_hint=(1, None), height=35, do_scroll_x=True, do_scroll_y=False,
            bar_width=0,
        )
        font_scroll.add_widget(font_row)
        self.text_context_toolbar.add_widget(font_scroll)

        action_row = BoxLayout(
            orientation='horizontal', size_hint_y=None, height=34, spacing=4,
            size_hint_x=None, width=740,
        )
        self.text_inline_input = TextInput(
            text="", hint_text="Edit text", multiline=True,
            size_hint=(None, 1), width=150, font_size='12sp',
            padding=[6, 4], background_color=PAGE_INPUT_BG,
            foreground_color=TEXT_PRIMARY, cursor_color=ACCENT_TEAL,
        )
        action_row.add_widget(self.text_inline_input)
        self.text_case_button = RoundedActionButton(
            text="aA", size_hint=(None, 1), width=38,
            background_color=BUTTON_BG, color=TEXT_PRIMARY,
        )
        action_row.add_widget(self.text_case_button)
        self.text_width_button = RoundedActionButton(
            text="Width", size_hint=(None, 1), width=50,
            background_color=BUTTON_BG, color=TEXT_PRIMARY, font_size='10sp',
        )
        action_row.add_widget(self.text_width_button)
        for name, caption, width in (
            ("rotate_left", "\u21ba", 32),
            ("rotate_right", "\u21bb", 32),
            ("comment", "Comment", 60),
            ("lock", "Lock", 44),
            ("duplicate", "Copy", 42),
            ("delete", "Delete", 48),
            ("more", "More", 44),
        ):
            button = RoundedActionButton(
                text=caption, size_hint=(None, 1), width=width,
                background_color=ACCENT_CORAL if name == "delete" else BUTTON_BG,
                color=TEXT_PRIMARY, font_size='10sp',
            )
            setattr(self, f"text_{name}_button", button)
            action_row.add_widget(button)
        action_scroll = ScrollView(
            size_hint=(1, None), height=35, do_scroll_x=True, do_scroll_y=False,
            bar_width=0,
        )
        action_scroll.add_widget(action_row)
        self.text_context_toolbar.add_widget(action_scroll)
        self.page_stage.add_widget(self.text_context_toolbar)
        self.page_stage.bind(
            pos=self._refresh_text_context_toolbar,
            size=self._refresh_text_context_toolbar,
        )

        self._text_color_dropdown = self._build_color_dropdown(
            TEXT_COLORS, self._set_selected_text_color,
        )
        self._text_more_dropdown = DropDown(auto_width=False, width=160)
        for caption, action in (
            ("Bring to front", lambda index: self.annotation.reorder_text_stroke(index, True)),
            ("Send to back", lambda index: self.annotation.reorder_text_stroke(index, False)),
            ("Remove comment", self._remove_selected_text_comment),
        ):
            option = RoundedActionButton(
                text=caption, size_hint_y=None, height=36,
                background_color=BUTTON_BG, color=TEXT_PRIMARY,
                font_size='11sp',
            )
            option.bind(on_release=lambda _button, callback=action: (
                self._text_more_dropdown.dismiss(),
                callback(self.annotation._selected_text_index),
                self._refresh_text_context_toolbar(),
            ))
            self._text_more_dropdown.add_widget(option)

        self.text_color_button.bind(
            on_release=lambda *_: self._text_color_dropdown.open(self.text_color_button)
        )
        self.text_font_spinner.bind(text=lambda _spinner, value: self._update_selected_text({"font_family": value}))
        self.text_style_preset_spinner.bind(
            text=lambda _spinner, value: self._apply_selected_text_preset(value)
        )
        self.text_spacing_spinner.bind(text=lambda _spinner, value: self._update_selected_text({"line_spacing": float(value)}))
        self.text_size_minus.bind(on_release=lambda *_: self._change_selected_text_size(-2))
        self.text_size_plus.bind(on_release=lambda *_: self._change_selected_text_size(2))
        self.text_alignment_button.bind(on_release=lambda *_: self._cycle_text_alignment())
        self.text_case_button.bind(on_release=lambda *_: self._change_selected_text_case())
        self.text_width_button.bind(on_release=lambda *_: self._cycle_text_width())
        def bind_style_toggle(toggle, key):
            def update_style(_toggle, state):
                toggle.background_color = CANVA_PURPLE if state == 'down' else BUTTON_BG
                toggle.color = (1, 1, 1, 1) if state == 'down' else TEXT_PRIMARY
                if not self._syncing_text_context:
                    self._update_selected_text({key: state == 'down'})
            toggle.bind(state=update_style)

        for key, toggle in self.text_style_toggles.items():
            bind_style_toggle(toggle, key)
        bind_style_toggle(self.text_bullet_toggle, "bullet")
        self.text_inline_input.bind(focus=self._on_inline_text_focus)
        self.text_inline_input.bind(text=self._on_inline_text_changed)
        self.text_rotate_left_button.bind(on_release=lambda *_: self._rotate_selected_text(-15))
        self.text_rotate_right_button.bind(on_release=lambda *_: self._rotate_selected_text(15))
        self.text_comment_button.bind(on_release=lambda *_: self._open_selected_comment())
        self.text_lock_button.bind(on_release=lambda *_: self._toggle_selected_text_lock())
        self.text_duplicate_button.bind(on_release=lambda *_: self._duplicate_selected_text())
        self.text_delete_button.bind(on_release=lambda *_: self._delete_selected_text())
        self.text_more_button.bind(on_release=lambda *_: self._text_more_dropdown.open(self.text_more_button))

        self.text_context_toolbar.clear_widgets()
        self.text_context_toolbar.orientation = 'horizontal'
        self.text_context_toolbar.width = 160
        self.text_context_toolbar.height = 42
        self.text_context_toolbar.spacing = 4
        self.text_context_toolbar.padding = (6, 4)
        self.text_context_toolbar.canvas.before.clear()
        with self.text_context_toolbar.canvas.before:
            Color(1, 1, 1, 1)
            self._text_context_background = RoundedRectangle(
                pos=self.text_context_toolbar.pos,
                size=self.text_context_toolbar.size,
                radius=[21],
            )
            Color(0.88, 0.88, 0.91, 1)
            self._text_context_border = Line(
                rounded_rectangle=(
                    *self.text_context_toolbar.pos,
                    *self.text_context_toolbar.size,
                    21,
                ),
                width=1,
            )
        self.text_context_toolbar.bind(
            pos=lambda _widget, value: (
                setattr(self._text_context_background, "pos", value),
                setattr(
                    self._text_context_border, "rounded_rectangle",
                    (*value, *self.text_context_toolbar.size, 21),
                ),
            ),
            size=lambda _widget, value: (
                setattr(self._text_context_background, "size", value),
                setattr(
                    self._text_context_border, "rounded_rectangle",
                    (*self.text_context_toolbar.pos, *value, 21),
                ),
            ),
        )
        self._context_comment_button = IconTap(
            kind="comment", color=(0.12, 0.12, 0.14, 1), size_hint=(1, 1),
        )
        self._context_duplicate_button = IconTap(
            kind="duplicate", color=(0.12, 0.12, 0.14, 1), size_hint=(1, 1),
        )
        self._context_delete_button = IconTap(
            kind="trash", color=(0.78, 0.16, 0.16, 1), size_hint=(1, 1),
        )
        self._context_more_button = IconTap(
            kind="more", color=(0.12, 0.12, 0.14, 1), size_hint=(1, 1),
        )
        for context_button in (
            self._context_comment_button, self._context_duplicate_button,
            self._context_delete_button, self._context_more_button,
        ):
            self.text_context_toolbar.add_widget(context_button)
        self._context_comment_button.bind(
            on_release=lambda *_: self._open_selected_comment()
        )
        self._context_duplicate_button.bind(
            on_release=lambda *_: self._duplicate_selected_text()
        )
        self._context_delete_button.bind(
            on_release=lambda *_: self._delete_selected_text()
        )
        self._context_more_button.bind(
            on_release=lambda *_: self._text_more_dropdown.open(self._context_more_button)
        )

        self.text_edit_overlay = TextInput(
            text="", multiline=True, size_hint=(None, None),
            background_normal="", background_active="",
            background_color=(1, 1, 1, 0),
            foreground_color=(0.05, 0.05, 0.08, 1),
            cursor_color=ACCENT_TEAL, padding=(2, 1),
            opacity=0, disabled=True,
        )
        self.text_edit_overlay.bind(text=self._on_page_text_changed)
        self.text_edit_overlay.bind(focus=self._on_page_text_focus)
        self.page_stage.add_widget(self.text_edit_overlay)
        self.page_stage.remove_widget(self.text_context_toolbar)
        self.page_stage.add_widget(self.text_context_toolbar)
        self.text_context_toolbar.bind(
            pos=self._refresh_text_context_toolbar,
            size=self._refresh_text_context_toolbar,
        )
        self._syncing_text_context = False
        self._inline_text_snapshot = None


    def _open_text_format_popup(self, *_args):
        if getattr(self, "_text_format_popup", None):
            if self._text_format_popup.parent is not None:
                self._text_format_popup.parent.remove_widget(
                    self._text_format_popup
                )

        self.annotation.set_mode('text')
        self._update_toolbar_state()
        page_left, page_bottom, page_right, page_top = (
            self.annotation._page_bounds()
        )
        if page_right <= page_left or page_top <= page_bottom:
            return
        selected_index = self.annotation._selected_text_index
        selected_text = (
            self.annotation.strokes[selected_index]
            if selected_index is not None
            and 0 <= selected_index < len(self.annotation.strokes)
            and self.annotation.strokes[selected_index].get("kind") == "text"
            else None
        )
        if selected_text is None:
            return
        stroke_index = self.annotation._selected_text_index

        selected = (
            self.annotation.strokes[stroke_index]
            if stroke_index is not None
            and 0 <= stroke_index < len(self.annotation.strokes)
            and self.annotation.strokes[stroke_index].get("kind") == "text"
            else {}
        )
        popup_width = min(920, max(240, Window.width - 20))
        compact_layout = popup_width < 920 or self.page_stage.width < 850
        available_toolbar_width = min(
            popup_width - 20, self.page_stage.width - 12
        )
        toolbar_width = max(200, min(available_toolbar_width, 520))
        toolbar_height = 88 if compact_layout else 44
        toolbar_rows = []
        toolbar = BoxLayout(
            orientation='vertical' if compact_layout else 'horizontal',
            size_hint=(None, None),
            width=toolbar_width,
            height=toolbar_height,
            spacing=3 if compact_layout else 5,
            padding=(6, 4),
        )
        if compact_layout:
            toolbar_rows = [
                BoxLayout(orientation='horizontal', spacing=5)
                for _ in range(2)
            ]
            for row in toolbar_rows:
                toolbar.add_widget(row)

        def add_toolbar_control(widget, row_index):
            parent = toolbar_rows[row_index] if compact_layout else toolbar
            parent.add_widget(widget)

        with toolbar.canvas.before:
            Color(1, 1, 1, 1)
            toolbar_bg = RoundedRectangle(
                pos=toolbar.pos, size=toolbar.size, radius=[14],
            )
            Color(0.68, 0.70, 0.76, 1)
            toolbar_border = Line(
                rounded_rectangle=(*toolbar.pos, *toolbar.size, 14), width=1.25,
            )
        toolbar.bind(
            pos=lambda _widget, value: (
                setattr(toolbar_bg, "pos", value),
                setattr(
                    toolbar_border, "rounded_rectangle",
                    (*value, *toolbar.size, 14),
                ),
            ),
            size=lambda _widget, value: (
                setattr(toolbar_bg, "size", value),
                setattr(
                    toolbar_border, "rounded_rectangle",
                    (*toolbar.pos, *value, 14),
                ),
            ),
        )

        def outlined(widget, radius=8):
            with widget.canvas.before:
                Color(1, 1, 1, 1)
                bg = RoundedRectangle(pos=widget.pos, size=widget.size, radius=[radius])
                Color(0.68, 0.70, 0.76, 1)
                border = Line(
                    rounded_rectangle=(*widget.pos, *widget.size, radius), width=1.25,
                )
            widget.bind(
                pos=lambda _widget, value: (
                    setattr(bg, "pos", value),
                    setattr(border, "rounded_rectangle", (*value, *widget.size, radius)),
                ),
                size=lambda _widget, value: (
                    setattr(bg, "size", value),
                    setattr(border, "rounded_rectangle", (*widget.pos, *value, radius)),
                ),
            )

        font_spinner = ThemedSpinner(
            text=selected.get("font_family", "Canva Sans"),
            values=TEXT_FONT_FAMILIES, size_hint=(None, 1),
            width=min(146, toolbar_width - 178) if compact_layout else 146,
            background_normal='', background_color=(1, 1, 1, 1),
            color=(0.08, 0.08, 0.1, 1), font_size='14sp',
        )
        outlined(font_spinner)
        add_toolbar_control(font_spinner, 0)

        size_stepper = BoxLayout(
            orientation='horizontal', size_hint=(None, 1),
            width=120, spacing=0, padding=(4, 0),
        )
        outlined(size_stepper, radius=12)
        size_minus = Button(
            text="\u2212", size_hint=(None, 1), width=32,
            background_normal='', background_down='',
            background_color=(0, 0, 0, 0),
            color=(0.08, 0.08, 0.1, 1), font_size='18sp',
        )
        size_label = Label(
            text=str(selected.get("font_size", 18)),
            size_hint=(None, 1), width=42, color=(0.08, 0.08, 0.1, 1),
        )
        size_plus = Button(
            text="+", size_hint=(None, 1), width=32,
            background_normal='', background_down='',
            background_color=(0, 0, 0, 0),
            color=(0.08, 0.08, 0.1, 1), font_size='20sp',
        )
        for control in (size_minus, size_label, size_plus):
            size_stepper.add_widget(control)
        add_toolbar_control(size_stepper, 0)

        class ColorFormatButton(ButtonBehavior, BoxLayout):
            pass

        color_control = ColorFormatButton(
            orientation='vertical', size_hint=(None, 1), width=36, spacing=0,
        )
        color_label = Label(
            text="A", color=(0.08, 0.08, 0.1, 1), bold=True, font_size='18sp',
            size_hint_y=1,
        )
        color_control.add_widget(color_label)
        rainbow = Widget(size_hint_y=None, height=4)
        with rainbow.canvas:
            rainbow_colors = (
                (0.98, 0.20, 0.25, 1), (1, 0.62, 0.16, 1),
                (0.98, 0.86, 0.18, 1), (0.20, 0.72, 0.42, 1),
                (0.20, 0.48, 0.95, 1), (0.60, 0.28, 0.88, 1),
            )
            rainbow_rects = []
            for color in rainbow_colors:
                Color(*color)
                rainbow_rects.append(Rectangle())

        def layout_rainbow(*_events):
            segment_width = rainbow.width / len(rainbow_rects)
            for index, rect in enumerate(rainbow_rects):
                rect.pos = (rainbow.x + index * segment_width, rainbow.y)
                rect.size = (segment_width + 1, rainbow.height)

        rainbow.bind(pos=layout_rainbow, size=layout_rainbow)
        color_control.add_widget(rainbow)
        outlined(color_control)
        add_toolbar_control(color_control, 0)

        toggles = {}
        for key, caption, style in (
            ("bold", "B", {"bold": True}),
            ("italic", "I", {"italic": True}),
            ("underline", "U", {}),
            ("strikethrough", "S", {}),
        ):
            toggle = ToggleButton(
                text=caption, size_hint=(None, 1), width=32,
                state='down' if selected.get(key, False) else 'normal',
                background_normal='', background_down='',
                background_color=(1, 1, 1, 1), color=(0.08, 0.08, 0.1, 1),
                **style,
            )
            outlined(toggle)
            add_toolbar_control(toggle, 1)
            toggles[key] = toggle

        case_button = Button(
            text="aA", size_hint=(None, 1), width=40,
            background_normal='', background_color=(0.94, 0.91, 1, 1),
            color=(0.25, 0.16, 0.46, 1), font_size='16sp',
        )
        outlined(case_button)
        add_toolbar_control(case_button, 1)

        done_button = Button(
            text="Done", size_hint=(None, 1), width=58,
            background_normal='', background_color=CANVA_PURPLE,
            color=(1, 1, 1, 1), bold=True, font_size='13sp',
        )
        add_toolbar_control(done_button, 1)
        done_button.bind(on_release=self._finish_text_editing)
        self._text_format_controls = {
            "font_spinner": font_spinner,
            "size_label": size_label,
            "size_minus": size_minus,
            "size_plus": size_plus,
            "color_control": color_control,
            "color_label": color_label,
            "toggles": toggles,
            "case_button": case_button,
            "done_button": done_button,
        }

        if getattr(self, "_text_format_popup", None):
            if self._text_format_popup.parent is not None:
                self._text_format_popup.parent.remove_widget(self._text_format_popup)
        self._text_format_popup = toolbar
        self.add_widget(toolbar)
        self.title_label.bind(
            pos=self._position_text_format_toolbar,
            size=self._position_text_format_toolbar,
        )
        self.bind(size=self._position_text_format_toolbar)
        Clock.schedule_once(self._position_text_format_toolbar, 0)

        def update_color(color):
            self._set_selected_text_color(color)
            color_label.color = color

        color_dropdown = self._build_color_dropdown(TEXT_COLORS, update_color)

        def update_size(delta):
            self._change_selected_text_size(delta)
            index = self.annotation._selected_text_index
            if index is not None and 0 <= index < len(self.annotation.strokes):
                size_label.text = str(self.annotation.strokes[index].get("font_size", 18))

        size_minus.bind(on_release=lambda *_: update_size(-2))
        size_plus.bind(on_release=lambda *_: update_size(2))
        font_spinner.bind(
            text=lambda _spinner, value: self._update_selected_text(
                {"font_family": value}
            )
        )
        color_control.bind(
            on_release=lambda *_: color_dropdown.open(color_control)
        )

        for key, toggle in toggles.items():
            def update_style(_toggle, state, style_key=key):
                _toggle.background_color = (
                    (0.91, 0.89, 0.98, 1) if state == "down" else (1, 1, 1, 1)
                )
                _toggle.color = CANVA_PURPLE if state == "down" else (0.08, 0.08, 0.1, 1)
                if not self._syncing_text_context:
                    self._update_selected_text({style_key: state == "down"})

            toggle.bind(state=update_style)

        case_button.bind(on_release=self._change_selected_text_case)
        self._refresh_text_context_toolbar()
        self._position_text_format_toolbar()
        self.text_edit_overlay.focus = not selected.get("locked", False)

    def _position_text_format_toolbar(self, *_args):
        toolbar = getattr(self, "_text_format_popup", None)
        if toolbar is None or toolbar.parent is not self:
            return
        toolbar.width = min(max(260, self.width - 20), 520)
        toolbar.x = (self.width - toolbar.width) / 2
        toolbar.y = 8

    def _finish_text_editing(self, *_args):
        """Commit the current text and leave Canva's text-editing state."""
        self.text_tool.exit()  # first: ignores the focus change below
        self.text_edit_overlay.focus = False
        self._persist_current_annotations()
        self._show_text_context(None)
        self.annotation.set_mode(None)
        toolbar = getattr(self, "_text_format_popup", None)
        if toolbar is not None:
            toolbar.opacity = 0
            toolbar.disabled = True
        self._update_toolbar_state()

    def _style_page_text_editor(self, *_args):
        index = self.annotation._selected_text_index
        if (
            index is None
            or not 0 <= index < len(self.annotation.strokes)
            or self.annotation.strokes[index].get("kind") != "text"
        ):
            self.text_edit_overlay.opacity = 0
            self.text_edit_overlay.disabled = True
            self.annotation._editing_text_index = None
            self.annotation._redraw()
            return
        stroke = self.annotation.strokes[index]
        left, top = self.annotation._to_widget_point(stroke.get("pos", [0, 0]))
        width, height = self.annotation._text_dimensions(stroke)
        self.text_edit_overlay.pos = (left, top - height)
        self.text_edit_overlay.size = (width, height)
        self.text_edit_overlay.font_size = stroke.get("font_size", 18)
        self.text_edit_overlay.font_name = resolve_text_font(
            stroke.get("font_family", "Sans")
        )
        stroke_color = tuple(stroke.get("color", (0.05, 0.05, 0.08, 1)))
        self.text_edit_overlay.foreground_color = (*stroke_color[:3], 0)
        self.text_edit_overlay.halign = stroke.get("alignment", "left")
        self.text_edit_overlay.bold = stroke.get("bold", False)
        self.text_edit_overlay.italic = stroke.get("italic", False)
        self.text_edit_overlay.readonly = stroke.get("locked", False)
        self.text_edit_overlay.opacity = 1
        self.text_edit_overlay.disabled = False
        if not self.text_edit_overlay.focus:
            self._syncing_text_context = True
            self.text_edit_overlay.text = stroke.get("text", "")
            self._syncing_text_context = False
        self.annotation._editing_text_index = index
        self.annotation._redraw()

    def _on_page_text_changed(self, _input, value):
        if self._syncing_text_context:
            return
        index = self.annotation._selected_text_index
        if (
            index is None
            or not 0 <= index < len(self.annotation.strokes)
            or self.annotation.strokes[index].get("kind") != "text"
            or self.annotation.strokes[index].get("locked", False)
        ):
            return
        self.annotation.strokes[index]["text"] = value
        self.annotation._redraw()
        self._refresh_text_context_toolbar()

    def _on_page_text_focus(self, _input, focused):
        self._on_page_text_focus_core(focused)
        tool = getattr(self, "text_tool", None)
        if tool is not None:
            tool.on_edit_focus(focused)

    def _on_page_text_focus_core(self, focused):
        if focused:
            self._page_text_snapshot = copy.deepcopy(self.annotation.strokes)
            return
        snapshot = getattr(self, "_page_text_snapshot", None)
        self._page_text_snapshot = None
        index = self.annotation._selected_text_index
        if (
            snapshot is not None
            and index is not None
            and 0 <= index < len(self.annotation.strokes)
            and snapshot[index].get("text") != self.annotation.strokes[index].get("text")
        ):
            self.annotation._record_undo(snapshot)
            if self.annotation.on_change:
                self.annotation.on_change()

    def _apply_selected_text_preset(self, preset):
        if preset not in TEXT_STYLE_PRESETS or self._syncing_text_context:
            return
        self._update_selected_text(TEXT_STYLE_PRESETS[preset])

    ANNOTATION_SAVE_DELAY = 0.6  # seconds of quiet before writing to disk
    _pending_annotation_save = None
    _annotation_save_event = None

    def _queue_annotation_save(self):
        """Snapshot the strokes now, write them shortly after the last change."""
        if not self.book:
            return
        pending = (
            self.book.get("title", ""), self.class_num, self.subject_name,
            self.page_index, copy.deepcopy(self.annotation.strokes),
        )
        if self._pending_annotation_save and self._pending_annotation_save[:4] != pending[:4]:
            self._flush_annotation_save()  # different page/book: save the old one first
        self._pending_annotation_save = pending
        if self._annotation_save_event is not None:
            self._annotation_save_event.cancel()
        self._annotation_save_event = Clock.schedule_once(
            self._flush_annotation_save, self.ANNOTATION_SAVE_DELAY
        )

    def _flush_annotation_save(self, *_args):
        if self._annotation_save_event is not None:
            self._annotation_save_event.cancel()
            self._annotation_save_event = None
        pending, self._pending_annotation_save = self._pending_annotation_save, None
        if pending:
            save_page_annotations(*pending)

    def _persist_current_annotations(self):
        if not self.book:
            return
        self._flush_annotation_save()
        save_page_annotations(
            self.book.get("title", ""), self.class_num, self.subject_name,
            self.page_index, self.annotation.strokes
        )

    def _on_annotations_changed(self):
        self._queue_annotation_save()
        self._update_toolbar_state()

    def _update_history_controls(self):
        can_undo = bool(self.annotation._undo_stack)
        can_redo = bool(self.annotation._redo_stack)
        self.undo_btn.disabled = not can_undo
        self.undo_btn.opacity = 1 if can_undo else 0.35
        self.redo_btn.disabled = not can_redo
        self.redo_btn.opacity = 1 if can_redo else 0.35

    def _open_text_menu(self):
        if self.draw_tool.is_active():
            self.draw_tool.close()
        self.text_tool.toggle_menu()

    def _update_toolbar_state(self):
        text_editing = self.annotation.mode == 'text'
        drawing = self.annotation.mode in ('draw', 'highlight', 'erase')
        busy = text_editing or drawing
        if self.annotation.mode is not None and self.live_scale != 1.0:
            # Strokes are page-relative; edit the whole page, not a zoomed crop.
            self.set_live_scale(1.0)
        self.tool_bar.height = 0 if busy else self._toolbar_h
        self.tool_bar.opacity = 0 if busy else 1
        self.tool_bar.disabled = busy
        # The text dock / draw bar take over the bottom while editing.
        self.bottom_bar.height = 0 if busy else PAGE_DOTS_H
        self.bottom_bar.opacity = 0 if busy else 1
        self.bottom_bar.disabled = busy
        format_toolbar = getattr(self, "_text_format_popup", None)
        if format_toolbar is not None:
            format_toolbar.opacity = 1 if text_editing else 0
            format_toolbar.disabled = not text_editing
        self._update_history_controls()
        for btn, modes in (
            (self.highlight_btn, ('highlight',)),
            (self.draw_btn, ('draw', 'erase')),
        ):
            btn.background_color = CANVA_PURPLE if self.annotation.mode in modes else BUTTON_BG

    def _open_selected_text_options(self, stroke_index):
        if not 0 <= stroke_index < len(self.annotation.strokes):
            return
        stroke = self.annotation.strokes[stroke_index]
        if stroke.get("kind") != "text":
            return
        self.annotation.set_mode('text')
        if (
            self.text_edit_overlay.focus
            and stroke_index == self.annotation._editing_text_index
        ):
            # Tapping or dragging the box being typed in keeps the keyboard up.
            self._style_page_text_editor()
            self._refresh_text_context_toolbar()
            return
        self._show_text_context(stroke_index)
        self._update_toolbar_state()
        self.text_tool.on_selection(stroke_index)

    def select_text_at(self, pos):
        """Tap on a placed text box (no tool armed) selects it for editing."""
        annotation = self.annotation
        if (
            annotation.mode is not None or self.live_scale != 1.0
            or not annotation._inside_page(*pos)
        ):
            return
        for index in range(len(annotation.strokes) - 1, -1, -1):
            stroke = annotation.strokes[index]
            if stroke.get("kind") == "text" and annotation._stroke_near_point(
                stroke, pos[0], pos[1], 6
            ):
                annotation.set_mode('text')
                annotation._selected_text_index = index
                self._open_selected_text_options(index)
                return

    def _show_text_context(self, stroke_index, focus=False):
        if (
            stroke_index is None
            or not 0 <= stroke_index < len(self.annotation.strokes)
            or self.annotation.strokes[stroke_index].get("kind") != "text"
        ):
            self.text_context_toolbar.opacity = 0
            self.text_context_toolbar.disabled = True
            self.text_edit_overlay.opacity = 0
            self.text_edit_overlay.disabled = True
            self.annotation._editing_text_index = None
            self.annotation._redraw()
            return
        overlay = self.text_edit_overlay
        if overlay.focus and (
            not focus or stroke_index != self.annotation._editing_text_index
        ):
            overlay.focus = False  # commit the previous box before switching
        self.annotation._selected_text_index = stroke_index
        self.annotation._editing_text_index = stroke_index
        self.annotation._redraw()
        self._style_page_text_editor()
        self._refresh_text_context_toolbar()
        if focus and not self.annotation.strokes[stroke_index].get("locked", False):
            overlay.focus = True

    def _refresh_text_context_toolbar(self, *_args):
        if not hasattr(self, "text_context_toolbar"):
            return
        index = self.annotation._selected_text_index
        if (
            self.annotation.mode != 'text'
            or index is None
            or not 0 <= index < len(self.annotation.strokes)
            or self.annotation.strokes[index].get("kind") != "text"
        ):
            if (
                hasattr(self, "text_inline_input")
                and self.text_inline_input.focus
            ):
                self.text_inline_input.focus = False
            self.text_context_toolbar.opacity = 0
            self.text_context_toolbar.disabled = True
            self.text_edit_overlay.opacity = 0
            self.text_edit_overlay.disabled = True
            self.annotation._editing_text_index = None
            self.annotation._redraw()
            toolbar = getattr(self, "_text_format_popup", None)
            if toolbar is not None:
                toolbar.opacity = 1 if self.annotation.mode == 'text' else 0
                toolbar.disabled = self.annotation.mode != 'text'
            return

        stroke = self.annotation.strokes[index]
        locked = stroke.get("locked", False)
        self._syncing_text_context = True
        self.text_font_spinner.text = stroke.get("font_family", "Sans")
        self.text_style_preset_spinner.text = matching_text_style_preset(stroke)
        self.text_size_value.text = str(stroke.get("font_size", 18))
        self.text_color_button.background_color = tuple(stroke.get("color", TEXT_COLORS[1][1]))
        for key, toggle in self.text_style_toggles.items():
            toggle.state = 'down' if stroke.get(key, False) else 'normal'
            toggle.background_color = CANVA_PURPLE if stroke.get(key, False) else BUTTON_BG
            toggle.color = (1, 1, 1, 1) if stroke.get(key, False) else TEXT_PRIMARY
        self.text_bullet_toggle.state = 'down' if stroke.get("bullet", False) else 'normal'
        self.text_bullet_toggle.background_color = (
            CANVA_PURPLE if stroke.get("bullet", False) else BUTTON_BG
        )
        self.text_bullet_toggle.color = (
            (1, 1, 1, 1) if stroke.get("bullet", False) else TEXT_PRIMARY
        )
        self.text_alignment_button.text = f"Align: {stroke.get('alignment', 'left').title()}"
        self.text_spacing_spinner.text = str(stroke.get("line_spacing", 1.0))
        self.text_lock_button.text = "Unlock" if locked else "Lock"
        self.text_inline_input.readonly = locked
        if not self.text_inline_input.focus:
            self.text_inline_input.text = stroke.get("text", "")
        for widget in (
            self.text_font_spinner, self.text_style_preset_spinner,
            self.text_size_minus, self.text_size_plus,
            self.text_color_button, self.text_alignment_button,
            self.text_spacing_spinner, self.text_case_button, self.text_width_button,
            self.text_rotate_left_button, self.text_rotate_right_button,
            self.text_duplicate_button,
        ):
            widget.disabled = locked
        for toggle in (*self.text_style_toggles.values(), self.text_bullet_toggle):
            toggle.disabled = locked
        self.text_delete_button.disabled = False
        self.text_lock_button.disabled = False
        self.text_comment_button.disabled = False
        self.text_more_button.disabled = False
        self._context_comment_button.disabled = False
        self._context_duplicate_button.disabled = locked
        self._context_delete_button.disabled = False
        self._context_more_button.disabled = False
        if locked and self.text_edit_overlay.focus:
            self.text_edit_overlay.focus = False
        format_controls = getattr(self, "_text_format_controls", None)
        if format_controls is not None:
            format_controls["font_spinner"].text = stroke.get(
                "font_family", "Canva Sans"
            )
            format_controls["size_label"].text = str(stroke.get("font_size", 18))
            format_controls["color_label"].color = tuple(
                stroke.get("color", TEXT_COLORS[1][1])
            )
            for key, toggle in format_controls["toggles"].items():
                is_active = stroke.get(key, False)
                toggle.state = 'down' if is_active else 'normal'
                toggle.background_color = (
                    (0.91, 0.89, 0.98, 1) if is_active else (1, 1, 1, 1)
                )
                toggle.disabled = locked
            for key in (
                "font_spinner", "size_minus", "size_plus",
                "color_control", "case_button",
            ):
                format_controls[key].disabled = locked
        self._syncing_text_context = False

        stage = self.page_stage
        left, top = self.annotation._to_widget_point(stroke.get("pos", [0.0, 0.0]))
        text_width, text_height = self.annotation._text_dimensions(stroke)
        toolbar_width = min(180, max(154, stage.width - 12))
        self.text_context_toolbar.width = toolbar_width
        x = left + text_width / 2 - toolbar_width / 2
        y = top + 8
        if y + self.text_context_toolbar.height > stage.top:
            y = top - text_height - self.text_context_toolbar.height - 8
        x = max(stage.x + 4, min(x, stage.right - toolbar_width - 4))
        y = max(stage.y + 4, min(y, stage.top - self.text_context_toolbar.height - 4))
        self.text_context_toolbar.pos = (x, y)
        self.text_context_toolbar.opacity = 1
        self.text_context_toolbar.disabled = False
        self.text_edit_overlay.readonly = locked
        self._style_page_text_editor()
        self._position_text_format_toolbar()
        tool = getattr(self, "text_tool", None)
        if tool is not None:
            tool.refresh()

    def _update_selected_text(self, changes):
        index = self.annotation._selected_text_index
        if (
            index is None
            or not 0 <= index < len(self.annotation.strokes)
            or self.annotation.strokes[index].get("locked", False)
            or self._syncing_text_context
        ):
            return
        self.annotation.update_text_stroke(index, changes)
        if (
            hasattr(self, "text_edit_overlay")
            and not self.text_edit_overlay.focus
            and "text" in changes
        ):
            self._syncing_text_context = True
            self.text_edit_overlay.text = changes["text"]
            self._syncing_text_context = False
        self._style_page_text_editor()
        self._refresh_text_context_toolbar()

    def _change_selected_text_size(self, delta):
        index = self.annotation._selected_text_index
        if index is None or not 0 <= index < len(self.annotation.strokes):
            return
        size = self.annotation.strokes[index].get("font_size", 18)
        self._update_selected_text({"font_size": max(8, min(96, size + delta))})

    def _set_selected_text_color(self, color):
        self._update_selected_text({"color": list(color)})

    def _cycle_text_alignment(self):
        index = self.annotation._selected_text_index
        if index is None or not 0 <= index < len(self.annotation.strokes):
            return
        alignments = ("left", "center", "right")
        current = self.annotation.strokes[index].get("alignment", "left")
        self._update_selected_text({
            "alignment": alignments[(alignments.index(current) + 1) % len(alignments)]
        })

    def _change_selected_text_case(self):
        index = self.annotation._selected_text_index
        if index is None or not 0 <= index < len(self.annotation.strokes):
            return
        stroke = self.annotation.strokes[index]
        case = stroke.get("case", 0)
        transforms = (str, str.upper, str.lower, str.title)
        next_case = (case + 1) % len(transforms)
        self._update_selected_text({
            "text": transforms[next_case](stroke.get("text", "")),
            "case": next_case,
        })

    def _cycle_text_width(self, index=None):
        index = self.annotation._selected_text_index if index is None else index
        if index is None or not 0 <= index < len(self.annotation.strokes):
            return
        widths = (0.42, 0.60, 0.80, 0.95)
        current = self.annotation.strokes[index].get("wrap_width", 0.8)
        next_width = min(widths, key=lambda width: abs(width - current))
        next_width = widths[(widths.index(next_width) + 1) % len(widths)]
        self._update_selected_text({"wrap_width": next_width})

    def _rotate_selected_text(self, delta):
        index = self.annotation._selected_text_index
        if index is None or not 0 <= index < len(self.annotation.strokes):
            return
        angle = self.annotation.strokes[index].get("rotation", 0)
        self._update_selected_text({"rotation": (angle + delta) % 360})

    def _open_selected_comment(self):
        index = self.annotation._selected_text_index
        if index is not None:
            self._edit_text_comment(index)

    def _toggle_selected_text_lock(self):
        index = self.annotation._selected_text_index
        if index is None or not 0 <= index < len(self.annotation.strokes):
            return
        stroke = self.annotation.strokes[index]
        self.annotation.update_text_stroke(index, {"locked": not stroke.get("locked", False)})
        self._refresh_text_context_toolbar()

    def _duplicate_selected_text(self):
        index = self.annotation._selected_text_index
        if index is None:
            return
        self.annotation.duplicate_text_stroke(index)
        self._show_text_context(self.annotation._selected_text_index)

    def _delete_selected_text(self):
        index = self.annotation._selected_text_index
        if index is None:
            return
        self.annotation.delete_text_stroke(index)
        self._refresh_text_context_toolbar()

    def _remove_selected_text_comment(self, index):
        if index is None or not 0 <= index < len(self.annotation.strokes):
            return
        self.annotation.update_text_stroke(index, {"comment": ""})

    def _on_inline_text_focus(self, _input, focused):
        if focused:
            index = self.annotation._selected_text_index
            if index is not None and 0 <= index < len(self.annotation.strokes):
                self._inline_text_snapshot = copy.deepcopy(self.annotation.strokes)
            return
        if self._inline_text_snapshot is None:
            return
        index = self.annotation._selected_text_index
        if (
            index is not None and 0 <= index < len(self.annotation.strokes)
            and self.annotation.strokes[index].get("text") != self.text_inline_input.text
        ):
            self.annotation._record_undo(self._inline_text_snapshot)
            if self.annotation.on_change:
                self.annotation.on_change()
        self._inline_text_snapshot = None

    def _on_inline_text_changed(self, _input, value):
        if self._syncing_text_context:
            return
        index = self.annotation._selected_text_index
        if (
            index is None or not 0 <= index < len(self.annotation.strokes)
            or self.annotation.strokes[index].get("locked", False)
        ):
            return
        self.annotation.strokes[index]["text"] = value
        self.annotation._redraw()
        self._refresh_text_context_toolbar()

    def _edit_text_comment(self, stroke_index):
        if not 0 <= stroke_index < len(self.annotation.strokes):
            return
        stroke = self.annotation.strokes[stroke_index]
        original = copy.deepcopy(self.annotation.strokes)
        content = BoxLayout(orientation='vertical', spacing=8, padding=10)
        comment_input = TextInput(
            text=stroke.get("comment", ""), hint_text="Add a comment",
            multiline=True,
        )
        content.add_widget(comment_input)
        actions = BoxLayout(size_hint_y=None, height=40, spacing=8)
        cancel_btn = Button(
            text="Cancel", background_normal='', background_color=BUTTON_BG,
            color=TEXT_PRIMARY,
        )
        save_btn = Button(
            text="Save comment", background_normal='', background_color=ACCENT_TEAL,
            color=TEXT_PRIMARY, bold=True,
        )
        actions.add_widget(cancel_btn)
        actions.add_widget(save_btn)
        content.add_widget(actions)
        popup = Popup(
            title="Text comment", content=content, size_hint=(0.82, 0.42),
            background_color=PAGE_BG,
        )
        cancel_btn.bind(on_release=popup.dismiss)

        def save_comment(*_args):
            self.annotation.update_text_stroke(
                stroke_index, {"comment": comment_input.text.strip()}, snapshot=original,
            )
            popup.dismiss()

        save_btn.bind(on_release=save_comment)
        popup.open()


    def _add_bookmark(self):
        if not self.book:
            return
        entry = {
            "class_num": self.class_num,
            "subject": self.subject_name,
            "title": self.book.get("title", ""),
            "image": self.book.get("image", ""),
            "page_index": self.page_index,
            "chapter_title": self.chapter_title or self.book.get("title", ""),
        }
        save_bookmark(entry)
        original_color = self.bookmark_btn.background_color
        self.bookmark_btn.background_color = ACCENT_TEAL
        Clock.schedule_once(
            lambda _dt: setattr(self.bookmark_btn, "background_color", original_color),
            1.2,
        )


class EducationApp(App):

    title = "StudySphere"

    icon = os.path.join(APP_FOLDER, "Assets", "App_Branding", "app_icon.png")

    def build_config(self, config):
        config.setdefaults("appearance", {"color_theme": "Canva"})

    def build(self):

        self.selected_board = None

        self.selected_resource_type = None

        sm = ScreenManager()
        sm.add_widget(BoardScreen(name='choose_board'))
        sm.add_widget(ClassScreen(name='choose_class'))
        sm.add_widget(SubjectScreen(name='choose_subject'))
        sm.add_widget(ResourceTypeScreen(name='choose_resource'))
        sm.add_widget(WebLinksScreen(name='web_links'))
        sm.add_widget(BookDetailScreen(name='book_detail'))
        sm.add_widget(ChapterScreen(name='chapters'))
        sm.add_widget(ReaderScreen(name='reader'))

        sm.current = 'choose_board'
        # The saved theme (education.ini) is restored; "Canva" is the default.
        theme_name = self.config.get("appearance", "color_theme")
        if theme_name not in THEME_PALETTES:
            theme_name = "Canva"
        apply_color_theme(theme_name, sm, extra_roots=sm.screens)
        prune_page_cache()
        return sm

    def on_stop(self):
        if self.root is not None and self.root.has_screen("reader"):
            self.root.get_screen("reader")._flush_annotation_save()

    def on_pause(self):
        # Phones may kill a backgrounded app without calling on_stop, so
        # write any pending annotations now. Returning True allows pausing.
        self.on_stop()
        return True

    def on_resume(self):
        pass

    def set_color_theme(self, theme_name, extra_roots=()):
        screens = self.root.screens if self.root is not None else ()
        apply_color_theme(
            theme_name,
            self.root,
            extra_roots=(*screens, *extra_roots)
        )
        self.config.set("appearance", "color_theme", theme_name)
        self.config.write()


if __name__ == '__main__':

    EducationApp().run()