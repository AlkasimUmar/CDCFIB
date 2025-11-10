import json
from pathlib import Path

# Read the JSON we just generated
json_file = Path(r"D:/WebSites/Security/fire_service_questions.json")
data = json.loads(json_file.read_text(encoding='utf-8'))
fire_service = data["fireService"]

# Add one more question to reach exactly 50
fire_service.append({
    "question": "Which legislation mandates fire safety in public buildings in Nigeria?",
    "options": ["Building Code", "Fire Prevention Act 1963", "National Building Code 2016", "Public Safety Act"],
    "correct": "National Building Code 2016"
})

print(f"Total Fire Service questions: {len(fire_service)}")

# Now read existing data.js and add fireService array
data_js_path = Path(r"D:/WebSites/Security/data.js")
data_js_content = data_js_path.read_text(encoding='utf-8')

# Build JS lines for fire service
js_lines = ['  fireService: [']
for q in fire_service:
    q_text = q['question'].replace('"', '\\"')
    opts = ', '.join([f'"{o.replace("\"", "\\\"")}"' for o in q['options']])
    corr = q['correct'].replace('"', '\\"')
    js_lines.append(f'    {{ question: "{q_text}", options: [{opts}], correct: "{corr}" }},')
js_lines.append('  ]')

fire_service_js = '\n'.join(js_lines)

# Replace the closing bracket/export with fireService section + closing bracket
# Find the line with the closing }; and add fireService before it
old_ending = '''  ]
};
if (typeof window !== "undefined") window.questions = questions;
if (typeof module !== "undefined" && module.exports) module.exports = { questions };'''

new_ending = f'''  ],
{fire_service_js}
}};
if (typeof window !== "undefined") window.questions = questions;
if (typeof module !== "undefined" && module.exports) module.exports = {{ questions }};'''

data_js_updated = data_js_content.replace(old_ending, new_ending)

# Write back
data_js_path.write_text(data_js_updated, encoding='utf-8')

print(f"Added {len(fire_service)} Fire Service questions to data.js")
