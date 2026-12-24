# hermes-workflow-lab
Portable workflow experiments. Hermes is one possible host. Record evidence, limits and decisions before adopting automation.

## How we learn

Start with a recurring problem. Reproduce a failure, test a small change,
then record why to keep, revise or retire it on the [roadmap](https://github.com/joeywang/hermes-workflow-lab/issues/1).
Share synthetic examples, not private conversations or configuration.

## Review Guard (offline experiment, [#2](https://github.com/joeywang/hermes-workflow-lab/issues/2))

Run `python3 -B -m unittest -v` from the repository root. No dependencies or network required.

`review_guard.compare(review_base, review_head, current_base, current_head)`
expects trusted full SHA-1 commit IDs for the same PR. Missing, malformed or
null IDs return `unknown`. A change to either endpoint returns `stale`, even
if the patch is unchanged. `match` only means the two pairs agree. It says
nothing about approval, CI or merge safety. This is not an installable plugin yet.

## Portability boundary (experiment #19)

Hosts translate messages and present results. Providers fetch evidence or perform
explicitly authorized actions. Workflows compose versioned capabilities, not host
SDKs. Keep durable state in versioned external records, not chat history. Missing
capabilities must stop the step, never silently route private data to another provider.
These are design requirements; real host adapters are not yet verified.

### Offline review comparison

Run `python3 -B -S review_cli.py --describe` to inspect the contract. Send one JSON
object to `python3 -B -S review_cli.py` on stdin, for example:

```json
{"version":"review.compare/v1","review_base":null,"review_head":null,"current_base":null,"current_head":null}
```

Output: `{"version":"review.compare/v1","result":"unknown"}`. Supply trusted
40-digit nonzero hexadecimal commit IDs for the same PR. Either endpoint moving
means `stale`; `match` never authorizes a merge. Invalid envelopes return
`invalid_request` with exit 2. No network, credentials or persistent state required.
Test with `python3 -B -S -m unittest`.
