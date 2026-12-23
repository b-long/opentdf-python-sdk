# Release Process for OpenTDF Python SDK

Releases are automated with [Release Please](https://github.com/googleapis/release-please) and GitHub Actions. All releases are stable releases, made from the `main` branch and published to [PyPI](https://pypi.org/project/otdf-python/). There is no alpha/prerelease channel.

## Creating a Release

1. Merge changes to `main` using [conventional commit messages](#conventional-commit-messages).
2. Once the test suite passes, Release Please opens (or updates) a release PR with the version bump and changelog.
3. Merge the release PR. After the test suite passes again, GitHub Actions:
   - Creates the tag and GitHub release
   - Builds the package from that tag
   - Publishes it to PyPI

Hotfixes follow the same process, using a `fix:` commit.

To run the workflow manually, go to **Actions** → **Release Please** → **Run workflow**, and select the `main` branch.

## Conventional Commit Messages

Release Please works out the next version from the commits since the last release:

- `feat:` → Minor version bump
- `fix:` → Patch version bump
- Breaking changes, marked with `!` (e.g. `feat!:`) or a `BREAKING CHANGE:` footer → Major version bump, or minor while the version is below 1.0 (`bump-minor-pre-major`)

The `changelog-sections` setting in `.release-please-config.json` lists the other accepted types. Types marked `hidden` there are left out of the changelog and do not trigger a release on their own.

## Packages

This repository contains two packages, which share one version number:
- `otdf-python`: the SDK, published to PyPI
- `otdf-python-proto`: generated protobuf code, bundled into the `otdf-python` wheel and not published separately

Release Please updates the version in both, using the `extra-files` setting.

## Configuration Files

- `.release-please-config.json`: Release configuration
- `.release-please-manifest.json`: Last released version
- `.github/workflows/release-please.yaml`: GitHub Actions workflow

## Troubleshooting

### No Release PR Created
- Check that the commits use the conventional commit format, and that at least one has a type that is not `hidden`
- Check that the test suite passed in the **Release Please** workflow run

### Failed Publishing
- Check the `publish` job logs in the **Release Please** workflow run
- Verify the PyPI trusted publisher configuration
- Ensure the version doesn't already exist on PyPI
