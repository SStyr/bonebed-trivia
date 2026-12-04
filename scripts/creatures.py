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

# Sample clues (Novice level) for six creatures.
# Rule: every clue, even clue 1, is specific enough to point to this creature for someone who knows the fact.
# Clue 1 is the least familiar fact and clue 10 the best known, so guessing gets easier as clues are added.
CLUES = {
    "Tyrannosaurus": [
        ("Each of its tiny arms had only two clawed fingers.", W + "Tyrannosaurus"),
        ("Its teeth were thick and rounded, a bit like bananas, and strong enough to crush bone.", W + "Tyrannosaurus"),
        ("A skeleton of it nicknamed Stan sold at auction in 2020 for about $32 million, a record for a fossil at the time.", W + "Stan_(dinosaur)"),
        ("A famous skeleton of it, nicknamed Sue, is at the Field Museum in Chicago.", W + "Sue_(dinosaur)"),
        ("It had one of the strongest bites of any land animal that ever lived.", W + "Tyrannosaurus"),
        ("It was the biggest meat-eater in North America at the very end of the age of dinosaurs, about 12 meters (40 feet) long.", W + "Tyrannosaurus"),
        ("It lived alongside Triceratops and probably hunted it.", W + "Tyrannosaurus"),
        ("It walked on two huge back legs and had a giant head but very small arms.", W + "Tyrannosaurus"),
        ("It is often called the king of the dinosaurs.", W + "Tyrannosaurus"),
        ("Its name means \"tyrant lizard king\", and many people call it by a short nickname.", W + "Tyrannosaurus"),
    ],
    "Triceratops": [
        ("Its bony neck frill was solid, without the big holes that most horned dinosaurs had in theirs.", W + "Triceratops"),
        ("Some of its skulls have healed wounds that match the horn tips of others of its kind, so they probably locked horns.", W + "Triceratops"),
        ("Its skull was one of the biggest of any land animal, up to about 2.5 meters (8 feet) long.", W + "Triceratops"),
        ("It is the state fossil of South Dakota and the state dinosaur of Wyoming.", W + "Triceratops"),
        ("It was one of the last dinosaurs alive before the asteroid hit, and it lived alongside Tyrannosaurus.", W + "Triceratops"),
        ("It was one of the biggest horned dinosaurs, about 8 to 9 meters (26 to 30 feet) long, as long as a school bus.", W + "Triceratops"),
        ("It had a beak like a parrot's and a big bony frill at the back of its head.", W + "Triceratops"),
        ("It probably defended itself from Tyrannosaurus with the horns on its face.", W + "Triceratops"),
        ("It had three horns on its face: two long ones above its eyes and a short one on its nose.", W + "Triceratops"),
        ("Its name means \"three-horned face\".", W + "Triceratops"),
    ],
    "Stegosaurus": [
        ("Scientists once wrongly believed it had a second brain in its hips.", W + "Stegosaurus"),
        ("A neck bone of an Allosaurus was found with a hole that matches the shape of one of its tail spikes.", W + "Stegosaurus"),
        ("Its tail spikes are nicknamed the \"thagomizer\", a word that started in a newspaper cartoon.", W + "Thagomizer"),
        ("The most complete skeleton of it, nicknamed Sophie, is at the Natural History Museum in London.", W + "Stegosaurus"),
        ("It is the state fossil of Colorado.", W + "Stegosaurus"),
        ("Its back legs were much longer than its front legs, so its back arched high over its hips while its tiny head stayed low.", W + "Stegosaurus"),
        ("Its tail ended in four long, sharp spikes, which it probably swung at attackers.", W + "Stegosaurus"),
        ("It had two rows of large, flat, upright plates along its back.", W + "Stegosaurus"),
        ("It is the most famous dinosaur with plates on its back and spikes on its tail.", W + "Stegosaurus"),
        ("Its name means \"roofed lizard\".", W + "Stegosaurus"),
    ],
    "Velociraptor": [
        ("Its arm bones have small bumps, called quill knobs, that show where big feathers were attached.", W + "Velociraptor"),
        ("A famous fossil found in Mongolia in 1971, called the Fighting Dinosaurs, shows one locked in battle with a Protoceratops.", W + "Fighting_Dinosaurs"),
        ("Its fossils were first found in 1923 in Mongolia's Gobi Desert, by a team from the American Museum of Natural History.", W + "Velociraptor"),
        ("It was a feathered meat-eater about the size of a turkey, up to about 2 meters (6.5 feet) long including its tail.", W + "Velociraptor"),
        ("It had a large, curved claw on the second toe of each foot, which it held up off the ground as it walked.", W + "Velociraptor"),
        ("It had feathers, even though it could not fly.", W + "Velociraptor"),
        ("In the Jurassic Park movies it was shown much bigger than it really was, and without feathers.", W + "Velociraptor"),
        ("It is the best-known of the fast, clever-looking meat-eaters with a sickle-shaped claw on each foot.", W + "Velociraptor"),
        ("Its name is often shortened to \"raptor\".", W + "Velociraptor"),
        ("Its name means \"swift seizer\".", W + "Velociraptor"),
    ],
    "Brachiosaurus": [
        ("Its first skeleton was found in 1900 near Grand Junction, Colorado.", W + "Brachiosaurus"),
        ("A huge relative from Tanzania, in Africa, was once thought to be the same animal but now has its own name, Giraffatitan.", W + "Giraffatitan"),
        ("Unlike most long-necked dinosaurs, its front legs were longer than its back legs.", W + "Brachiosaurus"),
        ("Its shoulders were so high that its back sloped down to its tail, a bit like a giraffe's.", W + "Brachiosaurus"),
        ("It probably held its neck upright and could reach leaves about 9 meters (30 feet) above the ground.", W + "Brachiosaurus"),
        ("It was one of the biggest land animals ever, about 18 to 22 meters (60 to 72 feet) long.", W + "Brachiosaurus"),
        ("It was a giant, giraffe-shaped plant-eater that lived in North America in the Late Jurassic.", W + "Brachiosaurus"),
        ("In the first Jurassic Park movie, one rears up on its back legs to eat from a tall tree.", W + "Brachiosaurus"),
        ("It is one of the most famous long-necked dinosaurs, often shown eating from treetops.", W + "Brachiosaurus"),
        ("Its name means \"arm lizard\", because of its long front legs.", W + "Brachiosaurus"),
    ],
    "Pterodactylus": [
        ("When its first fossil was studied in 1784, a scientist thought it might be a sea animal that used its long arms as flippers.", W + "Pterodactylus"),
        ("It was the first flying reptile ever to be named, in 1809.", W + "Pterodactylus"),
        ("Its fossils come from the fine limestone of Solnhofen, Germany, the same rocks where Archaeopteryx was found.", W + "Pterodactylus"),
        ("Some very well-preserved fossils show a low crest of soft tissue on top of its head.", W + "Pterodactylus"),
        ("It had a long, narrow head with about 90 small, pointed teeth.", W + "Pterodactylus"),
        ("It was small for a flying reptile: the biggest adults had wings about 1 meter (3 feet) across.", W + "Pterodactylus"),
        ("It was a flying reptile with a short tail that lived in Europe in the Late Jurassic.", W + "Pterodactylus"),
        ("It was not a dinosaur, but a flying reptile with wings of skin stretched from one very long finger on each hand.", W + "Pterosaur"),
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
