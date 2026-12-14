# Code

Most people never need this folder.

| Folder | What it does |
|---|---|
| [tools](tools/brain.py) | One script. It checks the notes, searches them, and releases approved changes |
| [automation](automation/README.md) | Comes back to unfinished work. **Switched off** |
| [tests](tests/) | Checks that the scripts work |
| [test-answers](test-answers/README.md) | Correct answers for the practice cases. The agent must not read them |

Run the tests from the main folder:

```bash
python3 -m unittest discover -s code/tests
```
