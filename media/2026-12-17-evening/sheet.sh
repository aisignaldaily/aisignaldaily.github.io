node snap.js "$@"; cd /tmp; a=""; for t in "$@"; do a="$a snap_$t.jpg"; done; montage $a -tile 6x -geometry 330x+4+4 sheet.jpg
