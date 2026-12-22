EMAIL = "dajayape@gmail.com"
LIVE_URL = "https://dajayape-readme.vercel.app"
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
    ("code", "Fullstack Developer"),
    ("phone", "Mobile Developer"),
    ("server", "DevOps Engineer"),
    ("chip", "Machine Learning Engineer"),
]

STACK = {
    "languages": [
        ("typescript", "TypeScript"),
        ("javascript", "JavaScript"),
        ("python", "Python"),
        ("go", "Go"),
        ("dart", "Dart"),
        ("php", "PHP"),
        ("cplusplus", "C++"),
    ],
    "fullstack": [
        ("react", "React"),
        ("nextdotjs", "Next.js"),
        ("nodedotjs", "Node.js"),
        ("tailwindcss", "Tailwind"),
        ("laravel", "Laravel"),
        ("fastapi", "FastAPI"),
        ("postgresql", "PostgreSQL"),
    ],
    "mobile & iot": [
        ("flutter", "Flutter"),
        ("android", "Android"),
        ("sqlite", "SQLite"),
        ("mqtt", "MQTT"),
        ("influxdb", "InfluxDB"),
        ("espressif", "ESP32"),
        ("platformio", "PlatformIO"),
    ],
    "devops": [
        ("docker", "Docker"),
        ("githubactions", "Actions"),
        ("linux", "Linux"),
        ("nginx", "Nginx"),
        ("caddy", "Caddy"),
        ("redis", "Redis"),
        ("gnubash", "Bash"),
    ],
    "machine learning": [
        ("pytorch", "PyTorch"),
        ("huggingface", "HuggingFace"),
        ("scikitlearn", "scikit-learn"),
        ("pandas", "Pandas"),
        ("numpy", "NumPy"),
    ],
}
LEARNING_TITLE = "learning next"
LEARNING = [
    ("kubernetes", "Kubernetes"),
    ("terraform", "Terraform"),
    ("amazonwebservices", "AWS"),
    ("langchain", "LangChain"),
    ("grafana", "Grafana"),
    ("kotlin", "Kotlin"),
    ("swift", "Swift"),
]
STACK_TEXT = "Stack. " + ". ".join(
    f"{title.capitalize()}: {', '.join(label for _, label in tools)}"
    for title, tools in [*STACK.items(), (LEARNING_TITLE, LEARNING)]
)

LANGUAGE_TILES = [
    dict(x=20, y=24, width=290, height=120, shade=0, label="Python", share="33%", texture="#@%&"),
    dict(x=20, y=148, width=290, height=88, shade=1, label="TypeScript", share="26%", texture="<>/="),
    dict(x=314, y=24, width=207, height=108, shade=2, label="PHP", share="21%", texture="$?>"),
    dict(x=314, y=136, width=116, height=100, shade=3, label="Dart", share="11%", texture="*+x"),
    dict(x=434, y=136, width=87, height=22, shade=4, label="JS 3%", share="", texture=""),
    dict(x=434, y=162, width=87, height=22, shade=4, label="C++ 3%", share="", texture=""),
    dict(x=434, y=188, width=87, height=22, shade=4, label="Go 1%", share="", texture=""),
    dict(x=434, y=214, width=87, height=22, shade=4, label="etc 2%", share="", texture=""),
]
TOP_LANGUAGES = "Top languages: Python, TypeScript, PHP, Dart"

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
