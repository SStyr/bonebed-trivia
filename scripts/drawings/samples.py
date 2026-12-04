"""First batch of creature drawings. Each function draws on the plate and returns its caption."""
from draw import ACCENT, FAR


def tyrannosaurus(p):
    p.limb([(312, 226), (298, 298), (282, 346), (304, 378)], [46, 28, 16], far=True, toes=[0, 15], toe_len=16)
    p.body([(70, 238, 1, 1), (150, 228, 9, 9), (240, 216, 22, 24), (320, 204, 38, 46), (400, 212, 44, 58),
            (466, 222, 36, 48), (510, 198, 26, 26), (540, 176, 32, 26), (596, 176, 30, 28), (648, 188, 22, 18),
            (688, 198, 7, 7)])
    p.limb([(338, 228), (372, 298), (344, 346), (370, 378)], [50, 30, 17], toes=[0, 15], toe_len=16)
    p.limb([(490, 252), (504, 272), (520, 268)], [8, 6], toes=[15, 45], toe_len=7)
    p.line([(586, 196), (632, 200), (684, 200)])
    p.line([(556, 186), (572, 202), (586, 196)], width=1.2)
    p.line([(596, 198), (600, 205), (608, 199), (613, 206), (621, 200), (626, 207), (634, 201), (639, 207), (647, 201),
            (652, 207), (660, 201), (665, 206), (673, 201)], width=1, smooth=False)
    p.eye(584, 168, 3.6)
    p.line([(570, 162), (584, 158), (598, 162)], width=1.4)
    p.stripes([[(380, 190), (395, 200), (405, 222)], [(420, 196), (432, 208), (440, 230)]])
    return dict(sci="Tyrannosaurus rex", when="Late Cretaceous, about 68 to 66 million years ago",
                facts="Western North America · About 12 m long",
                scale=(70, 392, 102, "2 m"))


def triceratops(p):
    p.limb([(492, 282), (484, 330), (478, 378)], [40, 30], far=True, toes=[0, 20], toe_len=10)
    p.limb([(318, 262), (324, 320), (306, 352), (316, 378)], [54, 34, 24], far=True, toes=[0, 20], toe_len=10)
    p.body([(90, 292, 1, 1), (160, 276, 11, 11), (250, 250, 30, 32), (330, 230, 50, 58), (430, 236, 52, 66),
            (510, 254, 44, 52), (560, 262, 32, 32)])
    # frill, head, horns and beak
    p.blob([(575, 250), (565, 200), (585, 150), (612, 132), (640, 160), (648, 210), (630, 262), (600, 274)])
    p.spikes([(634, 214, 690, 152, 7)], fill=FAR, layer="mid")
    p.blob([(590, 225), (630, 205), (680, 222), (712, 252), (718, 270), (700, 284), (655, 288), (605, 280)], fill="#d6c6a6")
    p.spikes([(648, 212, 704, 150, 8)], layer="mid")
    p.spikes([(700, 245, 712, 226, 6)], layer="mid")
    p.poly([(706, 258), (730, 274), (712, 290)], fill="#cbb994")
    p.eye(660, 228)
    p.line([(712, 282), (680, 286), (650, 284)], width=1.4)
    p.line([(585, 150), (600, 160), (612, 132)], width=1, color="#b9a785")
    p.limb([(514, 284), (524, 330), (520, 378)], [42, 32], toes=[0, 20], toe_len=10)
    p.limb([(344, 262), (374, 320), (354, 352), (366, 378)], [58, 36, 24], toes=[0, 20], toe_len=10)
    return dict(sci="Triceratops horridus", when="Late Cretaceous, about 68 to 66 million years ago",
                facts="Western North America · About 8 to 9 m long",
                scale=(70, 392, 70, "1 m"))


def stegosaurus(p):
    # plates: back row first (lighter), then front row
    back = [(204, 206, 186, 172, 11), (262, 176, 250, 118, 19), (330, 156, 334, 82, 26), (398, 162, 414, 96, 24),
            (458, 194, 480, 150, 16), (504, 232, 520, 204, 9)]
    front = [(232, 192, 214, 148, 15), (296, 164, 288, 96, 23), (364, 154, 372, 78, 27), (430, 176, 452, 116, 21),
             (482, 212, 502, 176, 13)]
    p.plates(back, fill=FAR)
    p.plates(front)
    p.spikes([(108, 246, 72, 206, 5), (128, 240, 100, 196, 5), (104, 250, 62, 240, 5), (124, 246, 88, 232, 5)])
    p.limb([(300, 215), (296, 290), (286, 340), (296, 378)], [44, 30, 22], far=True, toes=[0, 20], toe_len=9)
    p.limb([(458, 252), (452, 310), (446, 378)], [28, 22], far=True, toes=[0, 20], toe_len=8)
    p.body([(80, 252, 1, 1), (150, 242, 8, 8), (230, 216, 22, 24), (320, 182, 45, 55), (410, 196, 45, 58),
            (480, 236, 30, 38), (530, 262, 16, 16), (565, 275, 14, 12), (600, 283, 8, 7), (614, 287, 3, 3)])
    p.limb([(332, 215), (346, 290), (330, 340), (344, 378)], [48, 32, 22], toes=[0, 20], toe_len=9)
    p.limb([(482, 254), (488, 310), (482, 378)], [30, 23], toes=[0, 20], toe_len=8)
    p.eye(580, 272, 2.6)
    p.line([(586, 285), (612, 288)], width=1.2)
    return dict(sci="Stegosaurus stenops", when="Late Jurassic, about 155 to 145 million years ago",
                facts="Western United States · About 7 to 9 m long",
                scale=(70, 392, 75, "1 m"))


def brachiosaurus(p):
    p.limb([(470, 222), (468, 300), (460, 378)], [30, 24], far=True, toes=[0], toe_len=8)
    p.limb([(305, 262), (305, 320), (300, 378)], [34, 26], far=True, toes=[0], toe_len=8)
    p.body([(92, 302, 1, 1), (160, 284, 10, 10), (240, 256, 28, 30), (320, 238, 45, 55), (410, 216, 55, 62),
            (480, 190, 45, 52), (522, 148, 24, 26), (560, 100, 17, 17), (588, 64, 14, 14), (606, 48, 16, 11),
            (632, 52, 12, 9), (652, 58, 4, 4)])
    p.blob([(598, 40), (606, 28), (620, 30), (624, 42)], fill="#d6c6a6", width=1.6)
    p.limb([(492, 222), (502, 300), (497, 378)], [32, 24], toes=[0], toe_len=8)
    p.limb([(330, 262), (345, 320), (338, 378)], [36, 26], toes=[0], toe_len=8)
    p.eye(616, 46, 2.6)
    p.line([(626, 58), (650, 60)], width=1.2)
    p.stripes([[(500, 160), (515, 172)], [(530, 120), (545, 132)], [(556, 86), (570, 96)]])
    return dict(sci="Brachiosaurus altithorax", when="Late Jurassic, about 154 to 150 million years ago",
                facts="Western United States · About 18 to 22 m long",
                scale=(70, 392, 130, "5 m"))


def velociraptor(p):
    p.limb([(342, 240), (336, 300), (320, 345), (340, 378)], [32, 18, 10], far=True, toes=[0, 12], toe_len=12)
    p.blob([(436, 236), (468, 272), (502, 266), (506, 286), (470, 300), (440, 290), (428, 258)], fill=ACCENT, layer="back")
    p.body([(80, 200, 2, 2), (170, 206, 8, 8), (270, 214, 18, 18), (350, 220, 34, 42), (430, 228, 30, 36),
            (470, 205, 14, 14), (497, 176, 14, 12), (530, 170, 15, 13), (575, 176, 9, 7), (602, 179, 3, 3)])
    p.blob([(80, 200), (110, 188), (170, 194), (172, 220), (110, 214)], fill=ACCENT, layer="back")
    p.limb([(362, 238), (396, 300), (376, 345), (402, 378)], [36, 18, 10], toes=[0, 12], toe_len=12)
    p.line([(384, 372), (380, 358), (390, 350)], width=2.6)
    p.limb([(442, 240), (470, 275), (500, 266)], [9, 7], toes=[20, 50], toe_len=9, claws=True)
    p.eye(522, 166, 2.8)
    p.line([(540, 181), (598, 181)], width=1.3)
    p.stripes([[(300, 198), (310, 206)], [(330, 192), (340, 200)], [(360, 190), (370, 198)], [(390, 192), (400, 200)],
               [(420, 196), (430, 204)]])
    return dict(sci="Velociraptor mongoliensis", when="Late Cretaceous, about 75 to 71 million years ago",
                facts="Gobi Desert, Mongolia · About 2 m long, with feathers",
                scale=(70, 392, 105, "50 cm"))


def mosasaurus(p):
    p.blob([(340, 240), (370, 252), (380, 300), (350, 296)], fill=FAR, layer="back")
    p.blob([(480, 238), (512, 248), (530, 300), (496, 294)], fill=FAR, layer="back")
    p.blob([(76, 236), (110, 226), (130, 240), (104, 270), (84, 312), (74, 276)], fill=ACCENT, layer="back")
    p.body([(80, 236, 2, 2), (160, 226, 14, 14), (260, 214, 30, 32), (360, 206, 42, 46), (460, 206, 40, 42),
            (540, 202, 30, 28), (592, 197, 24, 22), (650, 201, 16, 12), (702, 207, 4, 4)])
    p.blob([(355, 240), (385, 252), (398, 306), (366, 302)])
    p.blob([(492, 238), (522, 248), (544, 304), (508, 298)])
    p.line([(598, 208), (650, 209), (700, 208)])
    p.line([(608, 208), (612, 214), (618, 209), (623, 215), (629, 209), (634, 215), (640, 209), (645, 214),
            (651, 209), (656, 214), (662, 209), (667, 213), (673, 209)], width=1, smooth=False)
    p.eye(612, 192, 3)
    p.stripes([[(260, 236), (360, 246), (470, 244), (540, 228)]])
    return dict(sci="Mosasaurus hoffmannii", when="Late Cretaceous, about 82 to 66 million years ago",
                facts="Seas of Europe and North America · Up to about 17 m long",
                scale=(70, 392, 107, "3 m"), sea=True)


SPECS = {
    "Tyrannosaurus": tyrannosaurus,
    "Triceratops": triceratops,
    "Stegosaurus": stegosaurus,
    "Brachiosaurus": brachiosaurus,
    "Velociraptor": velociraptor,
    "Mosasaurus": mosasaurus,
}
