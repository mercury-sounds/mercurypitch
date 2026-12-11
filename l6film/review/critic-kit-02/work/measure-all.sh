#!/bin/bash
for c in kit-lift/clip.mp4 kit-open/clip.mp4 kit-hosts/clip.mp4 kit-specimen/clip.mp4 kit-coldopen/clip-0.70.mp4 kit-coldopen/clip.mp4 kit-stairs/clip.mp4 kit-guide/clip-5.50.mp4 kit-mixup/clip-5.40.mp4 kit-recap/clip-4.00.mp4 kit-recap/clip.mp4 kit-turn/clip-4.00.mp4 kit-board/clip-4.00.mp4 kit-gap/clip.mp4 kit-column/clip.mp4 kit-room/clip.mp4 kit-frame0/clip.mp4; do
  n=$(echo $c | sed 's#/#_#; s#\.mp4##')
  echo "== $n"
  python3 /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py render /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/$c --out /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-kit-02/work/m/$n > /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-kit-02/work/m-$n.log 2>&1
done
echo DONE
