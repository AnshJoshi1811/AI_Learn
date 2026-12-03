# AI Learn: AI Engineer Reading Roadmap

A reading list for becoming an AI Engineer. It follows the topics and order of the [roadmap.sh AI Engineer roadmap](https://roadmap.sh/ai-engineer), and for each section it gives:

- **Topics to cover**
- **Articles to read, in order** (mostly Medium, chosen to be beginner-friendly)
- **"After this, you should know how to…"**, a checklist to confirm you've got it

It has 15 sections, 153 topics and 63 articles.

## Two views

| Page | What it is |
|---|---|
| `index.html` | **Roadmap view.** Sections run down a centre line with their topics branching off. Click any box to open its articles and checklist. Right-click a box to mark it done. |
| `list.html` | **List view.** The same content as one plain page, top to bottom. |

Progress (done topics, read articles, checked skills) is saved in your browser's localStorage. The two views share it, and it stays on your device only.

## Host it on GitHub Pages

1. Push this repo to GitHub.
2. Go to **Settings → Pages → Build and deployment**. Set *Source* to **Deploy from a branch**, choose `main` and `/ (root)`, then save.
3. After a minute it's live at `https://<your-username>.github.io/AI_Learn/`.

It's plain static HTML with no build step and no external scripts, so it works anywhere. You can also just open `index.html` in a browser.

## Update the content

The pages are generated from the files in `data/`:

- `data/sections.json`: sections, topics, and the "you should know" lines
- `data/articles/*.json`: the articles for each section (`"extra": true` puts an article in the "leftover topics" list)

After editing, rebuild both pages:

```
python scripts/build.py
```

## Notes

- Articles marked **Members-only** are Medium paywalled posts. Medium usually lets you read a few of those free each month.
- Some articles are older, and their descriptions say so. Tool names and screens may have changed since they were written.
- Topic structure follows [roadmap.sh](https://roadmap.sh/ai-engineer). This project isn't affiliated with roadmap.sh. All articles belong to their authors and are only linked here.
