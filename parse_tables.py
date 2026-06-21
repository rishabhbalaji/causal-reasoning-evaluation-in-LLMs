import csv

data = {}
# Mapping the variants correctly
# aviation:
# Llama-3.2-3B-Instruct-Q4_K_M
# Qwen2.5-14B-Instruct-Q4_K_M
# phi-4-Q4_K_S

# For aviation QA (original), use baseline, minimal_assumption, counterfactual_swap, temporal_reversal
# For aviation Causal v3, use binary_baseline, binary_minimal_assumption, binary_counterfactual_swap, binary_temporal_reversal

with open('thesis_code_snippets.md', 'r') as f:
    lines = f.readlines()

in_csv = False
for line in lines:
    if line.startswith('dataset,model,prompt_variant,em_accuracy'):
        in_csv = True
        continue
    if in_csv and line.startswith('```'):
        in_csv = False
        break
    if in_csv:
        parts = line.strip().split(',')
        if len(parts) == 4:
            d, m, p, a = parts
            data[(d, m, p)] = a

def get_val(d, m, p):
    return data.get((d, m, p), '--')

# Model string mappings
models = {
    'LLaMA 3.2 3B': 'Llama-3.2-3B-Instruct-Q4_K_M',
    'Phi-4 14B': 'phi-4-Q4_K_S',
    'Qwen 2.5 14B': 'Qwen2.5-14B-Instruct-Q4_K_M'
}

tables = []

def format_row(model_name, dataset, p_base, p_min, p_cf, p_temp):
    m = models[model_name]
    return f"{model_name:<13} & {get_val(dataset, m, p_base):<8} & {get_val(dataset, m, p_min):<17} & {get_val(dataset, m, p_cf):<14} & {get_val(dataset, m, p_temp)} \\\\"

# COPA
tables.append("""\\begin{table}[H]
\\centering
\\caption{EM Accuracy (\\%) --- COPA}
\\label{tab:results_copa}
\\begin{tabular}{lllll}
\\hline
\\textbf{Model} & \\textbf{Baseline} & \\textbf{Min.\\ Assumption} & \\textbf{Counterfactual} & \\textbf{Temporal Reversal} \\\\
\\hline""")
for name in models:
    tables.append(format_row(name, 'copa', 'baseline', 'minimal_assumption', 'counterfactual_swap', 'temporal_reversal'))
tables.append("""\\hline
\\end{tabular}
\\end{table}""")

# CausalBench
tables.append("""\\begin{table}[H]
\\centering
\\caption{EM Accuracy (\\%) --- CausalBench}
\\label{tab:results_causalbench}
\\begin{tabular}{lllll}
\\hline
\\textbf{Model} & \\textbf{Baseline} & \\textbf{Min.\\ Assumption} & \\textbf{Counterfactual} & \\textbf{Temporal Reversal} \\\\
\\hline""")
for name in models:
    tables.append(format_row(name, 'causalbench', 'baseline', 'minimal_assumption', 'counterfactual_swap', 'temporal_reversal'))
tables.append("""\\hline
\\end{tabular}
\\end{table}""")

# CounterBench
tables.append("""\\begin{table}[H]
\\centering
\\caption{EM Accuracy (\\%) --- CounterBench}
\\label{tab:results_counterbench}
\\begin{tabular}{lllll}
\\hline
\\textbf{Model} & \\textbf{Baseline} & \\textbf{Min.\\ Assumption} & \\textbf{Counterfactual} & \\textbf{Temporal Reversal} \\\\
\\hline""")
for name in models:
    tables.append(format_row(name, 'counterbench', 'baseline', 'minimal_assumption', 'counterfactual_swap', 'temporal_reversal'))
tables.append("""\\hline
\\end{tabular}
\\end{table}""")

# Aviation QA (Original)
tables.append("""\\begin{table}[H]
\\centering
\\caption{EM Accuracy (\\%) --- Aviation QA (Original Free-Form)}
\\label{tab:results_aviationqa}
\\begin{tabular}{lllll}
\\hline
\\textbf{Model} & \\textbf{Baseline} & \\textbf{Min.\\ Assumption} & \\textbf{Counterfactual} & \\textbf{Temporal Reversal} \\\\
\\hline""")
for name in models:
    tables.append(format_row(name, 'aviation', 'baseline', 'minimal_assumption', 'counterfactual_swap', 'temporal_reversal'))
tables.append("""\\hline
\\end{tabular}
\\end{table}""")

# Aviation Causal v3
tables.append("""\\begin{table}[H]
\\centering
\\caption{EM Accuracy (\\%) --- Aviation Causal v3}
\\label{tab:results_aviationcausalv3}
\\begin{tabular}{lllll}
\\hline
\\textbf{Model} & \\textbf{Baseline} & \\textbf{Min.\\ Assumption} & \\textbf{Counterfactual} & \\textbf{Temporal Reversal} \\\\
\\hline""")
for name in models:
    tables.append(format_row(name, 'aviation', 'binary_baseline', 'binary_minimal_assumption', 'binary_counterfactual_swap', 'binary_temporal_reversal'))
tables.append("""\\hline
\\end{tabular}
\\end{table}""")


with open('thesis_code_snippets.md', 'a') as f:
    f.write('\n\n---\n\n## LaTeX Results Tables\n\n')
    f.write('\\chapter{Results \\& Analysis}\n\\label{ch:results}\n\n')
    f.write('\\section{Overall Results}\n\\label{sec:results}\n\n')
    f.write('Tables~\\ref{tab:results_copa}--\\ref{tab:results_aviationcausalv3} report \n')
    f.write('Exact Match accuracy across all model and prompt variant combinations \n')
    f.write('for each dataset slice.\n')
    f.write('Accuracy is reported as a percentage of correct responses out of 100 \n')
    f.write('questions per condition.\n\n')
    f.write('\n'.join(tables) + '\n')

print("Done generating tables.")
