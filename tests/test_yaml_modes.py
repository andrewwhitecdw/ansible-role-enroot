import pathlib

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_bash_completion_directory_mode_is_quoted_octal():
    with open(REPO_ROOT / "tasks" / "main.yml") as f:
        tasks = yaml.safe_load(f)
    task = next(t for t in tasks if t.get("name") == "ensure bash completion dir exists")
    assert task["file"]["mode"] == "0755", (
        "directory mode must be quoted octal '0755' to avoid decimal interpretation by Ansible"
