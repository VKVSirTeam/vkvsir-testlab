# Computer Science question bank — index plan

Mirrors the Mechanical setup: one row per subject in `subjects`, placed on the home page / `/practice`
through `subject_heads` (track `foundation`, group **Computer Science & IT**, subgroup = domain),
and its chapters/topics in `syllabus` (unit → topic slug). Questions use the same `subject_id`,
`unit`, `unit_name`, `subtopic`, `concept_tag`.

Existing CS subjects are kept and reused: **CSF** (CS Fundamentals, placement mix, 713 q) and
**LCP** (C Programming Lab, 1203 q). New subjects below do not repeat their topics as copies;
CSF stays the quick placement mix.

Target: ~6 topics per subject × 100 questions = ~600 per subject, 18 subjects ≈ 10,800 questions.
Level mix 50% E / 30% M / 20% H. Numericals marked (N), diagram topics marked (D).

## Domains (subgroups under "Computer Science & IT") and their subjects

| Domain | Subjects (shared ones listed once, reused) |
|---|---|
| Core CS / IT | DMS, DSA, COA, OS, DBMS, CN, TOC, CD, SE, PY, WEB |
| Artificial Intelligence | AI (+ uses ML, DL, DMS) |
| Machine Learning | ML, DL (+ uses DSC, DMS) |
| Data Science | DSC (+ uses ML, DBMS, PY) |
| Cyber Security | CYS (+ uses CN, OS) |
| Cloud Computing | CC (+ uses CN, OS) |
| Blockchain | BC (+ uses CYS crypto unit, CN) |
| IoT & Embedded | IOT (+ uses CN, COA) |
| Networks | CN (shared with Core) |

## Subjects, units (chapters) and topics (subtopic slugs)

### DMS — Discrete Mathematics
1. Logic & Proofs: `propositional-logic`, `predicate-logic`
2. Sets, Relations, Functions: `relations-functions`
3. Combinatorics: `counting-pigeonhole` (N), `recurrence-relations` (N)
4. Graph Theory: `graph-theory` (D)

### DSA — Data Structures & Algorithms
1. Complexity: `asymptotic-analysis` (N)
2. Linear structures: `arrays-linked-lists`, `stacks-queues`
3. Trees: `trees-bst-heaps` (D)
4. Hashing: `hashing` (N)
5. Sorting & Searching: `sorting-searching` (N)
6. Graph algorithms: `graph-algorithms` (D)
7. Design paradigms: `greedy-dp-divide-conquer` (N)

### COA — Computer Organisation & Architecture
1. Number systems & digital logic: `number-systems-logic` (N)
2. CPU & instructions: `isa-addressing-modes`
3. Pipelining: `pipelining` (N, D)
4. Memory hierarchy: `cache-memory` (N)
5. I/O: `io-interrupts-dma`

### OS — Operating Systems
1. Processes & threads: `processes-threads`
2. CPU scheduling: `cpu-scheduling` (N, Gantt D)
3. Synchronisation: `synchronization`
4. Deadlocks: `deadlocks` (N)
5. Memory management: `memory-paging` (N)
6. Virtual memory: `page-replacement` (N)
7. File systems & disk: `files-disk-scheduling` (N)

### DBMS — Database Management Systems
1. ER model: `er-model` (D)
2. Relational model & algebra: `relational-algebra`
3. SQL: `sql`
4. Normalisation: `normalization` (N: keys/closures)
5. Transactions & concurrency: `transactions-concurrency`
6. Indexing: `indexing-bplus-trees` (N)

### CN — Computer Networks
1. Models: `osi-tcpip`
2. Physical & data link: `data-link-error-control` (N: CRC, Hamming)
3. MAC: `mac-ethernet` (N)
4. Network layer: `ip-subnetting` (N), `routing`
5. Transport: `tcp-udp` (N: window, throughput)
6. Application: `application-protocols`

### TOC — Theory of Computation
1. `finite-automata` (D), 2. `regular-languages`, 3. `cfg-pda`, 4. `turing-decidability`

### CD — Compiler Design
1. `lexical-analysis`, 2. `parsing` (N: FIRST/FOLLOW), 3. `sdt-intermediate-code`, 4. `code-optimization`

### SE — Software Engineering
1. `sdlc-models`, 2. `requirements-uml` (D), 3. `estimation-metrics` (N: COCOMO, FP), 4. `testing`, 5. `agile-devops`

### PY — Programming (Python & OOP)
1. `python-basics`, 2. `python-output` (code output), 3. `oop-concepts`, 4. `python-data-structures`

### WEB — Web Technologies
1. `html-css`, 2. `javascript`, 3. `http-rest`, 4. `backend-frameworks`

### AI — Artificial Intelligence
1. `agents-search` (N: BFS/DFS/A*), 2. `adversarial-search` (N: minimax), 3. `knowledge-logic`,
4. `uncertainty-bayes` (N), 5. `nlp-genai`

### ML — Machine Learning
1. `ml-basics`, 2. `regression` (N: gradient step), 3. `classification` (N: confusion matrix),
4. `trees-ensembles` (N: entropy/Gini), 5. `clustering-dim-reduction`, 6. `model-evaluation` (N)

### DL — Deep Learning
1. `neural-networks` (N), 2. `cnn` (N: output size), 3. `rnn-lstm`, 4. `transformers`, 5. `training-regularization`

### DSC — Data Science & Analytics
1. `statistics-probability` (N), 2. `data-wrangling-pandas`, 3. `visualization`, 4. `big-data`

### CYS — Cyber Security
1. `security-basics`, 2. `cryptography` (N: RSA, Caesar), 3. `network-security`,
4. `web-app-security`, 5. `malware-forensics`, 6. `security-management`

### CC — Cloud Computing
1. `cloud-models`, 2. `virtualization-containers`, 3. `cloud-services-aws`, 4. `cloud-security-devops`

### BC — Blockchain
1. `blockchain-basics`, 2. `consensus`, 3. `smart-contracts-ethereum`, 4. `crypto-for-blockchain` (N)

### IOT — Internet of Things
1. `iot-architecture`, 2. `sensors-microcontrollers`, 3. `iot-protocols`, 4. `iot-security-apps`

## Concept tags
`<topic>-<fact>`, e.g. `ip-subnetting-host-count`, `cpu-scheduling-rr-avg-wt`. Numerical families
with changed numbers share one concept tag so one paper never shows two of the same kind.

## Exams
Map to existing exam pages (GATE CS, placement) via `exam_items`; topics not yet covered show "Coming soon".
