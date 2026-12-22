EMAIL = "dajayape@gmail.com"
LIVE_URL = "https://dajayape-profile.vercel.app"
LIVE_CARDS = ("heatmap", "stats")

SIGNATURE_BITS = "01000100"

ABOUT = [
    [
        "Yo, I'm Daffa Jaya Perkasa. I build the whole thing: web, mobile, ML,",
        "and the servers that keep it all alive.",
    ],
    [
        "No cap, no shortcuts. I only ship what I'd trust with my own data.",
        "I test before I flex, and if it breaks, I own it and fix it.",
    ],
    ["Don't know something? I'll say so straight up, then go figure it out."],
]
ABOUT_TEXT = " ".join(line for paragraph in ABOUT for line in paragraph)

ROLES = [
    ("code", "Full-Stack Developer"),
    ("phone", "Mobile Developer"),
    ("server", "DevOps Engineer"),
    ("robot", "Machine Learning Engineer"),
    ("chip", "Firmware Engineer"),
]

STACK = {
    "languages": [
        ("python", "Python"),
        ("typescript", "TypeScript"),
        ("javascript", "JavaScript"),
        ("cplusplus", "C++"),
    ],
    "full-stack": [
        ("react", "React"),
        ("nextdotjs", "Next.js"),
        ("nodedotjs", "Node.js"),
        ("postgresql", "PostgreSQL"),
    ],
    "mobile": [
        ("flutter", "Flutter"),
        ("android", "Android"),
        ("kotlin", "Kotlin"),
        ("swift", "Swift"),
    ],
    "devops": [
        ("docker", "Docker"),
        ("kubernetes", "Kubernetes"),
        ("amazonwebservices", "AWS"),
        ("githubactions", "CI/CD"),
    ],
    "machine-learning": [
        ("pytorch", "PyTorch"),
        ("huggingface", "Hugging Face"),
        ("langchain", "LangChain"),
        ("scikitlearn", "scikit-learn"),
    ],
    "firmware": [
        ("espressif", "ESP32"),
        ("rtos", "FreeRTOS"),
        ("mqtt", "MQTT"),
        ("arduino", "Arduino"),
    ],
}
STACK_TEXT = "Stack. " + ". ".join(
    f"{title.replace('-', ' ').capitalize().replace('Devops', 'DevOps')}: {', '.join(label for _, label in tools)}"
    for title, tools in STACK.items()
)

LANGUAGE_TILES = [
    dict(x=20, y=24, width=178, height=125, shade=0, label="PHP", share="28%", usage="Laravel", texture="$?>"),
    dict(x=202, y=24, width=165, height=125, shade=1, label="Python", share="26%", usage="machine learning", texture="#@%&"),
    dict(x=20, y=153, width=200, height=83, shade=1, label="TypeScript", share="21%", usage="web apps", texture="<>/="),
    dict(x=224, y=153, width=143, height=83, shade=2, label="Dart", share="15%", usage="mobile apps", texture="*+x"),
    dict(x=371, y=24, width=150, height=27, shade=3, label="JavaScript", share="4%", usage="", texture=""),
    dict(x=371, y=55, width=150, height=27, shade=3, label="C++", share="4%", usage="", texture=""),
    dict(x=371, y=86, width=150, height=27, shade=4, label="Go", share="1%", usage="", texture=""),
    dict(x=371, y=117, width=150, height=26, shade=4, label="SQL", share="1%", usage="", texture=""),
    dict(x=371, y=147, width=150, height=27, shade=4, label="Kotlin", share="<1%", usage="", texture=""),
    dict(x=371, y=178, width=150, height=27, shade=4, label="Bash", share="<1%", usage="", texture=""),
    dict(x=371, y=209, width=150, height=27, shade=4, label="Swift", share="<1%", usage="", texture=""),
]
TOP_LANGUAGES = "Languages by code size: " + ", ".join(
    f"{tile['label']} {tile['share']}" for tile in LANGUAGE_TILES
)

DIGITS = {
    "0": [".###."] * 2 + ["##.##"] * 8 + [".###."] * 2,
    "1": [".##.."] * 2 + ["###.."] * 2 + [".##.."] * 6 + ["#####"] * 2,
}

ROLE_ICONS = {
    "code": [
        "...........",
        "...........",
        "..#...#.#..",
        ".#....#..#.",
        "#....#....#",
        "#....#....#",
        "#....#....#",
        ".#..#....#.",
        "..#.#...#..",
        "...........",
        "...........",
    ],
    "phone": [
        "..#######..",
        "..#.....#..",
        "..#.....#..",
        "..#.....#..",
        "..#.....#..",
        "..#.....#..",
        "..#.....#..",
        "..#.....#..",
        "..#######..",
        "..###.###..",
        "..#######..",
    ],
    "server": [
        "###########",
        "#.........#",
        "#.#.#.###.#",
        "#.........#",
        "###########",
        "...........",
        "###########",
        "#.........#",
        "#.#.#.###.#",
        "#.........#",
        "###########",
    ],
    "robot": [
        ".....#.....",
        ".....#.....",
        ".#########.",
        ".#.......#.",
        "##.##.##.##",
        "##.##.##.##",
        ".#.......#.",
        ".#.#####.#.",
        ".#.......#.",
        ".#########.",
        "...........",
    ],
    "chip": [
        "..#..#..#..",
        "..#..#..#..",
        "###########",
        "..#.....#..",
        "..#.###.#..",
        "###.###.###",
        "..#.###.#..",
        "..#.....#..",
        "###########",
        "..#..#..#..",
        "..#..#..#..",
    ],
}
