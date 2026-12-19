#!/usr/bin/env python3
"""Preserve the original voting issues. Bind new templates to comments on #66."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
REPO = 'SuiYueMengHen/latex-templates-hub'
BOARD = 'repos/' + REPO + '/issues/66'
OWNER = REPO.split('/')[0]
CAT = ROOT / 'catalog/templates.json'
SITE = ROOT / 'docs/data/templates.json'


def api(*args):
    return json.loads(subprocess.check_output(['gh', 'api', *args], text=True, timeout=90))


def sync(data, apply=False):
    board = api(BOARD)
    if board['user']['login'] != OWNER or '<!-- texhub-vote-board-v1 -->' not in board['body']:
        raise ValueError('Check vote board identity')
    comments = {}
    for page in api('--paginate', '--slurp', BOARD + '/comments?per_page=100'):
        for item in page:
            if item['user']['login'] != OWNER:
                continue
            match = re.search(r'<!-- texhub-vote:([a-z0-9-]+/[a-z0-9-]+) -->', item['body'])
            if match:
                key = match[1]
                if key in comments:
                    raise ValueError('Duplicate vote comments for ' + key)
                comments[key] = item['id']
    rows = data['templates']
    if len(set(t['id'] for t in rows)) != len(rows):
        raise ValueError('Duplicate template ID')
    for t in rows:
        key = t['id']
        if not re.fullmatch(r'[a-z0-9-]+/[a-z0-9-]+', key):
            raise ValueError('Invalid template ID')
        if t.get('vote_comment_id') and comments.get(key) != t['vote_comment_id']:
            raise ValueError('Missing or changed vote comment for ' + key)
        if t.get('vote_issue_number'):
            if key in comments or t.get('vote_comment_id'):
                raise ValueError('Conflicting voting targets')
            continue
        if key not in comments:
            print('New voting target:', key, flush=True)
            if not apply:
                continue
            body = (f'### `{key}`\n\n[模板说明 / Template guide](https://github.com/{REPO}/tree/main/{key})'
                    '\n\n请给本条评论添加 +1 反应。Add a +1 reaction to this comment to vote.'
                    f'\n\n<!-- texhub-vote:{key} -->')
            item = api(BOARD + '/comments', '-f', 'body=' + body)
            comments[key] = item['id']
            time.sleep(2)
        t['vote_comment_id'] = comments[key]
    return data


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true', help='Create missing board comments and update catalogs')
    apply = parser.parse_args().apply
    data = json.loads(CAT.read_text())
    if data != json.loads(SITE.read_text()):
        raise ValueError('Site catalog differs from source')
    sync(data, apply)
    if apply:
        for target in (CAT, SITE):
            target.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print('Voting targets checked:', len(data['templates']))
