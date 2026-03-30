from dataclasses import dataclass, field


@dataclass
class Project:
    name: str
    tagline: str
    description: str
    stack: list[str]
    url: str = ""


ABOUT = {
    "name": "halinskiy",
    "role": "Developer & Designer",
    "bio": (
        "I build macOS native apps and web products.\n"
        "Obsessed with terminal aesthetics and polished UX."
    ),
    "location": "macOS",
    "github": "https://github.com/halinskiy",
    "email": "",  # add your email here
}

PROJECTS: list[Project] = [
    Project(
        name="dEssence",
        tagline="Personal AI Memory Assistant",
        description=(
            "B2C product that helps people organize and recall digital memories "
            "with AI analysis. Pinboard + chat interface, 24 card types."
        ),
        stack=["React", "TypeScript", "Vite", "Tailwind CSS"],
        url="",
    ),
    Project(
        name="PTS — Pet in The System",
        tagline="macOS pixel-art desktop pet",
        description=(
            "Pixel-art mascot that lives above all windows. Walks on the dock, "
            "climbs window sides, reacts to system events with physics and mood."
        ),
        stack=["Swift", "AppKit", "SPM"],
        url="https://github.com/halinskiy/PTS",
    ),
    Project(
        name="Timex",
        tagline="macOS time tracker",
        description=(
            "Dark keyboard-driven TUI time tracker in a native window with "
            "menu bar widget, XLSX export, and smart notifications. No Electron."
        ),
        stack=["Python", "Textual", "PyWebview", "rumps"],
        url="",
    ),
    Project(
        name="Tasex",
        tagline="macOS task manager",
        description=(
            "Keyboard-driven task manager with TUI and menu bar widget. "
            "Inline metadata parsing: @project, #tag, due:date, !priority."
        ),
        stack=["Python", "Textual", "PyWebview", "rumps"],
        url="",
    ),
]

SKILLS: dict[str, list[str]] = {
    "Languages":   ["Swift", "Python", "TypeScript", "JavaScript"],
    "Frameworks":  ["React", "Vite", "Textual", "AppKit", "Tailwind CSS"],
    "Tools":       ["Figma", "Git", "Xcode", "SPM", "py2app"],
    "Platforms":   ["macOS", "Web"],
}

CONTACT: dict[str, str] = {
    "GitHub":  ABOUT["github"],
    "Email":   ABOUT["email"] or "—",
}
