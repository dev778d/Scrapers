import csv
import re

def refine_interioricons():
    input_file = "interioricons_data.csv"
    output_file = "interioricons_refined.csv"
    
    print(f"Refining {input_file}...")
    
    with open(input_file, 'r', encoding='utf-8') as f_in, \
         open(output_file, 'w', newline='', encoding='utf-8') as f_out:
        
        reader = csv.DictReader(f_in)
        fieldnames = reader.fieldnames
        
        # Insert "Specific Category" after "Product Type"
        if "Specific Category" not in fieldnames:
            idx = fieldnames.index("Product Type") + 1
            new_fieldnames = fieldnames[:idx] + ["Specific Category"] + fieldnames[idx:]
        else:
            new_fieldnames = fieldnames
            
        writer = csv.DictWriter(f_out, fieldnames=new_fieldnames)
        writer.writeheader()
        
        for row in reader:
            tags = row.get("Tags", "")
            specific_cat = ""
            
            # Interior Icons Logic: Look for 'type_...' tags
            # Example: "type_dining-tables, type_round-dining-table"
            candidates = []
            if tags:
                tag_list = [t.strip() for t in tags.split(",")]
                for tag in tag_list:
                    if tag.startswith("type_"):
                        # Remove prefix and replace dashes with spaces
                        clean = tag.replace("type_", "").replace("-", " ").title()
                        candidates.append(clean)
            
            if candidates:
                # Pick the longest one as it's likely more specific 
                # e.g. "Round Dining Table" (18) > "Dining Tables" (13) > "Tables" (6)
                specific_cat = max(candidates, key=len)
            else:
                # Fallback to existing Product Type if no specific tag found
                specific_cat = row.get("Product Type", "")
            
            row["Specific Category"] = specific_cat
            writer.writerow(row)
            
    print(f"Saved {output_file}")

def refine_arhaus():
    input_file = "arhaus_data.csv"
    output_file = "arhaus_refined.csv"
    
    print(f"Refining {input_file}...")
    
    with open(input_file, 'r', encoding='utf-8') as f_in, \
         open(output_file, 'w', newline='', encoding='utf-8') as f_out:
        
        reader = csv.DictReader(f_in)
        fieldnames = reader.fieldnames
        
        # Insert "Specific Category" after "Product Type"
        if "Specific Category" not in fieldnames:
            idx = fieldnames.index("Product Type") + 1
            new_fieldnames = fieldnames[:idx] + ["Specific Category"] + fieldnames[idx:]
        else:
            new_fieldnames = fieldnames
            
        writer = csv.DictWriter(f_out, fieldnames=new_fieldnames)
        writer.writeheader()
        
        for row in reader:
            tags = row.get("Tags", "")
            specific_cat = ""
            
            # Arhaus Logic: Look for 'sub_department:...' or 'sub_type:...'
            if tags:
                tag_list = [t.strip() for t in tags.split(",")]
                sub_dept = None
                sub_type = None
                
                for tag in tag_list:
                    if tag.startswith("sub_department:"):
                        sub_dept = tag.replace("sub_department:", "").strip()
                    elif tag.startswith("sub_type:"):
                        sub_type = tag.replace("sub_type:", "").strip()
                
                # Priority: Sub-Type > Sub-Department > Product Type
                if sub_type:
                    specific_cat = sub_type
                elif sub_dept:
                    specific_cat = sub_dept
                else:
                    specific_cat = row.get("Product Type", "")
            
            row["Specific Category"] = specific_cat
            writer.writerow(row)
            
    print(f"Saved {output_file}")

if __name__ == "__main__":
    try:
        refine_interioricons()
    except FileNotFoundError:
        print("interioricons_data.csv not found, skipping.")
        
    try:
        refine_arhaus()
    except FileNotFoundError:
        print("arhaus_data.csv not found, skipping.")
