#!/bin/bash
set -e
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_EXTRACT_CACHE_DIR=/dev/shm/critC02-extract MIX=voice
cd /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-C-02/work/root
date
/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/bin/heavy node tools/lab.mjs s09-types --clip --full
mv lab/s09-types/clip.mp4 /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-C-02/work/s09-full30.mp4
date
/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/bin/heavy node tools/lab.mjs s09-types --clip --from=0 --len=4.0 --fps=60
mv lab/s09-types/clip.mp4 /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-C-02/work/s09-step60.mp4
date
/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/bin/heavy node tools/lab.mjs s08-middle --clip --full
mv lab/s08-middle/clip.mp4 /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/review/critic-scenes-C-02/work/s08-full30.mp4
date
rm -rf /dev/shm/critC02-extract
echo DONE
