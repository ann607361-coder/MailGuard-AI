# Dataset: Enron-Spam (preprocessed)

MailGuard AI is trained on the public **Enron-Spam** email datasets (`enron1` to `enron6`),
which contain real email messages labelled **ham** (legitimate) or **spam**.

## Source

- Paper: V. Metsis, I. Androutsopoulos and G. Paliouras, *"Spam Filtering with Naive Bayes -
  Which Naive Bayes?"*, 3rd Conference on Email and Anti-Spam (CEAS 2006).
- Download used by the notebook (primary):
  `http://nlp.cs.aueb.gr/software_and_datasets/Enron-Spam/preprocessed/enron1.tar.gz` ... `enron6.tar.gz`
- Fallback mirror: `https://research.cs.wisc.edu/zhu/s/TTP/nlp/data/enron-spam/enron1.tar.gz` ... `enron6.tar.gz`

The notebook (section 2) downloads and extracts the archives into `data/raw/`.
**Raw data is not committed** (`data/raw/` is in `.gitignore`).

## Structure

Each archive extracts to a folder (`enron1`, ...) with two sub-folders, `ham/` and `spam/`,
holding one `.txt` file per email. The notebook reads each file into:

| Column | Meaning |
|---|---|
| `subject` | Text after `Subject:` on the first line of the file |
| `body` | The rest of the message |
| `label` | `ham` or `spam` (from the folder name) - the **target** |
| `source_set` | `enron1` ... `enron6` (used only for EDA, never as a model feature) |
| `file_name` | Original file name (used only to cross-check the label, never as a model feature) |

The preprocessed files contain the subject and body only. There is **no sender field**, so MailGuard AI
does not use sender metadata. File names include a date and a mailbox tag; they are not used as features.

## Limitations

- **Domain bias:** ham comes from the mailboxes of Enron employees (business email, 2000s era);
  spam comes from other public sources. A model can partly learn "sounds like Enron" instead of
  "is not spam", so results on modern personal email may be worse than the test scores suggest.
- Mostly English text; spam styles are from the early-to-mid 2000s.
- The "preprocessed" release was subsampled by its authors to reach target ham:spam ratios.
- Near-duplicate spam can exist in both the training and test split even after exact duplicates are removed,
  which can make test scores optimistic.
- I could not download the dataset while preparing this project, so no dataset statistics are
  stated here. The notebook prints the real counts, duplicates and class distribution when you run it.
