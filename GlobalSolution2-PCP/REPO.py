from models import Skill, Career

class RecommendationService:
    def __init__(self, careers_data):
        self.careers = careers_data

    def recommend_careers(self, profile, top_n=5):
        career_scores = []

        for career in self.careers:
            score = career.calculate_match_score(profile)
            missing_skills = career.get_missing_skills(profile)

            career_scores.append({
                'career': career,
                'score': score,
                'missing_skills': missing_skills
            })

        career_scores.sort(key=lambda x: x['score'], reverse=True)

        return career_scores[:top_n]

    def generate_learning_path(self, profile, career):
        missing_skills = career.get_missing_skills(profile)
        learning_path = []

        for skill_name, gap_info in missing_skills.items():
            if gap_info['gap'] > 0:
                learning_path.append({
                    'skill': skill_name,
                    'current_level': gap_info['current'],
                    'target_level': gap_info['required'],
                    'resources': self._get_learning_resources(skill_name)
                })

        return learning_path

    def _get_learning_resources(self, skill_name):
        resources = {
            'Python': ['Curso Python para Iniciantes', 'Projetos práticos com Django/Flask'],
            'JavaScript': ['JavaScript Moderno ES6+', 'Projetos com React/Node.js'],
            'Machine Learning': ['Curso de ML com Scikit-learn', 'Projetos de classificação'],
            'Cloud Computing': ['Certificação AWS/Azure', 'Projetos de deploy na nuvem'],
            'Liderança': ['Curso de gestão de equipes', 'Workshops de comunicação'],
            'Comunicação': ['Curso de oratória', 'Prática de apresentações'],
            'Resolução de Problemas': ['Curso de algoritmos', 'Desafios de lógica'],
            'Criatividade': ['Workshop de design thinking', 'Exercícios de brainstorming'],
            'Colaboração': ['Trabalho em projetos em grupo', 'Metodologias ágeis'],
            'Adaptabilidade': ['Curso de gestão de mudanças', 'Projetos em ambientes diversos']
        }

        return resources.get(skill_name, ['Recursos genéricos de desenvolvimento'])

    def analyze_profile_strengths(self, profile):
        technical_avg = profile.calculate_average_score('technical')
        behavioral_avg = profile.calculate_average_score('behavioral')
        strong_skills = profile.get_strong_skills()

        analysis = {
            'technical_score': technical_avg,
            'behavioral_score': behavioral_avg,
            'strong_skills': list(strong_skills.keys()),
            'profile_type': self._determine_profile_type(technical_avg, behavioral_avg)
        }

        return analysis

    def _determine_profile_type(self, tech_score, behavior_score):
        if tech_score >= 7 and behavior_score >= 7:
            return "Perfil Completo - Líder Técnico"
        elif tech_score >= 7:
            return "Perfil Técnico Especialista"
        elif behavior_score >= 7:
            return "Perfil Comportamental - Gestão"
        else:
            return "Perfil em Desenvolvimento"

def create_sample_skills():
    technical_skills = [
        Skill('Python', 'technical', 1.2),
        Skill('JavaScript', 'technical', 1.1),
        Skill('Machine Learning', 'technical', 1.3),
        Skill('Cloud Computing', 'technical', 1.2),
        Skill('SQL', 'technical', 1.0),
        Skill('DevOps', 'technical', 1.1)
    ]

    behavioral_skills = [
        Skill('Liderança', 'behavioral', 1.1),
        Skill('Comunicação', 'behavioral', 1.0),
        Skill('Resolução de Problemas', 'behavioral', 1.2),
        Skill('Criatividade', 'behavioral', 1.1),
        Skill('Colaboração', 'behavioral', 1.0),
        Skill('Adaptabilidade', 'behavioral', 1.3)
    ]

    return technical_skills + behavioral_skills

def create_sample_careers():
    careers = [
        Career(
            name="Cientista de Dados",
            description="Analisa e interpreta dados complexos para auxiliar na tomada de decisões",
            required_skills={
                'Python': 7,
                'Machine Learning': 6,
                'SQL': 6,
                'Resolução de Problemas': 7
            },
            learning_path=["Estatística", "Python para Data Science", "Machine Learning", "Big Data"],
            future_outlook="Muito Promissor"
        ),
        Career(
            name="Desenvolvedor Full Stack",
            description="Desenvolve aplicações web completas, tanto front-end quanto back-end",
            required_skills={
                'Python': 6,
                'JavaScript': 7,
                'SQL': 5,
                'Colaboração': 6
            },
            learning_path=["HTML/CSS", "JavaScript", "Framework Front-end", "Back-end", "DevOps"],
            future_outlook="Estável"
        ),
        Career(
            name="Engenheiro de Machine Learning",
            description="Projeta e implementa sistemas de aprendizado de máquina em produção",
            required_skills={
                'Python': 8,
                'Machine Learning': 8,
                'Cloud Computing': 6,
                'Resolução de Problemas': 8
            },
            learning_path=["Python Avançado", "Algoritmos de ML", "Engenharia de Software", "Cloud"],
            future_outlook="Muito Promissor"
        ),
        Career(
            name="Arquiteto de Cloud",
            description="Projeta e gerencia infraestruturas em nuvem",
            required_skills={
                'Cloud Computing': 8,
                'DevOps': 7,
                'Adaptabilidade': 7,
                'Resolução de Problemas': 7
            },
            learning_path=["Fundamentos de Cloud", "DevOps", "Segurança", "Arquitetura"],
            future_outlook="Em Crescimento"
        ),
        Career(
            name="Tech Lead",
            description="Lidera equipes técnicas e guia decisões arquiteturais",
            required_skills={
                'Liderança': 8,
                'Comunicação': 8,
                'Colaboração': 7,
                'Python': 6
            },
            learning_path=["Liderança Técnica", "Gestão de Projetos", "Arquitetura de Software"],
            future_outlook="Estável"
        )
    ]

    return careers
