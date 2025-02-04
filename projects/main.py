#!/usr/bin/env python3
"""
Cria um novo projeto Android a partir do template
https://github.com/vald3nir/Apps-Android-Template

Altera apenas o nome do app e o package, inicializa o git e adiciona o
toolkit (https://github.com/vald3nir/Android-Toolkit.git) como submodule.

Uso:
    python3 create_android_project.py "Meu App" br.com.meuapp
    python3 create_android_project.py                      # modo interativo
    python3 create_android_project.py "Meu App" br.com.meuapp -o ~/projetos
    python3 create_android_project.py "Meu App" br.com.meuapp --template ./Apps-Android-Template
"""

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

# --------------------------------------------------------------------------- #
# Configuração do template
# --------------------------------------------------------------------------- #
TEMPLATE_URL = "https://github.com/vald3nir/Apps-Android-Template.git"
TOOLKIT_URL = "https://github.com/vald3nir/Android-Toolkit.git"
TOOLKIT_DIR = "toolkit"

OLD_PACKAGE = "com.vald3nir.projectbase"  # só este prefixo é trocado (com.vald3nir.toolkit permanece)
OLD_APP_NAME = "Meu Projeto"

# Pastas de código onde o package vira diretório
SOURCE_ROOTS = ("java", "kotlin")

# Itens que nunca são copiados do template
IGNORE_NAMES = {".git", ".gradle", ".idea", "build", ".kotlin", "local.properties",
                ".gitmodules", TOOLKIT_DIR}

KEYWORDS = {
    "abstract", "assert", "boolean", "break", "byte", "case", "catch", "char", "class",
    "const", "continue", "default", "do", "double", "else", "enum", "extends", "final",
    "finally", "float", "for", "goto", "if", "implements", "import", "instanceof", "int",
    "interface", "long", "native", "new", "package", "private", "protected", "public",
    "return", "short", "static", "strictfp", "super", "switch", "synchronized", "this",
    "throw", "throws", "transient", "try", "void", "volatile", "while", "fun", "val",
    "var", "when", "object", "in", "is", "as", "null", "true", "false",
}

PACKAGE_RE = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$")


# --------------------------------------------------------------------------- #
# Utilitários
# --------------------------------------------------------------------------- #
def fail(message: str) -> None:
    print(f"\n[erro] {message}", file=sys.stderr)
    sys.exit(1)


def run(cmd, cwd=None, check=True):
    print(f"  $ {' '.join(map(str, cmd))}")
    return subprocess.run(cmd, cwd=cwd, check=check)


def validate_package(package: str) -> None:
    if not PACKAGE_RE.match(package):
        fail("Package inválido. Use letras minúsculas, números e '_', separados por '.', "
             "com pelo menos dois níveis (ex.: br.com.meuprojeto).")
    bad = [p for p in package.split(".") if p in KEYWORDS]
    if bad:
        fail(f"O package contém palavra reservada: {', '.join(bad)}")


def slugify(name: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "-", name).strip("-").lower()
    return slug or "novo-projeto"


def escape_for(path: Path, value: str) -> str:
    """Escapa o nome do app conforme o tipo do arquivo onde será inserido."""
    if path.suffix == ".xml":
        # strings.xml: & < > e apóstrofo precisam de escape
        return xml_escape(value).replace("'", "\\'")
    if path.suffix == ".kts":
        return value.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$")
    return value


# --------------------------------------------------------------------------- #
# Etapas
# --------------------------------------------------------------------------- #
def obtain_template(template: str | None, workdir: Path) -> Path:
    if template:
        path = Path(template).expanduser().resolve()
        if not path.is_dir():
            fail(f"Template não encontrado: {path}")
        return path
    dest = workdir / "template"
    print(f"Baixando template: {TEMPLATE_URL}")
    run(["git", "clone", "--depth", "1", TEMPLATE_URL, str(dest)])
    return dest


def copy_template(src: Path, dest: Path) -> None:
    def ignore(_dir, names):
        return [n for n in names if n in IGNORE_NAMES]

    shutil.copytree(src, dest, ignore=ignore, symlinks=True)


def replace_in_files(root: Path, package: str, app_name: str) -> int:
    changed = 0
    for path in root.rglob("*"):
        if not path.is_file() or path.is_symlink():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue  # binário (webp, jar, etc.)

        new_text = text.replace(OLD_PACKAGE, package)
        new_text = new_text.replace(OLD_APP_NAME, escape_for(path, app_name))

        if new_text != text:
            path.write_text(new_text, encoding="utf-8", newline="")
            changed += 1
    return changed


def move_package_dirs(root: Path, package: str) -> None:
    old_rel = Path(*OLD_PACKAGE.split("."))
    new_rel = Path(*package.split("."))

    for src_set in (root / "app" / "src").glob("*"):
        for kind in SOURCE_ROOTS:
            base = src_set / kind
            old_dir = base / old_rel
            if not old_dir.is_dir():
                continue
            new_dir = base / new_rel
            new_dir.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(old_dir), str(new_dir))
            # remove diretórios antigos que ficaram vazios (com/vald3nir, com)
            parent = old_dir.parent
            while parent != base and parent.exists() and not any(parent.iterdir()):
                parent.rmdir()
                parent = parent.parent


def setup_git(project: Path, skip_submodule: bool, skip_commit: bool) -> None:
    print("\nConfigurando git...")
    if run(["git", "init", "-b", "main"], cwd=project, check=False).returncode != 0:
        run(["git", "init"], cwd=project)

    if not skip_submodule:
        run(["git", "submodule", "add", TOOLKIT_URL, TOOLKIT_DIR], cwd=project)
        run(["git", "submodule", "update", "--init", "--recursive"], cwd=project)

    if not skip_commit:
        run(["git", "add", "-A"], cwd=project)
        run(["git", "commit", "-m", "Initial commit"], cwd=project, check=False)


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main() -> None:
    parser = argparse.ArgumentParser(description="Cria um projeto Android a partir do template.")
    parser.add_argument("name", nargs="?", help='Nome do app (ex.: "Meu App")')
    parser.add_argument("package", nargs="?", help="Package (ex.: br.com.meuprojeto)")
    parser.add_argument("-o", "--output", default=".", help="Diretório onde o projeto será criado (padrão: atual)")
    parser.add_argument("--template", help="Caminho de um clone local do template (padrão: baixa do GitHub)")
    parser.add_argument("--skip-submodule", action="store_true", help="Não adiciona o toolkit como submodule")
    parser.add_argument("--no-commit", action="store_true", help="Não cria o commit inicial")
    args = parser.parse_args()

    name = (args.name or input("Nome do projeto: ")).strip()
    package = (args.package or input("Package (ex.: br.com.meuprojeto): ")).strip()

    if not name:
        fail("O nome do projeto não pode ser vazio.")
    validate_package(package)

    output = Path(args.output).expanduser().resolve()
    project = output / slugify(name)
    if project.exists():
        fail(f"A pasta já existe: {project}")
    if shutil.which("git") is None:
        fail("git não encontrado no PATH.")

    output.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        template = obtain_template(args.template, Path(tmp))
        print(f"\nCriando projeto em: {project}")
        copy_template(template, project)

    changed = replace_in_files(project, package, name)
    move_package_dirs(project, package)
    print(f"  {changed} arquivo(s) atualizado(s); package -> {package}; app -> {name}")

    try:
        setup_git(project, args.skip_submodule, args.no_commit)
    except subprocess.CalledProcessError as exc:
        fail(f"Falha em um comando git ({exc}). O projeto foi criado em {project}, "
             "mas o git/submodule precisa ser finalizado manualmente.")

    print(f"""
Projeto criado com sucesso!

  Nome:    {name}
  Package: {package}
  Pasta:   {project}

Atenção — revise em app/build.gradle.kts:
  * AppEnvironmentParameters.from(envFilePath = ...) aponta para o caminho do template
  * BASE_API e demais buildConfigField
""")


if __name__ == "__main__":
    main()