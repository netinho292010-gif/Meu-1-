#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Uso: $0 /caminho/para/portfolio-ifrn-organizado-v2.zip"
  exit 1
fi

ZIP_PATH="$(realpath "$1")"
REPO_ROOT="$(git rev-parse --show-toplevel)"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

if [[ ! -f "$ZIP_PATH" ]]; then
  echo "Arquivo ZIP não encontrado: $ZIP_PATH" >&2
  exit 1
fi

unzip -q "$ZIP_PATH" -d "$TMP_DIR"
SOURCE_DIR="$TMP_DIR/portfolio-ifrn-organizado-v2"
DEST_DIR="$REPO_ROOT/portfolio-academico"

if [[ ! -d "$SOURCE_DIR" ]]; then
  echo "O ZIP não contém a pasta esperada portfolio-ifrn-organizado-v2." >&2
  exit 1
fi

mkdir -p "$DEST_DIR"
cp -a "$SOURCE_DIR/." "$DEST_DIR/"

git -C "$REPO_ROOT" add portfolio-academico

if git -C "$REPO_ROOT" diff --cached --quiet; then
  echo "Nenhuma alteração nova para registrar."
  exit 0
fi

echo "Arquivos preparados em: $DEST_DIR"
git -C "$REPO_ROOT" status --short
read -r -p "Criar commit com esses arquivos? [s/N] " CONFIRM
if [[ ! "$CONFIRM" =~ ^[sS]$ ]]; then
  echo "Operação cancelada. Os arquivos continuam na pasta local."
  exit 0
fi

git -C "$REPO_ROOT" commit -m "Adicionar projetos acadêmicos organizados"
BRANCH="$(git -C "$REPO_ROOT" branch --show-current)"
read -r -p "Enviar o commit para origin/$BRANCH? [s/N] " PUSH
if [[ "$PUSH" =~ ^[sS]$ ]]; then
  git -C "$REPO_ROOT" push origin "$BRANCH"
else
  echo "Commit salvo localmente. Para publicar depois, execute: git push origin $BRANCH"
fi
