import random
from typing import List, Dict

# --- Expanded Suggestion Template Library ---

SUGGESTION_TEMPLATES = {
    "cross_club": [
        {
            "title": "Cross-Club Social Mixer: {club_a} & {club_b}",
            "rationale": "Since {student_a} and {student_b} are connected via {connector}, a joint event between their clubs, {club_a} and {club_b}, could strengthen social ties and introduce new perspectives.",
            "effort": "medium",
            "expected_impact": "high",
            "steps": [
                "Contact the leads of both clubs to propose a collaboration.",
                "Organize a casual meet-and-greet with icebreakers.",
                "Gather feedback to plan future joint activities."
            ]
        },
        {
            "title": "Skill-Share Workshop: {club_a} meets {club_b}",
            "rationale": "{student_a} from {club_a} and {student_b} from {club_b} can bridge their interests. A workshop where members share skills can foster collaboration and mutual respect.",
            "effort": "medium",
            "expected_impact": "medium",
            "steps": [
                "Identify a common theme or project where both clubs' skills are valuable.",
                "Host a 1-hour session where members from each club teach a basic skill.",
                "Create small, mixed teams for a hands-on project to apply new skills."
            ]
        }
    ],
    "peer_mentoring": [
        {
            "title": "Peer Mentoring Opportunity: {student_a} & {student_b}",
            "rationale": "A one-on-one mentoring session can build a strong, direct connection. Given their different club interests, {student_a} could mentor {student_b} on a skill from {club_a}, or vice-versa.",
            "effort": "low",
            "expected_impact": "high",
            "steps": [
                "Ask their mutual connection, {connector}, to facilitate an introduction.",
                "Schedule a 30-minute introductory 'coffee chat' to establish rapport.",
                "Set a simple goal for one mentee to learn a new skill or concept."
            ]
        }
    ],
    "collaborative_project": [
        {
            "title": "Mini Collaborative Project Challenge",
            "rationale": "Working on a small, fun project together is a great way to build rapport. A creative challenge that combines skills from both {club_a} and {club_b} could be highly engaging.",
            "effort": "high",
            "expected_impact": "high",
            "steps": [
                "Define a simple, one-week project challenge (e.g., 'Design a promotional poster for a joint event').",
                "Provide them with a clear goal and necessary resources.",
                "Host a casual presentation of their project to their respective clubs."
            ]
        }
    ]
}

# --- Main Service Function ---
def generate_suggestions(pair: list[str], mutual_connectors: list[str], club_context: dict) -> List[Dict]:
    """
    Generates a diverse set of engagement suggestions for a pair of students.
    """
    student_a, student_b = pair[0], pair[1]
    clubs_a = club_context.get(student_a, [])
    clubs_b = club_context.get(student_b, [])

    club_a = clubs_a[0] if clubs_a else "their club"
    club_b = clubs_b[0] if clubs_b else "their club"
    primary_connector = mutual_connectors[0] if mutual_connectors else "a mutual friend"

    suggestions = []
    
    # Intelligently select one suggestion from each category if possible
    suggestion_types = list(SUGGESTION_TEMPLATES.keys())
    random.shuffle(suggestion_types) # Randomize the order of categories

    for sugg_type in suggestion_types:
        if len(suggestions) >= 3:
            break
        
        template = random.choice(SUGGESTION_TEMPLATES[sugg_type])
        
        # Create a copy to avoid modifying the original template
        suggestion = {k: v for k, v in template.items()}

        # Format the strings with the specific student and club details
        suggestion['title'] = suggestion['title'].format(student_a=student_a, student_b=student_b, club_a=club_a, club_b=club_b)
        suggestion['rationale'] = suggestion['rationale'].format(
            student_a=student_a,
            student_b=student_b,
            connector=primary_connector,
            club_a=club_a,
            club_b=club_b
        )
        suggestion['steps'] = [step.format(connector=primary_connector) for step in suggestion['steps']]

        suggestions.append(suggestion)

    return suggestions

