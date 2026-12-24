import json
import sys

from review_guard import compare

VERSION = 'review.compare/v1'
FIELDS = ['review_base', 'review_head', 'current_base', 'current_head']


def main():
    if sys.argv[1:] == ['--describe']:
        print(json.dumps(dict(version=VERSION, inputs=FIELDS,
                              results=['match', 'stale', 'unknown'],
                              permissions=[], execution='local', state='none')))
        return 0
    try:
        req = json.load(sys.stdin)
        if (sys.argv[1:] or not isinstance(req, dict) or req.get('version') != VERSION
                or set(req) != set(FIELDS + ['version'])):
            raise ValueError
    except (ValueError, RecursionError):
        print(json.dumps({'error': 'invalid_request'}))
        return 2
    print(json.dumps(dict(version=VERSION, result=compare(*(req[k] for k in FIELDS)))))


if __name__ == '__main__':
    sys.exit(main())