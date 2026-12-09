def calculate_match_score(user_a, user_b):
    prof_a = getattr(user_a, 'buddy_profile', None)
    prof_b = getattr(user_b, 'buddy_profile', None)
    
    if not prof_a or not prof_b:
        return 50 # Default baseline score

    skills_a = set(prof_a.get_skills_list())
    looking_a = set(prof_a.get_looking_for_list())
    skills_b = set(prof_b.get_skills_list())
    looking_b = set(prof_b.get_looking_for_list())

    # Mutual Match: Jo A dhoond raha hai wo B ke paas skills hain aur vice-versa
    mutual_match_a = len(looking_a.intersection(skills_b))
    mutual_match_b = len(looking_b.intersection(skills_a))
    common_skills = len(skills_a.intersection(skills_b))

    score = (mutual_match_a * 35) + (mutual_match_b * 35) + (common_skills * 15) + 30
    return min(score, 99) # Max score 99% cap