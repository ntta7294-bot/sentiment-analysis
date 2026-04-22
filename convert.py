import json

# Đọc file JSON từ Downloads
with open(r"C:\Users\Admin\Downloads\project-5-at-2026-04-22-11-28-f240d1c8.json", "r", encoding="utf-8") as f:
    data = json.load(f)

new_data = []

for item in data:
    text = item.get("data", {}).get("text", "")

    label = None
    if item.get("annotations"):
        results = item["annotations"][0].get("result", [])
        if results:
            label = results[0].get("value", {}).get("choices", [None])[0]

    if text and label:
        new_data.append({
            "text": text,
            "label": label
        })

# Lưu file mới (sẽ nằm trong project PyCharm)
with open("clean_data.json", "w", encoding="utf-8") as f:
    json.dump(new_data, f, indent=2, ensure_ascii=False)

print("Done!")