class Skill:
    def __init__(self, name, category, weight=1.0):
        self.name = name
        self.category = category
        self.weight = weight

    def __str__(self):
        return f"{self.name} ({self.category})"

    def __repr__(self):
        return f"Skill('{self.name}', '{self.category}', {self.weight})"

class Profile:
    def __init__(self, name, email, age=0):
        self.name = name
        self.email = email
        self.age = age
        self.skills = {}
        self.interests = []

    def add_skill(self, skill, level):
        if 1 <= level <= 10:
            self.skills[skill.name] = {
                'skill': skill,
                'level': level
            }
        else:
            raise ValueError("Nível deve estar entre 1 e 10")

    def add_interest(self, interest):
        if interest not in self.interests:
            self.interests.append(interest)

    def get_skill_level(self, skill_name):
        return self.skills.get(skill_name, {}).get('level', 0)

    def calculate_average_score(self, skill_category=None):
        if not self.skills:
            return 0

        if skill_category:
            filtered_skills = [data['level'] for data in self.skills.values()
                             if data['skill'].category == skill_category]
            return sum(filtered_skills) / len(filtered_skills) if filtered_skills else 0
        else:
            return sum(data['level'] for data in self.skills.values()) / len(self.skills)

    def get_strong_skills(self, threshold=7):
        return {name: data for name, data in self.skills.items()
                if data['level'] >= threshold}

    def __str__(self):
        return f"Perfil: {self.name} ({self.email})"

class Career:
    def __init__(self, name, description, required_skills, recommended_skills=None,
                 learning_path=None, future_outlook="Promissor"):
        self.name = name
        self.description = description
        self.required_skills = required_skills
        self.recommended_skills = recommended_skills or {}
        self.learning_path = learning_path or []
        self.future_outlook = future_outlook

    def calculate_match_score(self, profile):
        if not self.required_skills:
            return 0

        total_score = 0
        max_possible_score = len(self.required_skills) * 10

        for skill_name, min_level in self.required_skills.items():
            profile_level = profile.get_skill_level(skill_name)
            if profile_level >= min_level:
                score = min(10, (profile_level - min_level) + 5)
            else:
                score = max(0, profile_level - min_level)
            total_score += score

        return (total_score / max_possible_score) * 100

    def get_missing_skills(self, profile):
        missing = {}
        for skill_name, min_level in self.required_skills.items():
            profile_level = profile.get_skill_level(skill_name)
            if profile_level < min_level:
                missing[skill_name] = {
                    'required': min_level,
                    'current': profile_level,
                    'gap': min_level - profile_level
                }
        return missing

    def __str__(self):
        return f"{self.name}: {self.description}"
