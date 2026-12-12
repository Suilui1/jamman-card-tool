#!/bin/bash
# Signiert »JamMan Card Tool.app« — mit festem Zertifikat, sonst ad-hoc.
#
# Anlaß 12.12.2026 (Julius: »B«): Die ad-hoc-Signatur gibt jedem Bau eine eigene
# Kennung. macOS bindet die Ordnerfreigabe (Datenschutz & Sicherheit → Dateien &
# Ordner) an diese Kennung; nach jedem Update fragt es deshalb erneut. Mit einem
# festen Zertifikat bleibt die Kennung gleich und die Freigabe gilt weiter.
#
# WARUM EIN EIGENES WERKZEUG: Die Signatur muß der LETZTE Schritt sein. In
# tools/baue_mac_dmg.sh wird das Bündel nach dem Hüllenbau noch verändert
# (Info.plist, Programmdateien in Contents/Resources) — jede Änderung danach
# bricht das Siegel wieder. Deshalb wird hier nach jeder Änderung erneut signiert.
#
# Das Zertifikat liegt im Login-Schlüsselbund (»JamMan Local Sign«). Fehlt es
# (etwa auf dem CI-Rechner), wird ad-hoc signiert und deutlich gewarnt: der Bau
# soll nicht scheitern, aber niemand soll glauben, es sei fest signiert.
#
# Aufruf: tools/signiere_buendel.sh <Pfad/zu/JamMan Card Tool.app>
# Rückgabe: 0 = signiert und geprüft, 1 = Signatur ungültig, 2 = Aufruf falsch
set -euo pipefail

APP=${1:-}
if [ -z "$APP" ] || [ ! -d "$APP" ]; then
    echo "Aufruf: tools/signiere_buendel.sh <Pfad/zu/JamMan Card Tool.app>" >&2
    exit 2
fi

SIGN_NAME=${JAMMAN_SIGN_IDENTITY:-JamMan Local Sign}
IDENTITAETEN=$(security find-identity -v -p codesigning 2>/dev/null || true)

case "$IDENTITAETEN" in
    *"$SIGN_NAME"*)
        codesign --force --deep --timestamp=none -s "$SIGN_NAME" "$APP"
        TAT="fest ($SIGN_NAME)"
        ;;
    *)
        codesign --force --deep --timestamp=none -s - "$APP"
        TAT="ad-hoc (Zertifikat nicht gefunden)"
        # KEINE Sonderzeichen direkt hinter der Variablen (12.12.2026, im CI
        # gemessen): In »$SIGN_NAME« sah die Bash des CI-Rechners das « als Teil
        # des Namens (»SIGN_NAME<0xC2>: unbound variable«) und schrieb ein
        # einzelnes 0xC2 in die Ausgabe — daran scheiterte danach die Update-Probe
        # mit UnicodeDecodeError. Deshalb ${…} mit Klammern und kein »« daneben.
        echo "  ACHTUNG: Zertifikat ${SIGN_NAME} fehlt - ad-hoc signiert." >&2
        ;;
esac

if ! codesign --verify --strict "$APP" 2>/dev/null; then
    echo "ABBRUCH: die Signatur ist nicht gueltig: $APP" >&2
    exit 1
fi

echo "  Signatur: $TAT"
codesign -dv --verbose=2 "$APP" 2>&1 \
    | grep -E "^(Identifier|Authority|Signature|TeamIdentifier)" \
    | sed 's/^/  /' || true
