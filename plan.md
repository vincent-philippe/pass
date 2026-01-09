# Spécifications minimales

Cette application repose sur certains principes de la programmation
algorithmique sécurisée à travers :
- L’usage d’algorithmes de chiffrement.
- La gestion correcte des clés et des mots de passe.
- La validation et la sécurisation des entrées et des sorties.
- La résistance à certaines vulnérabilités courantes (ex. : attaque par
dictionnaire, mauvaises pratiques de hachage).
Les fonctionnalités minimales attendues, via une interface utilisateur en mode
console (menu de l’application) sont les suivantes :
1. Chiffrer un fichier ou un message.
2. Déchiffrer un fichier ou un message.
3. Quitter.
L’architecture logicielle (organisation des différents composants de l’application
du point de vue du système de fichiers) doit respecter la structure ci-dessous :

```
app
├── security/
├── tests/
├── ui/
└── main.py
```

- security : contient le(s) module(s) destiné(s) à chiffrer, hacher, gérer des clés, assurer l’intégrité des données, etc.
- tests : contient le(s) module(s) destiné(s) à tester l’application.
- ui : contient le(s) module(s) destiné(s) à mettre en œuvre l’interface utilisateur en mode console.
- main.py : point d’entrée principal de l’application.
Du point de vue de l’implémentation, quelques pistes concernant les éléments à
mettre en œuvre :
- Chiffrement symétrique (AES-GCM) :
    - L’utilisateur fournit un message ou un fichier (nom de fichier).
    - S’il s’agit d’un message, un fichier texte contenant le message est
créé.
    - Il saisit un mot de passe.
    - Une clé dérivée est générée via PBKDF2 (sel aléatoire + itérations)
afin de chiffrer le fichier.
    - Le fichier chiffré contient : salt + nonce + ciphertext + tag.
    - Le nom du fichier chiffré reprend le nom d’origine auquel l’extension .crypt est ajoutée.

- Déchiffrement sécurisé :
    - L’utilisateur saisit le même mot de passe.
    - Reconstitution de la clé depuis le mot de passe et le sel via la
lecture du fichier .crypt.
    - Vérification de l’intégrité du fichier via le tag AES-GCM.
    - Affichage du message en clair ou création du fichier déchiffré (ajout d’une extension .decrypt).

- Validation des entrées (liste non exhaustive) :
    - Dans le cas d’un fichier, s’assurer que le fichier existe.
    - S’assurer que le mot de passe est suffisamment sécurisé (robustesse,
entropie).
    - Empêcher les injections de chemin (ex. : "../../").
    - Etc.
- Exemples de tests unitaires (Pytest) recommandés :
    - Vérifier que le chiffrement, suivi du déchiffrement, rendent bien la
donnée initiale.
    - Vérifier qu’un mauvais mot de passe ne permet pas le
déchiffrement.
    - Autres.

# Plan todo

1. [x] Créer l'environnement d'exécution docker
2. [x] 