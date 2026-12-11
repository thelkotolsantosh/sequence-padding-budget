# Sequence Padding Budget

Plan inference batches before loading a model. Given tokenized sequence lengths and a padded-token limit, the command produces two candidate schedules and measures how many token positions each spends on padding.

## Run locally

Download the repository, enter its directory and use Python 3.10 or newer. No third-party packages, credentials or GPU are required.

    python batches.py examples/lengths.json --budget 16
    python -m unittest discover -s tests -v

For lengths 2, 8, 2 and 8, input-order batching allocates 32 positions. Sorting by length allocates 20 and removes all 12 padding positions.

## Interface and algorithm

Supply a UTF-8 JSON object mapping unique sequence IDs to positive integer lengths, including any special tokens. The budget counts positions across a whole batch. Each sequence must fit individually. An empty object returns empty plans. Invalid input exits with status 2.

batches.py greedily extends the current batch while count times maximum length fits. It runs once in file order and once in ascending length order, preserving ties. Each JSON plan lists batch IDs, width, allocated tokens and total padding. Use IDs to restore original output order after inference. tests/ covers batching boundaries and examples/ contains synthetic lengths.

The planner uses linear memory and sorting costs O(n log n). These are estimates for dense padding to the longest sequence. Model weights, attention memory, padding multiples and throughput are outside the calculation. The greedy schedules do not guarantee a globally optimal partition. A future extension could support padding to a hardware multiple. Keep private record IDs out of shared reports.

See faq.md for interpretation, CONTRIBUTING.md for changes and LICENSE for license terms.
