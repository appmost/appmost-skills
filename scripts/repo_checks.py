"""Portable validation and package boundaries."""
from __future__ import annotations
from datetime import date
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

SKILL_TOP_LEVEL = {"SKILL.md", "LICENSE.txt", "references", "agents", "scripts", "assets"}
TEXT_SUFFIXES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".svg", ".toml", ".sh"}
SECRET_PATTERNS = [
    ("private key", re.compile(r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})")),
    ("OpenAI-style secret", re.compile(r"sk-(?:proj-)?[A-Za-z0-9_-]{24,}")),
    ("AWS access key", re.compile(r"(?:AKIA|ASIA)[A-Z0-9]{16}")),
    ("bearer credential", re.compile(r"(?i)authorization:\s*bearer\s+[A-Za-z0-9._~-]{20,}")),
    ("credential-bearing URL", re.compile(r"https?://[^/\s:@]+:[^/\s@]+@")),
    ("private workstation path", re.compile(r"(?i)/(?:users|home)/[^\s/]+")),
    ("local path", re.compile(r"(?i)(?:[a-z]:[\\/]+users[\\/]|file:[/][/]|/(?:volumes|tmp|var/folders|private/tmp|mnt)/|(?:~|\$HOME|%USERPROFILE%)[\\/]+(?:desktop|documents|downloads|projects|\.ssh|\.codex|programming)[\\/])")),
    ("private endpoint", re.compile(r"(?i)\b(?:local[h]ost|127\.0\.0\.1|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}|[\w-]+\.(?:internal|local))\b")),
    ("email address", re.compile(r"(?i)[\w.+-]+@(?!example\.(?:com|org|net)(?![\w.-]))[\w.-]+\.[a-z]{2,}")),
    ("source or artifact digest", re.compile(r"(?i)\b[0-9a-f]{64}\b")),
    ("unique identifier", re.compile(r"(?i)\b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b")),
    ("credential assignment", re.compile(r"""(?i)\b(?:api[_-]?key|access[_-]?token|password|client[_-]?secret)["']?\s*[:=]\s*["']?[\w./+=-]{8,}""")),
    ("workspace detail", re.compile(r"(?i)(?:\.derived-data[\w-]*/|\.(?:codex|git)/worktrees/|\.(?:xcuserdatad|xcodeproj)/|\.firebaseapp\.com\b|\.cloudfunctions\.net\b|\.run\.app\b)")),
    ("operator note", re.compile(r"(?i)\b(?:owner|user)[ -](?:instructed|approved|feedback)\s*[:(]|(?:my|our) (?:private repo|local checkout|workstation)\b")),
    ("private artifact", re.compile(r"(?i)\b[\w.-]+\.(?:p8|p12|mobileprovision|keychain-db|appmostapp)\b")),
]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
VERSION = re.compile(r"\d+\.\d+\.\d+(?:-[A-Za-z0-9.-]+)?")

class CheckError(ValueError):
    pass

def within(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False

def visible_files(root: Path) -> list[Path]:
    """Include tracked ignored files; otherwise include unignored sources."""
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    try:
        top = subprocess.run(["git", "-C", str(root), "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, env=env, check=True)
        if Path(top.stdout.strip()).resolve() == root.resolve():
            result = subprocess.run(
                ["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
                capture_output=True, env=env, check=True)
            return sorted({root / os.fsdecode(p) for p in result.stdout.split(b"\0") if p})
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    result = []
    for base, dirs, names in os.walk(root, followlinks=False):
        for name in list(dirs):
            path = Path(base) / name
            if path.is_symlink():
                result.append(path)
                dirs.remove(name)
            elif name in {".git", ".build", "__pycache__"}:
                dirs.remove(name)
        result.extend(Path(base) / name for name in names if name != ".DS_Store")
    return sorted(result)

def frontmatter(path: Path) -> tuple[dict[str, str], str]:
    parts = path.read_text(encoding="utf-8").split("---", 2)
    if len(parts) != 3 or parts[0].strip():
        raise CheckError("SKILL.md requires YAML frontmatter")
    result = {}
    for line in parts[1].splitlines():
        match = re.fullmatch(r"([a-z][a-z0-9_-]*):\s*(.+)", line)
        if match:
            key, value = match.groups()
            if key in result:
                raise CheckError(f"duplicate frontmatter key: {key}")
            if value.startswith('"'):
                try:
                    value = json.loads(value)
                except json.JSONDecodeError as exc:
                    raise CheckError(f"invalid quoted scalar: {key}") from exc
            result[key] = value
    return result, parts[2]


def compatibility_metadata(path: Path) -> dict[str, str]:
    """Read this repository's flat, quoted metadata scalars; not a general YAML parser."""
    section = path.read_text(encoding="utf-8").split("---", 2)[1]
    result = {}
    in_metadata = False
    for line in section.splitlines():
        if not line.strip():
            continue
        if line == "metadata:":
            in_metadata = True
            continue
        if not line.startswith(" "):
            in_metadata = False
        if not in_metadata:
            continue
        match = re.fullmatch(r"  ([a-z][a-z0-9_-]*):\s*(.+)", line)
        if not match:
            raise CheckError("metadata must use flat, quoted string scalars")
        key, encoded = match.groups()
        if key in result:
            raise CheckError(f"duplicate metadata key: {key}")
        try:
            value = json.loads(encoded)
        except json.JSONDecodeError as exc:
            raise CheckError(f"invalid metadata scalar: {key}") from exc
        if not isinstance(value, str):
            raise CheckError(f"metadata value must be a string: {key}")
        result[key] = value
    return result

def check_format_compatibility(metadata: dict[str, str]) -> list[str]:
    errors = []
    major = metadata.get("appmost-document-version", "")
    reviewed = metadata.get("appmost-format-reviewed", "")
    if not re.fullmatch(r"[1-9][0-9]*", major):
        errors.append("invalid or missing Appmost document major")
    if not VERSION.fullmatch(reviewed):
        errors.append("invalid or missing reviewed format release")
    elif reviewed.split(".", 1)[0] != major:
        errors.append("format major mismatch between document and reviewed release")
    reviewed_at = metadata.get("appmost-format-review-date", "")
    try:
        if date.fromisoformat(reviewed_at).isoformat() != reviewed_at:
            raise ValueError("noncanonical date")
    except ValueError:
        errors.append("invalid or missing format review date")
    reference = metadata.get("appmost-format-reference", "")
    expected = (r"https://github\.com/appmost/project-format/blob/[0-9a-f]{40}/spec/"
                + re.escape(reviewed) + r"\.md")
    if not re.fullmatch(expected, reference):
        errors.append("format reference must pin a matching public specification to an immutable commit")
    if metadata.get("appmost-format-review-kind") != "reference-review":
        errors.append("format review kind must be reference-review; stronger claims need a reviewed evidence policy")
    return errors

def skill_files(skill: Path) -> list[Path]:
    result = []
    for path in sorted(skill.rglob("*")):
        relative = path.relative_to(skill)
        if path.is_symlink():
            raise CheckError(f"symlink in skill: {relative}")
        if not path.is_file():
            continue
        if relative.parts[0] not in SKILL_TOP_LEVEL:
            raise CheckError(f"unexpected packaged path: {relative}")
        if any(part in {".git", ".build", "__pycache__"} or part.startswith(".env")
               for part in relative.parts):
            raise CheckError(f"private/generated packaged path: {relative}")
        if not within(path, skill):
            raise CheckError(f"packaged path escapes skill: {relative}")
        if path.suffix not in TEXT_SUFFIXES:
            raise CheckError(f"unreviewed binary/type in skill: {relative}")
        result.append(path)
    return result

def check_links(path: Path, boundary: Path) -> list[str]:
    errors = []
    for target in LINK.findall(path.read_text(encoding="utf-8")):
        target = target.strip().split(" ", 1)[0].strip("<>")
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        destination = path.parent / target
        if not within(destination, boundary):
            errors.append(f"link escapes install boundary: {target}")
        elif not destination.exists():
            errors.append(f"missing link target: {target}")
    return errors

def scan_text(text: str) -> list[str]:
    decoded = unquote(text).replace("\\", "/")
    return [name for name, expression in SECRET_PATTERNS
            if expression.search(text) or expression.search(decoded)]

# Flag recurring unconditional instructions. Review context and alternatives manually.
PORTABILITY_PATTERNS = {
    "required image provider": r"\b(?:lock|require|obtain|generate|use|needs?)\b[^.!?\n]{0,55}\bImageGen\b",
    "mandatory reference step": r"\b(?:run the reference check|require a sketch)\b[^.!?\n]{0,55}\bbefore\b",
    "fixed edit quota": r"\bat least one (?:substantive |source )*correction\b|\bplan one to three iterations\b",
    "fixed localization language": r"\buse English localization source\b|\balways use English\b",
    "fixed source workflow": r"\buse the saved, versioned\b",
    "absolute style rule": r"\bcentered\b[^.!?\n]{0,60}\b(?:fails|as a defect)\b",
    "fixed verification policy": r"\b(?:never use|do not introduce) (?:computer.control|UI automation)\b",
}


def scan_guidance(path: str, text: str) -> list[str]:
    if not path.startswith(("skills/", "evals/")):
        return []
    return [label for label, pattern in PORTABILITY_PATTERNS.items()
            if re.search(pattern, text, re.I)]


def validate_repository(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    try:
        manifest = json.loads((root / "plugin.json").read_text())
        if manifest.get("$schema") != "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json":
            errors.append("plugin.json: unexpected schema")
        if not NAME.fullmatch(manifest.get("name", "")):
            errors.append("plugin.json: invalid name")
        if not VERSION.fullmatch(manifest.get("version", "")):
            errors.append("plugin.json: invalid version")
        if not manifest.get("description"):
            errors.append("plugin.json: missing description")
        catalog = json.loads((root / ".agents/plugins/marketplace.json").read_text())
        entries = catalog.get("plugins", [])
        if len(entries) != 1:
            errors.append("marketplace: expected this repository's one plugin")
        for entry in entries:
            source = entry.get("source", {})
            if entry.get("name") != manifest.get("name"):
                errors.append("marketplace: plugin identity mismatch")
            if source.get("source") != "local" or source.get("path") != "./":
                errors.append("marketplace: plugin must resolve from this repository root")
            if entry.get("policy") != {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}:
                errors.append("marketplace: unexpected installation policy")
    except (OSError, ValueError, TypeError) as exc:
        errors.append(f"plugin/catalog: {exc}")
        manifest = {}

    skills_root = root / "skills"
    skills = sorted(path for path in skills_root.iterdir() if path.is_dir()) if skills_root.exists() else []
    if not skills:
        errors.append("no skills found")
    sources = set(visible_files(root))
    for skill in skills:
        try:
            metadata, body = frontmatter(skill / "SKILL.md")
            if metadata.get("name") != skill.name or not NAME.fullmatch(skill.name) or len(skill.name) > 64:
                errors.append(f"{skill.name}: invalid or mismatched skill name")
            description = metadata.get("description", "")
            if not description or len(description) > 1024:
                errors.append(f"{skill.name}: description must contain 1-1024 characters")
            if len(body.splitlines()) >= 500:
                errors.append(f"{skill.name}: move detail out of the entrypoint (500 lines)")
            compatibility = compatibility_metadata(skill / "SKILL.md")
            if compatibility.get("version") != manifest.get("version"):
                errors.append(f"{skill.name}: skill/package version mismatch")
            errors.extend(f"{skill.name}: {message}" for message in check_format_compatibility(compatibility))
            if (skill / "LICENSE.txt").read_bytes() != (root / "LICENSE").read_bytes():
                errors.append(f"{skill.name}: packaged license differs from repository license")
            ui = (skill / "agents/openai.yaml").read_text()
            short = re.search(r'^  short_description:\s*"([^"]+)"\s*$', ui, re.M)
            if not short or not 25 <= len(short[1]) <= 64:
                errors.append(f"{skill.name}: UI description must contain 25-64 characters")
            if not re.search(r'^  display_name:\s*"[^"]+"\s*$', ui, re.M):
                errors.append(f"{skill.name}: missing display name")
            for path in skill_files(skill):
                if path not in sources:
                    errors.append("ignored file would enter a skill package")
                    continue
                if path.suffix == ".md":
                    errors.extend(f"{path.relative_to(root)}: {message}" for message in check_links(path, skill))
        except (OSError, ValueError) as exc:
            errors.append(f"{skill.name}: {exc}")

    for path in sorted(sources):
        relative = path.relative_to(root)
        if scan_text(str(relative)):
            errors.append("sensitive source filename")
            continue
        if path.is_symlink():
            errors.append(f"{relative}: repository source symlink")
            continue
        if not path.is_file():
            errors.append(f"{relative}: missing source file")
            continue
        if any(part in {".build", "__pycache__"} or part.startswith(".env") for part in relative.parts):
            errors.append(f"{relative}: private/generated source is tracked")
            continue
        if path.stat().st_size > 512_000:
            errors.append(f"{relative}: oversized source requires explicit review")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{relative}: binary source requires explicit review")
            continue
        errors.extend(f"{relative}: possible {finding}" for finding in scan_text(text))
        errors.extend(f"{relative}: review {finding}"
                      for finding in scan_guidance(relative.as_posix(), text))
        if path.suffix == ".md" and relative.parts[0] != "skills":
            errors.extend(f"{relative}: {message}" for message in check_links(path, root))
    return errors
