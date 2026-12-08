# Tweet Sentiment Scoring

A lexicon-based NLP course project that classifies tweets as negative, neutral, or positive with AFINN-111. The baseline lowercases each tweet, splits on whitespace, and sums unigram scores. The sign of the sum determines the label.

## Files

| Path | Purpose |
| --- | --- |
| [src/score_tweets.py](src/score_tweets.py) | Scores one tweet per line and writes integer labels |
| [src/evaluate_labels.py](src/evaluate_labels.py) | Computes classification metrics and writes the indices of mismatches |
| [notebooks/confusion-matrix.ipynb](notebooks/confusion-matrix.ipynb) | Plots the recorded confusion matrix |
| [results/course-metrics.txt](results/course-metrics.txt) | Original evaluation summary |
| [reports/course-report.fa.pdf](reports/course-report.fa.pdf) | Course report in Persian |

## Run

Use Python 3.11 or 3.12. Run the following from the repository root after activating an environment.

~~~sh
python -m pip install -r requirements.txt
python src/score_tweets.py
python src/evaluate_labels.py
~~~

Place `AFINN-111.txt`, `train_text.txt`, and `train_labels.txt` from the course files in `data/`. Each text line has one corresponding reference label. The labels are `0` for negative, `1` for neutral, and `2` for positive. The scorer also accepts `--lexicon`, `--input`, and `--output` paths.

The run writes predictions and metrics to `outputs/`. Open the confusion-matrix notebook with `jupyter lab` to view the historical matrix.

## Recorded results

The archived run scored 45,615 examples with 54.82% accuracy, 53.19% balanced accuracy, and 0.5256 macro F1.
