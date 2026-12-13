# Chat Fixture Check

Check a text-only JSONL conversation before replaying it in a bot test. The report gives physical line numbers and omits message contents.

Clone the repository and run with Python 3.10 or later. No dependencies are required.

    python -B check_chat.py example.jsonl

The included fixture prints `Fixture passed validation.` Each nonblank line must be a JSON object with a nonempty string `content` and role `system`, `user`, or `assistant`. The optional system message comes first, and each assistant message follows a user message. This is a fixture format for simple text exchanges. Tool calls and multimodal messages are outside its schema.

The exit code is 0 for a valid fixture, 1 for validation errors, and 2 for argument or file errors. Run tests with `python -B -m unittest -v`.
