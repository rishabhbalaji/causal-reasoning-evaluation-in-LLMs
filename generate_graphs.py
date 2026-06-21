import os
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# Set academic style
sns.set_theme(style="white", rc={
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.facecolor": "#ffffff",
    "figure.facecolor": "#ffffff"
})

output_dir = "Images for Documentation"
os.makedirs(output_dir, exist_ok=True)

# Data Definition
models = ["LLaMA 3.2 3B", "Phi-4 14B", "Qwen 2.5 14B"]
prompts = ["Baseline", "Min. Assumption", "Counterfactual", "Temporal Reversal"]

data = {
    "copa": {
        "LLaMA 3.2 3B": [90.0, 91.0, 86.0, 81.0],
        "Phi-4 14B": [0.0, 90.0, 0.0, 36.0],
        "Qwen 2.5 14B": [96.0, 96.0, 98.0, 97.0]
    },
    "causalbench": {
        "LLaMA 3.2 3B": [52.0, 44.0, 50.0, 50.0],
        "Phi-4 14B": [85.0, 46.0, 70.0, 80.0],
        "Qwen 2.5 14B": [76.0, 59.0, 70.0, 74.0]
    },
    "counterbench": {
        "LLaMA 3.2 3B": [66.0, 48.0, 58.0, 61.0],
        "Phi-4 14B": [57.0, 3.0, 63.0, 56.0],
        "Qwen 2.5 14B": [73.0, 69.0, 75.0, 46.0]
    },
    "aviationqa": {
        "LLaMA 3.2 3B": [14.29, 0.0, 13.0, 2.0],
        "Phi-4 14B": [0.99, 0.0, 2.0, 0.0],
        "Qwen 2.5 14B": [18.33, 0.0, 0.0, 0.0]
    },
    "aviationcausalv3": {
        "LLaMA 3.2 3B": [51.0, 47.0, 47.0, 50.0],
        "Phi-4 14B": [1.0, np.nan, np.nan, np.nan],
        "Qwen 2.5 14B": [45.0, 60.0, 40.0, 62.0]
    }
}

titles = {
    "copa": "EM Accuracy (%) by model and prompt variant — COPA",
    "causalbench": "EM Accuracy (%) by model and prompt variant — CausalBench",
    "counterbench": "EM Accuracy (%) by model and prompt variant — CounterBench",
    "aviationqa": "EM Accuracy (%) by model and prompt variant — Aviation QA (Original Free-Form)",
    "aviationcausalv3": "EM Accuracy (%) by model and prompt variant — Aviation Causal v3"
}

# Consistent colors per model
palette = {
    "LLaMA 3.2 3B": "#1f77b4",
    "Phi-4 14B": "#ff7f0e",
    "Qwen 2.5 14B": "#2ca02c"
}

def plot_bar_chart(dataset_key):
    dataset_data = data[dataset_key]
    
    # Restructure for DataFrame
    records = []
    for model in models:
        for i, prompt in enumerate(prompts):
            val = dataset_data[model][i]
            records.append({
                "Model": model,
                "Prompt Variant": prompt,
                "EM Accuracy (%)": val
            })
            
    df = pd.DataFrame(records)
    
    plt.figure(figsize=(10, 6))
    ax = sns.barplot(
        data=df,
        x="Prompt Variant",
        y="EM Accuracy (%)",
        hue="Model",
        palette=palette
    )
    
    plt.title(titles[dataset_key], fontsize=14, pad=15)
    plt.ylabel("EM Accuracy (%)")
    plt.xlabel("Prompt Variant")
    plt.ylim(0, 100) # Since EM accuracy is percentage, 0-100 makes sense
    plt.legend(title="Model", bbox_to_anchor=(1.01, 1), loc='upper left')
    plt.tight_layout()
    
    out_path = os.path.join(output_dir, f"results_{dataset_key}_bar.png")
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Generated {out_path}")

for ds in data.keys():
    plot_bar_chart(ds)

# Cross-dataset line chart
records_line = []
for ds in data.keys():
    for model in models:
        vals = data[ds][model]
        valid_vals = [v for v in vals if not np.isnan(v)]
        avg = np.mean(valid_vals) if len(valid_vals) > 0 else np.nan
        records_line.append({
            "Dataset": ds,
            "Model": model,
            "Average EM Accuracy (%)": avg
        })

df_line = pd.DataFrame(records_line)

# Pretty names for x axis
dataset_names = {
    "copa": "COPA",
    "causalbench": "CausalBench",
    "counterbench": "CounterBench",
    "aviationqa": "Aviation QA",
    "aviationcausalv3": "Aviation Causal v3"
}
df_line["Dataset Name"] = df_line["Dataset"].map(dataset_names)

plt.figure(figsize=(10, 6))
sns.lineplot(
    data=df_line,
    x="Dataset Name",
    y="Average EM Accuracy (%)",
    hue="Model",
    marker="o",
    palette=palette,
    linewidth=2,
    markersize=8
)

plt.title("Average EM Accuracy (%) per model across all dataset slices", fontsize=14, pad=15)
plt.ylabel("Mean EM Accuracy (%)")
plt.xlabel("Dataset")
plt.ylim(0, 100)
plt.legend(title="Model", bbox_to_anchor=(1.01, 1), loc='upper left')
plt.tight_layout()

out_path = os.path.join(output_dir, "results_cross_dataset_line.png")
plt.savefig(out_path, dpi=300, bbox_inches="tight")
plt.close()
print(f"Generated {out_path}")
