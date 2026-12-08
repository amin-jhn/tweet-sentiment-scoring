"""Score one tweet per line using AFINN-111."""

import argparse
from pathlib import Path

def load_afinn(afinn_file):
    afinn_dict = {}
    with open(afinn_file, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # Split by any kind of whitespace
            parts = line.split()

            # Last part is the score, everything before is a word or phrase
            score = int(parts[-1])
            word = ' '.join(parts[:-1])

            afinn_dict[word] = score
    return afinn_dict

def score_tweet(tweet, afinn_dict):
    words = tweet.lower().split()
    total = sum(afinn_dict.get(word, 0) for word in words)

    if total < 0:
        label = 0
    elif total == 0:
        label = 1
    else:
        label = 2
    return total, label

def process_tweets(input_file, output_file, afinn_dict):
    with open(input_file, 'r', encoding='utf-8') as fin, \
         open(output_file, 'w', encoding='utf-8') as fout:
        for tweet in fin:
            _, label = score_tweet(tweet.strip(), afinn_dict)
            fout.write(str(label) + '\n')


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lexicon", type=Path, default=root / "data" / "AFINN-111.txt")
    parser.add_argument("--input", type=Path, default=root / "data" / "train_text.txt")
    parser.add_argument("--output", type=Path, default=root / "outputs" / "pred_label.txt")
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    process_tweets(args.input, args.output, load_afinn(args.lexicon))


if __name__ == "__main__":
    main()
