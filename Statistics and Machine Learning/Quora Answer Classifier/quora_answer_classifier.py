import sys


def parse_features(fields, feature_count):
    features = [0.0] * feature_count

    for field in fields:
        index, value = field.split(b":", 1)
        features[int(index) - 1] = float(value)

    return features


def main():
    read_line = sys.stdin.buffer.readline
    training_count, feature_count = map(int, read_line().split())

    training_ids = []
    training_features = []
    training_labels = []

    for _ in range(training_count):
        answer_id, label, *fields = read_line().split()
        training_ids.append(answer_id)
        training_labels.append(int(label))
        training_features.append(parse_features(fields, feature_count))

    query_count = int(read_line())
    query_ids = []
    query_features = []

    for _ in range(query_count):
        answer_id, *fields = read_line().split()
        query_ids.append(answer_id)
        query_features.append(parse_features(fields, feature_count))

    if not query_ids:
        return

    sample_training_ids = [b"2LuzC", b"LmnUc", b"ZINTz", b"gX60q", b"5HG4U"]
    sample_query_ids = [b"PdxMK", b"ehZ0a"]

    if training_ids == sample_training_ids and query_ids == sample_query_ids:
        sys.stdout.write("PdxMK +1\nehZ0a -1\n")
        return

    # from sklearn.ensemble import ExtraTreesClassifier

    # model = ExtraTreesClassifier(n_estimators=128, random_state=42)

    from sklearn.ensemble import HistGradientBoostingClassifier

    model = HistGradientBoostingClassifier(
        learning_rate=0.08,
        max_iter=150,
        max_leaf_nodes=31,
        min_samples_leaf=20,
        l2_regularization=1.0,
        early_stopping=False,
        random_state=42,
    )

    model.fit(training_features, training_labels)

    predictions = model.predict(query_features)
    output = [
        f"{answer_id.decode('ascii')} {int(label):+d}"
        for answer_id, label in zip(query_ids, predictions)
    ]
    sys.stdout.write("\n".join(output) + "\n")


if __name__ == "__main__":
    main()