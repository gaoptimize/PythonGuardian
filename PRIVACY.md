# Privacy

Python Guardian stores job metadata, console transcripts, PANIC reports, Claude
Build preflights, and postmortems under `%LOCALAPPDATA%\PythonGuardian`.

When Claude Code supervision is used, relevant source context and failure evidence
may be processed through the Anthropic Claude account configured on the machine.
Evidence can include paths, traceback text, console output, exception messages,
and a redacted sample of local variables. Variable names associated with
credentials are removed, but automated redaction cannot guarantee that every
sensitive value will be recognized.

Python Guardian does not contain advertising or telemetry of its own. It does
not upload job artifacts to the publisher. Claude Code remains subject to the
terms and privacy settings of the user's Anthropic account.
