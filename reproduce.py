"""Reproduce the budget comparisons and, optionally, the two archived recording studies."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replays", action="store_true", help="Also reproduce the main wearable and station results.")
    parser.add_argument("--persistence", action="store_true", help="Re-estimate all seven Markov settings at both budgets over eight independent fits.")
    parser.add_argument("--output-dir", type=Path, default=Path("reproduced"), help="Directory for new output files.")
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)

    def run(module, *arguments):
        print(module, flush=True)
        subprocess.run([sys.executable, "-B", "-m", "verification."+module, *map(str,arguments)],
                       cwd=ROOT, check=True)

    for name in ("eswa_first_order_record", "eswa_weighted_converse", "eswa_exogenous_projection"):
        print(name, flush=True)
        with (output/(name+".json")).open("w", encoding="utf-8") as f:
            subprocess.run([sys.executable, "-B", ROOT/"verification"/(name+".py")],
                           cwd=ROOT, stdout=f, check=True)
    for name in ("eswa_envelope_example", "eswa_quota_slack", "eswa_joint_matching"):
        run(name, "--output", output/(name+".json"))
    run("plot_eswa_matched_costs", "--data", output/"eswa_joint_matching.json",
        "--output", output/"matched-costs.pdf")

    if args.replays:
        frontier = output/"eswa_hapt_frontier.json"
        run("eswa_hapt_frontier", "--output", frontier)
        run("eswa_hapt_frontier_plot", "--data", frontier, "--output", output/"hapt-frontier.pdf")
        run("plot_eswa_hapt_calibration", "--data", frontier, "--output", output/"hapt-calibration-curves.pdf")
        run("eswa_hapt_replay", "--output", output/"hapt-replay.json")
        run("eswa_hapt_ladder", "--source", output/"hapt-replay.json", "--output", output/"hapt-ladder.json")
        run("eswa_pasadena_replay", "--bootstrap", "--output", output/"pasadena-replay.json",
            "--reference", ROOT/"verification/seismic_reference_resampling.json")
        for name in ("eswa_pasadena_pooled", "eswa_pasadena_operating", "eswa_pasadena_posterior"):
            run(name, "--output", output/(name+".json"))
    replay = output/"hapt-replay.json" if args.replays else ROOT/"verification/eswa_hapt_replay.json"
    run("eswa_wearable_tradeoff", "--data", replay, "--output", output/"eswa_wearable_tradeoff.json",
        "--figure", output/"wearable-cost-curve.pdf")
    sensitivity = ROOT/"verification/eswa_persistence.json"
    if args.persistence:
        sensitivity = output/"eswa_persistence.json"
        run("eswa_persistence", "--workers", "2", "--output", sensitivity)
    run("eswa_persistence_plot", "--data", sensitivity, "--output", output/"persistence-results.pdf")
    print("Results written to", output, flush=True)


if __name__ == "__main__":
    main()
