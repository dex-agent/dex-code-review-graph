"""Controle negativo de ocultação lexical (missão do dono 22/12).

``new lib.Mailer()`` dentro de uma função cujo PARÂMETRO se chama ``lib`` não
pode ligar ao import de namespace ocultado. O contrato é binário: liga só ao
alvo comprovado (aqui, nenhum é comprovável) ou permanece não resolvido —
nunca uma aresta falsa para o ``Mailer`` de ``lib.ts``.
"""

from pathlib import Path

from code_review_graph.parser import CodeParser

LIB = "export class Mailer {}\n"
USE = (
    'import * as lib from "./lib";\n'
    "\n"
    "class AlternateMailer {}\n"
    "\n"
    "export function outside() {\n"
    "  return new lib.Mailer();\n"
    "}\n"
    "\n"
    "export function inside(lib: { Mailer: typeof AlternateMailer }) {\n"
    "  return new lib.Mailer();\n"
    "}\n"
    "\n"
    "inside({ Mailer: AlternateMailer });\n"
)


def _ctor_targets(tmp_path: Path, use_name: str) -> list[str]:
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    path = tmp_path / use_name
    path.write_text(USE, encoding="utf-8")
    _, edges = CodeParser(tmp_path).parse_file(path)
    root = tmp_path.resolve().as_posix() + "/"
    return sorted(
        e.target.replace(root, "")
        for e in edges if e.kind == "CALLS" and "Mailer" in e.target
    )


def test_outside_links_to_the_exported_class(tmp_path):
    targets = _ctor_targets(tmp_path, "use.ts")
    assert "lib.ts::Mailer" in targets


def test_inside_never_links_to_the_shadowed_import(tmp_path):
    targets = _ctor_targets(tmp_path, "use.ts")
    # o alvo do parâmetro (AlternateMailer em runtime) não é comprovável
    # estaticamente pelo import_map: a aresta tem de ficar ausente,
    # nunca apontar ao Mailer de lib.ts pelo import ocultado
    inside_ok = "use.ts::AlternateMailer" in targets or targets.count("lib.ts::Mailer") == 1
    assert inside_ok, f"inside vazou para o import ocultado: {targets}"


import pytest

SHADOW_CASES = [
    ("arrow-single-param", 'import * as lib from "./lib";\nexport const f = (lib) => new lib.Mailer();'),
    ("arrow-single-param-block", 'import * as lib from "./lib";\nexport const f = lib => { return new lib.Mailer(); };'),
    ("generator-param", 'import * as lib from "./lib";\nexport function* f(lib) { return new lib.Mailer(); }'),
    ("catch-binding", 'import * as lib from "./lib";\nexport function f() { try { g(); } catch (lib) { return new lib.Mailer(); } }'),
    ("const-local", 'import * as lib from "./lib";\nexport function f() { const lib = other; return new lib.Mailer(); }'),
    ("class-local", 'import * as lib from "./lib";\nexport function f() { class lib {} return new lib.Mailer(); }'),
    ("function-local", 'import * as lib from "./lib";\nexport function f() { function lib() {} return new lib.Mailer(); }'),
    ("identifier-param", 'import { Mailer } from "./lib";\nexport function f(Mailer) { return new Mailer(); }'),
]
@pytest.mark.parametrize(("label", "source"), SHADOW_CASES)
def test_local_bindings_shadow_the_import(tmp_path, label, source):
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    (tmp_path / "use.ts").write_text(source + "\n", encoding="utf-8")
    _, edges = CodeParser(tmp_path).parse_file(tmp_path / "use.ts")
    targets = [
        e.target for e in edges
        if e.kind == "CALLS" and e.target.endswith("lib.ts::Mailer")
    ]
    assert targets == [], f"{label}: aresta falsa para o import ocultado"


@pytest.mark.parametrize(("label", "source"), [
    ("type-only-named", 'import type { Mailer } from "./lib";\nexport function f() { return new Mailer(); }'),
    ("type-only-inline-spec", 'import { type Mailer } from "./lib";\nexport function f() { return new Mailer(); }'),
    ("type-only-namespace", 'import type * as lib from "./lib";\nexport function f() { return new lib.Mailer(); }'),
])
def test_type_only_imports_are_not_constructible(tmp_path, label, source):
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    (tmp_path / "use.ts").write_text(source + "\n", encoding="utf-8")
    _, edges = CodeParser(tmp_path).parse_file(tmp_path / "use.ts")
    targets = [
        e.target for e in edges
        if e.kind == "CALLS" and "Mailer" in e.target
    ]
    assert targets == [], f"{label}: import de tipo virou alvo construtível"


def test_sibling_param_does_not_shadow(tmp_path):
    source = (
        'import * as lib from "./lib";\n'
        "function other(lib) {}\n"
        "export function f() { return new lib.Mailer(); }\n"
    )
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    (tmp_path / "use.ts").write_text(source, encoding="utf-8")
    _, edges = CodeParser(tmp_path).parse_file(tmp_path / "use.ts")
    assert any(
        e.kind == "CALLS" and e.target.endswith("lib.ts::Mailer") for e in edges
    )


@pytest.mark.parametrize(("label", "source"), [
    ("for-of", 'import * as lib from "./lib";\nexport function f(xs) { for (const lib of xs) { new lib.Mailer(); } }'),
    ("for-in", 'import * as lib from "./lib";\nexport function f(o) { for (const lib in o) { new lib.Mailer(); } }'),
    ("for-let", 'import * as lib from "./lib";\nexport function f() { for (let lib = 0; lib < 2; lib++) { new lib.Mailer(); } }'),
    ("switch-case-const", 'import * as lib from "./lib";\nexport function f(x) { switch (x) { case 1: const lib = other; return new lib.Mailer(); } }'),
])
def test_for_and_switch_bindings_shadow_the_import(tmp_path, label, source):
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    (tmp_path / "use.ts").write_text(source + "\n", encoding="utf-8")
    _, edges = CodeParser(tmp_path).parse_file(tmp_path / "use.ts")
    targets = [
        e.target for e in edges
        if e.kind == "CALLS" and e.target.endswith("lib.ts::Mailer")
    ]
    assert targets == [], f"{label}: aresta falsa para o import ocultado"


def test_type_only_alias_does_not_construct(tmp_path):
    (tmp_path / "lib.ts").write_text("export class Foo {}\n", encoding="utf-8")
    (tmp_path / "use.ts").write_text(
        'import type { Foo as Bar } from "./lib";\n'
        "export function f() { return new Bar(); }\n",
        encoding="utf-8",
    )
    _, edges = CodeParser(tmp_path).parse_file(tmp_path / "use.ts")
    assert [e.target for e in edges if e.kind == "CALLS"] == []


def test_type_only_alias_does_not_shadow_the_original_name(tmp_path):
    (tmp_path / "use.ts").write_text(
        'import type { Mailer as Bar } from "./lib";\n'
        "class Mailer {}\n"
        "export function f() { return new Mailer(); }\n",
        encoding="utf-8",
    )
    _, edges = CodeParser(tmp_path).parse_file(tmp_path / "use.ts")
    targets = [e.target for e in edges if e.kind == "CALLS"]
    assert any(t.endswith("use.ts::Mailer") for t in targets), targets


def test_local_class_is_still_the_construction_target(tmp_path):
    source = (
        'import { Mailer as M } from "./lib";\n'
        "export function f() { class Mailer {} return new Mailer(); }\n"
    )
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    (tmp_path / "use.ts").write_text(source, encoding="utf-8")
    _, edges = CodeParser(tmp_path).parse_file(tmp_path / "use.ts")
    targets = [e.target for e in edges if e.kind == "CALLS"]
    assert any(t.endswith("use.ts::Mailer") for t in targets), targets
    assert not any(t.endswith("lib.ts::Mailer") for t in targets), targets


def test_switch_default_binding_shadows_the_import(tmp_path):
    source = (
        'import * as lib from "./lib";\n'
        "export function f(x) { switch (x) { default: const lib = other; return new lib.Mailer(); } }\n"
    )
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    (tmp_path / "use.ts").write_text(source, encoding="utf-8")
    _, edges = CodeParser(tmp_path).parse_file(tmp_path / "use.ts")
    assert [
        e.target for e in edges
        if e.kind == "CALLS" and e.target.endswith("lib.ts::Mailer")
    ] == []


@pytest.mark.parametrize("decl", ["class Mailer {}", "function Mailer() {}"])
def test_local_callable_wins_over_same_named_import(tmp_path, decl):
    source = (
        'import { Mailer } from "./lib";\n'
        f"export function f() {{ {decl} return new Mailer(); }}\n"
    )
    (tmp_path / "lib.ts").write_text(LIB, encoding="utf-8")
    (tmp_path / "use.ts").write_text(source, encoding="utf-8")
    _, edges = CodeParser(tmp_path).parse_file(tmp_path / "use.ts")
    targets = [e.target for e in edges if e.kind == "CALLS"]
    assert any(t.endswith("use.ts::Mailer") for t in targets), targets
    assert not any(t.endswith("lib.ts::Mailer") for t in targets), targets
