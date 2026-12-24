# hermes-workflow-lab
Small, testable workflow experiments for Hermes Agent. Record evidence, limits and decisions before adopting automation.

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
