# Writing style for this repo

All study text here (course pages, lab docs, READMEs, comments in YAML and
scripts) is for people learning a technical subject. Many of them are not
native English speakers and have no university degree. This course is for
very new starters: people who have never used Git and may have opened a
terminal only a few times.

## Technical documentation in plain English

This is technical documentation. Say exactly what Git does, with the real
technical terms, in clear and simple English. Never hide a concept behind a
metaphor, a made-up name or a vague word: the reader must learn the words they
will meet in Git's own output, its help pages and other people's projects.

Strict guidelines:

1. Use the correct technical term every time (repository, commit, working
   tree, staging area, index, branch, HEAD, remote, merge, rebase). The first
   time a term appears in a file, define it in one plain sentence that says
   what it is and what it does. Spell out every acronym on first use.
2. No metaphors or analogies in explanations. Not "a photo album", but "the
   commit history"; not "a parking spot", but "the staging area (the index)";
   not "a bookmark", but "a branch (a name that points to one commit)".
3. Simple sentences. Target a Flesch-Kincaid Grade Level of 7 or 8 for the
   prose around the terms. Keep sentences short; split long sentences into
   two. No corporate buzzwords.
4. Use short paragraphs (max 3-4 sentences per paragraph).
5. Use the active voice ("`git add` copies the file into the staging area",
   not "the file is staged").

## How this applies to course material

- **Why before how.** Every part opens with the problem a command solves and
  why a beginner meets it, before the first command.
- **One command at a time.** Introduce one command (or one option) per step:
  what it does, the command, its real output, then what the output shows.
  Never chain new commands with `&&` in teaching text.
- **Always show the way back.** Whenever a page changes something (a file, a
  commit, a branch, a setting), show how to undo it or clean it up.
- **Modern commands first.** Teach `git switch` and `git restore`. Mention
  `git checkout` only so the reader recognises it in older guides.
- **Know which file you are in.** A module has a short landing page, a few
  parts and a summary page. The landing page is a map: goals, what to know
  first, the order of the parts. The real teaching goes in the parts. The
  summary closes the module. A lab has a task, a step-by-step solution and a
  short intro. Keep each file to its job. Do not add "Prerequisite: ...
  Next: ..." navigation lines to pages.
- **Name files in steps of ten.** A section starts with `00-introduction.md`.
  Modules are `module-10`, `module-20`, `module-30`. In a module, the landing
  page is `course-000.md`, the parts are `course-010-<slug>.md`,
  `course-020-<slug>.md`, and the summary is always `course-100-summary.md`.
  Lab folders and lab names keep their own numbers, and question `id`s never
  change.
- **Keep each part short.** One idea per part, about 5 to 8 minutes of
  reading and at most about 8 command blocks. Split at a natural seam where
  each half ends with something the learner has seen work.
- **Read like a book, not like a web page.** Open each part with a short
  paragraph on the problem it solves. Link each paragraph to the next with a
  transition sentence. Close with a paragraph that sums up what the reader now
  knows, before `## Common pitfalls`. Write explanations as prose; keep
  bullets for real lists. Use `##` only when the topic changes and `###` only
  inside a long section, never for a single command.
- **The module ends with a summary.** The last page of every module is
  `course-100-summary.md` with the title `# Summary`: a few short prose
  paragraphs on what the reader learned, optionally with one short list of key
  facts. It names no parts, modules, sections or chapters, and has no links,
  lab table, quiz or commands. Its last line is
  `<!-- astrona:playground:destroy -->` on its own line.
- **Every heading gets an intro.** A `##` section that has `###` subsections
  starts with one to three sentences before the first `###`.
- **Every module stands on its own.** Never refer to other sections, modules
  or parts ("as module 3 showed", "Part 2 shows"). If the reader needs a fact
  from elsewhere, state the fact directly in one or two sentences.
- **Write words out in full.** Write "repository", "configuration",
  "administrator", "for example" and "that is", never "repo", "config",
  "admin", "e.g." or "i.e.". Names in code, commands and file paths stay as
  they are.
- **The space theme is only for examples.** Space appears only in the names
  of example projects, people and files (the `bridge`, `scout`, `shuttle` and
  `probe` repositories, authors such as Nova Reyes and Kai Okafor, files such
  as `flight-plan.md`) and in the short scenario that opens a lab task. The
  explanation around an example is plain technical text. Do not address the
  reader as an astronaut and do not use space metaphors for Git concepts.
  Titles name the technical task ("Undo A Commit With git revert").
- **Show one real example before the rule.** Start with a concrete case the
  reader can run, then give the general rule.
- **Say which part does the work.** Say whether the working tree, the
  staging area, the local repository or the remote changed.
- **Never change code to fit the style.** Commands, file contents, commit
  hashes and command output stay exactly as they are. They were run and
  checked with git 2.43.0 on Ubuntu 24.04. Never make up command output. If
  you shorten it, say that you did. Example commits use fixed author names and
  dates (`GIT_AUTHOR_DATE`, `GIT_COMMITTER_DATE`) so their hashes are the same
  on every machine; a commit the reader makes gets a different hash, and the
  page says so.
- **Prose only.** The grade-level and sentence rules apply to explanations,
  not to code blocks or reference lists.
- **Keep the page furniture the same.** Hands-on steps are part of the prose.
  A `> [!TIP]` box is only for a real, reusable tip; most pages need zero or
  one. Each part ends with a `## Common pitfalls` `> [!WARNING]` block for
  that part only. Draw a picture wherever it explains a flow, an order or a
  state change better than text. Prefer a hand-drawn SVG in the module's
  `images/` folder (shown with `![Diagram: what it shows](images/<name>.svg)`):
  light box fills with dark text so it reads on light and dark pages, real
  names in monospace, a `<title>` and `<desc>`. When an image has a version
  for each theme, name the pair `<name>.light.svg` and `<name>.dark.svg` and
  show it with a `<picture>` element, the dark file as the
  `prefers-color-scheme: dark` source and the light file as the `<img>`:

  ```html
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/three-areas.dark.svg">
    <img src="images/three-areas.light.svg" alt="Working tree, staging area and repository">
  </picture>
  ```

  A dark image without `.dark.` in its name is shown on the light theme, so
  never give a dark drawing a plain name. One image that reads on both themes
  keeps a plain name and the Markdown image link above. Mermaid is fine for a
  quick flow (`gitGraph` diagrams too). Keep either under about 12 boxes, and
  follow it with one sentence that says what it shows.
- **Labs come right after the part they practise.** In `astrona.yaml`, put
  each lab (its `question.md` reading, the `lab` entry and its `solution.md`
  reading) right after the reading part it tests. The part itself ends with
  `## Common pitfalls`; it has no lab commands.
- **Mermaid without HTML.** One line per box, no `<br/>` or other HTML,
  quote every label, put the logic on short arrow labels.
- **Every course starts with an Introduction** in `sections/intro/` (`id:
  module-intro`, title "Introduction"), with exactly four pages:
  `00-introduction.md` (`# Introduction`), `10-welcome.md`
  (`# Welcome To The Course`), `20-get-your-machine-ready.md`
  (`# Get Your Machine Ready`) and `30-how-this-course-is-made.md`
  (`# How This Course Is Made`, with "About the authors" as one HTML `<table>`
  per author that must match `AUTHORS.md`; `scripts/ci/check-authors.py`
  checks it). The Introduction never says how many sections, modules or
  objectives the course has.
- **No links to other course files.** A course page, the playground guide
  `docs/overview.md`, and a lab's `question.md` and `solution*.md` never link
  to another page or file of the repository. Name a thing in plain words
  instead ("the task is on the next page").
- **No links to outside sources.** Course pages, labs and playground docs do
  not link to outside websites and have no "References" lists. The one place
  for links is the `resources` field of a lab entry in `astrona.yaml`, and it
  links only to the official Git documentation at `https://git-scm.com/docs`.
  Addresses the reader uses in a command (`http://127.0.0.1:3000`) are fine.
- **Files go to the editor first.** When the reader must create or change a
  file, say "Open `flight-plan.md` in `nano` and add this line:" followed by a
  plain block with only the file content, then the Git command in its own
  block. Use `printf` or `echo >>` only for one-line test changes, and say
  what it does.
- **Helpers have readable names.** Shell helper functions and variables use
  names that say what they do (`commit_file`, `student_git`), never single
  letters.

## Labs

Every lab runs in its own QEMU virtual machine (Ubuntu 24.04 with git 2.43).
The image reference appears once per lab and once per playground, in
`config.yaml` under `runtime.qemu[0].image.source`; change it there only.

- **The VM.** astrona pipes each script alone into the VM as the
  administrator user `astrona` (passwordless sudo). The learner works as
  `student`. The browser terminal and `astrona ssh <lab>` open a POSIX `sh`
  shell in a folder under `~/.astrona/runtime/`, so every task starts with
  `cd ~/<workspace>`.
- **Workspace.** Each lab works in one folder
  `/home/student/<role>-<course>-<section>-<module>-<lab>` (for example
  `/home/student/orbit-135-010-02-01`), named in `testing/requirements.json`
  as `workspace`. Never a bare `~/bridge`.
- **Lab guard.** `vm/install.sh` writes the lab name to `/etc/astrona-lab`.
  `bootstrap/setup.sh`, `solution/apply.sh`, `validate.sh` and
  `testing/check.py` refuse to run unless that file names their own lab.
  Never remove the guard.
- **Shared files.** `testing/check.py`, `testing/verify-start.sh`,
  `testing/wait-solved.sh`, `bootstrap/helpers.sh` and the
  `validation/validate-<outcome>.sh` wrappers are copies of
  `scripts/ci/lab-files/` and identical in every lab. `live.py` holds the
  lab's own checks under `if wants('<id>'):`. After editing a lab, run
  `python3 scripts/ci/vm-lab.py <lab-dir>` to regenerate its `vm/` folder.
- **Pin and checksum every download.** Nothing in a lab installs "latest".
  Every file a script downloads has a fixed version and its SHA-256 is checked
  before use (`sha256sum -c`). The lab Git server (Gitea, used for the remote
  labs) is pinned this way in `bootstrap/helpers.sh`, and the install is
  skipped when the image already runs it as the `gitea` service.
- **Lab Git server.** Gitea listens only inside the VM: the HTTP API on
  `127.0.0.1:3000` and SSH on `127.0.0.1:2222`. The reader has no browser
  tab for it, so pages use `curl` against the API (the student password is
  `student-password`).
- **One grader per outcome.** `config.yaml` lists `validation.scripts`, one
  per outcome, each with `description` and `points`. Tag
  `requirements.json` behaviour entries with `"outcome"`.
- **`testing.init`.** `vm/verify-start.sh` (every outcome fails at the
  start), then `vm/apply-solution.sh`, then `vm/wait-solved.sh`.
- **Time and level.** `estimated_duration` is at most 20 minutes.
  `difficulty` is `beginner` (level 1) or `intermediate` (level 2), never
  `advanced`.
- **Hands off** `task_kind`, `tags` and `topic`: other tooling owns them.

### Lab docs: question and solution

A lab folder has no `README.md`. `question.md` and `solution*.md` have no
front matter except the extra solution pages (`solution.explained.md`,
`solution.common-mistakes.md`), which carry `title`, `order` and `summary`.

`question.md` reads like one short task:

- `# <Title>`, one or two sentences on what you start with (which folder,
  which repository, which files).
- The task as 2 to 5 numbered points. Each point matches one grader outcome.
- One line on how you know you are done, and one closing line of
  constraints (what must not change).
- No hints, no tour of the tools, no time line.

`solution.md` solves the task step by step:

- `# <Title> — Solution`, then one paragraph: keep `astrona submit --watch`
  running in a second terminal; each check passes as its task is done.
- `## Step 1: look at the starting state` with read-only commands.
- One `## Step N: <what> (check `<outcome>`)` per task, with the commands
  and their real output.
- The last step runs `astrona submit --watch` until every check passes, then
  `astrona submit`, which grades for real and ends the attempt.
- `## Common pitfalls` as one `> [!WARNING]` block.

All or nothing, checked for every lab:

- **Untouched lab fails every check.** Each `if wants('<id>'):` block starts
  with the guard that needs the learner's work (for example
  `require_repository()`), so a missing repository fails at once.
- **Reference solution passes every check.** After `solution/apply.sh` every
  outcome prints `PASS:`.
- **`solution.md` is the reference solution.** Its commands match
  `solution/apply.sh`, in the order `question.md` lists the tasks.
- PR CI (`labs.yml`) runs `astrona test` on every changed lab. Until it has
  run, say a lab was checked by reading, not tested.

## About this repo (ATS135 only)

The course covers **Working With Others**, worth **15%** of **Git Fundamentals**.
It is part of **ATP025**, which has no certification exam: there is no exam
code, no `certification` block and no exam scope.

Topics out of scope for the whole track, never written here: email and patch
workflows, submodules, worktrees, plumbing commands, Git server
administration and `filter-branch`.

### Reusable question data

Write original single-choice questions as YAML question banks. Each module has
one `sections/section-010/module-N0/quiz.yaml` with 5 to 8 questions, and the
course ends with `sections/final-domain-quiz.yaml`. Use the contract in
`scripts/ci/question-bank.schema.json`. Questions have `difficulty` only
(`beginner` or `intermediate`), no level or tags. Register every bank in
`astrona.yaml` as a `type: quiz` entry with `path`, `question_count` and
`pass_score`, after the module summary it checks.

### Review and authoring checks

Course pages (`00-introduction.md`, `course-*.md` and the intro pages) and a
lab's `question.md`, `solution.md` and `docs/` pages have no front matter.

The repository holds only what the platform and CI read: no planning,
coverage, sources or authoring files (`AUTHORING.yaml`, `CURRICULUM.md`,
`.astrona/` and the like). Do not add them.

Check facts against the official Git documentation (https://git-scm.com/docs)
and git 2.43.0 itself.

Run the same checks as CI before a pull request:

```sh
python3 -m pip install -r scripts/ci/requirements.txt
python3 scripts/ci/test-course-structure.py
python3 scripts/ci/check-course-structure.py   # registration, module order, lab layout
python3 scripts/ci/test-assessments.py
python3 scripts/ci/check-assessments.py        # quiz banks against the schema
python3 scripts/ci/check-authors.py            # intro page 30 against AUTHORS.md
```

CI boots only the labs and playgrounds a pull request changes
(`scripts/ci/list-environments.sh`).

### Releases

Publishing a GitHub release with a tag such as `v1.2.0` runs
`.github/workflows/release.yml`: it runs the course checks and pushes the
course to `ghcr.io/<owner>/courses/<repo>:<version>`. A version is published
once; to change the content, make a new release.
