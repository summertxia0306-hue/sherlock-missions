"""Generate D46–D50 with the established voices, cache and request pacing."""
import sys
from pathlib import Path

import generate_4a_unit6_audio as template


def main():
    template.listening.ensure_deps()
    template.listening.setup_ffmpeg()
    template.speaking.setup_ffmpeg()
    template.listening.synth_fragment = template.paced(template.listening.synth_fragment)
    template.speaking.synth = template.paced(template.speaking.synth)
    failures = []
    for module, prefix, tool in (("listening", "L", template.listening), ("speaking", "S", template.speaking)):
        if module == "speaking":
            plan = Path(template.listening.ROOT) / "content/drafts/4A-T1-W01-UNIT8/audio-generation-plan.json"
            print("Exact narrator fragments reused:", template.reuse_narrator_fragments(plan))
        manifest = tool.load_manifest()
        for day in range(46, 51):
            tool.process_course(f"content/{module}/{prefix}4A-T1-W01-D{day}.json", manifest, failures)
            tool.save_manifest(manifest)
    print("FAILURES", failures)
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
