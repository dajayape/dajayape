EMAIL = "dajayape@gmail.com"
LIVE_URL = "https://dajayape-profile.vercel.app"
LIVE_CARDS = ("heatmap", "stats")

SIGNATURE_BITS = "01000100"

ABOUT = [
    [
        "Yo, I'm Daffa Jaya Perkasa. I build the whole thing: web, mobile, AI,",
        "firmware, and the servers that keep it all alive.",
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
    ("robot", "AI Engineer"),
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
    "ai": [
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
    f"{title.replace('-', ' ').capitalize().replace('Devops', 'DevOps').replace('Ai', 'AI')}: {', '.join(label for _, label in tools)}"
    for title, tools in STACK.items()
)

LANGUAGE_TILES = [
    dict(x=20, y=24, width=152, height=212, shade=0, label="Python", share="60%", usage="AI, backend", texture="#@%&"),
    dict(x=176, y=24, width=176, height=119, shade=1, label="TypeScript", share="40%", usage="web apps", texture="<>/="),
    dict(x=176, y=147, width=176, height=89, shade=2, label="SQL", share="30%", usage="PostgreSQL", texture="$?>"),
    dict(x=356, y=24, width=165, height=68, shade=3, label="JavaScript", share="20%", usage="web", texture="+=x"),
    dict(x=356, y=96, width=165, height=68, shade=3, label="C++", share="20%", usage="firmware", texture="*+x"),
    dict(x=356, y=168, width=165, height=68, shade=3, label="Dart", share="20%", usage="Flutter", texture="<>/="),
]
TOP_LANGUAGES = "Languages by share of projects: " + ", ".join(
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
