# mail-anchors

Marks what a mail mentions as kuvert anchors, so orkestrator can highlight it and offer
the actions that take it up.

## Actions

- **`mark_mail(message, model)`**: a language model (through alpaka) finds the addresses,
  dates, people and phone numbers in the mail's text; they go on the mail as anchors
  (`@kuvert/anchor`), replacing the ones this app put there before. Run it by hand, or from
  a trigger on new mail (`@kuvert/message` CREATED, team mailboxes only).
- **`locate_address(anchor)`**: an OpenStreetMap search for an address anchor. Its port
  requires `@kuvert/anchor_kind = address`, so orkestrator offers it on addresses only.

Any app can add an action for a kind the same way:

```python
AddressAnchor = Annotated[
    Anchor, Requires(key="@kuvert/anchor_kind", operator=DescriptorOperator.EQUALS, value="address")
]
```

## Kinds and their values

| kind | `value` |
| --- | --- |
| `address` | `{"query": "Hauptstr. 1, 10115 Berlin"}` |
| `date` | `{"iso": "2027-01-08"}` or `{"iso": "2027-01-08T14:00"}` |
| `person` | `{"name": "Ana Lima"}` |
| `phone` | `{"number": "+49 30 1234"}` |

## Mail is untrusted

The model reads someone else's text, so its answer is held to it: a kind outside the table,
a value that does not fit its kind, or a quote the mail does not hold is dropped (kuvert
refuses such a quote too). An anchor never runs anything: clicking one opens the actions
for its kind, and you choose.

Run: `arkitekt run dev`
