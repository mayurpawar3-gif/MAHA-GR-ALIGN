from pathlib import Path

ROOT = Path.cwd()

DATASET = ROOT / "datasets" / "MGKC"

FOLDERS = [
    "catalog",
    "raw",
    "metadata",
    "parser",
    "knowledge_objects",
    "graph",
    "embeddings",
    "statistics",
    "docs",
]

DEPARTMENTS = [
    "Finance",
    "General_Administration",
    "Revenue_and_Forest",
    "School_Education",
    "Higher_and_Technical_Education",
    "Public_Health",
    "Agriculture_and_Cooperation",
    "Urban_Development",
    "Water_Resources",
    "Energy",
    "Industries_and_IT",
    "Home",
    "Social_Justice",
    "Tribal_Development",
    "Women_and_Child",
    "Others",
]