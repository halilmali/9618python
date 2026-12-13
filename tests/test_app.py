"""End-to-end integration tests for Cambridge 9618 Paper 4 Mastery Studio."""

from fastapi.testclient import TestClient

from app import app
from curriculum.questions import QUESTIONS

client = TestClient(app)


def test_serves_built_frontend():
    resp = client.get("/")
    assert resp.status_code == 200
    assert "9618 Paper 4 Mastery Studio" in resp.text


def test_health_and_curriculum():
    health = client.get("/api/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"

    curr = client.get("/api/curriculum")
    assert curr.status_code == 200
    data = curr.json()
    assert len(data["topics"]) == 8
    assert len(data["questions"]) == 19
    mock_marks = sum(q["marks"] for q in data["questions"] if q["isMockExam"])
    assert mock_marks == 75


def test_run_sandbox_stdin_files_and_timeout():
    # Stdin + file creation
    res = client.post(
        "/api/run",
        json={
            "code": (
                "name = input()\n"
                "with open('Out.txt', 'w') as f:\n"
                "    f.write('Hello ' + name)\n"
                "print('Done:', name)\n"
            ),
            "stdin": "Amina\n",
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert body["exitCode"] == 0
    assert "Done: Amina" in body["stdout"]
    assert body["workspaceFiles"]["Out.txt"] == "Hello Amina"

    # Infinite loop protection
    res_timeout = client.post(
        "/api/run",
        json={"code": "while True:\n    pass\n"},
    )
    assert res_timeout.status_code == 200
    assert res_timeout.json()["timedOut"] is True


def test_all_solutions_pass_and_starters_fail():
    for q in QUESTIONS:
        pass_resp = client.post(
            "/api/grade",
            json={"questionId": q["id"], "code": q["solutionCode"]},
        )
        assert pass_resp.status_code == 200
        pdata = pass_resp.json()
        assert pdata["allPassed"] is True, f"{q['id']} solution failed: {pdata}"
        assert pdata["earnedMarks"] == q["marks"]

        fail_resp = client.post(
            "/api/grade",
            json={"questionId": q["id"], "code": q["starterCode"]},
        )
        assert fail_resp.status_code == 200
        assert fail_resp.json()["allPassed"] is False, f"{q['id']} starter unexpectedly passed!"
