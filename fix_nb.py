import json

def fix_notebook(file_path):
    print(f"Checking {file_path}...")
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        changed = False
        for cell in data.get('cells', []):
            if cell.get('cell_type') == 'code':
                source = cell.get('source', [])
                if isinstance(source, str):
                    new_source = source.replace('lr=', 'learning_rate=')
                    if new_source != source:
                        changed = True
                    cell['source'] = new_source
                elif isinstance(source, list):
                    new_source = []
                    for line in source:
                        new_line = line.replace('lr=', 'learning_rate=')
                        if new_line != line:
                            changed = True
                        new_source.append(new_line)
                    cell['source'] = new_source
                
        if changed:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=1, ensure_ascii=False)
            print(f"Fixed {file_path}")
        else:
            print(f"No changes required in {file_path}")
    except Exception as e:
        print(f"Error processing {file_path}: {e}")

fix_notebook('tomato-leaf-disease-94-accuracy_1.ipynb')
fix_notebook('tomato-leaf-disease-94-accuracy_2.ipynb')
