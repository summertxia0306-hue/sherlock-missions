"""Unit 10 source, content, catalogue and resume checks with isolated data."""
import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from streamlit.testing.v1 import AppTest

from listening import audio, models as listening
from speaking import models as speaking, recorder
from tools import make_audio_speaking, make_audio_v2

ROOT = Path(__file__).resolve().parents[1]
BATCH = ROOT / "content/drafts/4A-T1-W01-UNIT10"
DAYS = range(56, 61)
AUDIO_REVISION = "336f2a43cc266e6fee5680d05e8356538bb05ede"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_app(runtime, **query):
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
    app.query_params.update(query)
    with mock.patch.dict(os.environ, {
        "SHERLOCK_RUNTIME_DIR": runtime, "RESULTS_TOKEN": "", "RESULTS_REPO": "",
    }):
        return app.run()


class Unit10Tests(unittest.TestCase):
    def test_source_transcriptions_match(self):
        folder = ROOT / "content/curriculum/4A_2026/4A确认版教材"

        def pages(path):
            text = path.read_text(encoding="utf-8")
            pattern = r"^## 教材页 p(\d+).*?^### 教材原文\s*$(.*?)^### 插图与版面说明"
            return {int(n): body.strip() for n, body in re.findall(pattern, text, re.M | re.S)}

        batch_path = next(folder.glob("*B012*"), None)
        full_book_path = next(folder.glob("**/*全册逐页转录*"), None)
        if batch_path is None or full_book_path is None:
            self.skipTest("Local confirmed textbook transcriptions are unavailable")
        batch = pages(batch_path)
        full_book = pages(full_book_path)
        self.assertEqual({n: full_book[n] for n in range(79, 87)}, batch)

    def test_course_schema_pairing_and_child_copies(self):
        private_fields = {
            "answer", "expected", "transcript", "passage_transcript", "test_transcript",
            "tag", "parent_note", "question", "scoring", "score",
        }

        def check_public(value):
            if isinstance(value, dict):
                self.assertFalse(private_fields.intersection(value))
                for child in value.values():
                    check_public(child)
            elif isinstance(value, list):
                for child in value:
                    check_public(child)

        ids = {module: [] for module in ("listening", "speaking")}
        for day, page in zip(DAYS, (81, 82, 83, 85, 86)):
            pair = f"4A-T1-W01-D{day}"
            for module, prefix, models in (
                ("listening", "L", listening), ("speaking", "S", speaking)
            ):
                cid = prefix + pair
                ids[module].append(cid)
                course = read_json(ROOT / f"content/{module}/{cid}.json")
                with self.subTest(course=cid):
                    self.assertEqual([], models.validate_course(course))
                    self.assertEqual(cid, course["course_id"])
                    self.assertEqual(pair, course["pair_id"])
                    self.assertEqual(pair, course["study_pack"])
                    self.assertEqual(f"4A Unit 10 p79-p{page}", course["scope"])
                    self.assertEqual("formal", course["publication_status"])
                    self.assertNotIn("open_date", course)
                    final_type = "weekly_test" if module == "listening" else "weekly_review"
                    self.assertEqual(final_type if day == 60 else "training", course["course_type"])
                    if module == "listening":
                        self.assertEqual([4 if day <= 58 else 5] * 5,
                                         [len(section["questions"]) for section in course["sections"]])
                    else:
                        self.assertEqual(["repeat"] * 6 + ["qa"] * (4 if day <= 57 else 6),
                                         [q["type"] for q in course["questions"]])
                    check_public(read_json(BATCH / f"child/{module}/{cid}.json"))
        for module, expected in ids.items():
            catalog = read_json(BATCH / f"child/{module}/catalog.json")
            self.assertEqual(expected, [entry["course_id"] for entry in catalog])
            check_public(catalog)

    def test_audio_plan_manifest_and_primary_backup_routes_match(self):
        plan = read_json(BATCH / "audio-generation-plan.json")["items"]
        self.assertEqual(154, len(plan))
        self.assertEqual(154, len({item["path"] for item in plan}))
        manifests = {module: read_json(ROOT / f"static/audio/{module}/manifest.json")
                     for module in ("listening", "speaking")}
        for item in plan:
            path = item["path"]
            module = item["module"]
            with self.subTest(path=path):
                expected = (make_audio_v2.content_hash(item) if module == "listening"
                            else make_audio_speaking.frag_key(item["clips"][0][1]))
                self.assertEqual(expected, manifests[module]["courses"][item["course_id"]][path])
                self.assertTrue(audio.local_audio_source(path).startswith(f"app/{path}?v="))
                backup = f"https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/{AUDIO_REVISION}/{path}"
                self.assertEqual([backup], audio.audio_sources(path))
                self.assertEqual(backup, audio.audio_url(path))
        for module, prefix in (("listening", "L"), ("speaking", "S")):
            self.assertIn("3e625677", audio.audio_url(f"static/audio/{module}/{prefix}4A-T1-W01-D55/q01.mp3"))
            self.assertIn("b5dbb07a", audio.audio_url(f"static/audio/{module}/{prefix}4A-T1-W01-D61/q01.mp3"))

    def test_hot_reload_refreshes_empty_u10_route_and_keeps_components(self):
        player = audio._component
        mic = recorder._component
        path = "static/audio/listening/L4A-T1-W01-D56/hello.mp3"
        audio._UNIT10_AUDIO_BASES = ()
        try:
            with tempfile.TemporaryDirectory() as runtime:
                app = load_app(runtime, course_id="L4A-T1-W01-D56")
                for _ in range(2):
                    self.assertFalse(app.exception)
                    args = json.loads(app.get("component_instance")[0].proto.json_args)
                    self.assertEqual(audio.audio_sources(path), args["sources"])
                    self.assertIn(AUDIO_REVISION, args["sources"][0])
                    self.assertIs(player, audio._component)
                    self.assertIs(mic, recorder._component)
                    with mock.patch.dict(os.environ, {
                        "SHERLOCK_RUNTIME_DIR": runtime, "RESULTS_TOKEN": "", "RESULTS_REPO": "",
                    }):
                        app.run()
        finally:
            if not audio._UNIT10_AUDIO_BASES:
                from importlib import reload
                reload(audio)

    def test_speaking_preview_shares_first_question_budget_without_writing(self):
        with tempfile.TemporaryDirectory() as runtime, mock.patch.dict(os.environ, {
            "SHERLOCK_RUNTIME_DIR": runtime, "RESULTS_TOKEN": "", "RESULTS_REPO": "",
        }):
            for day in DAYS:
                cid = f"S4A-T1-W01-D{day}"
                app = load_app(runtime, course_id=cid, student_id="u10-preview-fixture")
                s = app.session_state[f"S_formal_{cid}"]
                preview = app.get("component_instance")[0].proto
                args = json.loads(preview.json_args)
                self.assertEqual(-1, s["idx"])
                self.assertEqual("sq1", args["qid"])
                self.assertIn(f"/{cid}/q01.mp3", args["local_src"])
                self.assertEqual(speaking.DEMO_PLAYS, args["max_plays"])
                player = audio.limited_audio

                def play_once(*args, **kwargs):
                    player(*args, **kwargs)
                    return {"qid": "sq1", "used": 1}

                with mock.patch.object(audio, "limited_audio", side_effect=play_once):
                    app.run()
                self.assertEqual(1, s["plays"]["sq1"])
                self.assertEqual(-1, s["idx"])
                s["idx"] = 0
                app.run()
                question_player = app.get("component_instance")[0].proto
                question_args = json.loads(question_player.json_args)
                self.assertEqual(preview.id, question_player.id)
                self.assertEqual(1, question_args["used"])
            self.assertFalse(list(Path(runtime).glob("speaking_checkpoint_*.json")))
            self.assertFalse((Path(runtime) / "results.json").exists())

    def test_formal_completion_recommends_u10_and_ignores_test_fixture(self):
        for module, legacy, prefix in (("listening", "W", "L"), ("speaking", "S", "S")):
            with self.subTest(module=module), tempfile.TemporaryDirectory() as runtime:
                completed = [f"{legacy}01D{day}" for day in range(39, 51)]
                completed += [f"{prefix}4A-T1-W01-D{day:02}" for day in range(1, 56)]
                target = f"{prefix}4A-T1-W01-D56"
                rows = [{"course_id": cid, "student_id": "u10-fixture", "data_kind": "formal"}
                        for cid in completed]
                rows.append({"course_id": target, "student_id": "u10-fixture", "data_kind": "test"})
                (Path(runtime) / "results.json").write_text(json.dumps(rows), encoding="utf-8")
                app = load_app(runtime, module=module, student_id="u10-fixture")
                self.assertFalse(app.exception)
                self.assertTrue(any(target in info.value for info in app.info))
                displayed = [caption.value.split(" · ")[0] for caption in app.caption
                             if caption.value.startswith(prefix + "4A-")]
                self.assertEqual([f"{prefix}4A-T1-W01-D{day}" for day in range(54, 59)], displayed)

    def test_every_speaking_question_recovers_the_route(self):
        original_component = recorder._component
        with tempfile.TemporaryDirectory() as runtime, mock.patch.dict(os.environ, {
            "SHERLOCK_RUNTIME_DIR": runtime, "RESULTS_TOKEN": "", "RESULTS_REPO": "",
        }):
            for day in DAYS:
                cid = f"S4A-T1-W01-D{day}"
                course = speaking.load_course(cid)
                app = load_app(runtime, course_id=cid, student_id="u10-fixture")
                state = app.session_state[f"S_formal_{cid}"]
                for index, question in enumerate(course["questions"]):
                    with self.subTest(course=cid, question=question["id"]):
                        state["idx"] = index
                        state["q"] = {q["id"]: {"takes": [{"total": 85}], "done": True,
                                                "recordings": [], "recording_records": []}
                                      for q in course["questions"][:index]}
                        app.run()
                        del app.query_params["course_id"]
                        app.run()
                        self.assertFalse(app.exception)
                        self.assertEqual([cid], app.query_params["course_id"])
                        self.assertIs(original_component, recorder._component)
                        components = app.get("component_instance")
                        self.assertEqual(2, len(components))
                        self.assertEqual(str(question["id"]), json.loads(components[1].proto.json_args)["qid"])
            self.assertFalse((Path(runtime) / "results.json").exists())
