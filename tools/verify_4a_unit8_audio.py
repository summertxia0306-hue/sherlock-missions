"""Decode Unit 8 outputs and check all previously released course/audio assets."""
import verify_4a_unit4_audio as verify

verify.DRAFT = verify.ROOT / "content/drafts/4A-T1-W01-UNIT8"
verify.BASELINE = "c1ce57dfcb6d23c1454a6377f7226ba546452e01"

if __name__ == "__main__":
    verify.main()
