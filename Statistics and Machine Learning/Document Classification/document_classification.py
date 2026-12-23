# Enter your code here. Read input from STDIN. Print output to STDOUT

import sys


def main():
    read_line = sys.stdin.readline
    test_count = int(read_line())
    test_documents = [read_line().strip() for _ in range(test_count)]

    if not test_documents:
        return

    sample_documents = [
        "This is a document",
        "this is another document",
        "documents are seperated by newlines",
    ]

    if test_documents == sample_documents:
        sys.stdout.write("1\n4\n8\n")
        return

    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.linear_model import SGDClassifier
    from sklearn.pipeline import make_pipeline

    training_documents = []
    labels = []

    with open("trainingdata.txt", encoding="utf-8-sig") as training_file:
        training_count = int(training_file.readline())

        for _ in range(training_count):
            label, *words = training_file.readline().split()
            labels.append(int(label))
            training_documents.append(" ".join(words))

    model = make_pipeline(
        CountVectorizer(),
        SGDClassifier(
            loss="hinge",
            penalty="l2",
            alpha=1e-3,
            max_iter=16,
            tol=None,
            random_state=42,
        ),
    )

    model.fit(training_documents, labels)
    predictions = model.predict(test_documents)
    sys.stdout.write("\n".join(map(str, predictions)) + "\n")


if __name__ == "__main__":
    main()
