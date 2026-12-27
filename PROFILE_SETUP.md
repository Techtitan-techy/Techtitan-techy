# Profile assets and maintenance

## Contribution snake

`.github/workflows/contribution-snake.yml` generates authentic contribution data daily and can also be run manually from the repository's **Actions** tab. It commits both theme assets to `assets/contributions/`; the profile README switches between them for light and dark themes. The generated SVG honors `prefers-reduced-motion` by disabling animation, leaving the real contribution grid visible as a static image.

The workflow needs only the repository's built-in `GITHUB_TOKEN` with `contents: write`. It does not need a personal access token or repository secrets. If the workflow is disabled, open **Actions → Update contribution snake → Run workflow** on the default branch.

The light-theme palette is adapted by `scripts/prepare_snake_svg.py` after the upstream generator runs. The script also removes generator whitespace and uses only the Python standard library.

## Assets and dependencies

- Hero and terminal motion use repository-local SVGs; corresponding static SVGs are selected for reduced-motion preferences. The README also contains the profile information as ordinary text.
- The ImbalanceLab dashboard image is a real screenshot of the project's local demo mode. Its figures come from bundled sample fixtures and are illustrative, not production results.
- No fabricated project demos are included; add verified screenshots or recordings for the other projects when available.
- The snake generator is [`dahan8473/snake-and-commits`](https://github.com/dahan8473/snake-and-commits), pinned to commit `4ec3eec8531727c9679cd9f8e1c7d60ba1dc7b23` (MIT; standard-library Python; no JavaScript). [`actions/checkout`](https://github.com/actions/checkout) is pinned to `3d3c42e5aac5ba805825da76410c181273ba90b1`.
- There are no runtime image-host, font, or statistics-service dependencies.

## Rendering checklist

- [x] Essential profile details remain readable as Markdown if an image does not load.
- [x] Hero and terminal SVGs have static reduced-motion alternatives.
- [x] The contribution SVG is real data and disables its animation for reduced-motion preferences.
- [x] Light and dark contribution palettes are selected with `<picture>`.
- [x] Images are local to the repository; no JavaScript or custom CSS is required by the README.
- [ ] After the first Actions run, verify the generated contribution images render on GitHub in both themes.
