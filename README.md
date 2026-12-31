<p align="center">
  <img src="assets/khamsin.svg" width="100%" alt="ASCII-textured animation: a rider stands on a giant armored worm as it swims through amber dunes past sandstone mesas and a rock arch">
</p>

## Hi, I'm Ankit

Software developer in Pune · Open source contributor to GenAI and developer-tool projects

[![LinkedIn](assets/badges/linkedin.svg)](https://in.linkedin.com/in/ankit-kumar-7407271b2)

### Tech stack

**Languages**

<img src="assets/badges/python.svg" alt="Python"> <img src="assets/badges/c.svg" alt="C++"> <img src="assets/badges/sql.svg" alt="SQL"> <img src="assets/badges/shell.svg" alt="Shell">

**GenAI & AI frameworks**

<img src="assets/badges/langchain.svg" alt="LangChain"> <img src="assets/badges/langgraph.svg" alt="LangGraph"> <img src="assets/badges/rag.svg" alt="RAG"> <img src="assets/badges/hybrid-search-vector-bm25.svg" alt="Hybrid Search (Vector + BM25)"> <img src="assets/badges/chroma.svg" alt="Chroma"> <img src="assets/badges/mcp.svg" alt="MCP"> <img src="assets/badges/google-adk.svg" alt="Google ADK"> <img src="assets/badges/docling.svg" alt="Docling">

**Cloud & tools**

<img src="assets/badges/google-cloud-gcp.svg" alt="Google Cloud (GCP)"> <img src="assets/badges/oracle-database.svg" alt="Oracle Database"> <img src="assets/badges/git.svg" alt="Git"> <img src="assets/badges/linux.svg" alt="Linux"> <img src="assets/badges/pytest.svg" alt="pytest">

---

<!-- PRS:START -->
### Open source contributions

**33 pull requests:** 23 merged · 6 open · 4 closed without merging

#### [docling-project/docling](https://github.com/docling-project/docling)

| PR | Description | Status |
|----|-------------|--------|
| [#4448](https://github.com/docling-project/docling/pull/4448) | Make the cache key for pipeline settings the same in every run | ⚪ Closed: maintainers decided it was not needed, because the cache lives only inside one process |
| [#4487](https://github.com/docling-project/docling/pull/4487) | Keep the indentation of the first line in Markdown code blocks | ✅ Merged |
| [#4502](https://github.com/docling-project/docling/pull/4502) | Keep the indentation of the first line in LaTeX code blocks | ✅ Merged |
| [#4505](https://github.com/docling-project/docling/pull/4505) | Keep the Cc recipients when converting e-mails | ✅ Merged |
| [#4508](https://github.com/docling-project/docling/pull/4508) | Make `--to text` in the CLI write real plain text | ✅ Merged |
| [#4543](https://github.com/docling-project/docling/pull/4543) | Remove empty lines at the start of Markdown code blocks | ✅ Merged |
| [#4544](https://github.com/docling-project/docling/pull/4544) | Stop LaTeX `minted` settings from showing up as code | ✅ Merged |
| [#4582](https://github.com/docling-project/docling/pull/4582) | Fix the docs examples so they save plain text correctly | ✅ Merged |
| [#4587](https://github.com/docling-project/docling/pull/4587) | Split Word paragraphs at page and column breaks | 🟡 Open: maintainers asked for changes |
| [#4647](https://github.com/docling-project/docling/pull/4647) | Mark hidden PowerPoint slides as hidden in the output | ✅ Merged |
| [#4767](https://github.com/docling-project/docling/pull/4767) | Mark hidden slides in ODP files (LibreOffice Impress) as hidden | ✅ Merged |
| [#4860](https://github.com/docling-project/docling/pull/4860) | Mark hidden sections in ODT files (LibreOffice Writer) as hidden | ✅ Merged |
| [#4871](https://github.com/docling-project/docling/pull/4871) | Let users convert only some slides of a Keynote file | ✅ Merged |
| [#5026](https://github.com/docling-project/docling/pull/5026) | Skip hidden macOS system files inside ZIP uploads | ✅ Merged |
| [#5349](https://github.com/docling-project/docling/pull/5349) | Extract the pictures in a PDF with every PDF parser | 🟡 Open: waiting for review |
| [#5877](https://github.com/docling-project/docling/pull/5877) | Recognize e-mail files that have no file extension | 🟡 Open: waiting for review |
| [#6099](https://github.com/docling-project/docling/pull/6099) | Add support for SubRip (`.srt`) subtitle files | 🟡 Open: waiting for review |
| [#6482](https://github.com/docling-project/docling/pull/6482) | Stop --output-file from overwriting results from a ZIP input | 🟡 Open: waiting for review |

#### [google/adk-python](https://github.com/google/adk-python) (Agent Development Kit)

> Google does not merge PRs on GitHub. It copies accepted changes into its own codebase with a tool called Copybara and then closes the PR.

| PR | Description | Status |
|----|-------------|--------|
| [#7461](https://github.com/google/adk-python/pull/7461) | Make logging tests pass in any order | ⚪ Closed: the same fix landed on `main` first |
| [#7463](https://github.com/google/adk-python/pull/7463) | Stop `to_a2a` from changing the app's log level | ✅ Merged (via Copybara) |
| [#7481](https://github.com/google/adk-python/pull/7481) | Return a "not found" error when an eval set does not exist | ✅ Merged (via Copybara) |
| [#7495](https://github.com/google/adk-python/pull/7495) | Show the error type in telemetry when a step fails | ✅ Merged (via Copybara) |
| [#7525](https://github.com/google/adk-python/pull/7525) | Fix how workflow graphs are saved as JSON | ⚪ Closed: the same fix landed on `main` first |
| [#7599](https://github.com/google/adk-python/pull/7599) | Store files with no session at the user level | ✅ Merged (via Copybara) |
| [#7809](https://github.com/google/adk-python/pull/7809) | Hide pre-filled tool arguments from the AI model | ✅ Merged (via Copybara) |
| [#8672](https://github.com/google/adk-python/pull/8672) | Fix a file-naming problem in in-memory artifact storage | ⚪ Closed: Google was already making the same security fix internally |
| [#8773](https://github.com/google/adk-python/pull/8773) | Explain the timing breakdown in eval reports and update outdated docs | ✅ Merged (via Copybara) |
| [#8774](https://github.com/google/adk-python/pull/8774) | Let users control how many examples are fetched and how close they must match | 🟡 Open: waiting for review |

#### [microsoft/agent-framework](https://github.com/microsoft/agent-framework)

| PR | Description | Status |
|----|-------------|--------|
| [#8987](https://github.com/microsoft/agent-framework/pull/8987) | Ollama: don't send tools when tool use is turned off | ✅ Merged |
| [#9144](https://github.com/microsoft/agent-framework/pull/9144) | Ollama and Gemini: close the connection when a stream ends early | ✅ Merged |

#### [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)

| PR | Description | Status |
|----|-------------|--------|
| [#4126](https://github.com/HKUDS/LightRAG/pull/4126) | Web UI: stop one test from breaking the tests after it | ✅ Merged |
| [#4127](https://github.com/HKUDS/LightRAG/pull/4127) | Web UI: move the theme setup into its own file | ✅ Merged |

#### [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands)

| PR | Description | Status |
|----|-------------|--------|
| [#12596](https://github.com/OpenHands/OpenHands/pull/12596) | Replace outdated `libtmux` calls with the current ones | ✅ Merged |

<!-- PRS:END -->
