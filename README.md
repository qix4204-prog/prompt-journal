# prompt-journal

A simple command-line tool for saving and searching prompts and AI experiment notes.

I made it while learning Python and experimenting with AI-assisted workflows. It uses only Python's standard library and stores entries in a local JSON file.

## Usage

Add a prompt:

```bash
python3 prompt_journal.py add --title "Summarize" --prompt "Summarize this text:" --tags writing,summary
```

List saved prompts:

```bash
python3 prompt_journal.py list
```

Search saved prompts:

```bash
python3 prompt_journal.py search summary
```

Entries are saved to `prompts.json` in the current folder by default.
