#!/usr/bin/env bash
# El sistema original (LP2) versionaba un par de claves RSA de desarrollo en src/main/resources/keys/.
# Esta copia NO las incluye (hallazgo de la auditoría): se generan en tu equipo y git las ignora.
set -euo pipefail
DIR="$(cd "$(dirname "$0")/../.." && pwd)/sistema-auditado/sales-backend/src/main/resources/keys"
mkdir -p "$DIR"
if [ ! -f "$DIR/dev-private.pem" ]; then
  openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out "$DIR/dev-private.pem" 2>/dev/null
  openssl pkey -in "$DIR/dev-private.pem" -pubout -out "$DIR/dev-public.pem"
  echo "   claves de desarrollo generadas en $DIR (git las ignora)"
fi
