from models import Skill, Profile, Career
from REPO import RecommendationService, create_sample_skills, create_sample_careers

class CareerAdvisorCLI:
    def __init__(self):
        self.skills = create_sample_skills()
        self.careers = create_sample_careers()
        self.recommendation_service = RecommendationService(self.careers)
        self.current_profile = None

    def display_menu(self):
        print("\n" + "=" * 50)
        print("      SISTEMA DE ORIENTAÇÃO DE CARREIRAS")
        print("=" * 50)
        print("1. Criar Novo Perfil")
        print("2. Adicionar Competências ao Perfil")
        print("3. Ver Recomendações de Carreira")
        print("4. Análise Detalhada do Perfil")
        print("5. Gerar Plano de Desenvolvimento")
        print("6. Sair")
        print("=" * 50)

    def create_profile(self):
        print("\nCriar novo perfil")
        name = input("Nome: ")
        email = input("Email: ")
        age = input("Idade (opcional): ")

        try:
            age = int(age) if age else 0
        except ValueError:
            age = 0

        self.current_profile = Profile(name, email, age)
        print(f"\n Perfil criado com sucesso para {name}!")

    def add_skills_to_profile(self):
        if not self.current_profile:
            print(" Nenhum perfil criado. Crie um perfil primeiro.")
            return

        print("\nAdicionar Competências")
        print("Competências disponíveis:")

        technical_skills = [s for s in self.skills if s.category == 'technical']
        behavioral_skills = [s for s in self.skills if s.category == 'behavioral']

        print("\nTÉCNICAS:")
        for i, skill in enumerate(technical_skills, 1):
            print(f"{i}. {skill.name}")

        print("\nCOMPORTAMENTAIS:")
        for i, skill in enumerate(behavioral_skills, len(technical_skills) + 1):
            print(f"{i}. {skill.name}")

        print(f"\n{len(self.skills) + 1}. Voltar")

        while True:
            try:
                choice = int(input("\nEscolha uma competência (número): "))

                if choice == len(self.skills) + 1:
                    break

                if 1 <= choice <= len(self.skills):
                    selected_skill = self.skills[choice - 1]
                    level = int(input(f"Nível em {selected_skill.name} (1-10): "))

                    if 1 <= level <= 10:
                        self.current_profile.add_skill(selected_skill, level)
                        print(f" {selected_skill.name} adicionada com nível {level}")
                    else:
                        print("Nível deve estar entre 1 e 10")
                else:
                    print("Opção inválida")

                continue_adding = input("\nAdicionar outra competência? (s/n): ").lower()
                if continue_adding != 's':
                    break

            except ValueError:
                print(" Por favor, digite um número válido")
            except Exception as e:
                print(f" Erro: {e}")

    def show_recommendations(self):
        if not self.current_profile:
            print(" Nenhum perfil criado. Crie um perfil primeiro.")
            return

        if not self.current_profile.skills:
            print(" Adicione competências ao perfil primeiro.")
            return

        print("\n--- RECOMENDAÇÕES DE CARREIRA ---")
        recommendations = self.recommendation_service.recommend_careers(self.current_profile)

        for i, rec in enumerate(recommendations, 1):
            career = rec['career']
            score = rec['score']
            missing_skills = rec['missing_skills']

            print(f"\n{i}. {career.name}")
            print(f"   Compatibilidade: {score:.1f}%")
            print(f"   Descrição: {career.description}")
            print(f"   Perspectiva: {career.future_outlook}")

            if missing_skills:
                print(" Habilidades a desenvolver:")
                for skill_name, gap in missing_skills.items():
                    print(f"      - {skill_name}: Nível {gap['current']} → {gap['required']}")

    def show_profile_analysis(self):

        if not self.current_profile:
            print(" Nenhum perfil criado. Crie um perfil primeiro.")
            return

        analysis = self.recommendation_service.analyze_profile_strengths(self.current_profile)

        print("\n--- ANÁLISE DO PERFIL ---")
        print(f"Tipo de Perfil: {analysis['profile_type']}")
        print(f"Pontuação Técnica: {analysis['technical_score']:.1f}/10")
        print(f"Pontuação Comportamental: {analysis['behavioral_score']:.1f}/10")

        if analysis['strong_skills']:
            print("\n Pontos Fortes:")
            for skill in analysis['strong_skills']:
                level = self.current_profile.get_skill_level(skill)
                print(f"   - {skill}: Nível {level}")
        else:
            print("\n Nenhum ponto forte identificado (nível ≥ 7)")

    def generate_development_plan(self):
        if not self.current_profile:
            print(" Nenhum perfil criado. Crie um perfil primeiro.")
            return

        print("\n--- GERAR PLANO DE DESENVOLVIMENTO ---")
        print("Carreiras disponíveis:")

        for i, career in enumerate(self.careers, 1):
            score = career.calculate_match_score(self.current_profile)
            print(f"{i}. {career.name} ({score:.1f}% de compatibilidade)")

        try:
            choice = int(input("\nEscolha uma carreira para o plano: "))
            if 1 <= choice <= len(self.careers):
                selected_career = self.careers[choice - 1]
                learning_path = self.recommendation_service.generate_learning_path(
                    self.current_profile, selected_career
                )

                print(f"\n Plano de Desenvolvimento para {selected_career.name}:")
                print(f"Descrição: {selected_career.description}")

                if learning_path:
                    print("\n Habilidades a Desenvolver:")
                    for item in learning_path:
                        print(f"\n   {item['skill']}:")
                        print(f"      Nível Atual: {item['current_level']}")
                        print(f"      Nível Alvo: {item['target_level']}")
                        print(f"      Recursos:")
                        for resource in item['resources']:
                            print(f"        - {resource}")
                else:
                    print("\n Você já possui as habilidades necessárias!")

            else:
                print(" Opção inválida")
        except ValueError:
            print(" Por favor, digite um número válido")

    def run(self):
        print("Bem-vindo ao Sistema de Orientação de Carreiras!")

        while True:
            self.display_menu()

            try:
                choice = int(input("\nEscolha uma opção: "))
                if choice == 1:
                    self.create_profile()
                elif choice == 2:
                    self.add_skills_to_profile()
                elif choice == 3:
                    self.show_recommendations()
                elif choice == 4:
                    self.show_profile_analysis()
                elif choice == 5:
                    self.generate_development_plan()
                elif choice == 6:
                    print("Obrigado por usar o Sistema de Orientação de Carreiras!")
                    break
                else:
                    print(" Opção inválida. Tente novamente.")

            except ValueError:
                print(" Por favor, digite um número válido.")


if __name__ == "__main__":
    app = CareerAdvisorCLI()
    app.run()