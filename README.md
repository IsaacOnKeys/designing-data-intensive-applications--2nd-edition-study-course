# DDIA Second Edition Self-Study Course

A self-study companion to *Designing Data-Intensive Applications, 2nd Edition* by Martin Kleppmann and Chris Riccomini. Follow the book's 14 chapters using a video-lecture workbook, short Python labs, and chapter flashcards.

This is an unofficial collection of study materials. The videos explain related topics from several sources; they are not a single lecture series or a complete replacement for the book. The labs practice selected engineering trade-offs, while the flashcards support recall of concepts and vocabulary.

## What's included

| Material | Purpose |
|---|---|
| [Video course workbook](DDIA_Second_Edition_Video_Course.xlsx) | 162 topic rows grouped by chapter and subchapter, with lecture titles and video URLs. |
| [Micro-labs](labs/README.md) | One independent exercise per chapter, with starter code, checks, and a reference solution. |
| [Flashcards](<DDIA 2nd Edition flashcards/>) | 1,285 question-and-answer cards in 14 TSV files, one per chapter, intended for Quizlet import. |
| [Lab concept answers](labs/CONCEPT_ANSWERS.md) | Suggested answers to each lab's short explanation question. |

You also need access to the second edition of the book. If your copy of this project does not include it, use your own copy.

## Before you start

- Be comfortable with basic programming, relational databases, and SQL. Basic Python is needed for the labs.
- Install Python 3.10 or later, including its standard `sqlite3` module. The labs need no third-party packages, Docker, cloud accounts, or database servers.
- Use a spreadsheet application that opens `.xlsx` files, such as Excel or LibreOffice Calc.
- Use a text editor for Python and TSV files. VS Code is one option.
- Have internet access for the linked videos and Quizlet. The labs run offline.

Open a terminal in the project folder and check Python:

```sh
python --version
```

On Windows, use `py` in place of `python` if that is how your installation is configured.

## How to follow the course

Work through chapters 1–14 in order. There is no fixed weekly schedule.

1. **Open the workbook.** Use the `DDIA 2e Video Course` sheet. Its columns are `Chapter`, `Sub-chapter`, `Topic`, and `Video lecture`. Start with chapter 1 and follow its topic rows from top to bottom.
2. **Read and watch by topic.** Read the corresponding book section and use the listed videos to clarify it. Some cells contain several lecture titles and URLs. Copy a URL into your browser if it is not clickable in your spreadsheet application.
3. **Avoid repeating whole lectures unnecessarily.** The same video can appear against several topics. Watch it once, then revisit the relevant parts as needed. Topics marked as partial, selected, or complementary coverage still need the book for the remaining detail.
4. **Complete the chapter's lab.** After its core topics, follow the lab instructions below. Predict the result before running the baseline, implement the TODOs, and run the checks.
5. **Explain the trade-off.** Answer the lab's concept question in your own words, then compare with the supplied concept answers.
6. **Review the chapter's flashcards.** Import that chapter's TSV into Quizlet and review it alongside earlier chapters. Revisit the book or lab when you can recall a definition but cannot explain an example.

Keep your place with a simple checklist or study notes. The workbook is a topic and video index; it does not automatically track completion.

## Running the labs

From the project folder, enter `labs`. **Run the commands in individual lab READMEs from this directory.**

```sh
cd labs
python check.py 01 --solution
```

The solution check is a setup check: it should report `PASS 01_architecture` and `1/1 labs passed`. It does not complete the exercise for you.

For chapter 1:

```sh
python 01_architecture/starter.py
```

Read [Lab 01's instructions](labs/01_architecture/README.md), edit the TODO functions in `01_architecture/starter.py`, and then run:

```sh
python check.py 01
```

An `INCOMPLETE` result is expected while a TODO still raises `NotImplementedError`. A `FAIL` result shows an error or failed check to investigate. Continue when your starter passes and you can explain the result.

For later chapters, use their numbered folder and substitute the chapter number in the check command. If stuck, inspect that lab's `solution.py` after attempting the exercise.

These commands also run from `labs`:

```sh
# Check every starter; unfinished exercises will report INCOMPLETE.
python check.py all

# Check all supplied reference solutions.
python check.py all --solution
```

The labs take roughly 15–20 minutes each, with an estimated total of 3.9 hours excluding reading, videos, and flashcard review. SQLite labs execute real SQL, indexes, and transactions. The distributed-system exercises use small deterministic simulations; passing them demonstrates the exercise's behavior, not production readiness or a full implementation of the underlying system.

## Chapter guide

Flashcard filenames begin with the same chapter number as the workbook and labs.

| Chapter | Topic | Lab |
|---|---|---|
| 01 | Trade-offs in data systems architecture | [Operational data vs. derived analytics](labs/01_architecture/README.md) |
| 02 | Nonfunctional requirements | [Tail latency](labs/02_requirements/README.md) |
| 03 | Data models and query languages | [Normalize or embed?](labs/03_models/README.md) |
| 04 | Storage and retrieval | [Index the query](labs/04_storage/README.md) |
| 05 | Encoding and evolution | [Evolve a message](labs/05_encoding/README.md) |
| 06 | Replication | [Read your own writes](labs/06_replication/README.md) |
| 07 | Sharding | [Find the hot shard](labs/07_sharding/README.md) |
| 08 | Transactions | [Lost updates and partial transfers](labs/08_transactions/README.md) |
| 09 | The trouble with distributed systems | [Retry an unknown outcome](labs/09_faults/README.md) |
| 10 | Consistency and consensus | [Intersecting majorities](labs/10_consensus/README.md) |
| 11 | Batch processing | [Map, shuffle, and reduce](labs/11_batch/README.md) |
| 12 | Stream processing | [Out-of-order events and watermarks](labs/12_stream/README.md) |
| 13 | A philosophy of streaming systems | [Reconcile a materialized view](labs/13_derived_state/README.md) |
| 14 | Doing the right thing | [Subgroup error rates](labs/14_ethics/README.md) |

## Importing flashcards into Quizlet

Each TSV contains questions in the first column and answers in the second, with no header row.

1. Open the chapter's `.tsv` file from the [flashcards folder](<DDIA 2nd Edition flashcards/>) in a text editor.
2. Copy its contents into Quizlet's text-import field for a new flashcard set.
3. Set the separator between terms and definitions to **Tab**, and the separator between cards to **New line**. Questions become terms; answers become definitions.
4. Preview the import and confirm that each question has one answer, then save the set with its chapter number and title.

Import each chapter as a separate set. The folder's `README.txt` is an instruction file, not a flashcard deck.

## Using and maintaining your copy

Keep the folder structure intact so the README links and lab paths continue to work. Put your exercise changes in the relevant `starter.py`; keep `checks.py` and `solution.py` available for checking and comparison.

Video links and external service interfaces can change. If a link becomes unavailable, use its recorded lecture title and channel to locate it, or return to the corresponding book section. Third-party videos may use older software versions or terminology, so compare their explanations with the second edition.
