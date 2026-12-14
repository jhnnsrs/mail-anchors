"""What the model answers is held to the mail's text; locate asks for an address."""

import app as M

MAIL = "Hi,\nwe meet at Hauptstr. 1,\n10115 Berlin on 2027-01-08.\nCall Ana: +49 30 1234"


def test_only_what_the_mail_holds_is_kept():
    answer = """```json
    {"anchors": [
      {"kind": "address", "exact": "Hauptstr. 1, 10115 Berlin", "value": {"query": "Hauptstr. 1, 10115 Berlin"}},
      {"kind": "address", "exact": "Elm Street 5", "value": {"query": "Elm Street 5"}},
      {"kind": "date", "exact": "2027-01-08", "value": {}},
      {"kind": "shell", "exact": "Hi", "value": {}},
      {"kind": "phone", "exact": "+49 30 1234", "value": {"number": "+49301234"}}
    ]}
    ```"""
    kept = M.anchors_from(MAIL, answer)
    assert [(a.kind, a.exact) for a in kept] == [
        ("address", "Hauptstr. 1, 10115 Berlin"),  # invented, untyped and unknown dropped
        ("phone", "+49 30 1234"),
    ]
    assert kept[0].prefix.endswith("we meet at ")


def test_locate_requires_an_address():
    declaration = M.app.registry.to_implement_agent_input().model_dump(mode="json", exclude_none=True)
    [locate] = [i for i in declaration["implementations"] if i["interface"] == "locate_address"]
    [port] = locate["definition"]["args"]
    assert port["identifier"] == "@kuvert/anchor"
    assert port["requires"] == [{"key": "@kuvert/anchor_kind", "operator": "EQUALS", "value": "address"}]
