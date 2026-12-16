from datetime import date, timedelta

from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


def test_create_and_list_habit():
    r = client.post("/habits", json={"name": "Read 20 minutes"})
    assert r.status_code == 200
    hid = r.json()["id"]
    r2 = client.get("/habits")
    assert r2.status_code == 200
    assert any(h["id"] == hid for h in r2.json())


def test_checkin_flow():
    hid = client.post("/habits", json={"name": "Stretch"}).json()["id"]
    r = client.post(f"/habits/{hid}/checkin", json={"day": "2026-09-22"})
    assert r.status_code == 200
    r2 = client.get(f"/habits/{hid}/checkins")
    assert r2.json() == ["2026-09-22"]


def test_checkin_unknown_habit_404():
    r = client.post("/habits/99999/checkin", json={"day": "2026-09-22"})
    assert r.status_code == 404


def test_summary_counts_today_and_previous_six_days(monkeypatch):
    today = date(2026, 9, 22)

    class FixedDate(date):
        @classmethod
        def today(cls):
            return today

    monkeypatch.setattr(main, "date", FixedDate)
    habit_id = client.post("/habits", json={"name": "Walk"}).json()["id"]
    assert client.get(f"/habits/{habit_id}/summary").json() == {"count": 0}
    for offset in (-7, -6, -1, 0, 1):
        day = (today + timedelta(days=offset)).isoformat()
        response = client.post(f"/habits/{habit_id}/checkin", json={"day": day})
        assert response.status_code == 200
    assert client.get(f"/habits/{habit_id}/summary").json() == {"count": 3}
    assert client.get("/habits/99999/summary").status_code == 404
