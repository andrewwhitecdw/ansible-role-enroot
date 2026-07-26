"""Regression test: read-only kernel cmdline checks must be idempotent.

The two `shell` tasks in tasks/redhat.yml that probe /proc/cmdline for
`namespace.unpriv_enable=1` and `user_namespace.enable=1` mutate nothing,
so they must declare `changed_when: false`; otherwise every role run
reports spurious `changed` and breaks idempotency.
"""

from pathlib import Path

import pytest
import yaml

TASKS_FILE = Path(__file__).resolve().parent.parent / "tasks" / "redhat.yml"

CHECK_TASKS = [
    "check if kernel unpriv enabled",
    "check if user namespaces enabled",
]


def _load_tasks():
    with open(TASKS_FILE) as f:
        return yaml.safe_load(f)


@pytest.mark.parametrize("task_name", CHECK_TASKS)
def test_kernel_cmdline_check_is_not_changed(task_name):
    tasks = _load_tasks()
    matches = [t for t in tasks if t.get("name") == task_name]
    assert matches, f"task {task_name!r} not found in {TASKS_FILE}"
    task = matches[0]
    assert task.get("changed_when") is False, (
        f"task {task_name!r} lacks `changed_when: false`; a read-only "
        "shell probe of /proc/cmdline must never report changed"
    )
