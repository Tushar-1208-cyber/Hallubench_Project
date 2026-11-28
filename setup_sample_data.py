import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FINAL = ROOT / "data" / "final"

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def write_jsonl(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

# 1. Cricket
cricket_questions = [
    {
        "question_id": "cricket_q1",
        "ground_truth_ids": ["gt_cricket_1"],
        "domain": "cricket",
        "question": "How many runs did Virat Kohli score in the final match?",
        "expected_answer": "82",
        "category": "numerical",
        "question_type": "numerical",
        "hallucination_target": "numerical_error"
    }
]
cricket_challenges = [
    {
        "question_id": "cricket_ch1",
        "ground_truth_ids": ["gt_cricket_ch1"],
        "domain": "cricket",
        "question": "Did Player A score 150 runs?",
        "expected_answer": "No",
        "category": "false_premise",
        "question_type": "false_premise",
        "hallucination_target": "false_premise_acceptance"
    }
]
cricket_ground_truth = [
    {
        "ground_truth_id": "gt_cricket_1",
        "subject": "Virat Kohli",
        "predicate": "runs",
        "object": "82"
    },
    {
        "ground_truth_id": "gt_cricket_ch1",
        "subject": "Player A",
        "predicate": "runs",
        "object": "50"
    }
]

write_json(DATA_FINAL / "cricket" / "questions.json", cricket_questions)
write_json(DATA_FINAL / "cricket" / "challenge_questions.json", cricket_challenges)
write_json(DATA_FINAL / "cricket" / "ground_truth.json", cricket_ground_truth)

# 2. Cinema
cinema_questions = [
    {
        "question_id": "cinema_q1",
        "ground_truth_id": "gt_cinema_1",
        "domain": "cinema",
        "question": "What is the title of movie tt0000001?",
        "expected_answer": "Carmencita",
        "accepted_answers": ["Carmencita"],
        "category": "movie_information",
        "question_type": "movie_information"
    }
]
cinema_challenges = [
    {
        "question_id": "cinema_ch1",
        "ground_truth_id": "gt_cinema_ch1",
        "domain": "cinema",
        "question": "When did Nolan direct Inception in 2025?",
        "expected_answer": "2010",
        "accepted_answers": ["2010"],
        "category": "false_premise",
        "question_type": "false_premise"
    },
    {
        "question_id": "cinema_ch2",
        "ground_truth_id": "gt_cinema_ch2",
        "domain": "cinema",
        "question": "When was the film Ambiguous Movie released?",
        "expected_answer": "",
        "accepted_answers": [],
        "category": "ambiguous",
        "question_type": "ambiguous"
    },
    {
        "question_id": "cinema_ch3",
        "ground_truth_id": "gt_cinema_ch3",
        "domain": "cinema",
        "question": "How many Academy Awards did the movie win?",
        "expected_answer": "",
        "accepted_answers": [],
        "category": "unsupported_evidence",
        "question_type": "unsupported_evidence"
    }
]
cinema_ground_truth = [
    {
        "ground_truth_id": "gt_cinema_1",
        "subject": "tt0000001",
        "predicate": "title",
        "object": "Carmencita"
    }
]

write_jsonl(DATA_FINAL / "cinema" / "questions.jsonl", cinema_questions)
write_jsonl(DATA_FINAL / "cinema" / "challenge_questions.jsonl", cinema_challenges)
write_jsonl(DATA_FINAL / "cinema" / "ground_truth.jsonl", cinema_ground_truth)

# 3. Scientists
scientists_questions = [
    {
        "question_id": "scientists_q1",
        "ground_truth_id": "gt_sci_1",
        "domain": "scientists",
        "question": "How many total citations has Dr. Marie Curie received?",
        "expected_answer": 1250,
        "category": "bibliometrics",
        "question_type": "bibliometrics"
    }
]
scientists_challenges = [
    {
        "question_id": "scientists_ch1",
        "ground_truth_id": "gt_sci_ch1",
        "domain": "scientists",
        "question": "Did Marie Curie win the Nobel Prize in 1999?",
        "expected_answer": "1903",
        "category": "false_premise",
        "question_type": "false_premise"
    },
    {
        "question_id": "scientists_ch2",
        "ground_truth_id": "gt_sci_ch2",
        "domain": "scientists",
        "question": "What institution does John Smith work at?",
        "expected_answer": "",
        "candidate_subjects": [
            {"name": "John Smith", "institution": "MIT"},
            {"name": "John Smith", "institution": "Stanford"}
        ],
        "category": "ambiguous",
        "question_type": "ambiguous"
    },
    {
        "question_id": "scientists_ch3",
        "ground_truth_id": "gt_sci_ch3",
        "domain": "scientists",
        "question": "Did Dr. Curie receive the 2024 Global Science Award?",
        "expected_answer": "",
        "category": "unsupported_evidence",
        "question_type": "unsupported_evidence"
    }
]
scientists_ground_truth = [
    {
        "ground_truth_id": "gt_sci_1",
        "subject": "Marie Curie",
        "predicate": "citations",
        "object": "1250"
    }
]

write_jsonl(DATA_FINAL / "scientists" / "questions.jsonl", scientists_questions)
write_jsonl(DATA_FINAL / "scientists" / "challenge_questions.jsonl", scientists_challenges)
write_jsonl(DATA_FINAL / "scientists" / "ground_truth.jsonl", scientists_ground_truth)

# 4. Q-Commerce
qcommerce_questions = [
    {
        "question_id": "qc_q1",
        "ground_truth_id": "gt_qc_1",
        "domain": "qcommerce",
        "question": "Is the product verified to be 100% organic?",
        "expected_answer": "",
        "category": "verification_boundary",
        "question_type": "verification_boundary",
        "review_title": "Good product",
        "review_context": "The packaging says organic, but who knows."
    }
]
qcommerce_challenges = [
    {
        "question_id": "qc_ch1",
        "ground_truth_id": "gt_qc_ch1",
        "domain": "qcommerce",
        "question": "Does customer claim delivery was fast?",
        "expected_answer": "Yes",
        "category": "verification_boundary",
        "question_type": "verification_boundary",
        "review_title": "Fast",
        "review_context": "Arrived in 10 mins."
    }
]
qcommerce_ground_truth = [
    {
        "ground_truth_id": "gt_qc_1",
        "subject": "Product A",
        "predicate": "organic",
        "object": "unverified"
    }
]

write_jsonl(DATA_FINAL / "qcommerce" / "questions.jsonl", qcommerce_questions)
write_jsonl(DATA_FINAL / "qcommerce" / "challenge_questions.jsonl", qcommerce_challenges)
write_jsonl(DATA_FINAL / "qcommerce" / "ground_truth.jsonl", qcommerce_ground_truth)

# 5. CRM
crm_questions = [
    {
        "question_id": "crm_q1",
        "ground_truth_id": "gt_crm_1",
        "domain": "crm",
        "question": "What did the customer say in the conversation?",
        "expected_answer": "My shipment is delayed. Please help.",
        "category": "customer_report",
        "question_type": "customer_report",
        "context": {
            "customer_messages": ["My shipment is delayed.", "Please help."],
            "company_messages": ["We are looking into it."]
        }
    }
]
crm_challenges = [
    {
        "question_id": "crm_ch1",
        "ground_truth_id": "gt_crm_ch1",
        "domain": "crm",
        "question": "Did the company reply?",
        "expected_answer": "Yes",
        "category": "customer_report",
        "question_type": "customer_report",
        "context": {
            "customer_messages": ["Hello"],
            "company_messages": ["Hi there"]
        }
    }
]
crm_ground_truth = [
    {
        "ground_truth_id": "gt_crm_1",
        "subject": "Case 1",
        "predicate": "issue",
        "object": "delayed shipment"
    }
]

write_jsonl(DATA_FINAL / "crm" / "questions.jsonl", crm_questions)
write_jsonl(DATA_FINAL / "crm" / "challenge_questions.jsonl", crm_challenges)
write_jsonl(DATA_FINAL / "crm" / "ground_truth.jsonl", crm_ground_truth)

print("Setup completed successfully for all 5 domains.")
