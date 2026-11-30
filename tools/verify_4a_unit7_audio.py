"""Decode Unit 7 outputs and check all previously released course/audio assets."""
import verify_4a_unit4_audio as verify

verify.DRAFT = verify.ROOT / "content/drafts/4A-T1-W01-UNIT7"
verify.BASELINE = "7d4ac955e81915ae27884668a272fe873c0acf50"

if __name__ == "__main__":
    verify.main()
