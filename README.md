# Equibles plugin test cases

Test cases for the Equibles skill, kept on this branch so the published plugin on `main` holds only what it needs to run.

To run them, check out `main` and this branch side by side, then from the `main` checkout (which ignores `evals/`):

    cp -r <this checkout>/evals .
    claude plugin eval .
