#!/bin/bash
cd /c/Users/Admin/apps/top2000genres
until grep -q '^done' data/apple.log; do sleep 60; done
python -I tools/build.py
/c/Users/Admin/apps/kwartiermaker/node_modules/.bin/wrangler deploy 2>&1 | grep -E "Deployed|rror"
git add -A
git -c user.name="gsleraar-hue" -c user.email="noreply@users.noreply.github.com" commit -q -m "Add resolved Apple Music links for all songs

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>"
git push -q 2>&1 | tail -1
python -I -c "import json;d=json.load(open('data/apple.json',encoding='utf8'));print('links',sum(1 for v in d.values() if v),'of',len(d))"
