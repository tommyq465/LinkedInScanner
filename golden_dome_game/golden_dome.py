#!/usr/bin/env python3
"""
ESCAPE TO THE GOLDEN DOME
A tiny text adventure.

It's 5:30 AM. The ghost of Father Hesburgh is drifting across campus,
rounding up students for 6 AM mass at the Log Chapel. Reach the top of the
Golden Dome before he finds you.

Each turn, pick one of four directions: Left, Right, Up or Down.
Pick wrong three times and the ghost catches you.
"""

import sys

MAX_STRIKES = 3

DIRECTIONS = {
    "l": "left", "left": "left",
    "r": "right", "right": "right",
    "u": "up", "up": "up",
    "d": "down", "down": "down",
}

# Each scene: a description (with a hint), the correct direction, what happens
# when you choose it, and a message for each wrong direction.
SCENES = [
    {
        "title": "Your Dorm Room, Third Floor",
        "text": (
            "Your alarm never went off. Through the window you see a faint glow\n"
            "drifting across North Quad... and you hear someone humming the Alma Mater.\n"
            "The stairwell at the end of the hall spirals toward the ground floor."
        ),
        "correct": "down",
        "success": "You fly down three flights of stairs and burst out the front door.",
        "wrong": {
            "left": "You duck into your roommate's closet. It smells awful. A cold breeze tells you that you were spotted.",
            "right": "You walk into the bathroom and stare at yourself in the mirror. Somewhere behind you, a ghost clears his throat.",
            "up": "You climb to the roof access. It's locked. The humming gets louder.",
        },
    },
    {
        "title": "North Quad",
        "text": (
            "The quad is foggy and silent. To your left, the glow drifts near the\n"
            "dining hall. To your right, the spires of the Basilica rise above the trees."
        ),
        "correct": "right",
        "success": "You sprint toward the spires, keeping to the shadows of the trees.",
        "wrong": {
            "left": "You head for the dining hall. It's closed, and the glow is sitting right outside. Very close call.",
            "up": "You climb a tree. You are not a squirrel, and the ghost can see you just fine.",
            "down": "You lie face down in the grass and hope for the best. The fog grows colder around you.",
        },
    },
    {
        "title": "The Grotto",
        "text": (
            "Hundreds of candles flicker in the stone grotto. To your left, a path\n"
            "slopes toward St. Mary's Lake... and the Log Chapel. Stone steps climb\n"
            "the hill toward the Basilica."
        ),
        "correct": "up",
        "success": "You take the steps two at a time, leaving the lake and the chapel behind.",
        "wrong": {
            "left": "You jog toward the lake. The Log Chapel's door creaks open by itself. NOPE.",
            "right": "You wander into the bushes and get tangled in thorns. You hear a soft 'Bless you, child.'",
            "down": "You kneel to light a candle. Nice gesture, but you've lost precious time.",
        },
    },
    {
        "title": "Outside the Basilica of the Sacred Heart",
        "text": (
            "The Basilica bells are silent, for now. Gold gleams through the fog\n"
            "to your right, around the corner of the building."
        ),
        "correct": "right",
        "success": "You round the corner, and there it is: the Main Building, crowned in gold.",
        "wrong": {
            "left": "You circle the wrong way and end up behind the Basilica. The ghost is reading a prayer book here. He looks up.",
            "up": "You try climbing the Basilica wall. Bold. Ineffective. Loud.",
            "down": "You hide in a window well. A pair of glowing shoes stops right above you.",
        },
    },
    {
        "title": "The Front Steps of the Main Building",
        "text": (
            "The grand front steps rise before you. Everyone knows the tradition:\n"
            "walk up those steps before graduation and you'll never graduate.\n"
            "Below the steps is the ground-floor entrance."
        ),
        "correct": "down",
        "success": "You respect tradition and slip in through the ground-floor door. Smart.",
        "wrong": {
            "up": "You march up the front steps. Somewhere, your diploma bursts into flames. The ghost shakes his head sadly.",
            "left": "You run along the side of the building into a locked door. The fog follows you.",
            "right": "You wander toward South Quad. Wrong way, and the glow is coming from there too.",
        },
    },
    {
        "title": "The Rotunda",
        "text": (
            "You stand beneath the rotunda. Painted murals stretch above you, and a\n"
            "staircase spirals up toward the dome. The ghost's humming echoes from below."
        ),
        "correct": "up",
        "success": "You race up the spiral staircase, higher and higher.",
        "wrong": {
            "left": "You duck into the Registrar's Office. The ghost is already there, filling out a mass sign-up sheet.",
            "right": "You hide in a broom closet. A mop falls on your head. The humming stops right outside the door.",
            "down": "You head back down toward the humming. Why would you do that?",
        },
    },
    {
        "title": "The Top of the Staircase",
        "text": (
            "A narrow maintenance ladder leads to a hatch above. Sunrise glows\n"
            "golden through the cracks. Footsteps echo up the stairs behind you."
        ),
        "correct": "up",
        "success": None,  # final scene; the win message handles it
        "wrong": {
            "left": "You step onto a ledge and freeze. Heights. The footsteps get closer.",
            "right": "You open a dusty cabinet full of old football programs. Fascinating, but not now.",
            "down": "You look down the stairwell and lock eyes with a glowing figure. Go UP!",
        },
    },
]


def ask_direction():
    """Prompt until the player types a valid direction. Returns None on quit."""
    while True:
        try:
            choice = input("\nWhich way? [L]eft, [R]ight, [U]p, [D]own (or Q to quit): ")
        except EOFError:
            return None
        choice = choice.strip().lower()
        if choice in ("q", "quit"):
            return None
        if choice in DIRECTIONS:
            return DIRECTIONS[choice]
        print("The ghost doesn't wait for typos. Choose L, R, U or D.")


def ghost_meter(strikes):
    return "Ghost proximity: " + "👻" * strikes + "·" * (MAX_STRIKES - strikes)


def caught():
    print(
        "\n" + "=" * 60 + "\n"
        "A cold hand rests gently on your shoulder.\n\n"
        "  \"Good morning, my child,\" says the ghost of Father Hesburgh.\n"
        "  \"Mass starts in fifteen minutes. I saved you a seat.\"\n\n"
        "You spend the sunrise in the front pew of the Log Chapel.\n"
        "*** GAME OVER: 6 AM MASS ***\n" + "=" * 60
    )


def victory():
    print(
        "\n" + "=" * 60 + "\n"
        "You push open the hatch and climb out beside Mary atop the Golden Dome.\n"
        "The sun rises over campus as the Basilica bells ring six o'clock.\n\n"
        "Far below, a faint glowing figure looks up, chuckles, and tips\n"
        "his hat. \"Next Sunday, then.\" He fades into the morning fog.\n\n"
        "*** YOU WIN! YOU REACHED THE GOLDEN DOME! ***\n" + "=" * 60
    )


def play():
    print(
        "=" * 60 + "\n"
        "              ESCAPE TO THE GOLDEN DOME\n" + "=" * 60 + "\n"
        "It's 5:30 AM. The ghost of Father Hesburgh is looking for students\n"
        "to bring to 6 AM mass at the Log Chapel. Your only refuge: the top\n"
        "of the Golden Dome. Choose your path wisely. Three wrong moves and\n"
        "he's got you."
    )

    strikes = 0
    scene_index = 0

    while scene_index < len(SCENES):
        scene = SCENES[scene_index]
        print(f"\n--- {scene['title']} ---  ({ghost_meter(strikes)})")
        print(scene["text"])

        direction = ask_direction()
        if direction is None:
            print("\nYou give up and go back to bed. The ghost tucks you in. Goodbye!")
            return False

        if direction == scene["correct"]:
            if scene["success"]:
                print("\n" + scene["success"])
            scene_index += 1
        else:
            strikes += 1
            print("\n" + scene["wrong"][direction])
            if strikes >= MAX_STRIKES:
                caught()
                return False
            print(f"The ghost is getting closer... ({MAX_STRIKES - strikes} mistake(s) left)")

    victory()
    return True


def main():
    while True:
        play()
        try:
            again = input("\nPlay again? (y/n): ").strip().lower()
        except EOFError:
            break
        if again not in ("y", "yes"):
            print("Go Irish! ☘️")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nYou flee the game. Go Irish! ☘️")
        sys.exit(0)
