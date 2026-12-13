# Offline tests

## Inputs
- [Library tests](test_library.py) and ephemeral, synthetic directories.

## Process
1. Run `python3 -m unittest discover -s tests -v` at the root.
2. Inspect failures before changing the catalog, router or installer.

## Outputs
Only test status and isolated temporary files.

## Check
Require all tests to pass with no live business API calls.
