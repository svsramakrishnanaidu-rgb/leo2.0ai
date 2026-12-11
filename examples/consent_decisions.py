"""Run from the repository root with python3 -m examples.consent_decisions."""
from dataclasses import replace
from datetime import datetime, timedelta, timezone

from leo_core.policy import ConsentGrant, Impact, ToolRequest, authorize


def main() -> None:
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    grant = ConsentGrant(
        actor_id="reader",
        resource_id="notes",
        capabilities=frozenset({"document.read", "document.rename"}),
        expires_at=now + timedelta(minutes=15),
    )
    read = ToolRequest("reader", "reader", "notes", "document.read", Impact.READ)
    rename = replace(read, capability="document.rename", impact=Impact.EXTERNAL_WRITE)

    for label, request, consent in (
        ("Read selected file", read, grant),
        ("Rename selected file", rename, grant),
        ("Read after revocation", read, replace(grant, revoked=True)),
    ):
        print(f"{label}: {authorize(request, consent, now=now).value}")


if __name__ == "__main__":
    main()
