# Forge evidence site

Hugo extended 0.169.0, Go 1.25 and Hextra 0.13.0 match the CAD library
template. The generator reads Git refs and outputs Markdown. It does not
execute Forge models or tests.

With the relevant origin refs fetched, from the repository root:

```sh
python -m pip install -e tools
python -m forge_dev_tools.pages --root . --out build/site/content
hugo --source site --contentDir "$PWD/build/site/content" --destination "$PWD/build/site/public"
```

The stable landing is /; development is /dev/. Raw evidence links target
the exact build commit, and source examples target the qualified commit.
If a build branch is absent, the page says so.

Pages workflow is independent of CI. It publishes the generated site to
`gh-pages`, including `.nojekyll`, even before hosting is enabled. Configure
Settings → Pages → Build and deployment → Source = Deploy from a branch,
branch = gh-pages, folder = /(root). After pages.yml is on main, use
Actions → Pages → Run workflow (main) to rebuild the branch. CI sends a
dispatch after durable publication but does not wait for Pages. A separate
REST build request refreshes hosting when enabled, because GITHUB_TOKEN
branch pushes do not automatically trigger Pages. The branch remains
available if that hosting request is rejected.
