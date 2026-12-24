import json
import sys

from review_guard import compare

VERSION = 'review.compare/v1'
FIELDS = ['review_base', 'review_head', 'current_base', 'current_head']


RESULTS = ['match', 'stale', 'unknown']
INVALID = {'error': 'invalid_request'}
MANIFEST = {
    'version': VERSION, 'inputs': FIELDS, 'results': RESULTS,
    'permissions': [], 'execution': 'local', 'state': 'none',
    'request': {
        'type': 'object', 'required': ['version', *FIELDS],
        'properties': {'version': {'const': VERSION}, **{key: {} for key in FIELDS}},
        'additionalProperties': False, 'duplicateKeys': 'reject',
    },
    'pin': {'pattern': '^[0-9a-fA-F]{40}$', 'exclude': '0' * 40, 'invalid': 'unknown'},
    'responses': {'0': {'version': VERSION, 'result': RESULTS}, '2': INVALID},
}


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('duplicate field')
    return obj


def main():
    if sys.argv[1:] == ['--describe']:
        print(json.dumps(MANIFEST))
        return 0
    try:
        req = json.load(sys.stdin, object_pairs_hook=unique_object)
        if (sys.argv[1:] or not isinstance(req, dict) or req.get('version') != VERSION
                or set(req) != set(FIELDS + ['version'])):
            raise ValueError
    except (ValueError, RecursionError):
        print(json.dumps(INVALID))
        return 2
    print(json.dumps(dict(version=VERSION, result=compare(*(req[k] for k in FIELDS)))))


if __name__ == '__main__':
    sys.exit(main())