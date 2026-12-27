<h1 align="center">Project DNA</h1>

<p align="center">
  <b>Point it at a Git repository and see how the code really fits together.</b><br>
  Parses the source, mines the Git history, and shows structure, complexity, ownership and risk on one dashboard and a 3D code graph.
</p>

<p align="center">
  <a href="https://project-dna-platform.vercel.app/"><b>Live demo</b></a> ·
  <a href="#quickstart"><b>Quickstart</b></a> ·
  <a href="HOW_TO_USE.md"><b>User guide</b></a> ·
  <a href="#limitations"><b>Limitations</b></a>
</p>

<p align="center">
  <a href="https://github.com/itripathiharsh/project-dna/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/itripathiharsh/project-dna/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="React 19" src="https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black">
  <img alt="Tree-sitter" src="https://img.shields.io/badge/parsing-Tree--sitter-6366f1">
</p>

<p align="center">
  <img src="docs/images/demo.gif" width="860" alt="Complexity heatmap, the 3D code graph being rotated, and the Git activity page">
</p>
<p align="center"><sub>Project DNA analyzing its own code.</sub></p>

## What it answers

| Question | Where to look |
|---|---|
| Which files are the hardest to change? | **Complexity heatmap**: cyclomatic and cognitive complexity, nesting and size per file and function |
| What breaks if I touch this? | **Graph workspace**: a 3D map of files, classes and functions, with cycles, inheritance and imports |
| Where does the team keep reworking? | **Git activity**: hot, unstable and abandoned files, and who edits the same code |
| Who is the only person who knows this? | **Ownership heatmap**: knowledge concentration and bus factor |
| What should I fix first? | **Risk center**: churn, complexity and security findings combined |

Findings come from fixed rules over the parsed code and the Git history, and are stored as evidence. No language model is needed, and your code is not sent to one.

<p align="center">
  <img src="docs/images/dashboard.png" width="410" alt="Dashboard with health scores">
  <img src="docs/images/git-activity.png" width="410" alt="Git activity page">
</p>

Parses **Python, JavaScript, TypeScript, Go and Rust**.

## Quickstart

You need Python 3.12, Node.js 20 and Git.

1. Get the code and start the API
   ```bash
   git clone https://github.com/itripathiharsh/project-dna.git
   cd project-dna
   pip install -r requirements.txt
   python start.py
   ```
2. In a second terminal, start the web app
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
3. Open http://localhost:5173 and give it a local folder or a public GitHub URL

API reference: http://localhost:8000/docs

## Architecture

```mermaid
flowchart LR
    R[Local folder or<br>GitHub URL] --> D[Discovery<br>and file index]
    subgraph Pipeline
        D --> P[Tree-sitter<br>parser]
        P --> N[Normalizer and<br>symbol table]
        N --> G[Entity and<br>dependency graph]
        D --> H[Git history<br>miner]
        G --> E1[Structural]
        G --> E2[Risk]
        H --> E3[Evolution]
        H --> E4[Knowledge]
        E1 & E2 & E3 & E4 --> I[Reasoning<br>and scores]
    end
    G --> S[(SQLite<br>entities)]
    E1 & E2 & E3 & E4 --> V[(SQLite<br>evidence)]
    S & V --> A[FastAPI]
    I --> A
    A <--> W[React + Three.js]
```

The steps run as a dependency graph, so independent engines run side by side and a failed step is retried.

```text
backend/dna/
├── discovery/ indexer/     find and classify files
├── parser/ normalizer/     Tree-sitter syntax trees to one common shape
├── symbols/ graph/ entities/   who defines, imports and calls what
├── git_history/            commits, churn, blame
├── engines/ reasoning/     structural, evolution, knowledge, risk, scores
├── evidence/ storage/      SQLite stores
└── api/                    FastAPI routes
frontend/src/pages/         dashboard, graph workspace, heatmaps
```

## Tests

```bash
python -m pytest
```

442 tests cover parsing, Git mining, the engines, storage, security checks and the API. CI runs them and builds the frontend on every push.

## Limitations

- **The live demo is one shared workspace.** It shows the latest repository anyone analyzed. Use public code only, and run it locally for anything private.
- **The demo can be slow to wake.** It runs on a free server that sleeps when idle.
- **Some scores are not real measurements yet.** *Reliability* and *Documentation* on the dashboard are fixed placeholder values, and the test ratio undercounts test files.
- **Files over 1 MB are skipped**, and other languages are listed but not parsed.
- **Secret and vulnerability checks are pattern based.** They complement a security scanner and do not replace one.

## Roadmap

- [ ] Replace the two placeholder scores with measured ones
- [ ] Separate workspaces, so demo visitors don't share one
- [ ] Reparse only changed files without losing links between files
- [ ] Java and Kotlin parsing

## License

Proprietary. All rights reserved.
