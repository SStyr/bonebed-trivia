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

# Creature images: freely licensed paleoart from Wikimedia Commons (see images/CREDITS.md).
IMAGES = json.loads((pathlib.Path(__file__).resolve().parent / "image_credits.json").read_text())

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

# Sample Apprentice and Paleontologist clues for the same six creatures.
# Apprentice: a step up from Novice. Clue 1 is about as hard as a mid-game Novice clue.
# Paleontologist: for keen dinosaur fans, not professionals. Who named it and when,
# where it was found, and some scientific terms, but no specimen numbers.
MORE_CLUES = {
    "Apprentice": {
        "Tyrannosaurus": [
            ("One of its most famous skeletons is nicknamed Sue.", W + "Sue_(dinosaur)"),
            ("Its eyes faced forward, giving it good depth perception, a bit like a hawk.", W + "Tyrannosaurus"),
            ("Its thick, banana-shaped teeth could crush bone, and bones with its bite marks have been found.", W + "Tyrannosaurus"),
            ("Some scientists once argued it was only a scavenger, but healed bite wounds on its prey show it also hunted.", W + "Tyrannosaurus"),
            ("Its skull was up to about 1.5 meters (5 feet) long.", W + "Tyrannosaurus"),
            ("It is the biggest and best-known member of the tyrannosaur family.", W + "Tyrannosaurus"),
            ("It lived in western North America at the very end of the Cretaceous, alongside Triceratops.", W + "Tyrannosaurus"),
            ("It had a huge head and strong back legs, but tiny arms with two fingers each.", W + "Tyrannosaurus"),
            ("It is often called the king of the dinosaurs.", W + "Tyrannosaurus"),
            ("Its species name, rex, is Latin for \"king\".", W + "Tyrannosaurus"),
        ],
        "Triceratops": [
            ("Its skull was one of the biggest of any land animal, up to about 2.5 meters (8 feet) long.", W + "Triceratops"),
            ("Its first fossil horns, found near Denver, were mistaken for those of a giant bison.", W + "Triceratops"),
            ("Unlike most horned dinosaurs, its frill was solid bone with no holes in it.", W + "Triceratops"),
            ("Some of its skulls show healed wounds from horn-locking fights with others of its kind.", W + "Triceratops"),
            ("It is the state fossil of South Dakota.", W + "Triceratops"),
            ("Its two brow horns could be about 1 meter (3 feet) long.", W + "Triceratops"),
            ("It was one of the last dinosaurs alive before the asteroid hit, and lived alongside Tyrannosaurus.", W + "Triceratops"),
            ("It had a beak like a parrot's and a big bony frill.", W + "Triceratops"),
            ("It had three horns on its face.", W + "Triceratops"),
            ("Its name means \"three-horned face\".", W + "Triceratops"),
        ],
        "Stegosaurus": [
            ("A skeleton of it nicknamed Apex sold at auction in 2024 for about $44.6 million, a record for a fossil.", W + "Stegosaurus"),
            ("Scientists once wrongly believed it had a second brain in its hips.", W + "Stegosaurus"),
            ("Its throat was protected by many small, pebble-like bones in its skin.", W + "Stegosaurus"),
            ("Its plates had grooves for blood vessels, so they may have been used for display or to control its temperature.", W + "Stegosaurus"),
            ("An Allosaurus neck bone has a hole that matches the shape of one of its tail spikes.", W + "Stegosaurus"),
            ("It is the state fossil of Colorado.", W + "Stegosaurus"),
            ("Its tail spikes are nicknamed the \"thagomizer\".", W + "Thagomizer"),
            ("It had a tiny head, and its back legs were much longer than its front legs.", W + "Stegosaurus"),
            ("It had two rows of large, flat plates along its back and spikes on its tail.", W + "Stegosaurus"),
            ("Its name means \"roofed lizard\".", W + "Stegosaurus"),
        ],
        "Velociraptor": [
            ("It weighed only about 15 to 20 kilograms (33 to 44 pounds), about as much as a medium-sized dog.", W + "Velociraptor"),
            ("A famous fossil called the Fighting Dinosaurs shows one locked in battle with a Protoceratops.", W + "Fighting_Dinosaurs"),
            ("Its arm bones have small bumps, called quill knobs, that show it had feathers.", W + "Velociraptor"),
            ("Its fossils were first found in Mongolia's Gobi Desert in the 1920s.", W + "Velociraptor"),
            ("It was a dromaeosaurid, part of a family of feathered meat-eaters closely related to birds.", W + "Velociraptor"),
            ("It had a large, curved claw on the second toe of each foot.", W + "Velociraptor"),
            ("The \"raptors\" in the Jurassic Park movies were much bigger than it really was.", W + "Velociraptor"),
            ("It was a turkey-sized, feathered meat-eater from Mongolia.", W + "Velociraptor"),
            ("It is often called a \"raptor\" for short.", W + "Velociraptor"),
            ("Its name means \"swift seizer\".", W + "Velociraptor"),
        ],
        "Brachiosaurus": [
            ("The famous mounted skeleton in Berlin's natural history museum once carried its name, but that animal is now called Giraffatitan.", W + "Giraffatitan"),
            ("Its first skeleton was found in 1900 near Grand Junction, Colorado.", W + "Brachiosaurus"),
            ("Unlike most long-necked dinosaurs, its front legs were longer than its back legs.", W + "Brachiosaurus"),
            ("A whole family of long-necked dinosaurs is named after it.", W + "Brachiosauridae"),
            ("Weight estimates for it range from about 28 to 58 metric tons.", W + "Brachiosaurus"),
            ("It could probably reach leaves about 9 meters (30 feet) above the ground.", W + "Brachiosaurus"),
            ("It was a giant sauropod that lived in North America about 154 million years ago.", W + "Brachiosaurus"),
            ("It is the first dinosaur the visitors see in the 1993 movie Jurassic Park.", W + "Brachiosaurus"),
            ("It was a giraffe-shaped, long-necked dinosaur whose back sloped down to its tail.", W + "Brachiosaurus"),
            ("Its name means \"arm lizard\".", W + "Brachiosaurus"),
        ],
        "Pterodactylus": [
            ("When its first fossil was studied in 1784, a scientist thought it might be a sea animal.", W + "Pterodactylus"),
            ("Many of its fossils are of young animals, which were once thought to be separate species.", W + "Pterodactylus"),
            ("A whole group of short-tailed pterosaurs is named after it.", W + "Pterodactyloidea"),
            ("It was the first flying reptile ever to be named, in 1809.", W + "Pterodactylus"),
            ("Its fossils come from Solnhofen, Germany, the same limestone where Archaeopteryx was found.", W + "Pterodactylus"),
            ("It had a long neck and a narrow skull with many small teeth.", W + "Pterodactylus"),
            ("It was small for a flying reptile, with wings about 1 meter (3 feet) across.", W + "Pterodactylus"),
            ("It was a short-tailed flying reptile from the Late Jurassic of Europe.", W + "Pterodactylus"),
            ("The everyday word \"pterodactyl\" comes from its name.", W + "Pterodactylus"),
            ("Its name means \"winged finger\".", W + "Pterodactylus"),
        ],
    },
    "Paleontologist": {
        "Tyrannosaurus": [
            ("Its bite force has been estimated at about 35,000 to 57,000 newtons.", W + "Tyrannosaurus"),
            ("Its species name was given by Henry Fairfield Osborn in 1905.", W + "Tyrannosaurus"),
            ("Its eyes faced forward more than in most large theropods, giving it good depth perception.", W + "Tyrannosaurus"),
            ("Barnum Brown of the American Museum of Natural History found its first partial skeletons in Montana in the early 1900s.", W + "Tyrannosaurus"),
            ("Some scientists once argued it was only a scavenger, but healed bite wounds on the bones of its prey show it also hunted.", W + "Tyrannosaurus"),
            ("Its skull was up to about 1.5 meters (5 feet) long, with large openings that kept it lighter.", W + "Tyrannosaurus"),
            ("Its fossils come from the Hell Creek Formation of Montana and similar rocks from the last few million years of the Cretaceous.", W + "Tyrannosaurus"),
            ("Adults weighed around 8 metric tons or more, heavier than an African elephant.", W + "Tyrannosaurus"),
            ("It was the top predator of western North America at the end of the Cretaceous, hunting animals like Triceratops and Edmontosaurus.", W + "Tyrannosaurus"),
            ("Its species name, rex, is Latin for \"king\".", W + "Tyrannosaurus"),
        ],
        "Triceratops": [
            ("Its first fossils, a pair of horns found near Denver in 1887, were mistaken for those of a giant bison.", W + "Triceratops"),
            ("Othniel Charles Marsh named it in 1889.", W + "Triceratops"),
            ("Some scientists have proposed that Torosaurus was just the fully grown adult form of it, an idea that is still debated.", W + "Torosaurus"),
            ("Its jaws held hundreds of teeth packed in columns, used to slice through tough plants.", W + "Triceratops"),
            ("It is one of the most common dinosaurs found in the Hell Creek Formation of Montana and the Dakotas.", W + "Triceratops"),
            ("Its two brow horns could be about 1 meter (3 feet) long.", W + "Triceratops"),
            ("It weighed around 6 to 12 metric tons, more than an elephant.", W + "Triceratops"),
            ("It was a ceratopsian, or horned dinosaur, from western North America at the very end of the Cretaceous.", W + "Triceratops"),
            ("It had a beak, a solid frill and three horns on its face.", W + "Triceratops"),
            ("Its name comes from Greek words meaning \"three\", \"horn\" and \"face\".", W + "Triceratops"),
        ],
        "Stegosaurus": [
            ("Othniel Charles Marsh named it in 1877, during the fossil rivalry known as the Bone Wars.", W + "Stegosaurus"),
            ("Its throat was protected by many small, pebble-like bones in its skin.", W + "Stegosaurus"),
            ("Its plates had grooves for blood vessels, so they may have helped control its temperature or been used for display.", W + "Stegosaurus"),
            ("Marsh first thought its plates lay flat over its back like roof tiles, which is how it got its name.", W + "Stegosaurus"),
            ("It usually had 17 plates, arranged in two staggered rows.", W + "Stegosaurus"),
            ("Its fossils come mainly from the Morrison Formation of the western United States.", W + "Stegosaurus"),
            ("It lived about 155 to 145 million years ago, at the same time as Allosaurus and Diplodocus.", W + "Stegosaurus"),
            ("It is the best-known member of the stegosaurs, a group of plated, spiked plant-eaters.", W + "Stegosaurus"),
            ("Its four tail spikes formed a weapon nicknamed the thagomizer.", W + "Thagomizer"),
            ("Its name means \"roofed lizard\".", W + "Stegosaurus"),
        ],
        "Velociraptor": [
            ("Henry Fairfield Osborn named it in 1924.", W + "Velociraptor"),
            ("Its skull was long and low, with a snout that curved slightly upward.", W + "Velociraptor"),
            ("Its fossils come from the Djadokhta Formation, rocks laid down in a sandy desert with dunes.", W + "Velociraptor"),
            ("It was a dromaeosaurid, part of a family of feathered meat-eaters closely related to birds.", W + "Velociraptor"),
            ("In the Fighting Dinosaurs fossil, its foot claw is lodged in the neck of a Protoceratops.", W + "Fighting_Dinosaurs"),
            ("It weighed only about 15 to 20 kilograms (33 to 44 pounds).", W + "Velociraptor"),
            ("Its type species, mongoliensis, is named after the country where it was found.", W + "Velociraptor"),
            ("The \"raptors\" in the Jurassic Park movies were sized more like its larger relative Deinonychus.", W + "Velociraptor"),
            ("It was a small, feathered dromaeosaurid from Mongolia, made famous by movies.", W + "Velociraptor"),
            ("Its name comes from Latin words meaning \"swift\" and \"seizer\".", W + "Velociraptor"),
        ],
        "Brachiosaurus": [
            ("Elmer Riggs of the Field Museum named it in 1903.", W + "Brachiosaurus"),
            ("For decades, the famous mounted skeleton in Berlin's natural history museum carried its name, but that animal is now called Giraffatitan.", W + "Giraffatitan"),
            ("Its upper arm bone was about as long as its thigh bone, unusual for a sauropod.", W + "Brachiosaurus"),
            ("A whole family of sauropods is named after it.", W + "Brachiosauridae"),
            ("Its first skeleton was found in the Morrison Formation of western Colorado.", W + "Brachiosaurus"),
            ("Weight estimates for it range from about 28 to 58 metric tons.", W + "Brachiosaurus"),
            ("It was a sauropod from North America that lived about 154 million years ago.", W + "Brachiosaurus"),
            ("It is the first dinosaur the visitors see in the 1993 movie Jurassic Park.", W + "Brachiosaurus"),
            ("It was a giant, giraffe-shaped sauropod with front legs longer than its back legs.", W + "Brachiosaurus"),
            ("Its name comes from Greek words meaning \"arm\" and \"lizard\".", W + "Brachiosaurus"),
        ],
        "Pterodactylus": [
            ("Cosimo Alessandro Collini described its first fossil in 1784.", W + "Pterodactylus"),
            ("The French scientist Georges Cuvier was the first to recognize it as a flying reptile.", W + "Pterodactylus"),
            ("Many of its fossils are of young animals, which were once thought to be separate species.", W + "Pterodactylus"),
            ("A whole group of short-tailed pterosaurs is named after it.", W + "Pterodactyloidea"),
            ("It probably hunted fish and other small animals along the shores of shallow lagoons.", W + "Pterodactylus"),
            ("Its fossils come from the Solnhofen limestone of Bavaria, Germany, about 150 million years old.", W + "Pterodactylus"),
            ("It had a long neck and a long, narrow skull with many small teeth.", W + "Pterodactylus"),
            ("It was a small, short-tailed pterosaur from the Late Jurassic of Europe.", W + "Pterodactylus"),
            ("The everyday word \"pterodactyl\" comes from its name.", W + "Pterodactylus"),
            ("Its name comes from Greek words meaning \"wing\" and \"finger\".", W + "Pterodactylus"),
        ],
    },
}

CREATURE_HEADERS = ["Creature", "Accepted spellings", "Group", "Period", "Fossils found in", "Lowest level", "Drawing file", "Drawing credit", "Description", "Image source"]
CLUE_HEADERS = ["Creature", "Level", "Clue number", "Clue text", "Source", "Checked?"]


def read_descriptions():
    """Reads scripts/descriptions.txt: "## Creature" headings, each followed by one line."""
    out, name = {}, None
    for line in (pathlib.Path(__file__).resolve().parent / "descriptions.txt").read_text().splitlines():
        line = line.strip()
        if line.startswith("## "):
            name = line[3:].strip()
        elif line and not line.startswith("#"):
            assert name and name not in out, ("description", name)
            out[name] = line
    return out


def creature_rows():
    descriptions = read_descriptions()
    assert set(descriptions) == {c[0] for c in CREATURES}, set(descriptions) ^ {c[0] for c in CREATURES}
    rows = []
    for name, alts, group, period, where, level in CREATURES:
        img = IMAGES[name]
        rows.append([name, alts, group, period, where, level, img["file"], img["credit"], descriptions[name], img["source"]])
    return rows


CLUE_FILES = [
    ("Novice", "novice.txt"),
    ("Apprentice", "apprentice.txt"),
    ("Paleontologist", "paleontologist-1.txt"),
    ("Paleontologist", "paleontologist-2.txt"),
]


def read_clue_file(path):
    """Reads a clue file: "## Creature" headings, each followed by 10 clue lines.
    A line may end with " @ Page_name" to give a different Wikipedia source page."""
    out, name = {}, None
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or (line.startswith("#") and not line.startswith("## ")):
            continue
        if line.startswith("## "):
            name = line[3:].strip()
            out[name] = []
            continue
        text, _, page = line.partition(" @ ")
        out[name].append((text.strip(), W + (page.strip() or name)))
    return out


def all_clues():
    """{level: {creature: [(text, source), ...]}}: the six samples first, then the clue files."""
    by_level = {"Novice": dict(CLUES), **{lvl: dict(c) for lvl, c in MORE_CLUES.items()}}
    folder = pathlib.Path(__file__).resolve().parent / "clues"
    for level, filename in CLUE_FILES:
        for name, clues in read_clue_file(folder / filename).items():
            assert name not in by_level[level], ("duplicate", level, name)
            by_level[level][name] = clues
    return by_level


def clue_rows():
    rows = []
    for level, creatures in all_clues().items():
        for name, clues in creatures.items():
            assert len(clues) == 10, (level, name, len(clues))
            for i, (text, src) in enumerate(clues, 1):
                rows.append([name, level, i, text, src, "No"])
    return rows


def check_coverage():
    """Every creature has clues for its lowest level and every level above it, and no others."""
    order = ["Novice", "Apprentice", "Paleontologist"]
    have = all_clues()
    for name, *_rest, lowest in CREATURES:
        for level in order:
            needed = order.index(level) >= order.index(lowest)
            assert (name in have[level]) == needed, (name, level, "needed" if needed else "not needed")


if __name__ == "__main__":
    import sys
    root = pathlib.Path(__file__).resolve().parent.parent
    assert len(CREATURES) == 50
    check_coverage()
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
