import json
import os

def process_data(input_file, output_file):
    # Read the source JSON file
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Open the output file for writing
    with open(output_file, 'w', encoding='utf-8') as f:
        for item in data:
            # Extract the messages list
            if "messages" in item:
                output_obj = {
                    "messages": item["messages"]
                }
                # Write to the output file as a JSON line
                f.write(json.dumps(output_obj, ensure_ascii=False) + '\n')

if __name__ == "__main__":
    # Define file paths
    base_dir = r"d:\Learning\PostgraduationExam\课件\每天上课代码及课堂笔记\day36\day36"
    input_path = os.path.join(base_dir, "SoulChatCorpus-sft-multi-Turn.json")
    output_path = os.path.join(base_dir, "SoulChatCorpus_formatted.jsonl")

    print(f"Processing {input_path}...")
    try:
        process_data(input_path, output_path)
        print(f"Successfully processed data to {output_path}")
    except Exception as e:
        print(f"Error processing data: {e}")
