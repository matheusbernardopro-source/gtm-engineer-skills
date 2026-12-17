"""Validate the local package itself, independently of the user's Codex profile."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "plugins" / "gtm-engineer-skills"
SKILLS = PACKAGE / "skills"
ROUTER = (SKILLS / "ask-gtm/SKILL.md").read_text(encoding="utf-8")
FICHAS: tuple[tuple[str, int], ...] = (
    ("map-gtm", 7),
    ("define-icp", 14),
    ("define-stages", 10),
    ("design-inbound", 8),
    ("design-outbound", 9),
    ("review-pipeline", 9),
    ("plan-attribution", 9),
    ("manage-expansion", 11),
)


class PluginContract(unittest.TestCase):
    def test_marketplace_discovers_plugin(self) -> None:
        catalog = ROOT / ".agents/plugins/marketplace.json"
        entry: object = json.loads(catalog.read_text(encoding="utf-8"))
        match entry:
            case {"plugins": [{"source": {"path": str(path)}, "name": str(name)}]}:
                self.assertEqual(ROOT / path, PACKAGE)
                self.assertEqual(name, PACKAGE.name)
            case _:
                self.fail(f"{entry!r} deve ter um plugin local com nome e caminho.")

    def test_manifest_points_to_skills(self) -> None:
        manifest = PACKAGE / ".codex-plugin/plugin.json"
        plugin: object = json.loads(manifest.read_text(encoding="utf-8"))
        match plugin:
            case {"name": str(name), "skills": str(path)}:
                self.assertEqual(name, PACKAGE.name)
                self.assertEqual(PACKAGE / path, SKILLS)
            case _:
                self.fail(f"{plugin!r} deve informar name e skills como texto.")
        self.assertTrue((SKILLS / "ask-gtm/SKILL.md").is_file())

    def test_router_opens_each_specialist(self) -> None:
        expected = {nome for nome, _ in FICHAS} | {
            "model-gtm-data",
            "govern-gtm",
            "improve-gtm",
            "evaluate-gtm-ai",
            "audit-gtm-stack",
            "gtm-glossary",
        }
        self.assertEqual(set(re.findall(r"\.\./([a-z-]+)/SKILL\.md", ROUTER)), expected)
        for name in expected:
            self.assertTrue((SKILLS / name / "SKILL.md").is_file(), name)

    def test_fichas_preservam_a_ordem_e_os_campos(self) -> None:
        for numero, (nome, tamanho) in enumerate(FICHAS, 1):
            folha = SKILLS / nome / "references" / "ficha.md"
            conteudo = folha.read_text(encoding="utf-8")
            self.assertTrue(conteudo.startswith(f"# Ficha {numero:02} "), nome)
            linhas = [
                linha for linha in conteudo.splitlines() if linha.startswith("| ")
            ]
            self.assertEqual(len(linhas) - 1, tamanho, nome)
            self.assertTrue(all(linha.count("|") == 4 for linha in linhas), nome)

    def test_skill_prompts_use_discovered_names(self) -> None:
        for path in SKILLS.glob("*/SKILL.md"):
            name = path.parent.name
            body = path.read_text(encoding="utf-8")
            self.assertIn(f"\nname: {name}\ndescription: ", body)
            interface = path.parent / "agents" / "openai.yaml"
            self.assertIn(
                f"${PACKAGE.name}:{name}", interface.read_text(encoding="utf-8")
            )

    def test_links_resolve_inside_plugin(self) -> None:
        for path in SKILLS.rglob("*.md"):
            for target in re.findall(
                r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")
            ):
                linked = (path.parent / target).resolve()
                self.assertTrue(
                    linked.is_relative_to(PACKAGE) and linked.is_file(), linked
                )

    def test_categorias_e_diagnostico_completos(self) -> None:
        matriz = SKILLS / "audit-gtm-stack/references/sistemas.md"
        self.assertEqual(matriz.read_text(encoding="utf-8").count("\n| "), 12)
        self.assertEqual(
            re.findall(r"^\| ([1-5]) ", ROUTER, re.MULTILINE), list("12345")
        )

    def test_manual_tracks_the_router_catalog(self) -> None:
        manual = (ROOT / "README.md").read_text(encoding="utf-8")
        prefix = SKILLS.relative_to(ROOT).as_posix()
        for line in ROUTER.splitlines():
            if "/SKILL.md)" in line:
                self.assertIn(line.replace("](../", f"]({prefix}/"), manual)
