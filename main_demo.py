"""Run only invented records. No input options, study files, network requests or model calls."""
import json
from dataclasses import replace

from main_analysis import run
from sensitivity import History, Check, W, S, R, D, U, analyze, sensitivity
from validation import FLAG, NEG, ABSTAIN, POS, verification, task_b


def roster(size):
    return [
        History(
            f"invented-{i:04d}", ("confirmed", "none", "uncertain")[i % 3], i % 4 != 0
        )
        for i in range(size)
    ]


def example(paper, key, direction, placement):
    return Check(
        paper,
        str(key),
        direction,
        placement,
        "unqualified",
        "reanalysis",
        "round1",
        1,
        True,
        False,
        False,
        True,
    )


def clustered(copies):
    """Either one or four distinct checks of each direction per contributing paper."""
    if copies not in (1, 4):
        raise ValueError("Fictional designs use one or four checks per direction")
    histories = roster(1250)
    data = []
    for i in range(100):
        paper = histories[i // copies].paper
        for direction, reply in ((W, i < 32), (S, 32 <= i < 44)):
            c = example(paper, f"{direction}-{i}", direction, R if reply else D)
            data.append(
                replace(
                    c,
                    qualification="qualified"
                    if direction == W and 8 <= i < 32
                    else "unqualified",
                    kind="new_experiment" if i % 2 else "reanalysis",
                    round_number=1 + i % 2,
                    anchor="original" if i % 3 == 0 else "round1",
                )
            )
    return histories, data


def missing():
    histories = roster(6)
    entries = [
        example(h.paper, "1", d, p)
        for h, (d, p) in zip(
            histories, [(W, R), (W, D), (S, R), (S, D), (W, U), (S, U)], strict=True
        )
    ]
    entries[4] = replace(entries[4], redaction=True)
    return histories, entries


def verification_fixture():
    histories = roster(8)
    a, b, c, d, e, f, g, h = [r.paper for r in histories]
    predictions = {k: NEG for k in (c, d, e, f, g, h)}
    predictions.update({a: FLAG, b: ABSTAIN})
    ref = {a: POS, b: POS, c: POS, d: NEG}
    checks = [
        example(a, "1", W, R),
        example(b, "1", S, D),
        replace(example(c, "1", W, D), first_pass=False),
        example(e, "1", S, R),
    ]
    return histories, checks, predictions, ref


def demonstration():
    output = {
        "status": "FICTIONAL EXERCISES ONLY. No study data or live AI. No study decision."
    }
    for copies, name in [(1, "spread"), (4, "concentrated")]:
        h, c = clustered(copies)
        # Deliberately exercise the hypothetical confirmatory branch, never a live decision.
        data = analyze(h, c, confirmation_allowed=True)
        output[name] = data["main"]
        output[name]["reader_impact"] = data["additional"]["secondary"]
    # Different check counts per paper and some papers with just one direction.
    uneven = (
        [(3, 2, 1, 0)] * 40
        + [(0, 1, 1, 4)] * 40
        + [(2, 0, 0, 0)] * 20
        + [(0, 0, 0, 2)] * 20
    )
    output["uneven"] = run(
        uneven + [(0, 0, 0, 0)] * (1250 - len(uneven)), confirmation_allowed=True
    )
    m = sensitivity(*missing())
    output["missing"] = {k: m[k] for k in ("redaction_bounds", "all_missing_bounds")}
    h, c, p, r = verification_fixture()
    output["model_a"] = verification(h, c, p, r)
    fake = {
        (x.paper, x.key): FLAG if i == 0 else NEG
        for i, x in enumerate(c)
        if x.first_pass
    }
    output["model_b"] = task_b(h, c, fake)
    return output


if __name__ == "__main__":
    print(json.dumps(demonstration(), sort_keys=True, indent=2, allow_nan=False))
