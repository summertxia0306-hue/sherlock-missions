"""Decode U10 audio and compare earlier releases against the U9 release baseline."""
import verify_4a_unit4_audio as verify

verify.DRAFT = verify.ROOT / "content/drafts/4A-T1-W01-UNIT10"
verify.BASELINE = "bd0361052b5cb563912fe87991479ed4c53886ae"

if __name__ == "__main__":
    verify.main()
