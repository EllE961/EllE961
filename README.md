<div align="center">

# Yahya Al Salmi

**I build things from scratch, then make them prove it.**

<a href="mailto:yahyaalsalmi961@gmail.com"><img src="https://img.shields.io/badge/email-yahyaalsalmi961%40gmail.com-1f1d1b?style=flat-square&labelColor=0d0c0b" alt="email: yahyaalsalmi961@gmail.com"></a>
<img src="https://img.shields.io/badge/mostly-python%20%C2%B7%20pytorch-d95926?style=flat-square&labelColor=0d0c0b" alt="mostly Python and PyTorch">
<img src="https://img.shields.io/badge/also-typescript%20%C2%B7%20c%23%20%C2%B7%20rust-3987e5?style=flat-square&labelColor=0d0c0b" alt="also TypeScript, C# and Rust">

</div>

```text
$ whoami
yahya: takes things apart until they make sense, then builds them again from zero

$ cat interests.txt
machine learning   models trained from scratch on one very tired GPU
tooling            the tools I wished existed five minutes ago
free time          the occasional CTF
```

Most of what's here started as "how hard can it be?" A language model without `transformers`. A search engine
with its own vector index. A Connect Four bot that got good by playing itself 186,000 times. A song recogniser
that fits in a browser tab. Then comes the part I actually enjoy: pitting it against the simplest thing that
could possibly work. When the simple thing wins, the README says so. A baseline you can't beat is a finding, not
an embarrassment.

---

## Featured

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/kneepoint"><img src="https://raw.githubusercontent.com/EllE961/kneepoint/main/docs/assets/trailer.gif" alt="Kneepoint: a ticket sale loses its cache, the shared database is swamped, and the checkout goes down with it"></a>
      <h3><a href="https://github.com/EllE961/kneepoint">kneepoint</a></h3>
      A live simulator for web systems. Draw one, send traffic through it, switch things off while it runs, and it works out what really caused the failure by replaying the same traffic with one suspect less. <a href="https://elle961.github.io/kneepoint/">Break one in the browser</a>.
      <br><br><sub>Rust, WebAssembly, React, MCP</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/netloom"><img src="https://raw.githubusercontent.com/EllE961/netloom/main/docs/assets/airport.gif" alt="Netloom: the network of an airport is lifted into three floors and a packet climbs through them"></a>
      <h3><a href="https://github.com/EllE961/netloom">netloom</a></h3>
      A 3D table for computer networks. Build one, watch a packet climb from cables to networks to routes, take away every part once to see who loses what, and get repairs that were tried before you see them. <a href="https://elle961.github.io/netloom/">Break an airport in the browser</a>.
      <br><br><sub>TypeScript, three.js, React, MCP</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/notewitness"><img src="https://raw.githubusercontent.com/EllE961/notewitness/main/docs/assets/listen.gif" alt="Notewitness: a clip plays under a crowd of voices, the song is named, and the evidence opens"></a>
      <h3><a href="https://github.com/EllE961/notewitness">notewitness</a></h3>
      Names a song from a few seconds of it and shows the evidence. The 98 KB engine and all 56 songs run in the page, so nothing the microphone hears leaves it. Within 12 seconds it names 96% correctly under rain as loud as the music. <a href="https://elle961.github.io/notewitness/">Try it in the browser</a>.
      <br><br><sub>Rust, WebAssembly, React, audio fingerprinting</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/Hexis"><img src="https://raw.githubusercontent.com/EllE961/Hexis/main/docs/assets/hero.png" alt="Hexis showing a repository as a honeycomb of hex cells grouped into coloured folder territories"></a>
      <h3><a href="https://github.com/EllE961/Hexis">Hexis</a></h3>
      An IDE that draws your repository as a honeycomb. Files are hex cells and folders are territories, next to an editor, a git panel, a terminal and Claude agents that plan, code and review on the same grid.
      <br><br><sub>React, Express, Tauri, CodeMirror, Claude Agent SDK</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/forge-llm"><img src="https://raw.githubusercontent.com/EllE961/forge-llm/main/docs/assets/generate.png" alt="Forge playground: generated text coloured by token surprisal with the top-5 alternatives for a token"></a>
      <h3><a href="https://github.com/EllE961/forge-llm">forge-llm</a></h3>
      A 26.7M-parameter Llama-style model built from scratch: BPE tokenizer, pretraining, a KV-cached decoder captured as a CUDA graph (590 tok/s), speculative decoding and LoRA, plus a playground for looking inside it.
      <br><br><sub>PyTorch, CUDA graphs, FastAPI</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/sift-rag"><img src="https://raw.githubusercontent.com/EllE961/sift-rag/main/docs/assets/ui-ask.png" alt="Sift answering a SciFact claim with citation chips and highlighted source spans"></a>
      <h3><a href="https://github.com/EllE961/sift-rag">sift-rag</a></h3>
      Hybrid-search RAG from first principles: BM25, a numba HNSW index, rank fusion and reranking, with citations that point at exact character spans. 0.736 nDCG@10 on SciFact, evaluated on BEIR.
      <br><br><sub>Python, numba, Claude citations, BEIR</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/zero-four"><img src="https://raw.githubusercontent.com/EllE961/zero-four/main/docs/assets/ui_play.png" alt="Zero Four app: a Connect Four game with the search's visit bars, Q values and the solver's verdict under each column"></a>
      <h3><a href="https://github.com/EllE961/zero-four">zero-four</a></h3>
      AlphaZero for Connect Four, trained only by self-play for 3.3 hours and graded against a perfect solver it ships with. It picks an optimal move on 98.1% of benchmark positions and rates Elo 1621.
      <br><br><sub>PyTorch, numba, MCTS</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/lumen-diffusion"><img src="https://raw.githubusercontent.com/EllE961/lumen-diffusion/main/docs/assets/ui-studio.png" alt="Lumen studio: a grid of generated horse images with the sampler controls and the noise schedule"></a>
      <h3><a href="https://github.com/EllE961/lumen-diffusion">lumen-diffusion</a></h3>
      Flow matching and diffusion from scratch on CIFAR-10, with five samplers and classifier-free guidance. FID-50k 10.86 in 32 steps, and a studio that streams every denoising step.
      <br><br><sub>PyTorch, flow matching, FastAPI</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/compass-recsys"><img src="https://raw.githubusercontent.com/EllE961/compass-recsys/main/docs/assets/taste.png" alt="Compass taste builder: five liked films and twelve recommendations, each explained by the films behind it"></a>
      <h3><a href="https://github.com/EllE961/compass-recsys">compass-recsys</a></h3>
      A two-stage film recommender on MovieLens-1M: SASRec and a two-tower retriever feed a LambdaRank ranker, scored over all 3,706 films. 0.179 NDCG@10 and 10.6 ms p50 serving on CPU.
      <br><br><sub>PyTorch, LightGBM, FastAPI</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/EllE961/council"><img src="https://raw.githubusercontent.com/EllE961/council/main/docs/assets/scaling.png" alt="Council: accuracy vs. story length for direct retrieval, decomposition only, and the full verify+retry loop"></a>
      <h3><a href="https://github.com/EllE961/council">council</a></h3>
      Planner / Researcher / Verifier agents for questions a single retrieval pass can't answer. Direct retrieval: 0%, by construction. Decomposition alone degrades from 88% to 34% as questions get harder; a Verifier-triggered retry holds it at 100% throughout.
      <br><br><sub>sift-rag's BM25, multi-agent, symbolic verification</sub>
    </td>
  </tr>
</table>

---

## Machine learning

| Project | What it is |
|---|---|
| [zero-four](https://github.com/EllE961/zero-four) | AlphaZero for Connect Four, trained only by self-play and graded against a perfect solver: Elo 1621, optimal moves on 98.1% of benchmark positions. |
| [compass-recsys](https://github.com/EllE961/compass-recsys) | Two-stage film recommender on MovieLens-1M: SASRec and a two-tower retriever feeding a LambdaRank ranker, 0.179 NDCG@10 over all 3,706 films. |
| [sentinel](https://github.com/EllE961/sentinel) | Freezes compass-recsys's EASE model and monitors it on real MovieLens-1M timestamps. Genre drift (PSI) spikes 8-25x in the last window; NDCG@10 doesn't follow, which is why input drift and output quality are tracked separately. |
| [marja](https://github.com/EllE961/marja) | Arabic-aware search over a real Sultan Qaboos University document: normalisation and light stemming written from scratch lift recall@5 from 0.057 to 0.811 on the same BM25 index. |
| [Parkinson's voice classifier](https://github.com/EllE961/Parkinson-s-Disease-Kaggle) | Shows that random splits inflate accuracy from 0.78 to 0.90 when the same speakers sit in train and test. |
| [Amazon Fine Food Reviews](https://github.com/EllE961/Amazon-Fine-Food-Reviews) | Sentiment model on all 568k reviews, 0.899 accuracy, with an analysis of 3-star reviews and duplicates. |
| [Fake News Detection](https://github.com/EllE961/Fake-News-Detection) | Fake news classifier that measures how much of its 0.990 accuracy comes from the Reuters byline. |
| [news-detector-app](https://github.com/EllE961/news-detector-app) | The same model in a PyQt5 desktop app that labels a pasted article Fake or Real. |
| [Spam Detection](https://github.com/EllE961/Spam-Email-Detection) | SMS spam filter with TF-IDF and Naive Bayes, 0.961 accuracy and no false positives. |
| [Novel genre classification](https://github.com/EllE961/Automated-Multi-Genre-Classification-of-Novels) | Group project tagging 762 Project Gutenberg books with ten genres, 0.49 macro F1. |
| [Movie recommender](https://github.com/EllE961/Movie-Recommendation-System) | MovieLens SVD compared against bias and k-NN baselines, with learned movie similarities. |
| [Customer segmentation](https://github.com/EllE961/Mall-Customer-Segmentation-Data-KMeans) | KMeans with k chosen by silhouette and checked for stability across 20 seeds. |
| [Titanic](https://github.com/EllE961/Titanic-Survival-Prediction) · [Iris](https://github.com/EllE961/Iris-Flower-Classification) · [Loan](https://github.com/EllE961/Loan-Prediction) | Classic tabular problems, each cross-validated against the simplest rule that could beat it. |
| [chess-ai](https://github.com/EllE961/chess-ai) | Experimental AlphaZero-style agent: policy/value net, MCTS self-play, screen board detection and mouse automation. |
| [Coin collector RL](https://github.com/EllE961/RLAgent-curriculum-) | Unity ML-Agents arena where 12 PPO agents learn to collect coins and avoid obstacles. |
| [TextProcessor](https://github.com/EllE961/TextProcessor-EllE) | Tkinter app that paraphrases and summarizes text with two T5 models. |
| [100 DS/ML projects](https://github.com/EllE961/DataScience-ML-Projects) | My checklist of 100 project ideas with datasets, linked to the ones I've finished. |

## LLM and agents

| Project | What it is |
|---|---|
| [forge-align](https://github.com/EllE961/forge-align) | DPO alignment from scratch for forge-llm, with a reward model, a 4-beta sweep, and an evaluation harness built to catch reward hacking. It found overfitting instead, and says so. |
| [council](https://github.com/EllE961/council) | Planner, Researcher and Verifier agents for multi-hop questions, measured against single-shot retrieval (0%) and decomposition alone (degrades with difficulty) on 1,800 generated questions. |
| [Itqahn](https://github.com/EllE961/Itqahn) | Written design for an agent platform that runs a software company: 62 docs, 97 agent role specs and OPA policies, with no running platform yet. |
| [PenEllE](https://github.com/EllE961/PenEllE) | Experimental research-writing pipeline. The planner turns a thesis into sections, word budgets and search queries; later stages are schemas only. |

## Computer vision

| Project | What it is |
|---|---|
| [lumen-diffusion](https://github.com/EllE961/lumen-diffusion) | Flow matching and diffusion from scratch on CIFAR-10: FID-50k 10.86 with 32 sampling steps. |
| [CarDetection](https://github.com/EllE961/CarDetection) | YOLOv8 vehicle tracking with zone-to-zone traffic counts. |
| [Digit Recognizer](https://github.com/EllE961/Digit-Recognizer-Application) | Tkinter drawing pad that reads handwritten digits with a Keras CNN, 99.01% on the MNIST test set. |
| [Color Detection](https://github.com/EllE961/Color-Detection) | PyQt5 webcam app that boxes and names 44 colors from hand-written HSV ranges in OpenCV. |
| [Face Mask Detection](https://github.com/EllE961/Face-Mask-Detection) | Faster R-CNN that finds faces and classifies them as masked or unmasked. |
| [Face recognition](https://github.com/EllE961/real-time-face-recognition-system) | PyQt5 app for registering faces and recognizing them in real time. |

## Security and CTFs

| Project | What it is |
|---|---|
| [ghidra-decompile-all](https://github.com/EllE961/ghidra-decompile-all) | Ghidra script that dumps every decompiled function in a program to one C-style text file. |
| [pwnelle](https://github.com/EllE961/pwnelle) | Static ELF triage for pwn: protections, interesting functions, ROP gadgets and ranked exploit paths. |
| [SmartHunter](https://github.com/EllE961/smarthunter) | Scans a file for hidden strings and flags across 11 encodings, ranked by confidence. |
| [CTF Task Tracker](https://github.com/EllE961/CTF-Task-Tracker-bot) | Discord bot that tracks a team's CTF challenges and scaffolds a matching GitHub repo. |
| [LA CTF 2025: McFlagChecker](https://github.com/EllE961/LA-CTF-McFlagChecker) | Reversing a Minecraft datapack flag checker by inverting a GF(251) matrix and discrete logs. |
| [DamCTF 2025](https://github.com/EllE961/damctf2025-writeup) · [UMDCTF 2025](https://github.com/EllE961/UMDCTF2025Writeup) | Write-ups across pwn, rev, crypto, misc and OSINT, each with a solver. |

## Tools, apps and games

| Project | What it is |
|---|---|
| [kneepoint](https://github.com/EllE961/kneepoint) | Live simulator for web systems: finds the load where a design breaks, the part that runs out first, and which fix helps. In the browser, in a terminal, or for an AI agent. Live at [elle961.github.io/kneepoint](https://elle961.github.io/kneepoint/). |
| [netloom](https://github.com/EllE961/netloom) | 3D network designer and simulator: follows packets, tries every failure, finds repairs, and writes what to type into the real switches. In the browser, in a terminal, or for an AI agent. Live at [elle961.github.io/netloom](https://elle961.github.io/netloom/). |
| [notewitness](https://github.com/EllE961/notewitness) | Song recogniser that runs entirely in the browser, and says so when it does not know a song. Live at [elle961.github.io/notewitness](https://elle961.github.io/notewitness/). |
| [bushra](https://github.com/EllE961/bushra) | Arabic congratulation certificates for Quran students: type a name, pick the surah and one of 14 designs drawn in code, download the image. Live at [bushra-quran.vercel.app](https://bushra-quran.vercel.app). |
| [GitEllE](https://github.com/EllE961/GitEllE) | Git reimplemented in Python to learn its internals: SHA-1 zlib object store, staging index and refs. |
| [ArcadeHub](https://github.com/EllE961/ArcadeHub) | WinForms arcade launcher in C# with a Snake game written from scratch on a timer loop and GDI+. |
| [Fikra](https://github.com/EllE961/Fikra) | Expo app for first-time founders: GPT-4o proposes business ideas from a questionnaire, each with a Business Model Canvas. |
| [elle-donuts](https://github.com/EllE961/elle-donuts) | Next.js 14 storefront prototype for a fictional donut shop whose cart becomes a prefilled WhatsApp order. |
| [Quick-Cash](https://github.com/EllE961/Quick-Cash) | Android job board from a university group project, on Firebase with Google Maps and PayPal. |
| [reactplayground](https://github.com/EllE961/reactplayground) | Expo app with a live Flexbox playground and stack, tab and drawer navigator demos. |
| [prodmanager](https://github.com/EllE961/prodmanager) | React and Bootstrap product manager UI (its first scaffold is [product-management-app](https://github.com/EllE961/product-management-app)). |

<details>
<summary><b>Coursework</b></summary>
<br>

| Project | What it is |
|---|---|
| [A3-CSCI4177](https://github.com/EllE961/A3-CSCI4177) | Load tests, OWASP ZAP scans and monitoring for a Next.js and Express microservice store. |
| [CSCI4177L3](https://github.com/EllE961/CSCI4177L3) | React and Redux product catalogue on an Express and PostgreSQL API with JWT roles. |
| [lab7csci3172](https://github.com/EllE961/lab7csci3172) | React portfolio with persistent dark mode and data from Netlify Functions. |
| [lab5csci3172](https://github.com/EllE961/lab5csci3172) | Meme generator with canvas pixel effects and Unsplash search through a Netlify Function. |
| [STAT2430-Assignment-1](https://github.com/EllE961/STAT2430-Assignment-1) | ggplot2 study of the Palmer penguins in R Markdown. |

</details>
