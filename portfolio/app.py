from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import VerticalScroll
from textual.widgets import Footer, Static, TabbedContent, TabPane
from rich.panel import Panel
from rich.text import Text

from .data import ABOUT, CONTACT, PROJECTS, SKILLS

# ── header ───────────────────────────────────────────────────────────────────

class PortfolioHeader(Static):
    """Thin custom header bar."""

    def render(self) -> Text:
        t = Text(no_wrap=True, overflow="ellipsis")
        t.append(f" ◆ {ABOUT['name']}", style=f"bold #e2e8f0")
        t.append("  ·  portfolio", style="#4a5568")
        return t


# ── helpers ──────────────────────────────────────────────────────────────────

DIM      = "#4a5568"
MUTED    = "#64748b"
BODY     = "#cbd5e1"
HEADING  = "#e2e8f0"
ACCENT   = "#7c3aed"
LINK     = "#3b82f6"
SEP      = "#252525"
TAG_FG   = "#94a3b8"
TAG_BG   = "#181818"


# ── panes ─────────────────────────────────────────────────────────────────────

class BasePane(VerticalScroll):
    BINDINGS = [
        Binding("j", "scroll_down", "", show=False),
        Binding("k", "scroll_up",   "", show=False),
    ]


class AboutPane(BasePane):
    def compose(self) -> ComposeResult:
        t = Text()
        t.append("\n")
        t.append(f"  ◆  {ABOUT['name']}\n", style=f"bold {HEADING}")
        t.append(f"\n  {ABOUT['role']}\n", style=MUTED)
        t.append("\n")
        for line in ABOUT["bio"].split("\n"):
            t.append(f"  {line}\n", style=BODY)
        t.append(f"\n  {'─' * 44}\n\n", style=SEP)
        t.append(f"  {'GitHub':<12}", style=DIM)
        t.append(f"{ABOUT['github']}\n", style=LINK)
        if ABOUT["email"]:
            t.append(f"\n  {'Email':<12}", style=DIM)
            t.append(f"{ABOUT['email']}\n", style=BODY)
        yield Static(t)


class ProjectsPane(BasePane):
    def compose(self) -> ComposeResult:
        for project in PROJECTS:
            body = Text()
            body.append(f"{project.tagline}\n\n", style=MUTED)
            body.append(f"{project.description}\n\n", style=BODY)
            for i, tech in enumerate(project.stack):
                if i > 0:
                    body.append(" · ", style=DIM)
                body.append(tech, style=ACCENT)
            if project.url:
                body.append("\n\n")
                body.append(project.url, style=f"{LINK} underline")
            yield Static(
                Panel(
                    body,
                    title=f"[bold {HEADING}]{project.name}[/bold {HEADING}]",
                    title_align="left",
                    border_style=SEP,
                    padding=(1, 2),
                ),
                classes="project-card",
            )


class SkillsPane(BasePane):
    def compose(self) -> ComposeResult:
        t = Text()
        t.append("\n")
        for category, items in SKILLS.items():
            t.append(f"  {category}\n", style=f"bold {HEADING}")
            t.append("  ")
            for i, item in enumerate(items):
                if i > 0:
                    t.append("  ")
                t.append(f" {item} ", style=f"{TAG_FG} on {TAG_BG}")
            t.append("\n\n")
        yield Static(t)


class ContactPane(BasePane):
    def compose(self) -> ComposeResult:
        t = Text()
        t.append("\n")
        for key, value in CONTACT.items():
            t.append(f"  {key:<14}", style=DIM)
            if value.startswith("http"):
                t.append(f"{value}\n\n", style=LINK)
            else:
                t.append(f"{value}\n\n", style=BODY)
        yield Static(t)


# ── app ───────────────────────────────────────────────────────────────────────

class PortfolioApp(App):
    CSS_PATH = "portfolio.tcss"
    TITLE = ABOUT["name"]

    BINDINGS = [
        Binding("q",        "quit",              "quit"),
        Binding("1",        "show_tab('about')",    "1:about",    show=False),
        Binding("2",        "show_tab('projects')", "2:projects", show=False),
        Binding("3",        "show_tab('skills')",   "3:skills",   show=False),
        Binding("4",        "show_tab('contact')",  "4:contact",  show=False),
    ]

    def compose(self) -> ComposeResult:
        yield PortfolioHeader()
        with TabbedContent(initial="about"):
            with TabPane("About",    id="about"):
                yield AboutPane()
            with TabPane("Projects", id="projects"):
                yield ProjectsPane()
            with TabPane("Skills",   id="skills"):
                yield SkillsPane()
            with TabPane("Contact",  id="contact"):
                yield ContactPane()
        yield Footer()

    def action_show_tab(self, tab_id: str) -> None:
        self.query_one(TabbedContent).active = tab_id
