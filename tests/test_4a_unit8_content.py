"""Unit 8 checks using isolated progress and checkpoint data."""
import importlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from streamlit.testing.v1 import AppTest
from listening import models as listening
from speaking import models as speaking, recorder

ROOT = Path(__file__).resolve().parents[1]
BATCH = ROOT / "content/drafts/4A-T1-W01-UNIT8"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


class Unit8ContentTests(unittest.TestCase):
    def test_hot_deploy_refreshes_u8_audio_and_preserves_component_registration(self):
        from listening import audio, page as listening_page
        from speaking import page as speaking_page

        component = audio._component
        del audio._UNIT8_AUDIO_BASES
        try:
            with tempfile.TemporaryDirectory() as runtime, mock.patch.dict(os.environ, {
                "SHERLOCK_RUNTIME_DIR": runtime, "RESULTS_TOKEN": "", "RESULTS_REPO": "",
            }):
                app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
                app.query_params["course_id"] = "L4A-T1-W01-D46"
                app.run()
                self.assertFalse(app.exception)
                self.assertIn("fdc7f23f4f4806cccca7943d19196bcca1eb7da3", audio.audio_url("static/audio/listening/L4A-T1-W01-D46/hello.mp3"))
                self.assertIs(component, audio._component)
                self.assertIs(listening_page.limited_audio, audio.limited_audio)
                self.assertIs(speaking_page.limited_audio, audio.limited_audio)
                app.run()
                self.assertFalse(app.exception)
                self.assertIs(component, audio._component)
        finally:
            if not hasattr(audio, "_UNIT8_AUDIO_BASES"):
                importlib.reload(audio)

    def test_fixed_backup_revision_and_exact_batch_boundaries(self):
        from listening import audio

        revision = "fdc7f23f4f4806cccca7943d19196bcca1eb7da3"
        for day in range(46, 51):
            for module, prefix in (("listening", "L"), ("speaking", "S")):
                path = f"static/audio/{module}/{prefix}4A-T1-W01-D{day}/q01.mp3"
                self.assertEqual([f"https://raw.githubusercontent.com/summertxia0306-hue/sherlock-missions/{revision}/{path}"],
                                 audio.audio_sources(path))
        self.assertIn("d031e9b9", audio.audio_url("static/audio/listening/L4A-T1-W01-D45/q01.mp3"))
        self.assertIn("b5dbb07a", audio.audio_url("static/audio/listening/L4A-T1-W01-D56/q01.mp3"))

    def test_paired_scopes_counts_and_supported_question_types(self):
        for index, day in enumerate(range(46, 51)):
            with self.subTest(day=day):
                pair = f"4A-T1-W01-D{day}"
                lc = read_json(ROOT / f"content/listening/L{pair}.json")
                sc = read_json(ROOT / f"content/speaking/S{pair}.json")
                self.assertEqual([], listening.validate_course(lc, check_audio=False))
                self.assertEqual([], speaking.validate_course(sc, check_audio=False))
                for course in (lc, sc):
                    self.assertEqual(pair, course["study_pack"])
                    self.assertEqual(pair, course["pair_id"])
                    self.assertEqual(f"4A Unit 8 p63-p{[65, 67, 67, 69, 70][index]}", course["scope"])
                    self.assertEqual("formal", course["publication_status"])
                    self.assertNotIn("open_date", course)
                    self.assertNotIn("Unit 9", json.dumps(course))
                self.assertEqual([4 if day <= 48 else 5] * 5,
                                 [len(s["questions"]) for s in lc["sections"]])
                self.assertEqual(10 if day <= 47 else 12, len(sc["questions"]))
                self.assertEqual(["repeat"] * 6 + ["qa"] * (len(sc["questions"]) - 6),
                                 [q["type"] for q in sc["questions"]])
                if day <= 48:
                    self.assertNotRegex(json.dumps([lc, sc]).lower(), r"\b(?:king|seeds?|pots?)\b")
                for question in sc["questions"]:
                    self.assertLessEqual(len((question.get("text") or question["expected"]).split()), 20)
                    if question["type"] == "qa":
                        self.assertTrue(question["hint"].startswith("用完整句回答："))
                if day == 50:
                    self.assertEqual("weekly_test", lc["course_type"])
                    self.assertEqual("weekly_review", sc["course_type"])

    def test_child_copies_filter_answer_and_transcript_fields(self):
        forbidden = {"answer", "expected", "transcript", "passage_transcript",
                     "test_transcript", "tag", "parent_note", "question", "scoring", "score"}

        def check(value):
            if isinstance(value, dict):
                self.assertFalse(forbidden.intersection(value))
                for child in value.values():
                    check(child)
            elif isinstance(value, list):
                for child in value:
                    check(child)

        paths = list((BATCH / "child").glob("*/*.json"))
        self.assertEqual(12, len(paths))
        for path in paths:
            check(read_json(path))

    def test_audio_files_match_the_current_generation_plan(self):
        from tools import make_audio_speaking, make_audio_v2

        plan = read_json(BATCH / "audio-generation-plan.json")
        self.assertEqual(154, len(plan["items"]))
        self.assertEqual(154, len({item["path"] for item in plan["items"]}))
        manifests = {module: read_json(ROOT / f"static/audio/{module}/manifest.json")
                     for module in ("listening", "speaking")}
        for item in plan["items"]:
            self.assertGreater((ROOT / item["path"]).stat().st_size, 1000)
            actual = manifests[item["module"]]["courses"][item["course_id"]][item["path"]]
            expected = (make_audio_v2.content_hash(item) if item["module"] == "listening"
                        else make_audio_speaking.frag_key(item["clips"][0][1]))
            self.assertEqual(expected, actual, item["path"])

    def test_formal_completion_recommends_u8_and_test_completion_does_not(self):
        for module, legacy, prefix in (("listening", "W", "L"), ("speaking", "S", "S")):
            with self.subTest(module=module), tempfile.TemporaryDirectory() as runtime:
                completed = [legacy + f"01D{day:02}" for day in range(39, 51)]
                completed += [prefix + f"4A-T1-W01-D{day:02}" for day in range(1, 46)]
                rows = [{"course_id": cid, "student_id": "sherlock", "data_kind": "formal"}
                        for cid in completed]
                target = prefix + "4A-T1-W01-D46"
                rows.append({"course_id": target, "student_id": "sherlock", "data_kind": "test"})
                (Path(runtime) / "results.json").write_text(json.dumps(rows), encoding="utf-8")
                with mock.patch.dict(os.environ, {"SHERLOCK_RUNTIME_DIR": runtime,
                        "RESULTS_TOKEN": "", "RESULTS_REPO": ""}):
                    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
                    app.query_params["module"] = module
                    app.run()
                    self.assertFalse(app.exception)
                    self.assertTrue(any(target in info.value for info in app.info))
                    displayed = [caption.value.split(" · ")[0] for caption in app.caption
                                 if caption.value.startswith(prefix + "4A-")]
                    self.assertEqual([prefix + f"4A-T1-W01-D{day}" for day in range(44, 49)], displayed)

    def test_every_speaking_question_survives_route_loss_with_stable_controls(self):
        original = recorder._component
        with tempfile.TemporaryDirectory() as runtime, mock.patch.dict(os.environ, {
            "SHERLOCK_RUNTIME_DIR": runtime, "RESULTS_TOKEN": "", "RESULTS_REPO": "",
        }):
            for day in range(46, 51):
                cid = f"S4A-T1-W01-D{day}"
                course = speaking.load_course(cid)
                app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20)
                app.query_params["course_id"] = cid
                app.run()
                state = app.session_state[f"S_formal_{cid}"]
                for idx, question in enumerate(course["questions"]):
                    with self.subTest(course=cid, question=question["id"]):
                        state["idx"] = idx
                        state["q"] = {prior["id"]: {"takes": [{"total": 85}], "done": True,
                                      "recordings": [], "recording_records": []}
                                      for prior in course["questions"][:idx]}
                        app.run()
                        app.query_params.clear()
                        app.run()
                        self.assertFalse(app.exception)
                        self.assertIs(original, recorder._component)
                        self.assertIn(f"第 {idx+1} 题", " ".join(x.value for x in app.markdown))
                        components = app.get("component_instance")
                        self.assertEqual(2, len(components))
                        self.assertEqual(str(question["id"]), json.loads(components[1].proto.json_args)["qid"])
            self.assertFalse((Path(runtime) / "results.json").exists())


if __name__ == "__main__":
    unittest.main()
