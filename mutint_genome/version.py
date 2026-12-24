"""The version of mutint-genome itself.

An installed app contributes a version by exposing `__version__` from a `version` submodule;
`./mutint version` finds it that way, `/about` through `register_about_section` in apps.py.
`NAME` is what `./mutint version` prints and what `--component` matches.

Bump with `./mutint version --bump patch --component mutint-genome`, and tag the release
commit `v<version>` to match.
"""

NAME = "mutint-genome"

__version__ = "0.0.1"
