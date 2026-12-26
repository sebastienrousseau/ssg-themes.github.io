#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check JSON-LD against schema.org's fields and Google's required ones.

schema_fields.json lists, for each type the site uses, the fields it uses
that https://schema.org/<Type> allows. A type or field outside the list is a
fault: look it up on that page, then add it. A misplaced field is valid JSON,
so nothing else notices it.

REQUIRED holds what Google asks of a type before it shows a rich result:
https://developers.google.com/search/docs/appearance/structured-data
Never invent a rating to satisfy it. Describe the thing with a type that
needs none, such as CreativeWork or SoftwareSourceCode.
"""
from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path

FIELDS = {name: set(fields) for name, fields in json.loads(Path(__file__).with_name("schema_fields.json").read_text(encoding="utf-8")).items()}
APP = (("name",), ("offers",), ("aggregateRating", "review"))
REQUIRED = {
    "SoftwareApplication": APP, "WebApplication": APP, "MobileApplication": APP,
    "Product": (("name",), ("offers", "aggregateRating", "review")),
    "FAQPage": (("mainEntity",),), "ProfilePage": (("mainEntity",),), "BreadcrumbList": (("itemListElement",),),
    "AccountingService": (("name",), ("address",)),
}


def nodes(data: object) -> Iterator[dict]:
    """Every typed entity, at any depth."""
    if isinstance(data, dict):
        if "@type" in data:
            yield data
        for value in data.values():
            yield from nodes(value)
    elif isinstance(data, list):
        for value in data:
            yield from nodes(value)


def check(node: dict, name: str) -> list[str]:
    missing = [f"{name} needs {' or '.join(choice)}" for choice in REQUIRED.get(name, ()) if not any(node.get(field) for field in choice)]
    if name not in FIELDS:
        return [*missing, f"{name} is not in schema_fields.json"]
    return missing + [f"{name} has no field {field}" for field in node if not field.startswith("@") and field not in FIELDS[name]]


def faults(data: object) -> list[str]:
    found = []
    for node in nodes(data):
        kinds = node["@type"] if isinstance(node["@type"], list) else [node["@type"]]
        for name in kinds:
            found += check(node, str(name))
    return found
