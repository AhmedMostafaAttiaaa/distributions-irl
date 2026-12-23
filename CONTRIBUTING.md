# Contributing

Thanks for reading the book. Corrections are welcome.

- **Found a mistake?** Open an issue with the lesson name (for example `06_03`), what is wrong, and what you expected.
- **Fixing it yourself?** Edit the notebook, re-run it top to bottom (`jupyter nbconvert --to notebook --execute --inplace <notebook>`) and keep its `assert` cells passing.
- **Lesson pages** are single HTML files under 150 KB with no console errors. After adding a lesson run `python tools/build_book.py` and `python tools/link_book.py`.
- Readability beats cleverness: one idea per code cell, with a short explanation before it.
