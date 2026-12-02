#!/usr/bin/env bash
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
for c in gh keytool base64 sha256sum; do command -v "$c" >/dev/null || { echo "Missing: $c" >&2; exit 1; }; done
gh auth status >/dev/null
repo=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
private=$(gh repo view "$repo" --json isPrivate --jq .isPrivate)
[[ "$private" == true ]] || { echo 'Use a private repository for this project.' >&2; exit 1; }
keydir="$HOME/.mr-quran-signing"
mkdir -p "$keydir"; chmod 700 "$keydir"
key=${1:-$keydir/mr-al-quran-release.p12}
alias=${2:-mr-al-quran}
pin=$(gh variable list -R "$repo" --json name,value --jq '.[] | select(.name == "QURAN_CERT_SHA256") | .value')
if [[ ! -f "$key" ]]; then
  [[ -z "$pin" && $# -eq 0 ]] || { echo 'Existing signing identity or explicit keystore not found. Restore the original key; do not generate a replacement.' >&2; exit 1; }
  existing=$(gh secret list -R "$repo" --json name --jq '.[] | select(.name == "QURAN_KEYSTORE_B64") | .name')
  [[ -z "$existing" ]] || { echo 'Existing signing secret found. Restore the original keystore first.' >&2; exit 1; }
  echo 'Creating a NEW signing key. It will not match old debug APKs.'
  read -rsp 'New keystore password (at least 12 characters): ' QURAN_STORE_PASSWORD; echo
  read -rsp 'Confirm password: ' confirm; echo
  [[ ${#QURAN_STORE_PASSWORD} -ge 12 && "$QURAN_STORE_PASSWORD" == "$confirm" ]] || { echo 'Passwords differ or too short.' >&2; exit 1; }
  unset confirm
  export QURAN_STORE_PASSWORD
  keytool -genkeypair -storetype PKCS12 -keystore "$key" -alias "$alias" -keyalg RSA -keysize 3072 -validity 36500 -dname 'CN=MR Al Quran, O=MR VisionTech, C=IN' -storepass:env QURAN_STORE_PASSWORD -keypass:env QURAN_STORE_PASSWORD
  QURAN_KEY_PASSWORD=$QURAN_STORE_PASSWORD
else
  echo "Reusing existing keystore: $key"
  read -rsp 'Keystore password: ' QURAN_STORE_PASSWORD; echo
  read -rsp 'Key password (Enter if same): ' QURAN_KEY_PASSWORD; echo
  QURAN_KEY_PASSWORD=${QURAN_KEY_PASSWORD:-$QURAN_STORE_PASSWORD}
fi
export QURAN_STORE_PASSWORD QURAN_KEY_PASSWORD
# Export a temporary CSR to verify private-key password, without exporting the private key.
keytool -certreq -keystore "$key" -alias "$alias" -storepass:env QURAN_STORE_PASSWORD -keypass:env QURAN_KEY_PASSWORD >/dev/null
fingerprint=$(keytool -exportcert -keystore "$key" -alias "$alias" -storepass:env QURAN_STORE_PASSWORD | sha256sum | cut -d ' ' -f 1)
[[ -z "$pin" || "$pin" == "$fingerprint" ]] || { echo 'Certificate differs from pinned signing identity. Refusing to replace it.' >&2; exit 1; }
echo "Repository: $repo"
echo "Certificate SHA-256: $fingerprint"
read -rp 'Set signing secrets for this repository? Type YES: ' ok
[[ "$ok" == YES ]] || exit 1
base64 -w 0 "$key" | gh secret set QURAN_KEYSTORE_B64 -R "$repo"
printf '%s' "$QURAN_STORE_PASSWORD" | gh secret set QURAN_STORE_PASSWORD -R "$repo"
printf '%s' "$QURAN_KEY_PASSWORD" | gh secret set QURAN_KEY_PASSWORD -R "$repo"
printf '%s' "$alias" | gh secret set QURAN_KEY_ALIAS -R "$repo"
gh variable set QURAN_CERT_SHA256 -R "$repo" --body "$fingerprint"
unset QURAN_STORE_PASSWORD QURAN_KEY_PASSWORD
echo 'Signing configuration saved. Back up the keystore and password securely, outside Git.'
echo "Keystore: $key"
