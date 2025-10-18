import random
from typing import List, Dict

def suggest_club(student_name: str, existing_clubs: List[str], all_student_data: Dict[str, List[str]]) -> str:
    """
    Suggests a new club for a student to join and a specific member to connect with.
    """
    existing_clubs_set = set(existing_clubs)
    
    # Create a dictionary of clubs and their members
    club_memberships = {}
    for student, clubs in all_student_data.items():
        for club in clubs:
            if club not in club_memberships:
                club_memberships[club] = []
            club_memberships[club].append(student)

    # Find candidate clubs the student is not a member of
    candidate_clubs = [club for club in club_memberships if club not in existing_clubs_set]

    if not candidate_clubs:
        return "This student is already a member of all available clubs."

    # Select a random new club
    suggested_club = random.choice(candidate_clubs)
    
    # Find a member in the suggested club to connect with
    potential_contacts = club_memberships.get(suggested_club, [])
    # Ensure the contact is not the student themselves
    potential_contacts = [p for p in potential_contacts if p != student_name]

    if not potential_contacts:
         return f"Based on {student_name}'s interest in {existing_clubs[0] if existing_clubs else 'their current clubs'}, the '{suggested_club}' could be a great new club to explore and broaden their network."

    # Select a random contact from the new club
    contact_person = random.choice(potential_contacts)

    # Create a more detailed, collaborative suggestion
    if existing_clubs:
        return (f"Based on {student_name}'s interest in {existing_clubs[0]}, joining the '{suggested_club}' could be a great next step. "
                f"They could connect with '{contact_person}', who is an active member, to learn more and get introduced to the group.")
    else:
        return (f"To help {student_name} get more involved, joining the '{suggested_club}' is a great option. "
                f"We suggest they reach out to '{contact_person}', a member of that club, for an introduction.")