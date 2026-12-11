# FAQ

## 1. What does this tool plan?

It groups variable-length sequences into batches that fit a specified padded-token budget.

## 2. Which problem does it expose?

Short sequences can consume many empty positions when batched with long ones.

## 3. Who can use the results?

An inference engineer can use the IDs to schedule batches before loading a model.

## 4. What features does it provide?

It compares two orderings and reports each batch width, membership and allocated positions.

## 5. Which language runs the planner?

Python implements both ordering strategies and token arithmetic.

## 6. Which libraries does it use?

The command uses the standard json, argparse and pathlib modules.

## 7. What hardware is needed?

A CPU machine with Python 3.10 or newer can plan batches without running inference.

## 8. How do I install it?

Download the source and run batches.py from the checkout. There are no dependency downloads.

## 9. How is the token budget configured?

Pass a positive integer with --budget. It applies separately to every batch.

## 10. How do I try it?

Run python batches.py examples/lengths.json --budget 16.

## 11. Where is each component?

batches.py contains validation and packing, examples holds input, and tests contains regression cases.

## 12. When does the planner close a batch?

It closes the batch when adding the next sequence would exceed the cap at the resulting maximum width.

## 13. What should lengths include?

Use post-tokenization lengths including special tokens that will occupy positions during inference.

## 14. What does padding measure?

It is the total allocated positions across batches minus the sum of actual lengths.

## 15. Can I use the result with my model?

Read each batch’s ids and fetch those sequences in that order in your inference code.

## 16. How does an oversized sequence behave?

The entire request fails with an input error so no sequence silently disappears.

## 17. Why do I get a duplicate ID error?

The JSON file repeats a key. Give each sequence its own unique identifier.

## 18. How can I investigate unexpected totals?

Multiply each batch width by its ID count, sum the products and subtract the original lengths.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v from the checkout.

## 20. How can I contribute?

Add a reproducible set of lengths with expected batches and follow CONTRIBUTING.md.

## 21. Which padding rule is assumed?

All sequences in a batch are padded to that batch’s longest member.

## 22. Can this guarantee GPU memory fit?

No. Measure memory with the actual model, precision and attention implementation.

## 23. What could be extended?

A rounding multiple could estimate additional padding introduced by a runtime.

## 24. What data leaves the machine?

The program uses local files and standard output. Reports contain the supplied identifiers.

## 25. Where is the worked calculation?

README.md explains the two schedules for the four-sequence example.
