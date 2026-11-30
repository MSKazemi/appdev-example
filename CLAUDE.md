# calc
Run tests with `python3 -m unittest -q` from the repository root. Keep changes minimal.

## Publication policy
Automated publication is permitted for this repository: push a short-lived task branch, open a non-draft PR to main that says `Closes #N`, and merge with `gh pr merge N --merge` once the `unittest` check is green and the review below approves. No human review is required. Never push directly to main.
Every PR needs one independent review by a separate reviewer agent that did not write the change, before merging.
This repository is public: PR descriptions and comments must not include local filesystem paths, usernames or machine details.
