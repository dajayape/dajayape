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
    ("robot", "ML Engineer"),
    ("chip", "Firmware Engineer"),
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
        ("html5", "HTML"),
        ("css3", "CSS"),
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
    "mobile": [
        ("flutter", "Flutter"),
        ("kotlin", "Kotlin"),
        ("swift", "Swift"),
        ("android", "Android"),
        ("sqlite", "SQLite"),
    ],
    "firmware": [
        ("espressif", "ESP32"),
        ("arduino", "Arduino"),
        ("platformio", "PlatformIO"),
        ("mqtt", "MQTT"),
        ("influxdb", "InfluxDB"),
    ],
    "devops": [
        ("docker", "Docker"),
        ("kubernetes", "Kubernetes"),
        ("terraform", "Terraform"),
        ("amazonwebservices", "AWS"),
        ("grafana", "Grafana"),
        ("githubactions", "Actions"),
        ("linux", "Linux"),
        ("nginx", "Nginx"),
        ("caddy", "Caddy"),
        ("redis", "Redis"),
        ("gnubash", "Bash"),
    ],
    "machine-learning": [
        ("pytorch", "PyTorch"),
        ("huggingface", "HuggingFace"),
        ("langchain", "LangChain"),
        ("scikitlearn", "scikit-learn"),
        ("pandas", "Pandas"),
        ("numpy", "NumPy"),
    ],
}
STACK_TEXT = "Stack. " + ". ".join(
    f"{title.capitalize()}: {', '.join(label for _, label in tools)}"
    for title, tools in STACK.items()
)

LANGUAGE_TILES = [
    dict(x=20, y=24, width=290, height=120, shade=0, label="Python", usage="ml, backend, data", texture="#@%&"),
    dict(x=20, y=148, width=150, height=88, shade=1, label="TypeScript", usage="web apps", texture="<>/="),
    dict(x=174, y=148, width=136, height=88, shade=2, label="JavaScript", usage="web", texture="+=x"),
    dict(x=314, y=24, width=101, height=108, shade=1, label="Go", usage="services", texture="*+x"),
    dict(x=419, y=24, width=102, height=108, shade=2, label="PHP", usage="laravel", texture="$?>"),
    dict(x=314, y=136, width=101, height=30, shade=3, label="Dart", usage="", texture=""),
    dict(x=419, y=136, width=102, height=30, shade=3, label="Kotlin", usage="", texture=""),
    dict(x=314, y=170, width=101, height=30, shade=4, label="Swift", usage="", texture=""),
    dict(x=419, y=170, width=102, height=30, shade=4, label="SQL", usage="", texture=""),
    dict(x=314, y=204, width=101, height=32, shade=4, label="C++", usage="", texture=""),
    dict(x=419, y=204, width=102, height=32, shade=4, label="Bash", usage="", texture=""),
]
TOP_LANGUAGES = "Languages: " + ", ".join(tile["label"] for tile in LANGUAGE_TILES)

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
