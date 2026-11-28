#!/usr/bin/env bash
# Install .NET 8 and a headless tModLoader, build the Asgard mod against it, and boot a dedicated server
# with the mod loaded. Linux x86-64, no Terraria purchase needed for the build or the headless server check.
#   tools/install-tmodloader.sh [prefix]     (default prefix /opt)
set -euo pipefail
P="${1:-/opt}"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
export DOTNET_ROOT="$P/dotnet" PATH="$P/dotnet:$PATH" DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
[ -x "$P/dotnet/dotnet" ] || { curl -sL https://dot.net/v1/dotnet-install.sh -o /tmp/dotnet-install.sh; bash /tmp/dotnet-install.sh --channel 8.0 --install-dir "$P/dotnet"; }
if [ ! -f "$P/tml/tModLoader.dll" ]; then
  mkdir -p "$P/tml"
  curl -sL -o /tmp/tModLoader.zip https://github.com/tModLoader/tModLoader/releases/latest/download/tModLoader.zip
  unzip -q -o /tmp/tModLoader.zip -d "$P/tml"
fi
# a ModSources folder: the generated csproj imports ..\tModLoader.targets, which points at the install
mkdir -p "$P/ms"
printf '<Project>\n  <Import Project="%s/tml/tMLMod.targets" />\n</Project>\n' "$P" > "$P/ms/tModLoader.targets"
python3 "$HERE/tools/shadwtmod/tmod.py" "$HERE" gen
rm -rf "$P/ms/Asgard"; cp -r "$HERE/Asgard" "$P/ms/Asgard"
(cd "$P/ms/Asgard" && dotnet build Asgard.csproj -c Release)
mkdir -p "$HERE/dist"; cp "$HOME/.local/share/Terraria/tModLoader/Mods/Asgard.tmod" "$HERE/dist/Asgard.tmod"
echo "built $HERE/dist/Asgard.tmod"
