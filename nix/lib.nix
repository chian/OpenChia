# nix/lib.nix — Shared helpers for nix stuff
#
# The pinned Node runtime (Node 26 with npm 12) and the filtered Python
# source (pythonSrc), which leaves out docs, tests and infra so that a change
# there does not trigger a Python venv rebuild.
{
  lib,
  callPackage,
  nodejs_26,
  symlinkJoin,
  ...
}:
let
  repoRoot = ./..;

  npm12 = callPackage ./npm-pinned.nix { };
  node_gyp_11_4_0 = callPackage ./node-gyp-11-4-0.nix { };
  nodejs_26_npm_12 = symlinkJoin {
    name = "nodejs-26-npm-12";
    paths = [
      npm12
      nodejs_26
    ];
    inherit (nodejs_26) meta passthru;
  };

  nodejs = nodejs_26_npm_12;

  # ── Source filters for reducing rebuild scope ──────────────────────
  # Changing a .mjs or docs file should NOT trigger a Python venv rebuild.

  # Python source: everything except JS/TS/docs/infra directories.
  pythonSrc = lib.cleanSourceWith {
    src = repoRoot;
    name = "hermes-python-source";
    filter =
      path: type:
      let
        relPath = lib.removePrefix (toString repoRoot + "/") (toString path);
        components = lib.splitString "/" relPath;
        topComponent = if components == [ ] then "" else builtins.head components;
        excludedDirs =
          [
            # Documentation
            "docs"
            # CI/infra
            ".github"
            # Content/examples
            "infographic"
            "datagen-config-examples"
            # unused packaging infra
            "packaging"
            # Test infrastructure
            "tests"
            # Plan/temp files
            "plans"
            # Nix build definitions (Python build doesn't need these)
            "nix"
            # locales/ is a bare data dir (no __init__.py) shipped via a
            # symlink + HERMES_BUNDLED_LOCALES, not via the wheel. Excluding
            # it keeps catalog edits from rebuilding the Python venv.
            "locales"
          ];
        excludedFiles = [
          # Nix lock — editing it shouldn't rebuild the venv.  (Input
          # changes rebuild regardless.)
          "flake.lock"
          # Root docs the wheel doesn't consume.  README.md and LICENSE
          # must stay — pyproject.toml references them (readme /
          # license-files).
          "AGENTS.md"
          "CONTRIBUTING.md"
          "SECURITY.md"
          "README.zh-CN.md"
          ".gitignore"
          "setup-hermes.sh"
        ];
      in
      if relPath == "" then
        true
      else if lib.hasPrefix "scripts/build/" relPath && lib.hasSuffix ".mjs" relPath then
        # Node build recipes are not Python source.
        false
      else if builtins.elem relPath excludedFiles then
        false
      else if builtins.elem topComponent excludedDirs then
        false
      else
        true;
  };

in
{
  inherit pythonSrc nodejs;
  node-gyp = node_gyp_11_4_0;
}
