"""Generate fictitious onboarding case events and load them into SQLite (data/onboarding.db)."""
import random
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

STAGES = ["received", "documents_complete", "credit_approved", "control_desk_review", "activated"]
EXCEPTIONS = ["missing_documents", "name_mismatch", "expired_certificate", "signer_not_authorized",
              "condition_not_met", "invalid_cnpj"]
SEGMENTS = ["SMB", "Mid-market", "Enterprise"]


def main(n=300, seed=21):
    rng = random.Random(seed)
    db = Path(__file__).with_name("onboarding.db")
    db.unlink(missing_ok=True)
    con = sqlite3.connect(db)
    con.executescript("""
        CREATE TABLE cases (case_id TEXT PRIMARY KEY, segment TEXT, analyst TEXT, received_at TEXT);
        CREATE TABLE events (case_id TEXT, stage TEXT, event_at TEXT);
        CREATE TABLE exceptions (case_id TEXT, exception TEXT, opened_at TEXT, resolved_at TEXT);
    """)
    start = datetime(2026, 9, 1, 9)
    for i in range(1, n + 1):
        cid = f"ONB-{i:04d}"
        seg = rng.choices(SEGMENTS, [0.6, 0.3, 0.1])[0]
        t = start + timedelta(hours=rng.randint(0, 24 * 90))
        con.execute("INSERT INTO cases VALUES (?,?,?,?)", (cid, seg, rng.choice(["Analyst A", "Analyst B", "Analyst C"]), t.isoformat()))
        stop_at = len(STAGES) if rng.random() > 0.08 else rng.randint(2, 4)  # some cases still open
        for k, stage in enumerate(STAGES[:stop_at]):
            if k:
                t += timedelta(hours=rng.uniform(2, 20) * (1.6 if seg == "Enterprise" else 1))
            if stage == "control_desk_review" and rng.random() < 0.35:
                exc = rng.choices(EXCEPTIONS, [0.35, 0.2, 0.15, 0.1, 0.12, 0.08])[0]
                fix = timedelta(hours=rng.uniform(4, 60))
                con.execute("INSERT INTO exceptions VALUES (?,?,?,?)", (cid, exc, t.isoformat(), (t + fix).isoformat()))
                t += fix
            con.execute("INSERT INTO events VALUES (?,?,?)", (cid, stage, t.isoformat()))
    con.commit()
    con.close()
    print(f"{n} synthetic cases loaded into {db}")


if __name__ == "__main__":
    main()
