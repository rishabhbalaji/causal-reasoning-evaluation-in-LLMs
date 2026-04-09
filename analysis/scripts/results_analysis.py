import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

def main():
    # 1. Read data
    with open('analysis/results/summary.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        raw_rows = list(reader)

    # 2. Filter canonical rows
    canonical_rows = []
    for row in raw_rows:
        ds = row['dataset']
        mod = row['model']
        ver = row['version']
        n_items = int(row['n_items'])
        nulls = int(row['null_predictions'])
        
        if ds == 'aviation':
            if mod == 'llama32_3b_q4km' and ver == 'v2':
                canonical_rows.append(row)
            elif mod == 'phi4_q4ks' and ver == 'v1':
                canonical_rows.append(row)
            elif mod == 'qwen25_14b_q4km' and ver == 'v1':
                canonical_rows.append(row)
        else:
            if n_items == 100 and nulls == 0:
                canonical_rows.append(row)

    DATASET_LABELS = {
        "aviation": "Level 1: Causal QA (Extractive)",
        "copa": "Level 2: Causal Reasoning (Choice)",
        "causalbench": "Level 3a: Causal Discovery (Binary)",
        "counterbench": "Level 3b: Counterfactual Reasoning (Binary)",
    }
    DATASET_ORDER = ["aviation", "copa", "causalbench", "counterbench"]

    MODEL_LABELS = {
        "llama32_3b_q4km": "Llama 3.2 3B",
        "phi4_q4ks": "Phi-4 14B",
        "qwen25_14b_q4km": "Qwen 2.5 14B",
    }
    MODEL_ORDER = ["llama32_3b_q4km", "phi4_q4ks", "qwen25_14b_q4km"]

    # Pre-process data into dicts
    data = {ds: {} for ds in DATASET_ORDER}
    for row in canonical_rows:
        ds = row['dataset']
        mod = row['model']
        if ds in data and mod in MODEL_LABELS:
            data[ds][mod] = row

    out_dir = Path('analysis/figures')
    out_dir.mkdir(parents=True, exist_ok=True)
    
    try:
        plt.style.use('seaborn-v0_8-whitegrid')
    except:
        pass # fallback to default if style not available

    # OUTPUT A: table_em_accuracy.csv
    out_a = out_dir / "table_em_accuracy.csv"
    with open(out_a, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        headers = ["Dataset"] + [MODEL_LABELS[m] for m in MODEL_ORDER] + ["Random Baseline"]
        writer.writerow(headers)
        for ds in DATASET_ORDER:
            row_out = [DATASET_LABELS[ds]]
            for mod in MODEL_ORDER:
                val = data[ds].get(mod)
                if val:
                    em_acc = float(val['em_accuracy']) * 100
                    row_out.append(f"{em_acc:.1f}%")
                else:
                    row_out.append("N/A")
            if ds == "aviation":
                row_out.append("N/A")
            else:
                row_out.append("50.0%")
            writer.writerow(row_out)
        writer.writerow(["* Human Approx. comment in the footnote string only"])

    # OUTPUT B: table_f1_aviation.csv
    out_b = out_dir / "table_f1_aviation.csv"
    with open(out_b, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Model", "n_items", "em_correct", "em_accuracy", "mean_f1"])
        for mod in MODEL_ORDER:
            val = data["aviation"].get(mod)
            if val:
                writer.writerow([
                    MODEL_LABELS[mod],
                    val['n_items'],
                    val['em_correct'],
                    f"{float(val['em_accuracy']):.4f}",
                    val['mean_f1']
                ])
        writer.writerow(["* phi4 n_items=100 but 1 null prediction excluded from F1 mean"])

    # OUTPUT C: fig_em_by_dataset.png
    fig_c = out_dir / "fig_em_by_dataset.png"
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    
    x = np.arange(len(DATASET_ORDER))
    width = 0.25
    
    for i, mod in enumerate(MODEL_ORDER):
        em_vals = []
        for ds in DATASET_ORDER:
            val = data[ds].get(mod)
            em_vals.append(float(val['em_accuracy']) * 100 if val else 0.0)
        offset = (i - 1) * width
        ax.bar(x + offset, em_vals, width, label=MODEL_LABELS[mod])
        
    ax.axhline(y=50, color='gray', linestyle='--', label='Random baseline (50%)')
    
    ax.set_ylabel('EM Accuracy (%)')
    ax.set_title('Exact Match Accuracy by Dataset and Model')
    ax.set_xticks(x)
    ax.set_xticklabels([DATASET_LABELS[ds] for ds in DATASET_ORDER], rotation=15, ha='right')
    ax.set_ylim(0, 100)
    
    ax.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
    
    plt.figtext(0.5, 0.01, "* F1 is primary metric for aviation", ha="center", fontsize=10)
    
    plt.tight_layout()
    plt.savefig(fig_c, bbox_inches='tight')
    plt.close()

    # OUTPUT D: fig_f1_aviation.png
    fig_d = out_dir / "fig_f1_aviation.png"
    fig, ax = plt.subplots(figsize=(7, 5), dpi=300)
    f1_vals = []
    labels = []
    for mod in MODEL_ORDER:
        val = data["aviation"].get(mod)
        if val and val['mean_f1']:
            f1_vals.append(float(val['mean_f1']))
        else:
            f1_vals.append(0.0)
        labels.append(MODEL_LABELS[mod])
        
    bars = ax.bar(labels, f1_vals, color='#5DADE2')
    ax.set_ylabel('Mean Token F1')
    ax.set_title('Aviation — Mean Token F1 by Model')
    ax.set_ylim(0, 1.0)
    
    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2.0, yval + 0.02, f'{yval:.4f}', ha='center', va='bottom')
        
    plt.tight_layout()
    plt.savefig(fig_d, bbox_inches='tight')
    plt.close()

    # OUTPUT E: fig_em_heatmap.png
    fig_e = out_dir / "fig_em_heatmap.png"
    fig, ax = plt.subplots(figsize=(8, 5), dpi=300)
    
    heatmap_data = np.zeros((len(MODEL_ORDER), len(DATASET_ORDER)))
    for i, mod in enumerate(MODEL_ORDER):
        for j, ds in enumerate(DATASET_ORDER):
            val = data[ds].get(mod)
            heatmap_data[i, j] = float(val['em_accuracy']) if val else 0.0
            
    cax = ax.imshow(heatmap_data, cmap='Blues', vmin=0, vmax=1.0)
    
    ax.set_xticks(np.arange(len(DATASET_ORDER)))
    ax.set_yticks(np.arange(len(MODEL_ORDER)))
    ax.set_xticklabels([DATASET_LABELS[ds] for ds in DATASET_ORDER], rotation=25, ha='right')
    ax.set_yticklabels([MODEL_LABELS[mod] for mod in MODEL_ORDER])
    
    for i in range(len(MODEL_ORDER)):
        for j in range(len(DATASET_ORDER)):
            val = heatmap_data[i, j]
            color = "white" if val > 0.5 else "black"
            ax.text(j, i, f"{val*100:.1f}%", ha="center", va="center", color=color)
            
    ax.set_title('EM Accuracy Heatmap')
    plt.tight_layout()
    plt.savefig(fig_e, bbox_inches='tight')
    plt.close()

    print("All outputs generated in analysis/figures/")

if __name__ == "__main__":
    main()
