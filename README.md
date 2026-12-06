# How a model of attention changes what a language model reads

Wiktor Tomasik · *Strange loop in J-space* · External-reader experiments

An expectation about where your attention will go can help send it there. That makes a curious kind of prediction possible. Someone watching you could forecast what you will notice. But a forecast that *you use while looking* can help bring about the very pattern it predicts. Can a system acquire a characteristic way of reading through that loop? And if it can, where does the difference between one reader and another reside?

This repository holds the external-module branch of that investigation. A small system attached to a language model learns a description of its own attention and uses it to shape its next selection. Four copies can read identical text and continue to select different features of it. Surprisingly, much of the difference survives when their immediate summaries are reduced to two possibilities shared by all four. An intervention on *how they select* can matter more than the apparent richness of *what they have just seen*. The companion research asks what happens when the language model itself can interpret information returned from its own activity. [External-reader research report](attention_reader/RESEARCH_REPORT.md) · [Inward-facing experiments in Qwen](https://github.com/Pixedar/inward-cognition)

## Four histories, then the same page

The language model is Qwen3-8B. At each position it has already computed features of the text. An attached **reader** looks across the most recent sixteen positions and assigns each a weight. It combines what it selected into a compact summary called a *picture*. An eight-number *stance* affects the query used to select information next time. A learned habit links the stance to the features the reader tends to pick out.

There is one more part. From the current context the reader learns to predict its *attentional pull* — the difference between the features it will emphasize and the average features available in the window. It adds that predicted direction to its next query. A tendency learned from previous selections can now help determine a future selection. The label “own” identifies which copy supplied the training signal. Recognizing something as one's own would be a further capacity.

Four copies start with the same stance. During a warm-up each reads its own text. Then all four receive the same stream. The experiment asks whether a copy continues selecting features that resemble its own earlier selections more than those of the others. In the **recorded** experiment, all four read saved Qwen activity. In the **live** experiment, selected content can also be written into an earlier Qwen block. A subsequent reading samples activity that Qwen produced after that intervention. The recorded experiment isolates a loop within the reader. The live experiment includes a route through the language model itself. [Architecture and controls](attention_reader/ARCHITECTURE_CHOICES.md) · [Condition definitions](attention_reader/evidence/CONDITIONS.md)

There was already a lesson about individuality in an earlier architecture. Its learner had to recognize which internal state came next in a sequence of eight steps. Give it wrong answers from other *moments of the same sequence*, and a common rotation, like a clock hand, helps it succeed across very different sequences. Give it wrong answers from *other sequences at the same moment*, and knowing the time buys it much less. A trace of which sequence this is becomes useful. The attention reader likewise began with training that rewarded distinguishable dynamics across copies. Its later differences had to develop through actual reading, but the pressure to remain distinguishable was partly designed in from the beginning. [Earlier time and identity codes](history/REPORT_20261014.md) · [Reader training history](attention_reader/RESEARCH_REPORT.md)

## A way of looking can persist with very little picture

Imagine that every reader must summarize a passage with one of the same two stamps. Would they now have to attend to the same material? The experiment fitted two representative pictures across the four copies, then replaced each new picture with whichever representative lay nearer. Much of the characteristic selection survived. Even a single fixed picture left some organization, although several copies became less responsive to changes in the text. The stance, habit, forecast and recent observations remained available. The stamp analogy concerns the picture alone. [Picture replacement experiments](attention_reader/RESEARCH_REPORT.md#3-where-the-lasting-differences-live)

The opposite manipulation was to keep the reader intact and exchange the learned attention maps of two copies for 1,000 observations. Their selections could move toward one another. Returning the maps could bring selection back toward the course of a matched unexchanged run. A similarly sized random change provided a comparison for the disruption caused simply by changing the reader. In a separate comparison on the same recorded text, eleven of twelve newly chosen starts had more persistent distinctive selection with the copy's own forecast than with a neighbor's. A history can be carried partly in the process that decides what to notice. That still leaves open how sophisticated the process needs to be. [Exchange trajectories](attention_reader/evidence/archive_analysis.json) · [Fresh starts](attention_reader/evidence/fresh_analysis.json)

## How much does predicting oneself add?

Suppose a reader usually favors a particular kind of feature. Simply remembering its average preference might keep it reading in a distinctive way. A forecast that takes account of the current sentence could predict the fine changes much more accurately. Would using the better forecast make the reader more consistently itself?

<a href="attention_reader/figures/forecast-and-selection.png">
  <picture>
    <source media="(max-width: 600px)" srcset="attention_reader/figures/forecast-and-selection-phone.png">
    <img alt="Six matched starts. The context forecast beats each copy's recent average at predicting its changing attention in all six. Using the better forecast gives more persistent distinctive selection in only two of six." src="attention_reader/figures/forecast-and-selection.png">
  </picture>
</a>

Each row compares the same starting configuration. In the upper panel, the context forecast explains more of the variation in actual attention at every start. In the lower panel, each method is allowed to *guide* the reading. Persistence compares selected content in separated 100-observation blocks, subtracting similarity to other copies from similarity to the same copy. Only starts 10 and 12 move to the right with the context forecast. The two axes measure different quantities. These six starts do not establish equivalence between the methods.

There is a further clue in what happens when the simple average belongs to somebody else. In five of these six starts, a copy's *own* recent average sustained more distinctiveness than a neighbor's average. A personal history can make a causal difference through quite an ordinary memory. The context forecast adds genuine predictive information. Much of the measured persistence is achievable without using that extra information. [Forecast scores](attention_reader/evidence/schema_baseline_analysis.json) · [Deployed controllers](attention_reader/evidence/mean_analysis.json) · [Figure source](attention_reader/figures/forecast_and_selection.py)

## When does a changed selection change a meaning?

Two panels displaying readings from the same sensor can agree without providing two independent confirmations. In a live Qwen study, written rules made this distinction testable across several situations. One direction in Qwen's later activity was associated with whether the supplied evidence was sufficient. Restoring that part of the activity to the value it had before the reader acted removed part of the change in Qwen's preference between the two answers. A matched unrelated edit did less. The experiment traces part of a decision difference through a representation with an interpretable role.

A narrower intervention makes the scale intelligible. Replacing just the learned attention forecast with a recurrent comparison changed the normalized probability of an answer by about one percentage point on average. Most answer rankings stayed the same. Exchanging forecasts *between copies* also failed to isolate this same semantic route. What reached Qwen could matter to an inference, while correct ownership of the forecast remained an open explanation for that effect. [Evidence direction, controls and answers](attention_reader/RESEARCH_REPORT.md#5-what-changes-in-qwens-use-of-meaningful-information) · [Matched language behavior](attention_reader/PATTERN_BEHAVIOR.md)

## Why the research turned inward

One way to picture the external reader is as a robot whose terrain is the activity in Qwen’s middle layers, among the abstractions the model forms while reading. It moves by changing what it attends to, and it can learn where its own movements tend to take it.

<picture>
  <source media="(max-width: 600px)" srcset="attention_reader/figures/two-ways-phone.png">
  <img alt="Left: an added reader network measures activity in Qwen's middle layers, forecasts its own attention and adjusts what it attends to next, without interpreting any words. Right: an instrument, such as the Jacobian lens, turns Qwen's activity into words, Qwen reads them as it would a message, and chooses a tool that changes its later activity." src="attention_reader/figures/two-ways.png">
</picture>

In the external reader, the learned predictor turns its measurements into an adjustment of attention. It can regulate the selection of words it never has to interpret as words. Qwen supplies the richer semantic activity. The later research brought the instrument within reach of the language model. A tool can turn a reading of earlier activity into words that Qwen can interpret, write about or use in choosing an intervention. There is a crossing from a neural event to a description *about* it, and potentially a return from what that description means to what the system does next. Knowing how to use such a description, recognizing where it came from and understanding what one's own intervention changed are experimentally separable.

The historical reader remains valuable for precisely this reason. We already have a machine in which measuring an activity changes the activity, and in which one measured consequence initially looks as if it required a richer self-model than it did. The later work can ask what further capacities become possible when the system reading the instrument understands language. [Main research repository](https://github.com/Pixedar/inward-cognition) · [Mind in a Mirror](https://pixedar.github.io/projects/self-awareness/internal-mirror/)

## Explore and reproduce the research

| For this question | Start here |
| --- | --- |
| What did the reader select, and how did its choices affect Qwen? | [Eight-chapter interactive study](https://pixedar.github.io/projects/self-awareness/attention-reader/study/index.html) and [full research report](attention_reader/RESEARCH_REPORT.md). The browser plays recorded measurements. |
| What came before the attention reader? | [History of the experimental families](HISTORY.md) and [October report](history/REPORT_20261014.md). The frozen word-direction loop, trained memory between text segments, and controlled evidence-selection tasks use different architectures. |
| What is the implemented reference? | [Reader code](attention_reader/src/), [default configuration](attention_reader/config.json), [model card](attention_reader/MODEL_CARD.md) and [released weights](https://huggingface.co/Pixedar/jspace-strange-loop). The reference configuration is called c8. |
| Which claims survived simpler controls? | [Recurrent comparisons](attention_reader/RECURRENCE_REPORT.md), [specificity tests](attention_reader/SPECIFICITY_REPORT.md) and [implementation and scale checks](attention_reader/NEW_RESULTS.md). |
| How can I check the results? | [Reproduction guide and CPU symmetry demo](attention_reader/README.md), [data and conditions](attention_reader/evidence/CONDITIONS.md) and [pinned numerical evidence](https://huggingface.co/datasets/Pixedar/jspace-strange-loop-evidence/tree/ddf5dbe50a20a9bc633e072e7ef808cee64c12d4). |
| How should I cite this edition? | [Citation](CITATION.cff), [signed publication record and provenance](PROVENANCE.md), [license scope](LICENSING.md) and [third-party notices](THIRD_PARTY_NOTICES.md). The signed record identifies the earlier scientific release. |

The plotted comparison uses two small JSON files already in this repository. From its root, with Python and Matplotlib installed, run `python attention_reader/figures/forecast_and_selection.py` to redraw it and print the paired means. To reproduce aggregates from the larger archive, follow the reproduction guide above. Its 64 current records and 72 late-extension records include overlapping comparisons. The [previous repository introduction](README-previous.md) preserves the earlier reading routes, [companion demo](https://huggingface.co/spaces/Pixedar/strange-loop-in-j-space) and release details.

Wiktor Tomasik's [original 2024 account](https://medium.com/@pixedar/part-1-inside-the-loop-decoding-the-mystery-of-self-awareness-in-cognitive-systems-1e2e1716abe7) describes the motivating problem of a network learning a map of its behavior while the act of learning changes the map.

The runs used rented GPU machines (Vast.ai) and a laptop; the scripts that managed the rented machines are in the repository history at tag v4.0.2. This repository was previously named `jspace-strange-loop`; links to that name lead here.

