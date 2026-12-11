"""Decode U9 audio and compare earlier releases against the U8 release baseline."""
import verify_4a_unit4_audio as verify

verify.DRAFT = verify.ROOT / "content/drafts/4A-T1-W01-UNIT9"
verify.BASELINE = "b4fe0790863bb44d19b4d738546a06ffc3f60715"

if __name__ == "__main__":
    verify.main()
