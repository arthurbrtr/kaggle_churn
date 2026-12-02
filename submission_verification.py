import pandas as pd


def submission_verification(path="data/submission.csv", example_path="data/example_submission.csv"):
    submission = pd.read_csv(path)
    sample = pd.read_csv(example_path)

    assert list(submission.columns) == list(
        sample.columns), "Colonnes différentes de celles de l'exemple"
    assert len(submission) == len(
        sample), f"{len(submission)} lignes au lieu de {len(sample)}"
    assert (submission["id"] == sample["id"]).all(
    ), "les id ne sont pas les mêmes ou pas dans le même ordre que l'exemple"
    assert submission.notna().all().all(), "il y a des valeurs manquantes"
    assert pd.api.types.is_integer_dtype(
        submission["target"]), "target doit être un entier"
    assert submission["target"].isin(
        [0, 1]).all(), "target doit valoir seulement 0 ou 1"

    share = submission["target"].mean()
    if not 0.01 < share < 0.7:
        print(f"Attention : {share:.1%} de 1, c'est pas normal normal !")
    print(
        f"All good, il y a bien {len(submission)} lignes et {share:.1%} de 1")
