"""Read-only MCP server for the public Anlogic FPGA skill snapshot."""

from pathlib import Path, PurePosixPath
import re

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError


REPO_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_SKILLS = (
    "anlogic-fpga-workflow",
    "anlogic-needs-analysis",
    "anlogic-code-design",
    "anlogic-testbench",
    "anlogic-modelsim",
    "anlogic-project-creation",
    "anlogic-synthesis",
    "anlogic-place-route",
    "anlogic-create-bitstream",
    "anlogic-download",
    "anlogic-debug",
)
ALLOWED_SUFFIXES = {".md", ".txt", ".v", ".tcl", ".yaml", ".yml"}
MAX_FILE_BYTES = 512 * 1024

mcp = MCPServer("anlogic-fpga-workflow-public")


def _skill_root(name: str) -> Path:
    if name not in PUBLIC_SKILLS:
        raise ToolError(f"Unknown public skill: {name}")
    return (REPO_ROOT / name).resolve()


def _public_file(name: str, relative_path: str) -> Path:
    skill_root = _skill_root(name)
    normalized = PurePosixPath(relative_path.replace("\\", "/"))
    if normalized.is_absolute() or ".." in normalized.parts or not normalized.parts:
        raise ToolError("relative_path must stay inside the selected public skill")

    target = (skill_root / Path(*normalized.parts)).resolve()
    if not target.is_relative_to(skill_root):
        raise ToolError("relative_path must stay inside the selected public skill")
    if not target.is_file() or target.suffix.lower() not in ALLOWED_SUFFIXES:
        raise ToolError(f"Public text file not found: {relative_path}")
    if target.stat().st_size > MAX_FILE_BYTES:
        raise ToolError(f"Public text file is too large: {relative_path}")
    return target


def _description(skill_file: Path) -> str:
    text = skill_file.read_text(encoding="utf-8")
    match = re.search(r'^description:\s*["\']?(.*?)["\']?\s*$', text, re.MULTILINE)
    return match.group(1) if match else ""


@mcp.tool()
def list_skills() -> list[dict[str, str]]:
    """List the 11 skills included in this sanitized public snapshot."""
    return [
        {
            "name": name,
            "description": _description(_skill_root(name) / "SKILL.md"),
        }
        for name in PUBLIC_SKILLS
    ]


@mcp.tool()
def get_skill(name: str) -> dict[str, str]:
    """Read one public SKILL.md by its exact allowlisted skill name."""
    skill_file = _public_file(name, "SKILL.md")
    return {
        "name": name,
        "description": _description(skill_file),
        "content": skill_file.read_text(encoding="utf-8"),
    }


@mcp.tool()
def list_skill_files(name: str) -> list[str]:
    """List readable public text files bundled with one allowlisted skill."""
    skill_root = _skill_root(name)
    files: list[str] = []
    for path in skill_root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in ALLOWED_SUFFIXES:
            continue
        resolved = path.resolve()
        if resolved.is_relative_to(skill_root) and resolved.stat().st_size <= MAX_FILE_BYTES:
            files.append(path.relative_to(skill_root).as_posix())
    return sorted(files)


@mcp.tool()
def read_skill_file(name: str, relative_path: str) -> dict[str, str]:
    """Read an allowlisted text file that belongs to one public skill."""
    target = _public_file(name, relative_path)
    return {
        "skill": name,
        "path": target.relative_to(_skill_root(name)).as_posix(),
        "content": target.read_text(encoding="utf-8"),
    }


def main() -> None:
    """Run the local MCP server over STDIO."""
    mcp.run()


if __name__ == "__main__":
    main()
