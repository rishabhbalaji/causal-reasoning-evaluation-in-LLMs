import pandas as pd
import json
import os
import logging

# Configure logging for clean terminal output
logging.basicConfig(level=logging.INFO, format='%(message)s')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR)) # Goes up to causal-assurance/

DATA_DIR = os.path.join(PROJECT_ROOT, "datasets", "processed")
MANIFEST_PATH = os.path.join(DATA_DIR, "manifest.json")

os.makedirs(DATA_DIR, exist_ok=True)

DATASETS = [
    "CausalBench_Baseline_Messy.csv",
    "CausalBench_Cleaned_Natural.csv",
    "CausalBench_Cleaned_Balanced.csv",
    "CausalBench_Perfect_Study.csv",
]

def check_template_leakage(df: pd.DataFrame) -> int:
    """Calculates how many templates strongly predict a single answer (>90%)."""
    # Extract first 8 words as the template
    templates = df["Question"].apply(lambda x: " ".join(str(x).lower().split()[:8]))
    
    # Calculate dominance
    leakage = df.groupby(templates)["Ground Truth"].value_counts(normalize=True)
    dominant = leakage[leakage > 0.9]
    
    return dominant.index.get_level_values(0).nunique()

def convert_to_qa_format(df: pd.DataFrame, source_filename: str):
    """Converts the CSV dataframe into the JSON orchestrator format."""
    json_filename = source_filename.replace(".csv", ".json")
    json_path = os.path.join(DATA_DIR, json_filename)
    
    qa_list = []
    for _, row in df.iterrows():
        qa_dict = {
            "context": row["Scenario"],
            "question": row["Question"],
            "answers": [
                {
                    "text": row["Ground Truth"],
                    "answer_start": 0 # Defaulting to 0 as required by your pipeline
                }
            ]
        }
        qa_list.append(qa_dict)
        
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(qa_list, f, indent=2)
        
    logging.info(f"    [+] Converted to QA JSON: {json_filename}")

def run_audit_pipeline():
    logging.info("🚀 STARTING CAUSALBENCH DATASET AUDIT\n" + "="*50)
    
    manifest = {}
    
    for filename in DATASETS:
        filepath = os.path.join(DATA_DIR, filename)
        
        if not os.path.exists(filepath):
            logging.warning(f"⚠️ SKIPPED: {filename} (File not found)")
            continue
            
        logging.info(f"\n📊 AUDITING: {filename}")
        logging.info("-" * 50)
        
        df = pd.read_csv(filepath)
        dataset_key = filename.replace(".csv", "").lower()
        
        # A. Size & Duplicates
        total_rows = len(df)
        duplicates = df.duplicated(subset=["Scenario", "Question"]).sum()
        logging.info(f"  Total Rows : {total_rows}")
        logging.info(f"  Duplicates : {duplicates}")
        
        # B. Ground Truth Distribution
        gt_dist = df["Ground Truth"].value_counts().to_dict()
        logging.info(f"  GT Split   : {gt_dist}")
        
        # C. Bucket Distribution (if exists)
        bucket_dist = {}
        if "bucket" in df.columns:
            bucket_dist = df["bucket"].value_counts().to_dict()
            logging.info(f"  Buckets    : {bucket_dist}")
        else:
            logging.info("  Buckets    : None (Unstratified)")
            
        # D. Template Leakage Check
        leaky_count = check_template_leakage(df)
        logging.info(f"  Leakage    : {leaky_count} dominant templates detected")
        
        # E. Human Sanity Check (5 Random Samples)
        logging.info("\n  🔍 5 Random Samples:")
        samples = df.sample(min(5, total_rows), random_state=42)[["Question", "Ground Truth"]]
        for _, row in samples.iterrows():
            logging.info(f"      Q: {row['Question']}")
            logging.info(f"      A: {row['Ground Truth']}\n")
            
        # F. Update Manifest Payload
        manifest[dataset_key] = {
            "path": filepath,
            "rows": total_rows,
            "gt_distribution": gt_dist,
            "bucket_distribution": bucket_dist,
            "leaky_templates_count": leaky_count,
            "duplicates_count": int(duplicates),
            "format": "QA_JSON_Ready"
        }
        
        # G. Convert to Experiment JSON format
        convert_to_qa_format(df, filename)

    # Finalize Manifest
    logging.info("\n" + "="*50)
    with open(MANIFEST_PATH, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=4)
    logging.info(f"✅ MANIFEST FROZEN: {MANIFEST_PATH}")
    logging.info("🚀 PIPELINE COMPLETE. DATA IS READY FOR INFERENCE.")

if __name__ == "__main__":
    run_audit_pipeline()