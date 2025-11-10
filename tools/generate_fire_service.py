import json

# Fire Service questions — 50 structured MCQs for Nigerian Fire Service exam
fire_service_questions = [
    {
        "question": "When was the Nigerian Fire Service officially established?",
        "options": ["1901", "1904", "1920", "1950"],
        "correct": "1904"
    },
    {
        "question": "The Nigeria Fire Service operates under which ministry?",
        "options": ["Ministry of Defence", "Ministry of Interior", "Ministry of Labour", "Ministry of Justice"],
        "correct": "Ministry of Interior"
    },
    {
        "question": "What is the primary mandate of the Nigerian Fire Service?",
        "options": ["Traffic control", "Fire prevention, rescue, and fire fighting", "Border patrol", "Immigration"],
        "correct": "Fire prevention, rescue, and fire fighting"
    },
    {
        "question": "Which of the following is NOT a core function of the Fire Service?",
        "options": ["Fire prevention", "Rescue operations", "Diplomacy", "Fire investigation"],
        "correct": "Diplomacy"
    },
    {
        "question": "The Nigerian Fire Service motto is:",
        "options": ["Safety First", "Courage and Service", "Protection and Prevention", "Your Safety is Our Priority"],
        "correct": "Your Safety is Our Priority"
    },
    {
        "question": "In fire classification, what does Class A fire involve?",
        "options": ["Electrical equipment", "Flammable liquids", "Ordinary combustibles (wood, paper, cloth)", "Metals"],
        "correct": "Ordinary combustibles (wood, paper, cloth)"
    },
    {
        "question": "Which extinguishing agent is used for Class B fires?",
        "options": ["Water", "Foam or CO2", "Dry powder", "Nitrogen"],
        "correct": "Foam or CO2"
    },
    {
        "question": "Class C fires involve:",
        "options": ["Flammable gases", "Electrical equipment", "Metals", "Ordinary materials"],
        "correct": "Electrical equipment"
    },
    {
        "question": "What is the proper procedure for evacuating a building during a fire emergency?",
        "options": ["Use elevators", "Use stairs and move to designated assembly points", "Hide in rooms", "Wait for rescue"],
        "correct": "Use stairs and move to designated assembly points"
    },
    {
        "question": "The minimum response time for fire service to arrive at an emergency is usually:",
        "options": ["30 minutes", "15-20 minutes", "5-10 minutes", "1 hour"],
        "correct": "5-10 minutes"
    },
    {
        "question": "Which organisation coordinates emergency responses in Nigeria?",
        "options": ["NSCDC", "FRSC", "NEMA", "NIS"],
        "correct": "NEMA"
    },
    {
        "question": "The Fire Service rank immediately below Senior Fire Officer is:",
        "options": ["Fire Officer", "Principal Fire Officer", "Deputy Chief Fire Officer", "Chief Fire Officer"],
        "correct": "Principal Fire Officer"
    },
    {
        "question": "What is the highest rank in the Nigerian Fire Service?",
        "options": ["Chief Fire Officer", "Director", "Controller General", "Fire Commissioner"],
        "correct": "Chief Fire Officer"
    },
    {
        "question": "Who is the current Chief Fire Officer of the Nigerian Fire Service (2025)?",
        "options": ["Jaji Muhammad", "Ibrahim Liman", "Adekunle Ajibade", "Temitope Johnson"],
        "correct": "Jaji Muhammad"
    },
    {
        "question": "Fire Service personnel wear which colour uniform?",
        "options": ["Khaki", "Red and yellow", "Blue", "Black"],
        "correct": "Red and yellow"
    },
    {
        "question": "The Nigerian Fire Service is abbreviated as:",
        "options": ["NFS", "FNS", "NFD", "FSN"],
        "correct": "NFS"
    },
    {
        "question": "Which document is required for fire safety compliance in buildings?",
        "options": ["Building permit", "Fire Certificate", "Tax clearance", "Insurance policy"],
        "correct": "Fire Certificate"
    },
    {
        "question": "What is the correct action if your clothes catch fire?",
        "options": ["Run around", "Stop, drop, and roll", "Pour water immediately", "Remove clothing quickly"],
        "correct": "Stop, drop, and roll"
    },
    {
        "question": "The Fire Service training academy is located in:",
        "options": ["Lagos", "Abuja", "Ibadan", "Kano"],
        "correct": "Abuja"
    },
    {
        "question": "Which is the safest place to go during a fire in a multi-story building?",
        "options": ["Roof", "Ground floor", "Basement", "Middle floor"],
        "correct": "Ground floor"
    },
    {
        "question": "The standard fire extinguisher pressure gauge should be in the:",
        "options": ["Red zone", "Yellow zone", "Green zone", "Blue zone"],
        "correct": "Green zone"
    },
    {
        "question": "How often should fire extinguishers be serviced?",
        "options": ["Every 2 years", "Every year", "Every 6 months", "Every 3 years"],
        "correct": "Every year"
    },
    {
        "question": "What does 'PASS' stand for in fire extinguisher use?",
        "options": ["Position, Activate, Spray, Stop", "Pull, Aim, Squeeze, Sweep", "Prepare, Activate, Start, Stop", "Place, Attack, Subdue, Suppress"],
        "correct": "Pull, Aim, Squeeze, Sweep"
    },
    {
        "question": "The emergency fire service number in Nigeria is:",
        "options": ["199", "112", "911", "100"],
        "correct": "199"
    },
    {
        "question": "Which type of fire hydrant is used in most Nigerian cities?",
        "options": ["Pillar hydrant", "Underground hydrant", "Wall hydrant", "Mobile hydrant"],
        "correct": "Pillar hydrant"
    },
    {
        "question": "The Fire Service Act that governs Nigeria's fire service is:",
        "options": ["Fire Prevention Act 1963", "Fire Service Act 1999", "National Fire Service Decree", "Fire Control Regulation 2019"],
        "correct": "Fire Prevention Act 1963"
    },
    {
        "question": "What is the primary responsibility of the Fire Prevention Officer?",
        "options": ["Fighting fires", "Inspecting buildings for fire safety compliance", "Operating fire trucks", "Training firefighters"],
        "correct": "Inspecting buildings for fire safety compliance"
    },
    {
        "question": "The standard temperature at which most fires ignite is called:",
        "options": ["Flash point", "Ignition temperature", "Combustion point", "Critical point"],
        "correct": "Ignition temperature"
    },
    {
        "question": "Which region of Nigeria has the Fire Service Training Centre?",
        "options": ["North Central", "South West", "South South", "South East"],
        "correct": "North Central"
    },
    {
        "question": "The fire tetrahedron consists of:",
        "options": ["Heat, fuel, oxygen", "Heat, fuel, oxygen, chain reaction", "Heat and fuel only", "Oxygen and fuel only"],
        "correct": "Heat, fuel, oxygen, chain reaction"
    },
    {
        "question": "What is the primary cause of fire in residential buildings in Nigeria?",
        "options": ["Electrical faults", "Gas leaks", "Arson", "Cooking accidents"],
        "correct": "Electrical faults"
    },
    {
        "question": "The Fire Service uses which communication system for emergency dispatch?",
        "options": ["Radio VHF/UHF", "Telephone only", "Mobile phones", "Internet"],
        "correct": "Radio VHF/UHF"
    },
    {
        "question": "Which organization works closely with the Fire Service on occupational safety?",
        "options": ["FIRS", "NBTE", "OSHA equivalent", "NSCDC"],
        "correct": "OSHA equivalent"
    },
    {
        "question": "The term 'backdraft' refers to:",
        "options": ["Sudden oxygen entry causing rapid fire spread", "Cooling of fire", "Smoke dispersal", "Delayed ignition"],
        "correct": "Sudden oxygen entry causing rapid fire spread"
    },
    {
        "question": "What is the maximum height of buildings without internal fire safety equipment in Nigeria?",
        "options": ["3 storeys", "5 storeys", "10 storeys", "15 storeys"],
        "correct": "3 storeys"
    },
    {
        "question": "The Fire Service conducts fire drills and awareness campaigns to promote:",
        "options": ["Tourism", "Fire prevention and public safety awareness", "Business growth", "Government revenue"],
        "correct": "Fire prevention and public safety awareness"
    },
    {
        "question": "Which equipment is essential on every fire truck?",
        "options": ["Fire pump", "Ladder", "Water tank", "All of the above"],
        "correct": "All of the above"
    },
    {
        "question": "The term 'flashover' in a fire means:",
        "options": ["Fire spreading quickly to other materials", "Sudden ignition of all combustible materials in a space", "Quick extinguishing of fire", "Smoke moving upward"],
        "correct": "Sudden ignition of all combustible materials in a space"
    },
    {
        "question": "What is the proper distance to maintain from an electrical fire when extinguishing?",
        "options": ["1 meter", "2 meters", "5 meters", "10 meters"],
        "correct": "2 meters"
    },
    {
        "question": "The Fire Service cooperates with which federal agency on disaster management?",
        "options": ["NDMA", "NEMA", "FPS", "NSO"],
        "correct": "NEMA"
    },
    {
        "question": "Which certification is required for Fire Safety Officers in Nigeria?",
        "options": ["ISO 9001", "ISO 45001 (or equivalent)", "ISO 27001", "ISO 14001"],
        "correct": "ISO 45001 (or equivalent)"
    },
    {
        "question": "The smoke from a fire can be harmful because it contains:",
        "options": ["Only heat", "Carbon monoxide and toxic gases", "Only carbon dioxide", "Steam only"],
        "correct": "Carbon monoxide and toxic gases"
    },
    {
        "question": "Fire Service vehicles are fitted with:",
        "options": ["Sirens and beacons", "Two-way radios", "Emergency lighting", "All of the above"],
        "correct": "All of the above"
    },
    {
        "question": "The proper way to store flammable liquids is:",
        "options": ["In open containers", "In properly sealed containers in cool, ventilated areas", "Mixed with water", "On high shelves"],
        "correct": "In properly sealed containers in cool, ventilated areas"
    },
    {
        "question": "What is the role of a Fire Warden in an organization?",
        "options": ["Fighting large fires", "Assisting in fire prevention and evacuation drills", "Managing budgets", "Administrative duties"],
        "correct": "Assisting in fire prevention and evacuation drills"
    },
    {
        "question": "The international standard for fire safety management is:",
        "options": ["ISO 9001", "ISO 31000", "ISO 45001", "NFPA standards"],
        "correct": "NFPA standards"
    },
    {
        "question": "Which is NOT a common cause of workplace fires?",
        "options": ["Unsafe electrical installations", "Improper use of open flames", "Poor housekeeping", "Regular maintenance"],
        "correct": "Regular maintenance"
    },
    {
        "question": "The Fire Service contributes to national development by:",
        "options": ["Providing employment", "Protecting lives and properties", "Reducing economic losses from fire incidents", "All of the above"],
        "correct": "All of the above"
    },
    {
        "question": "What is the recommended action if caught in thick smoke during a fire?",
        "options": ["Stand upright", "Crawl close to the floor where air is cleaner", "Run quickly", "Stay still"],
        "correct": "Crawl close to the floor where air is cleaner"
    }
]

# Write to JSON for reference
output_json = {
    "fireService": fire_service_questions
}

from pathlib import Path
out_file = Path(r"D:/WebSites/Security/fire_service_questions.json")
out_file.write_text(json.dumps(output_json, indent=2), encoding='utf-8')

print(f"Generated {len(fire_service_questions)} Fire Service questions and saved to fire_service_questions.json")
