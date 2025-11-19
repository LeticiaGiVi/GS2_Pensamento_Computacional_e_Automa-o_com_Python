# GS2_Pensamento Computacional e Automação com Python

feito por: Leticia Giordani villegas - RM564028, Sarah Sayako Trolezi - RM563841 1CCR e Giovanna Aparecida Gonçalves Pavesi Botero - RM562018 1CCPQ

# Sistema de Orientação de Carreiras

# Video de demonstração de uso

https://youtu.be/fNMBnY-PWhs?si=pNZXXGUIyRGT7--g

# Descrição do Projeto:

Uma aplicação Python desenvolvida para auxiliar profissionais e estudantes na identificação de carreiras adequadas ao seu perfil de competências. O sistema analisa habilidades técnicas e comportamentais do usuário e fornece recomendações personalizadas de carreiras, além de planos de desenvolvimento para alcançar os objetivos profissionais.
Propósito

    Avaliação de Perfil: Analisar competências técnicas e comportamentais do usuário

    Recomendações Inteligentes: Sugerir carreiras compatíveis com o perfil do usuário

    Plano de Desenvolvimento: Identificar lacunas de habilidades e fornecer recursos de aprendizado

    Orientação Profissional: Auxiliar na tomada de decisão sobre trilhas de carreira

# Instruções de Execução

Como Executar:
baixar projeto pelo gitbash:
```
git clone  https://github.com/LeticiaGiVi/GS2_Pensamento_Computacional_e_Automacao_com_Python.git
```
para abrir o projeto:
```
cd GS2_Pensamento_Computacional_e_Automacao_com_Python
```
```
code .
```

E execute o programa:

    Criar Perfil → Adicionar Competências → Ver Recomendações → Gerar Plano de Desenvolvimento
    

# Classes Principais
1. Skill

Representa uma competência individual.

Atributos:

    name: Nome da competência

    category: Categoria ('technical' ou 'behavioral')

    weight: Peso da competência (padrão: 1.0)

Métodos principais:

    __str__(), __repr__(): Representações em string

2. Profile

Representa o perfil de um usuário.

Atributos:

    name: Nome do usuário

    email: Email de contato

    age: Idade (opcional)

    skills: Dicionário de competências e níveis

    interests: Lista de interesses

Métodos principais:

    add_skill(skill, level): Adiciona competência com nível (1-10)

    add_interest(interest): Adiciona interesse

    get_skill_level(skill_name): Retorna nível de uma competência

    calculate_average_score(): Calcula média dos níveis

    get_strong_skills(): Retorna competências fortes (≥7)

3. Career

Representa uma carreira profissional.

Atributos:

    name: Nome da carreira

    description: Descrição da carreira

    required_skills: Habilidades obrigatórias {nome: nível_mínimo}

    recommended_skills: Habilidades recomendadas

    learning_path: Trilha de aprendizado

    future_outlook: Perspectiva futura

Métodos principais:

    calculate_match_score(profile): Calcula compatibilidade com perfil

    get_missing_skills(profile): Identifica habilidades faltantes

4. RecommendationService

Serviço principal de recomendações.

Métodos principais:

    recommend_careers(profile, top_n): Recomenda top N carreiras

    generate_learning_path(profile, career): Gera plano de desenvolvimento

    analyze_profile_strengths(profile): Analisa pontos fortes do perfil

    _get_learning_resources(skill_name): Retorna recursos de aprendizado

5. CareerAdvisorCLI

Interface de linha de comando.

Funcionalidades:

    Menu interativo

    Criação de perfis

    Adição de competências

    Visualização de recomendações

    Geração de planos de desenvolvimento

Funções

    create_sample_skills(): Cria competências de exemplo

    create_sample_careers(): Cria carreiras de exemplo

