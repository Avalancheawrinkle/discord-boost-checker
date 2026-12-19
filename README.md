# Check Discord Member Boosts

Reads a saved Discord member JSON object and reports whether `premium_since` indicates an active boost. This is useful for checking stored Discord API responses without making a network request.

Requires Python 3.11. Uses only the Python standard library.

## Quickstart

Create `member.json`:

```json
{
  "premium_since": "2024-01-15T12:00:00+00:00"
}
```

Run:

```console
python entry.py --input member.json
```

Output:

```json
{"boosting":true,"premium_since":"2024-01-15T12:00:00+00:00"}
```

## Input and output

`--input` is required and must point to a UTF-8 JSON file containing one object with the exact field name `premium_since`.

- A string value produces `"boosting": true`.
- JSON `null` produces `"boosting": false`.
- The `premium_since` value is copied to the output; timestamps are not parsed or validated.

The command writes one compact JSON object to standard output with the fields `boosting` and `premium_since`. Invalid JSON, a non-object value, a missing `premium_since` field, or a value that is neither a string nor `null` prints `error: ...` to standard error and exits with status 1.

<!-- checked: 2026-12-19 -->
