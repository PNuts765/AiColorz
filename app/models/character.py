from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Character:
    id: str
    name: str
    category: str
    image: Path | None = None
    tags: list[str] = field(default_factory=list)