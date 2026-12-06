# Seoul Postcards

Hang a year of GitHub activity outside a Seochon bookshop. Each red-and-blue *cheongsachorong* lantern marks one day. Brighter lanterns mean more activity. Below the street, a *bojagi* patchwork shows the languages in your repositories.

![Demo of a Seochon bookshop, a calendar with 323 lit lanterns, a language quilt, and a release stamp](examples/seochon.png)

*Seochon demo with 323 active days out of 365. The account, projects, and numbers in this illustration are sample data. Your installed postcard uses your GitHub activity.*

## Add a postcard to your profile

1. Open your **public profile repository**. Its name must match your GitHub username. For example, `octocat` would use `octocat/octocat`. Create the repository with a README if you are setting up a profile for the first time. [GitHub's profile README guide](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)
2. In that repository, choose **Add file → Create new file**. Name it `.github/workflows/seoul-postcard.yml`, paste the workflow below, and commit it to the default branch. [Copy the workflow file](examples/profile-workflow.yml)

```yaml
name: Seoul Postcard
on:
  workflow_dispatch:
  schedule:
    - cron: "17 18 * * *"

permissions:
  contents: write

concurrency:
  group: seoul-postcard-${{ github.ref }}
  cancel-in-progress: false

jobs:
  postcard:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: WEB-0/seoul-postcards@v1.0.0
        with:
          theme: seochon
```

3. Open **Actions → Seoul Postcard → Run workflow**. Select the default branch and run it once. When the job succeeds, visit `github.com/YOUR-USERNAME` to see your postcard.

The action uses GitHub's built-in token. It commits `profile/seochon.png` and appends an image with working project, PR, and release links to your README. Later runs refresh that same block. The example schedule runs daily at **18:17 UTC**, or **03:17 the following morning in Seoul**.

## Choose a neighborhood

Change `theme: seochon` in your workflow to any of these values and run it again. The README will point to the new scene.

| Theme | Scene |
| --- | --- |
| `seochon` | A bookshop, tiled hanok roofs, and a narrow alley. [View scene](seoul-pixel/assets/seochon.png) |
| `gwanghwamun` | Gwanghwamun Gate and King Sejong overlooking the plaza. [View scene](seoul-pixel/assets/gwanghwamun.png) |
| `jongno` | Streamside stalls and evening lights along Cheonggyecheon. [View scene](seoul-pixel/assets/jongno.png) |
| `yeouido` | The 63 Building and Parc.1 reflected in the Han River. [View scene](seoul-pixel/assets/yeouido.png) |
| `namsan` | A cable car crossing the hillside below N Seoul Tower. [View scene](seoul-pixel/assets/namsan.png) |

## Read the details

| On the postcard | What it shows |
| --- | --- |
| Lantern calendar | The last 365 UTC dates. Each column is a week, with Sunday at the top. Brightness follows GitHub's contribution levels. **Active days** counts dates with a lit lantern. |
| Merged PRs | If the official calendar totals zero but public merged PRs are visible, lanterns light up on their merge dates. The header then says **Merged PRs**. The four light levels represent 1, 2–3, 4–7, and 8+ merges in a day. |
| Shop sign | Your first public pinned repository. If you have no public pins, the sign features your most-starred public, non-fork project, excluding the profile repository. Click the image to visit it. |
| Repos, stars, and quilt | Repos counts your public non-fork repositories. Stars adds the stars they have received. Cloth width shows each language's share by code bytes across those repositories. With more than four languages, the top three are named and the rest form **Other**. |
| Mail and postage | **Sent to** features a merged PR you authored in someone else's public repository. **Merged PR** features one in your own repository. The card prefers an external PR, selects by update time, and prints the actual merge date. The stamp shows the most recently published of the stable releases marked latest in your public non-fork repositories. |

With no qualifying PR, the address side shows the date you joined GitHub. With no qualifying release, the stamp carries the neighborhood artwork.

## Placement and troubleshooting

- **Move the card** by moving the whole generated block in your profile README, including both HTML comments. Keep one pair of markers. The next refresh updates the card in its new position.
- **Workflow missing in Actions?** Check that the file is under `.github/workflows/` on the default branch and Actions is enabled in the repository.
- **Push rejected?** The job needs `contents: write`, as shown above. Repository or organization rules must allow the workflow to commit to the target branch. Open the failed run to see which rule applied.
- **Few lanterns lit?** Look at the date range and the metric above the calendar. Ten PRs merged on the same date light one lantern. The example at the top deliberately uses a busy sample year.
- **Remove the postcard** by deleting your workflow, then removing the marked block from your profile README. You can also delete its generated PNG from `profile/`.

## Preview locally

From a checkout of this project, run the following with Python 3.13. Demo mode works offline after Pillow is installed.

```sh
python -m pip install "Pillow==12.3.0"
python seoul-pixel/render.py --demo --theme namsan --output preview
```

Open `preview/namsan.png` to see the result. To suggest a fix or a neighborhood, [open an issue](https://github.com/WEB-0/seoul-postcards/issues).

## Credits and licenses

The Seoul scenes and lantern sprite were created with OpenAI ImageGen. The idea of turning contribution history into profile art was inspired by [GitHub Profile 3D Contrib](https://github.com/yoshi389111/github-profile-3d-contrib).

- Code and documentation are released under the [MIT License](LICENSE).
- You may use the illustrations and generated postcards on your GitHub profile under the [artwork terms](ARTWORK.md).
- The bundled Galmuri11 pixel font by Lee Minseo (quiple) uses the [SIL Open Font License 1.1](seoul-pixel/assets/OFL.md). [Galmuri project](https://github.com/quiple/galmuri)
