#!/usr/bin/env bash
#
# Build the StudySphere release AAB from a NEUTRAL directory, so no account
# username (e.g. /home/mohit_jain/...) gets baked into the compiled Python
# bytecode or the native .so files. Run this on the Linux build machine
# instead of calling `buildozer android release` directly inside your home
# folder.
#
# Usage:
#   export P4A_RELEASE_KEYSTORE=/secure/path/studysphere-upload.jks
#   export P4A_RELEASE_KEYSTORE_PASSWD='...'
#   export P4A_RELEASE_KEYALIAS=upload
#   export P4A_RELEASE_KEYALIAS_PASSWD='...'
#   bash build_release.sh [project-dir]
#
# project-dir defaults to StudySphere_full/StudySphere (relative to this script).
# The keystore and passwords are read from the environment only; this script
# never stores or prints them. Keep the .jks out of the project tree.

set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
# Default project: this folder if it holds the app, else the full build tree.
if [ -n "${1:-}" ]; then
  project="$1"
elif [ -f "$here/buildozer.spec" ]; then
  project="$here"
else
  project="$here/StudySphere_full/StudySphere"
fi
# Neutral build root: no username in the path. Override with SS_BUILD_ROOT.
build_root="${SS_BUILD_ROOT:-/tmp/studysphere-build}"

if [ ! -f "$project/buildozer.spec" ]; then
  echo "error: no buildozer.spec in '$project'." >&2
  echo "Pass the project directory as the first argument." >&2
  exit 1
fi

for v in P4A_RELEASE_KEYSTORE P4A_RELEASE_KEYSTORE_PASSWD P4A_RELEASE_KEYALIAS P4A_RELEASE_KEYALIAS_PASSWD; do
  if [ -z "${!v:-}" ]; then
    echo "error: \$$v is not set. Export the four P4A_RELEASE_* signing variables first (see the header of this script)." >&2
    exit 1
  fi
done

echo ">> source project : $project"
echo ">> neutral build  : $build_root"

# Fresh neutral copy. Exclude previous build output so no old /home/<user>
# paths survive from an earlier run.
rm -rf "$build_root"
mkdir -p "$build_root"
if command -v rsync >/dev/null 2>&1; then
  rsync -a --exclude '.buildozer/' --exclude 'bin/' --exclude '__pycache__/' \
        --exclude '*.pyc' --exclude 'build.log' --exclude 'build_error.log' \
        "$project"/ "$build_root"/
else
  cp -a "$project"/. "$build_root"/
  rm -rf "$build_root/.buildozer" "$build_root/bin"
fi

cd "$build_root"
echo ">> building release AAB (30-60 min on a clean machine)..."
yes | buildozer -v android release

aab="$(ls -1 bin/*.aab 2>/dev/null | head -n1 || true)"
if [ -z "$aab" ]; then
  echo "error: no AAB was produced. Check the build output above." >&2
  exit 1
fi

echo ">> built: $build_root/$aab"
# Prove the username leak is gone: no /home/<something>/ path left in the AAB.
if strings -a "$aab" 2>/dev/null | grep -Eo '/home/[a-z0-9_.-]+/' | sort -u | grep -q .; then
  echo ">> WARNING: a /home/<user>/ path is still present in the AAB:" >&2
  strings -a "$aab" | grep -Eo '/home/[a-z0-9_.-]+/' | sort -u >&2
else
  echo ">> clean: no /home/<user>/ path embedded in the AAB."
fi

# Copy the finished AAB back next to the project for convenience.
cp "$aab" "$here/" 2>/dev/null && echo ">> copied $(basename "$aab") to $here/" || true
echo ">> done. Upload the AAB from: $build_root/bin/"
