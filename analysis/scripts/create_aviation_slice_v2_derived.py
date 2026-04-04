import json
from pathlib import Path

def main():
    # 1. Setup paths relative to project root
    script_path = Path(__file__).resolve()
    project_root = script_path.parents[2]
    
    raw_dataset_path = project_root / "datasets" / "raw" / "aviation_qa_v1.1.json"
    ids_list_path = project_root / "datasets" / "slices" / "aviation_slice_v2_ids.json"
    output_dir = project_root / "datasets" / "derived" / "aviation_slice_v2"
    
    # 2. Build index from raw dataset
    if not raw_dataset_path.is_file():
        print(f"ERROR: Raw dataset not found at {raw_dataset_path}")
        return

    with open(raw_dataset_path, "r", encoding="utf-8") as f:
        raw_data = json.load(f)
        
    index = {}
    for entry in raw_data.get("data", []):
        # event_category comes from the event_category field (or title as fallback)
        event_category = entry.get("event_category", entry.get("title", "unknown"))
        for paragraph in entry.get("paragraphs", []):
            context = paragraph.get("context", "")
            for qa in paragraph.get("qas", []):
                qa_id = qa.get("id")
                if not qa_id:
                    continue
                index[qa_id] = {
                    "id": qa_id,
                    "context": context,
                    "question": qa.get("question", ""),
                    "answers": qa.get("answers", []),
                    "event_category": event_category
                }
                
    # 3. Load v2 IDs list
    if not ids_list_path.is_file():
        print(f"ERROR: IDs list not found at {ids_list_path}")
        return

    with open(ids_list_path, "r", encoding="utf-8") as f:
        slice_ids = json.load(f)
        
    # 4. Process each ID
    output_dir.mkdir(parents=True, exist_ok=True)
    
    written_count = 0
    skipped_count = 0
    
    for qa_id in slice_ids:
        if qa_id in index:
            item = index[qa_id]
            output_file = output_dir / f"{qa_id}.json"
            
            with open(output_file, "w", encoding="utf-8") as out:
                json.dump(item, out, indent=2)
            written_count += 1
        else:
            print(f"WARNING: ID '{qa_id}' not found in raw dataset index.")
            skipped_count += 1
            
    # 6. Print summary
    print("--------------------------------------------------")
    print(f"Extraction complete.")
    print(f"Written: {written_count}")
    print(f"Skipped: {skipped_count}")
    print(f"Output:  {output_dir}")
    print("--------------------------------------------------")

if __name__ == "__main__":
    main()
