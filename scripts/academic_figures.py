"""Render paper-ready vector plots from the same records as the tables."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_figures(output, records, billing, context):
    plt.rcParams.update({"svg.hashsalt": "cloudselect-phase8", "svg.fonttype": "path"})
    footer = f"Model {context[0][:12]} · Catalog {context[1]} · Pricing {context[2]}"

    def save(figure, name, note, revision=footer):
        figure.text(0.04, 0.02, f"{note}\n{revision}", fontsize=8)
        figure.tight_layout(rect=(0.02, 0.13, 0.99, 0.98))
        path = output / name
        figure.savefig(path, metadata={"Date": None, "Description": note})
        lines = path.read_text(encoding="utf-8").splitlines()
        path.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf-8")
        plt.close(figure)

    figure, axes = plt.subplots(1, 3, figsize=(10, 4), sharey=True)
    for axis, key in zip(axes, ("D", "E", "F")):
        record = records[key]
        for index, item in enumerate(record["alternatives"]):
            cost = item["monthly_cost"]
            partial = not cost["complete"]
            amount = cost["partial_subtotal"] if partial else cost["total"]
            axis.bar(index, float(amount), facecolor="#e8eef5" if partial else "#3674ac",
                     edgecolor="#154f77", hatch="//" if partial else "")
        axis.axhline(float(record["inputs"]["max_budget_usd"]), color="#a52b32", linestyle="--")
        axis.set_xticks(range(3), ["AWS", "Azure", "GCP"])
        axis.set_title(f"Scenario {key} · {record['outcome']}")
    axes[0].set_ylabel("USD per modeled month")
    save(figure, "scenario-costs.svg",
         "Provider catalog, assumed workloads. Hatched bars are partial. Dashed lines are stakeholder caps.")

    figure, axis = plt.subplots(figsize=(7, 4.2))
    names = {"Amazon Web Services": "AWS", "Microsoft Azure": "Azure (partial)", "Google Cloud": "GCP"}
    for provider, label in names.items():
        amounts = [float(total if total is not None else partial)
                   for key, _, name, total, partial, *_ in billing if key == "D" and name == provider]
        axis.plot([0, 1], amounts, marker="o", label=label, linestyle="--" if "partial" in label else "-")
    axis.set_xticks([0, 1], ["Full published allowance", "Allowance exhausted"])
    axis.set_ylabel("USD per modeled month")
    axis.set_title("Scenario D · Effect of available egress allowance")
    axis.legend()
    save(figure, "allowance.svg", "Provider catalog. Paid tier occupancy and other charges held fixed.")

    figure, axis = plt.subplots(figsize=(7, 4.2))
    tie = records["synthetic-tie"]
    for row in tie["alternatives"]:
        ratings = {criterion["key"]: criterion["rating"] for criterion in row["criteria"]}
        axis.plot([0, 100], [ratings["security"], ratings["cost"]], label=row["name"])
    axis.axvline(50, linestyle="--", color="#6e6e6e", label="Exact tie at 50%")
    axis.set(xlabel="Cost weight (%)", ylabel="MCDA score (1–5)", title="Synthetic cost/security preference switch")
    axis.legend()
    save(figure, "synthetic-switch.svg", "Synthetic functional data. No provider observation.",
         f"Model {context[0][:12]} · Catalog and pricing synthetic-demo-1")
