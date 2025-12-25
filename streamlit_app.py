import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="Programme Mathématiques",
    page_icon="📚",
    layout="wide"
)

# CSS personnalisé
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #1e293b 0%, #1e40af 50%, #1e293b 100%);
    }
    .stButton>button {
        width: 100%;
        text-align: left;
        background-color: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        color: white;
        font-weight: bold;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: rgba(255, 255, 255, 0.2);
    }
    .stat-card {
        background: rgba(59, 130, 246, 0.3);
        border: 1px solid rgba(147, 197, 253, 0.3);
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
    }
    .problem-box {
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(71, 85, 105, 1);
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    .theory-item {
        color: #d1d5db;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Données du programme
program = [
    {
        "day": 1,
        "title": "Nombres réels - Partie 1",
        "theory": [
            "Ensemble ℝ : construction et propriétés",
            "Densité de ℚ et de ℝ\ℚ dans ℝ",
            "Valeur absolue : propriétés et inégalités triangulaires",
            "Partie entière et mantisse",
            "Approximations décimales et encadrements"
        ],
        "exercises": [
            {
                "title": "Exercice 1 - Inégalités avec valeurs absolues",
                "problems": [
                    "Démontrer que pour tous réels a et b : |a| - |b| ≤ |a - b| ≤ |a| + |b|",
                    "Résoudre dans ℝ : |2x - 3| < |x + 1|",
                    "Soit x ∈ ℝ. Montrer que |x - 1| + |x + 2| ≥ 3"
                ]
            },
            {
                "title": "Exercice 2 - Partie entière",
                "problems": [
                    "Résoudre dans ℝ : ⌊x⌋ + ⌊2x⌋ = 5",
                    "Soit n ∈ ℕ*. Démontrer que ⌊√n⌋ est le plus grand entier k tel que k² ≤ n",
                    "Calculer la somme S = ⌊√1⌋ + ⌊√2⌋ + … + ⌊√100⌋"
                ]
            },
            {
                "title": "Exercice 3 - Densité et approximations",
                "problems": [
                    "Montrer qu'entre deux réels distincts, il existe toujours un rationnel",
                    "Soit x ∈ ℝ. Pour tout ε > 0, montrer qu'il existe q ∈ ℚ tel que |x - q| < ε",
                    "Donner un encadrement de √2 d'amplitude 10⁻⁴ en utilisant la dichotomie"
                ]
            }
        ]
    },
    {
        "day": 2,
        "title": "Nombres réels - Partie 2 & Équations",
        "theory": [
            "Puissances et racines n-ièmes",
            "Équations du type xⁿ = a",
            "Manipulation d'expressions avec radicaux",
            "Équations du premier degré : théorie complète",
            "Équations produits et quotients"
        ],
        "exercises": [
            {
                "title": "Exercice 4 - Radicaux et simplifications",
                "problems": [
                    "Simplifier : √(7 + 4√3) et √(9 - 4√5)",
                    "Résoudre : √(x + 2) + √(x - 1) = 3",
                    "Démontrer que √2 + √3 < √10 (sans calculatrice)"
                ]
            },
            {
                "title": "Exercice 5 - Équations avec paramètres",
                "problems": [
                    "Discuter selon m ∈ ℝ le nombre de solutions de : (m - 2)x = 3m + 1",
                    "Résoudre : |x - 2| = mx + 1 selon les valeurs de m ∈ ℝ",
                    "Pour quelles valeurs de a l'équation (a² - 1)x + 2a = a + 2 admet-elle une solution unique ?"
                ]
            },
            {
                "title": "Exercice 6 - Équations complexes",
                "problems": [
                    "Résoudre : (x² - 4)/(x + 1) = x - 2",
                    "Résoudre : √(x + 3) = x² - 2x + 1",
                    "Résoudre le système : {x + y = 5, xy = 6} puis {x + y = 3, x² + y² = 5}"
                ]
            }
        ]
    },
    {
        "day": 3,
        "title": "Inégalités - Partie 1",
        "theory": [
            "Propriétés de l'ordre dans ℝ",
            "Inégalités classiques : AM-GM, Cauchy-Schwarz (introduction)",
            "Techniques de démonstration : séparation, étude de fonction",
            "Inégalités avec valeurs absolues",
            "Tableaux de signes avancés"
        ],
        "exercises": [
            {
                "title": "Exercice 7 - Démonstrations d'inégalités",
                "problems": [
                    "Démontrer que pour tous a, b > 0 : (a + b)/2 ≥ √(ab) (inégalité AM-GM)",
                    "Soit x, y > 0. Montrer que : x/y + y/x ≥ 2",
                    "Démontrer que pour tout x ∈ ℝ : x⁴ + 1 ≥ x³ + x"
                ]
            },
            {
                "title": "Exercice 8 - Inégalités avec plusieurs variables",
                "problems": [
                    "Soient a, b, c > 0 tels que abc = 1. Montrer que : a + b + c ≥ 3",
                    "Pour x, y, z ∈ ℝ, démontrer : x² + y² + z² ≥ xy + xz + yz",
                    "Si a + b + c = 1 avec a, b, c > 0, montrer que : 1/a + 1/b + 1/c ≥ 9"
                ]
            },
            {
                "title": "Exercice 9 - Applications",
                "problems": [
                    "Trouver le minimum de f(x) = x + 1/x pour x > 0 par une inégalité",
                    "Encadrer (1 + 1/n)ⁿ pour n ∈ ℕ* (introduire e)",
                    "Montrer que pour x ∈ [0,1] : √x(1-x) ≤ 1/2"
                ]
            }
        ]
    },
    {
        "day": 4,
        "title": "Inéquations - Partie 2",
        "theory": [
            "Résolution méthodique d'inéquations",
            "Inéquations quotients et produits",
            "Inéquations avec valeurs absolues",
            "Systèmes d'inéquations",
            "Inéquations irrationnelles"
        ],
        "exercises": [
            {
                "title": "Exercice 10 - Inéquations rationnelles",
                "problems": [
                    "Résoudre : (2x - 3)/(x + 1) > (x - 2)/(x - 3)",
                    "Résoudre : (x² - 5x + 6)/(x² - 1) ≤ 0",
                    "Résoudre : 1/(x - 1) + 1/(x + 2) > 1/x"
                ]
            },
            {
                "title": "Exercice 11 - Valeurs absolues et distance",
                "problems": [
                    "Résoudre : |x - 2| + |x + 1| ≤ 5",
                    "Résoudre : |2x + 1| > |x - 3|",
                    "Trouver l'ensemble des x tels que : ||x - 1| - 2| < 1"
                ]
            },
            {
                "title": "Exercice 12 - Inéquations irrationnelles",
                "problems": [
                    "Résoudre : √(x + 1) > x - 1",
                    "Résoudre : √(2x + 3) ≤ x + 1",
                    "Résoudre : √(x² - 1) > x - 2"
                ]
            }
        ]
    },
    {
        "day": 5,
        "title": "Polynômes du second degré - Partie 1",
        "theory": [
            "Forme canonique et discriminant",
            "Théorème : ax² + bx + c = a(x - α)(x - β)",
            "Relations coefficients-racines (Viète)",
            "Signe d'un trinôme selon Δ",
            "Factorisation et forme canonique"
        ],
        "exercises": [
            {
                "title": "Exercice 13 - Formes et factorisations",
                "problems": [
                    "Mettre sous forme canonique puis factoriser : 3x² - 6x + 1",
                    "Trouver a, b, c sachant que x² + bx + c = (x - 3)(x + 1) = x² - 2x - 3 pour tout x",
                    "Sans calcul de racines, factoriser : x² - (√3 + √2)x + √6"
                ]
            },
            {
                "title": "Exercice 14 - Relations de Viète",
                "problems": [
                    "Les racines de x² - 5x + 3 = 0 sont α et β. Calculer α² + β², 1/α + 1/β, α³ + β³",
                    "Déterminer le trinôme de racines 2+√3 et 2-√3",
                    "Soit P(x) = 2x² - 7x + 3. Trouver un trinôme de racines 1/α et 1/β"
                ]
            },
            {
                "title": "Exercice 15 - Tableaux de signes",
                "problems": [
                    "Étudier le signe de : f(x) = -2x² + 3x + 5",
                    "Résoudre : x² - 4x + 3 < 2x² - 5x + 2",
                    "Pour quelles valeurs de m, mx² - (m+1)x + 1 est-il toujours positif ?"
                ]
            }
        ]
    },
    {
        "day": 6,
        "title": "Polynômes du second degré - Partie 2",
        "theory": [
            "Équations et inéquations avec paramètres",
            "Conditions sur le discriminant",
            "Positions relatives : trinôme et droite",
            "Extremums de fonctions du second degré",
            "Applications aux problèmes d'optimisation"
        ],
        "exercises": [
            {
                "title": "Exercice 16 - Équations paramétrées",
                "problems": [
                    "Discuter selon m le nombre de solutions de : x² - 2mx + m² - 1 = 0",
                    "Pour quelles valeurs de k l'équation x² - (k+2)x + 2k = 0 a-t-elle deux racines positives ?",
                    "Trouver m pour que 2x² + (m-1)x + m = 0 ait une racine double"
                ]
            },
            {
                "title": "Exercice 17 - Optimisation",
                "problems": [
                    "Maximiser le produit de deux nombres dont la somme vaut 10",
                    "Un rectangle a un périmètre de 40 m. Quelle est son aire maximale ?",
                    "Trouver le minimum de f(x) = x² - 4x + 7 sur [0, 5]"
                ]
            },
            {
                "title": "Exercice 18 - Positions relatives",
                "problems": [
                    "Pour quelles valeurs de m la parabole y = x² - 2x + m ne coupe pas l'axe des abscisses ?",
                    "Étudier l'intersection de y = x² - 3x + 1 et de y = 2x - 3",
                    "Trouver m pour que x² + mx + 1 ≥ 0 pour tout x ∈ ℝ"
                ]
            }
        ]
    },
    {
        "day": 7,
        "title": "Synthèse et problèmes complexes",
        "theory": [
            "Révision des 4 chapitres",
            "Connexions entre les thèmes",
            "Résolution de problèmes de synthèse"
        ],
        "exercises": [
            {
                "title": "Problème 1 - Synthèse complète",
                "problems": [
                    "Soit f(x) = √(x² - 4x + 3). a) Déterminer Df. b) Résoudre f(x) ≤ 2. c) Montrer que f(x) ≥ 0 sur Df.",
                    "Résoudre le système : {x + y = 5, x² + y² = 13, x ≥ y}",
                    "Soit P(x) = x² - 2mx + m² - 4. Déterminer m pour que P admette deux racines distinctes α et β telles que α² + β² = 20"
                ]
            },
            {
                "title": "Problème 2 - Olympiades",
                "problems": [
                    "Montrer que pour tous a, b, c > 0 : (a+b)(b+c)(c+a) ≥ 8abc",
                    "Résoudre dans ℝ² : {√x + √y = 3, x + y = 5}",
                    "Soit n ∈ ℕ*. Déterminer le nombre de solutions entières de : x² - y² = 2n + 1"
                ]
            },
            {
                "title": "Problème 3 - Challenge",
                "problems": [
                    "Pour x, y ∈ ℝ⁺*, minimiser : f(x,y) = x² + y² sachant que xy = 4",
                    "Résoudre : |x² - 4| < 2x - 1",
                    "Soit P(x) = ax² + bx + c avec a > 0. Si P(x) ≥ 0 pour tout x, montrer que b² ≤ 4ac"
                ]
            }
        ]
    }
]

# En-tête
st.markdown("""
<div style='background: rgba(255, 255, 255, 0.1); backdrop-filter: blur(10px); 
            border-radius: 16px; border: 1px solid rgba(255, 255, 255, 0.2); 
            padding: 2rem; margin-bottom: 2rem;'>
    <h1 style='color: white; margin: 0;'>📚 Programme Mathématiques</h1>
    <p style='color: #fbbf24; font-size: 1.2rem; margin-top: 0.5rem;'>
        Niveau Seconde - Lycée Louis-le-Grand
    </p>
</div>
""", unsafe_allow_html=True)

# Statistiques
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class='stat-card'>
        <div style='color: #93c5fd; font-weight: 600;'>Chapitres</div>
        <div style='color: white; font-size: 1.5rem; font-weight: bold;'>4</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class='stat-card' style='background: rgba(168, 85, 247, 0.3); border-color: rgba(196, 181, 253, 0.3);'>
        <div style='color: #c4b5fd; font-weight: 600;'>Jours</div>
        <div style='color: white; font-size: 1.5rem; font-weight: bold;'>7</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class='stat-card' style='background: rgba(34, 197, 94, 0.3); border-color: rgba(134, 239, 172, 0.3);'>
        <div style='color: #86efac; font-weight: 600;'>Exercices</div>
        <div style='color: white; font-size: 1.5rem; font-weight: bold;'>21</div>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div class='stat-card' style='background: rgba(239, 68, 68, 0.3); border-color: rgba(252, 165, 165, 0.3);'>
        <div style='color: #fca5a5; font-weight: 600;'>Problèmes</div>
        <div style='color: white; font-size: 1.5rem; font-weight: bold;'>63</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Affichage des jours
for day_data in program:
    with st.expander(f"**Jour {day_data['day']} - {day_data['title']}** • {len(day_data['exercises'])} exercices • {sum(len(ex['problems']) for ex in day_data['exercises'])} problèmes"):
        
        # Théorie
        st.markdown("### 📖 Notions théoriques")
        for theory in day_data['theory']:
            st.markdown(f"<div class='theory-item'>• {theory}</div>", unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Exercices
        st.markdown("### 🧮 Exercices")
        for exercise in day_data['exercises']:
            st.markdown(f"**{exercise['title']}**")
            for i, problem in enumerate(exercise['problems'], 1):
                st.markdown(f"""
                    <div class='problem-box'>
                        <span style='color: #fbbf24; font-weight: bold;'>{i}.</span>
                        <span style='color: #d1d5db;'> {problem}</span>
                    </div>
                """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

# Conseils
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style='background: rgba(245, 158, 11, 0.2); backdrop-filter: blur(10px); 
            border-radius: 16px; border: 1px solid rgba(251, 191, 36, 0.3); 
            padding: 1.5rem;'>
    <h3 style='color: #fbbf24; margin-top: 0;'>💡 Conseils de travail</h3>
    <ul style='color: #d1d5db;'>
        <li>Consacrer 3-4h par jour minimum à ce programme</li>
        <li>Faire tous les exercices sans exception, chercher au moins 20 min avant de regarder une solution</li>
        <li>Rédiger intégralement les démonstrations avec rigueur</li>
        <li>Refaire les exercices ratés le lendemain</li>
        <li>Les problèmes du jour 7 sont de niveau concours : chercher 1h minimum par problème</li>
    </ul>
</div>
""", unsafe_allow_html=True)
