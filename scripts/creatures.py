# Source data for the first version of the content sheet.
# After the sheet is created, the sheet is the place to edit content;
# this file only seeds it and builds data/content.json (the backup copy).
import json, pathlib

W = "https://en.wikipedia.org/wiki/"

# name, accepted spellings, group, period, fossils found in, lowest level
CREATURES = [
    ("Herrerasaurus", "", "Dinosaur", "Late Triassic", "Argentina", "Paleontologist"),
    ("Eoraptor", "", "Dinosaur", "Late Triassic", "Argentina", "Paleontologist"),
    ("Coelophysis", "", "Dinosaur", "Late Triassic", "New Mexico, USA", "Apprentice"),
    ("Plateosaurus", "", "Dinosaur", "Late Triassic", "Germany", "Paleontologist"),
    ("Dilophosaurus", "", "Dinosaur", "Early Jurassic", "Arizona, USA", "Novice"),
    ("Cryolophosaurus", "", "Dinosaur", "Early Jurassic", "Antarctica", "Paleontologist"),
    ("Megalosaurus", "", "Dinosaur", "Middle Jurassic", "England", "Apprentice"),
    ("Allosaurus", "", "Dinosaur", "Late Jurassic", "USA", "Novice"),
    ("Stegosaurus", "", "Dinosaur", "Late Jurassic", "USA", "Novice"),
    ("Brachiosaurus", "", "Dinosaur", "Late Jurassic", "USA", "Novice"),
    ("Diplodocus", "", "Dinosaur", "Late Jurassic", "USA", "Novice"),
    ("Apatosaurus", "Brontosaurus", "Dinosaur", "Late Jurassic", "USA", "Novice"),
    ("Ceratosaurus", "", "Dinosaur", "Late Jurassic", "USA", "Paleontologist"),
    ("Archaeopteryx", "Archeopteryx", "Dinosaur", "Late Jurassic", "Germany", "Novice"),
    ("Compsognathus", "", "Dinosaur", "Late Jurassic", "Germany, France", "Apprentice"),
    ("Mamenchisaurus", "", "Dinosaur", "Late Jurassic", "China", "Paleontologist"),
    ("Kentrosaurus", "", "Dinosaur", "Late Jurassic", "Tanzania", "Paleontologist"),
    ("Iguanodon", "", "Dinosaur", "Early Cretaceous", "Belgium, England", "Novice"),
    ("Baryonyx", "", "Dinosaur", "Early Cretaceous", "England", "Apprentice"),
    ("Deinonychus", "", "Dinosaur", "Early Cretaceous", "USA", "Apprentice"),
    ("Microraptor", "", "Dinosaur", "Early Cretaceous", "China", "Paleontologist"),
    ("Muttaburrasaurus", "", "Dinosaur", "Early Cretaceous", "Australia", "Paleontologist"),
    ("Tyrannosaurus", "Tyrannosaurus rex, T. rex, T-rex, T rex, Trex", "Dinosaur", "Late Cretaceous", "USA, Canada", "Novice"),
    ("Triceratops", "", "Dinosaur", "Late Cretaceous", "USA, Canada", "Novice"),
    ("Ankylosaurus", "", "Dinosaur", "Late Cretaceous", "USA, Canada", "Novice"),
    ("Parasaurolophus", "", "Dinosaur", "Late Cretaceous", "Canada, USA", "Novice"),
    ("Edmontosaurus", "", "Dinosaur", "Late Cretaceous", "Canada, USA", "Apprentice"),
    ("Styracosaurus", "", "Dinosaur", "Late Cretaceous", "Canada", "Apprentice"),
    ("Pachycephalosaurus", "", "Dinosaur", "Late Cretaceous", "USA", "Novice"),
    ("Maiasaura", "", "Dinosaur", "Late Cretaceous", "Montana, USA", "Paleontologist"),
    ("Velociraptor", "Raptor", "Dinosaur", "Late Cretaceous", "Mongolia", "Novice"),
    ("Protoceratops", "", "Dinosaur", "Late Cretaceous", "Mongolia", "Apprentice"),
    ("Oviraptor", "", "Dinosaur", "Late Cretaceous", "Mongolia", "Apprentice"),
    ("Gallimimus", "", "Dinosaur", "Late Cretaceous", "Mongolia", "Apprentice"),
    ("Therizinosaurus", "", "Dinosaur", "Late Cretaceous", "Mongolia", "Apprentice"),
    ("Spinosaurus", "", "Dinosaur", "Late Cretaceous", "Egypt, Morocco", "Novice"),
    ("Giganotosaurus", "", "Dinosaur", "Late Cretaceous", "Argentina", "Novice"),
    ("Carnotaurus", "", "Dinosaur", "Late Cretaceous", "Argentina", "Apprentice"),
    ("Argentinosaurus", "", "Dinosaur", "Late Cretaceous", "Argentina", "Apprentice"),
    ("Majungasaurus", "", "Dinosaur", "Late Cretaceous", "Madagascar", "Paleontologist"),
    ("Dimorphodon", "", "Pterosaur", "Early Jurassic", "England", "Paleontologist"),
    ("Pterodactylus", "Pterodactyl", "Pterosaur", "Late Jurassic", "Germany", "Novice"),
    ("Pteranodon", "", "Pterosaur", "Late Cretaceous", "Kansas, USA", "Novice"),
    ("Quetzalcoatlus", "", "Pterosaur", "Late Cretaceous", "Texas, USA", "Apprentice"),
    ("Ichthyosaurus", "", "Marine reptile", "Early Jurassic", "England", "Apprentice"),
    ("Plesiosaurus", "", "Marine reptile", "Early Jurassic", "England", "Novice"),
    ("Liopleurodon", "", "Marine reptile", "Middle Jurassic", "England, France", "Apprentice"),
    ("Elasmosaurus", "", "Marine reptile", "Late Cretaceous", "Kansas, USA", "Paleontologist"),
    ("Mosasaurus", "", "Marine reptile", "Late Cretaceous", "Netherlands", "Novice"),
    ("Deinosuchus", "", "Crocodile relative", "Late Cretaceous", "USA, Mexico", "Paleontologist"),
]

DRAWINGS = {"Pterodactylus": "pterodactylus.svg"}

# Sample clues (Novice level) for six creatures. Clue 1 is the hardest, clue 10 the easiest.
CLUES = {
    "Tyrannosaurus": [
        ("It lived at the very end of the age of dinosaurs, about 68 to 66 million years ago.", W + "Tyrannosaurus"),
        ("It was a meat-eater.", W + "Tyrannosaurus"),
        ("Its fossils have been found in western North America.", W + "Tyrannosaurus"),
        ("It walked on two strong back legs.", W + "Tyrannosaurus"),
        ("It was one of the biggest meat-eating dinosaurs, about 12 meters (40 feet) long.", W + "Tyrannosaurus"),
        ("Its biggest teeth, including the root, were about 30 centimeters (1 foot) long.", W + "Tyrannosaurus"),
        ("It had a huge head and one of the strongest bites of any land animal ever.", W + "Tyrannosaurus"),
        ("Its arms were tiny, with just two fingers on each hand.", W + "Tyrannosaurus"),
        ("A famous skeleton of this dinosaur, nicknamed Sue, is at the Field Museum in Chicago.", W + "Sue_(dinosaur)"),
        ("Its name means \"tyrant lizard king\", and many people call it by a short nickname.", W + "Tyrannosaurus"),
    ],
    "Triceratops": [
        ("It lived at the very end of the age of dinosaurs, about 68 to 66 million years ago.", W + "Triceratops"),
        ("It was a plant-eater.", W + "Triceratops"),
        ("Its fossils have been found in the western United States and Canada.", W + "Triceratops"),
        ("It walked on four sturdy legs.", W + "Triceratops"),
        ("It was about 8 to 9 meters (26 to 30 feet) long, about as long as a school bus.", W + "Triceratops"),
        ("It had a beak at the front of its mouth, a bit like a parrot's.", W + "Triceratops"),
        ("It lived in the same time and place as Tyrannosaurus, which probably hunted it.", W + "Triceratops"),
        ("It had a big, solid, bony frill at the back of its head.", W + "Triceratops"),
        ("It had three horns on its face: two long ones above its eyes and a short one on its nose.", W + "Triceratops"),
        ("Its name means \"three-horned face\".", W + "Triceratops"),
    ],
    "Stegosaurus": [
        ("It lived in the Late Jurassic, about 155 to 145 million years ago.", W + "Stegosaurus"),
        ("It was a plant-eater.", W + "Stegosaurus"),
        ("Its fossils have been found mostly in the western United States, and also in Portugal.", W + "Stegosaurus"),
        ("It walked on four legs, and its back legs were much longer than its front legs.", W + "Stegosaurus"),
        ("The biggest ones were about 9 meters (30 feet) long.", W + "Stegosaurus"),
        ("It had a very small head for such a big body.", W + "Stegosaurus"),
        ("Its tail ended in four long, sharp spikes, which it probably swung at attackers.", W + "Stegosaurus"),
        ("Its tail spikes are nicknamed the \"thagomizer\", a word that started in a newspaper cartoon.", W + "Thagomizer"),
        ("It had two rows of large, flat, upright plates along its back.", W + "Stegosaurus"),
        ("Its name means \"roofed lizard\".", W + "Stegosaurus"),
    ],
    "Velociraptor": [
        ("It lived in the Late Cretaceous, about 75 to 71 million years ago.", W + "Velociraptor"),
        ("It was a meat-eater.", W + "Velociraptor"),
        ("Its fossils have been found in Mongolia and China.", W + "Velociraptor"),
        ("It walked on two legs.", W + "Velociraptor"),
        ("It was about the size of a turkey, up to about 2 meters (6.5 feet) long including its long tail.", W + "Velociraptor"),
        ("It had feathers. Its arm bones have small bumps where big feathers were attached.", W + "Velociraptor"),
        ("It had a large, curved claw on the second toe of each foot.", W + "Velociraptor"),
        ("A famous fossil shows one locked in a fight with a Protoceratops.", W + "Fighting_Dinosaurs"),
        ("Movies made it look much bigger, and scaly instead of feathered.", W + "Velociraptor"),
        ("Its name means \"swift seizer\", and it is often called a raptor for short.", W + "Velociraptor"),
    ],
    "Brachiosaurus": [
        ("It lived in the Late Jurassic, about 154 million years ago.", W + "Brachiosaurus"),
        ("It was a plant-eater.", W + "Brachiosaurus"),
        ("Its fossils have been found in the western United States.", W + "Brachiosaurus"),
        ("It walked on four legs.", W + "Brachiosaurus"),
        ("It was one of the biggest land animals ever, about 18 to 22 meters (60 to 72 feet) long.", W + "Brachiosaurus"),
        ("It had a very long neck and could reach leaves high up in the trees.", W + "Brachiosaurus"),
        ("Unlike most long-necked dinosaurs, its front legs were longer than its back legs.", W + "Brachiosaurus"),
        ("Its back sloped down from its shoulders to its tail, a bit like a giraffe's.", W + "Brachiosaurus"),
        ("It is one of the most famous long-necked dinosaurs, often shown eating from treetops.", W + "Brachiosaurus"),
        ("Its name means \"arm lizard\", because of its long front legs.", W + "Brachiosaurus"),
    ],
    "Pterodactylus": [
        ("It lived in the Late Jurassic, about 150 million years ago.", W + "Pterodactylus"),
        ("It ate small animals, probably including fish.", W + "Pterodactylus"),
        ("Its fossils come from limestone quarries in southern Germany.", W + "Pterodactylus"),
        ("It was a flying reptile, not a dinosaur.", W + "Pterodactylus"),
        ("Its wings were made of skin, stretched from one very long finger on each hand down to its legs.", W + "Pterosaur"),
        ("The biggest adults had wings about 1 meter (3 feet) across.", W + "Pterodactylus"),
        ("It had long, narrow jaws filled with small, pointed teeth.", W + "Pterodactylus"),
        ("It was the first flying reptile ever to be named, in 1809.", W + "Pterodactylus"),
        ("A shortened form of its name is often used, incorrectly, for any flying reptile from the age of dinosaurs.", W + "Pterodactylus"),
        ("Its name means \"winged finger\".", W + "Pterodactylus"),
    ],
}

CREATURE_HEADERS = ["Creature", "Accepted spellings", "Group", "Period", "Fossils found in", "Lowest level", "Drawing file", "Drawing credit"]
CLUE_HEADERS = ["Creature", "Level", "Clue number", "Clue text", "Source", "Checked?"]


def creature_rows():
    rows = []
    for name, alts, group, period, where, level in CREATURES:
        f = DRAWINGS.get(name, "")
        rows.append([name, alts, group, period, where, level, f, "Original drawing, Bonebed Trivia" if f else ""])
    return rows


def clue_rows():
    rows = []
    for name, clues in CLUES.items():
        for i, (text, src) in enumerate(clues, 1):
            rows.append([name, "Novice", i, text, src, "No"])
    return rows


if __name__ == "__main__":
    import sys
    root = pathlib.Path(__file__).resolve().parent.parent
    assert len(CREATURES) == 50
    content = {
        "creatures": [dict(zip(CREATURE_HEADERS, r)) for r in creature_rows()],
        "clues": [dict(zip(CLUE_HEADERS, r)) for r in clue_rows()],
    }
    (root / "data" / "content.json").write_text(json.dumps(content, indent=1, ensure_ascii=False) + "\n")
    if "--sheet" in sys.argv:
        out = pathlib.Path(sys.argv[sys.argv.index("--sheet") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "creatures.json").write_text(json.dumps([CREATURE_HEADERS] + creature_rows(), ensure_ascii=False))
        (out / "clues.json").write_text(json.dumps([CLUE_HEADERS] + clue_rows(), ensure_ascii=False))
    print(len(content["creatures"]), "creatures,", len(content["clues"]), "clues")
