"""Builds the timed 16:9 script for "What If You Were Born as Doctor Doom?".
Timing = word count at the narrator pace below + a short breath after each line.
Run: python build_doom_script.py  ->  what_if_doom_script.md
"""
import os

WPM = 160          # US YouTube explainer pace (the references run ~155-170)
BREATH = 0.25      # seconds of air after each line (STYLE.md §10.3: 0.25-0.8 s gaps)

# (section, [(VO line, visual direction, extra hold seconds)])
S = []
def sec(title, rows): S.append((title, rows))

sec("COLD OPEN — the hook", [
 ("Imagine waking up as the most dangerous man in the Marvel universe.",
  "WIDE · Throne room (green brick, gold throne, braziers). Doom on the throne, arms crossed. Slow push 1.00→1.08. Label **you** + arrow writes on.", 0),
 ("You rule your own country.",
  "WIDE · Space / planet-top. Green castle pops onto the globe with puff clouds; halo behind. Label **latveria**.", 0),
 ("You have diplomatic immunity, an army of robot copies of yourself,",
  "WIDE · Line-up of 5 identical Dooms that pop in left→right, one every 4 frames (SFX pop on each).", 0),
 ("and a face you never, ever show anyone.",
  "CLOSE-UP · Doom mask fills the frame. Eyes behind the slots dart to camera.", 0),
 ("Sounds awesome, right?",
  "MEDIUM · Doom gives a stiff thumbs-up (arm 'up' pose). Pink sunburst BG, sparkles.", 0),
 ("Yeah... no.",
  "Same frame, cut-in to close-up. The sparkles vanish and the BG snaps to grey.", 0.4),
 ("Because to become Doctor Doom, you have to survive one of the worst life stories in comic book history.",
  "WIDE · Cinema set. The screen pops the card **WORST. LIFE. EVER.** Rows of red seats.", 0),
 ("So let's live it. From the very beginning.",
  "TITLE CARD · Cinema screen: **WHAT IF YOU WERE DOCTOR DOOM?** Film-tag chip top-left. White flash in.", 0.6),
])

sec("ACT 1 — Born in Latveria", [
 ("You're born in Latveria, a tiny kingdom hidden in the mountains of Eastern Europe.",
  "INSERT · Paper map card (rounded continents like ref A). A red dashed line travels to a pin. Label **latveria**.", 0),
 ("It's not on any real map. Don't check. Trust me.",
  "Same map. A red **X** stamps over the pin. A sweat drop appears on a tiny 'you' head in the corner.", 0),
 ("But your family isn't royalty. Not even close.",
  "WIDE · Castle on a hill at dusk. Cut to the next shot on 'close'.", 0),
 ("You're Romani, part of a people who travel in wagons and camps, always on the move,",
  "WIDE · Campsite day: striped tents, covered wagon, pines, snow peaks. Slow lateral drift right.", 0),
 ("and never really welcome anywhere.",
  "WIDE · Village street. 4 villagers in a line-up side-eye the camera, arms crossed.", 0),
 ("Your dad, Werner, is the camp healer.",
  "FULL · Father (bald, grey mustache, brown coat, medicine bag). Label **dad**.", 0),
 ("He sets broken bones, cures fevers, and never takes money from anyone who can't pay.",
  "MEDIUM · Father bandages a villager's arm. A coin pops toward him; he pushes it back (pose change).", 0),
 ("Basically, he's the nicest man in the country.",
  "CLOSE-UP · Father smiling, pink sunburst, sparkles, blush.", 0),
 ("Your mom, Cynthia, is... a different story.",
  "FULL · Mother (long dark hair, red dress, gold beads), arms crossed, side-eye. Label **mom**.", 0),
 ("She's a witch. Like, an actual witch.",
  "MEDIUM · Mother raises one hand; green magic sparkles orbit it; green rim light.", 0),
 ("And she is sick of watching her people get pushed around.",
  "CLOSE-UP · Mother, angry lids + teeth-grid mouth, red sunburst BG.", 0),
 ("And then there's you. Little Victor.",
  "FULL · Small kid between the parents in a line-up. Label **you**. Kid blinks and smiles.", 0),
])

sec("ACT 2 — The Deal", [
 ("One night, your mom does the one thing you should never do in a Marvel comic.",
  "WIDE · Night campsite, moon, campfire. Mother alone by the fire. Orange pool light.", 0),
 ("She makes a deal with a demon.",
  "Same set. A red horned demon POPS in beside her with a puff burst. Red glow floods the left side.", 0),
 ("His name is Mephisto, and he's basically Marvel's version of the Devil.",
  "MEDIUM · Demon smug, half lids, grin. Label **mephisto**. Card underneath: **MARVEL'S DEVIL**.", 0),
 ("He gives her power. A lot of power.",
  "MEDIUM · Mother's eyes glow, green energy swirl, WHITE FLASH (6 f), camera shake.", 0),
 ("And like every deal with the Devil, the fine print is a disaster.",
  "INSERT · Giant scroll contract unrolls off-frame; a magnifying glass reveals microscopic text.", 0),
 ("Her magic spirals out of control.",
  "WIDE · Camp at night washed red; smoke puffs; tents tremble (jitter).", 0),
 ("People get hurt. Soldiers come.",
  "WIDE · Row of grey-helmet soldiers marches in from the right, torches glowing.", 0),
 ("And your mom doesn't make it.",
  "WIDE · Empty campfire, embers; her red shawl lies on the ground. Slow push, no music.", 0.6),
 ("Even worse, her soul now belongs to Mephisto. Forever.",
  "MEDIUM · Hell set (red-orange spires). Mephisto holds a glowing green soul-orb, grinning.", 0),
 ("You're just a kid. You don't know any of this yet.",
  "FULL · Kid playing alone with a toy; blinks; innocent smile.", 0),
 ("But you will.",
  "CLOSE-UP · Kid's eyes slide to camera; sweat drop. Hard cut on the last word.", 0.5),
])

sec("ACT 3 — The Snow", [
 ("A few years later, the local baron's wife gets sick.",
  "WIDE · Castle bedroom: baron (crown, red robe) beside a bed with his pale wife.", 0),
 ("Really sick. Nothing-anyone-can-do sick.",
  "CLOSE-UP · Wife in bed, sweat drops, IV-stand prop.", 0),
 ("So the baron drags your dad in and basically says: save her, or else.",
  "MEDIUM · Baron shouting (teeth-grid mouth, red sunburst) at father, who sweats.", 0),
 ("Your dad tries everything. She dies anyway.",
  "MEDIUM · Father, head down. A candle on the nightstand goes out (puff of smoke).", 0),
 ("And the baron decides that's murder.",
  "INSERT · **WANTED** poster nailed to a wall, with the father's portrait.", 0),
 ("So your dad grabs you, and he runs.",
  "WIDE · Father carrying the kid slides across frame left→right over snowy hills (whole rig translate).", 0),
 ("Into the mountains. In the middle of winter.",
  "WIDE · Snow set (blue night, white peaks, snowy pines). Heavy snowfall particles.", 0),
 ("It's freezing. No food. Nowhere to go.",
  "CLOSE-UP · Kid shivering (1–2 px jitter), blue night tint, breath puffs.", 0),
 ("So your dad does the only thing he can.",
  "MEDIUM · Father kneels in the snow, looking at the kid.", 0),
 ("He wraps you in his coat, and holds you until morning.",
  "MEDIUM · Father hugs the kid, coat over both; a soft warm glow sprite between them in the cold scene.", 0.4),
 ("When the sun comes up, you're alive.",
  "WIDE · Sunrise: pink-orange sky over the snow peaks; sparkles on the snow.", 0),
 ("He isn't.",
  "WIDE · Kid alone, wrapped in the big brown coat. 3-second hold. Only wind SFX.", 1.6),
 ("And somewhere in that snow, a little kid stops being a little kid.",
  "CLOSE-UP · Kid's face: tears stop; lids slide to angry; brows drop. Slow push.", 0.4),
])

sec("ACT 4 — The Genius", [
 ("You grow up with your mom's old things. Her books. Her tools.",
  "INSERT · A wooden trunk creaks open with green glow; spellbooks pop out with sparkles.", 0),
 ("And you make a promise: you will get her soul back from the Devil himself.",
  "MEDIUM · Kid hugs a spellbook, determined. Card: **GET MOM BACK**.", 0),
 ("Spoiler: that takes a while.",
  "INSERT · Small sticky note on a corkboard: **SPOILER: IT TAKES A WHILE**.", 0),
 ("You also realize something else about yourself.",
  "CLOSE-UP · Lightbulb pops above the kid's head (pop-in + bloom).", 0),
 ("You're a genius. Not good-at-school genius. Scary genius.",
  "MEDIUM · Chalkboard crammed with equations; kid smug, half lids, grin, sparkles.", 0),
 ("You build robots out of scrap metal. You outsmart the soldiers hunting your people.",
  "WIDE · Tiny scrap robot waddles past two confused soldiers (question marks pop over their heads).", 0),
 ("When the baron's soldiers raid your camp, you don't run anymore. You set traps. Smart ones.",
  "WIDE · Night camp; soldiers trip a rope, a bucket drops, a net springs. Puffs + shake on each gag.", 0),
 ("The other kids want to be you. The adults are a little scared of you. Both are correct.",
  "TWO-SHOT · Kids with star-eyes on the left, adults with sweat drops on the right; Victor centre, smug.", 0),
 ("Word gets around. And one day, a letter arrives. From America.",
  "INSERT · Envelope with a US stamp slides into frame, flips open.", 0),
 ("Empire State University wants you. Full scholarship.",
  "WIDE · University building (red brick, columns, autumn trees). Card pops: **ACCEPTED**.", 0),
 ("So you pack one suitcase, and you move to New York City.",
  "WIDE · City street day; teen Victor (green jacket) with suitcase. Label **new york**.", 0),
])

sec("ACT 5 — The Machine", [
 ("On your first day, you meet a guy named Reed Richards.",
  "FULL · Dorm hallway. Reed (blue sweater, brown hair, grey temples) waves, big smile. Label **reed richards**.", 0),
 ("Reed is also a genius. He's friendly. He wants to be your roommate.",
  "TWO-SHOT · Reed sparkles + smile on the left; Victor side-eyes him on the right.", 0),
 ("You say no.",
  "INSERT · Giant card **NO.** pops (punch-in).", 0),
 ("Because you don't want a friend. You want a rival.",
  "SPLIT · Left half red sunburst with Victor, right half blue sunburst with Reed. Both stare.", 0),
 ("And you have a secret project.",
  "WIDE · Lab door with a hand-painted sign **KEEP OUT**. Push-in.", 0),
 ("A machine that can reach into the afterlife, find your mom, and talk to her.",
  "WIDE · Lab: the big machine glows; Victor's thought bubble shows his mother.", 0),
 ("Then Reed looks at your notes and says, very politely,",
  "MEDIUM · Reed holds a notebook page, sweat drop.", 0),
 ("Hey, I think your math is off.",
  "INSERT · Notebook page; one number gets a red circle drawn around it (write-on).", 0),
 ("You're Victor von Doom. Your math is never off.",
  "CLOSE-UP · Victor shouting, teeth-grid mouth, red sunburst, camera shake.", 0),
 ("So you turn it on anyway.",
  "MEDIUM · Victor pulls the lever (pose ease + overshoot); dial hands spin.", 0),
 ("And it explodes.",
  "WIDE · WHITE FLASH 8 f, big shake, smoke puffs, debris.", 0.5),
 ("In your face. Literally.",
  "CLOSE-UP · Hospital bed, Victor's face fully bandaged, only angry eyes visible.", 0),
 ("The university is not thrilled. You get expelled.",
  "INSERT · Card **EXPELLED** + Polaroid of Victor with a red X. Punch-in.", 0),
 ("But in your mind, this is not your fault. It's never your fault.",
  "INSERT · Notebook table: **FAILURES** | **WHOSE FAULT?** Every row says 'Reed Richards'.", 0),
 ("It's Reed's.",
  "INSERT · Reed's Polaroid pinned to a dartboard; three darts thunk in (shake each).", 0.4),
])

sec("ACT 5.5 — The Rival", [
 ("Meanwhile, Reed does fine. Better than fine.",
  "WIDE · City street; Reed walks past with a coffee, sparkles trailing him.", 0),
 ("He builds a rocket, flies it into space with his friends, and gets hit by cosmic rays.",
  "WIDE · Space; a cartoon rocket crosses frame; a rainbow ray-beam blasts it (flash).", 0),
 ("Now he can stretch like rubber, his girlfriend turns invisible, her brother bursts into flames, and his best friend is made of rock.",
  "WIDE · The four pop into a line-up one per clause: stretchy, see-through, flaming, rocky. Labels on each.", 0),
 ("They call themselves the Fantastic Four. The whole world loves them.",
  "WIDE · Crowd cheering under the four; confetti; card **FANTASTIC?**", 0),
 ("And you? You are watching all of this from a castle, in a mask, furious.",
  "CLOSE-UP · Doom watching an old CRT TV showing the four; the screen glow lights his mask; eyes narrow.", 0.4),
 ("Fun fact: this is exactly how you debuted in real life, in Fantastic Four number five, in 1962, created by Stan Lee and Jack Kirby.",
  "INSERT · Comic-book cover card (original design, no real art) **ISSUE #5 · 1962**; film-tag style chip **COMIC**.", 0),
])

sec("ACT 6 — The Mask", [
 ("You leave America, hiding your face, and wander the world for years.",
  "WIDE · Hooded figure walks across a desert, then a jungle, then snow (three 1 s cuts).", 0),
 ("Until you collapse at the top of a mountain in Tibet.",
  "WIDE · Snowy peak at dusk; the figure falls face-first (rotation, puff of snow).", 0),
 ("A group of monks takes you in.",
  "WIDE · Monastery courtyard; four monks in orange robes in a line-up, blinking.", 0),
 ("They teach you discipline, focus and patience. You learn two out of three.",
  "MEDIUM · Monks meditating calmly; Victor in the middle, fidgeting, foot tapping. Card **2 / 3**.", 0),
 ("Then you ask them to help you forge a suit of armor.",
  "WIDE · Forge: brick hearth, orange fire, sparks. Armor plates on a table.", 0),
 ("And a mask.",
  "INSERT · Steel mask on an anvil, glowing orange-hot, heat shimmer.", 0),
 ("The monks finish it. It's still glowing hot.",
  "CLOSE-UP · Mask edges glowing; monk wipes his brow (sweat drop).", 0),
 ("And you put it on anyway. Right there. While it's still burning.",
  "MEDIUM → CUT-IN · Victor holds the mask (fire rim light), then lifts it; ORANGE flash, shake.", 0),
 ("Whatever face you had left, it's gone now.",
  "CLOSE-UP · Masked face; steam puffs rise; eyes behind the slots blink once.", 0.4),
 ("You're not Victor anymore.",
  "WIDE · Silhouette in front of the forge glow; push-in.", 0),
 ("You're Doom.",
  "TITLE CARD · Green radial BG, white stacked text: small **victor von**, huge **DOOM**.", 0.8),
])

sec("ACT 7 — The King", [
 ("So you go home to Latveria, and you take it.",
  "WIDE · Castle at night under green lightning (branching lines, flash).", 0),
 ("You kick out the king who's been ruling it,",
  "MEDIUM · Fat king with crown flies out of frame (rotation + slide), crown left spinning.", 0),
 ("and you sit on the throne yourself.",
  "WIDE · Throne room; Doom sits; slow push. Label **doctor doom**.", 0),
 ("And here's the twist nobody sees coming. You're actually kind of... good at it?",
  "INSERT · Card **GOOD AT IT?** with a sweat drop on the question mark.", 0),
 ("No crime. Everyone has a job. The streets are spotless.",
  "WIDE · Village street; happy villagers in a line-up, sparkles; a tiny street sweeper robot.", 0),
 ("A lot of Latverians genuinely love you.",
  "WIDE · Villagers cheering, arms up; hearts pop over their heads.", 0),
 ("Criticize you, though, and that's a very different conversation.",
  "MEDIUM · One villager raises a hand; Doom's head slowly turns; red sunburst; villager sweat.", 0),
 ("And you have a code. You always keep your word. Always.",
  "MEDIUM · Doom raises one hand like taking an oath; card **DOOM KEEPS HIS WORD**.", 0),
 ("You'll fight the Avengers on a Tuesday, then team up with them on Wednesday if the deal is fair.",
  "WIDE · Calendar split: Tuesday half shows a clash with sparks, Wednesday half shows a handshake with sparkles.", 0),
 ("You build an army of Doombots, robot copies of you, so nobody ever knows if they're fighting the real Doom.",
  "WIDE · Row of 6 Dooms; one random Doom gets a **?** label that hops along the line.", 0),
 ("You build a working time machine. Because, why not.",
  "WIDE · Lab with a glowing time platform; clock hands spinning around it.", 0),
 ("And you get diplomatic immunity, so when you attack New York, technically, nobody can arrest you.",
  "MEDIUM · A stamped document **DIPLOMATIC IMMUNITY**; Reed facepalms in a corner inset.", 0),
])

sec("ACT 8 — Peak Doom", [
 ("But you never forget your promise.",
  "CLOSE-UP · Doom on throne; eyes slide to the side; thought bubble of his mother.", 0),
 ("Once a year, on one special night, you're allowed to challenge Mephisto for your mother's soul.",
  "WIDE · Hell set: Doom (left) vs Mephisto (right), red-orange spires, a fiery ring between them.", 0),
 ("Every year you fight. And every year, you lose.",
  "INSERT · Calendar pages flip fast; each gets a red **L** stamp.", 0),
 ("Until one year, with a little help from Doctor Strange,",
  "FULL · Strange (red cloak, goatee, blue tunic) pops in with sparkles. Label **doctor strange**.", 0),
 ("you finally win. And you set her free.",
  "WIDE · The green soul-orb rises and becomes the mother's glowing silhouette; pink sunburst; Doom's eyes shine.", 0.6),
 ("And that's not even your peak.",
  "INSERT · Card **NOT EVEN THE PEAK**.", 0),
 ("In the Secret Wars comics, the entire multiverse starts collapsing.",
  "WIDE · Space full of planets; cracks spread across them (lightning-line FX), shake.", 0),
 ("And you're the one who saves what's left,",
  "WIDE · Doom with both arms raised; green energy pours from him.", 0),
 ("by stealing the power of godlike beings and becoming God Emperor Doom.",
  "WIDE · Callback to ref A's intro: gold halo throne on top of a planet. Label **god emperor doom**.", 0),
 ("You stitch reality back together as one patchwork planet, Battleworld, and you rule all of it.",
  "WIDE · Patchwork globe with stitched seams (like ref A), slowly rotating.", 0),
 ("For a while, you are the most powerful being in existence.",
  "WIDE · Tiny Doom on the giant patchwork planet, cosmic pull-out.", 0),
 ("And you are still mad at Reed Richards.",
  "CLOSE-UP · Doom; a thought bubble pops with Reed's smiling face. Comic beat.", 0.5),
])

sec("ACT 9 — The MCU, and you", [
 ("Which brings us to the MCU.",
  "WIDE · Cinema set; screen glows. Push-in.", 0),
 ("After years of rumors, Doom was finally teased at the end of The Fantastic Four: First Steps.",
  "WIDE · Cinema screen card **THE FANTASTIC FOUR: FIRST STEPS** + film-tag chip '2025 FILM'. Shadowy masked silhouette on screen.", 0),
 ("And now, he's coming in Avengers: Doomsday, played by Robert Downey Jr.",
  "WIDE · Screen card **AVENGERS: DOOMSDAY** + chip '2026 FILM'. (No actor likeness; text only.)", 0),
 ("Yes. Iron Man is Doctor Doom now. The internet is still processing it.",
  "WIDE · Audience line-up of cartoon viewers in the seats, all with sweat drops and 'o' mouths. Card **WAIT, WHAT?**", 0),
 ("And funny enough, in the comics, you actually tried being Iron Man once. For real. It's called Infamous Iron Man.",
  "WIDE · Doom in a red-and-gold version of his armour striking a hero pose; card **INFAMOUS IRON MAN · 2016**.", 0),
 ("You were trying to be a hero. It went about as well as you'd expect.",
  "MEDIUM · Same red-gold Doom; a cat rescued from a tree scratches his mask; sweat drop.", 0),
 ("We don't know yet exactly which version of your life the MCU will tell.",
  "INSERT · Three Polaroids of different Doom silhouettes, each with a **?**.", 0),
 ("But if it's anything like the comics, it goes like this.",
  "WIDE · Cinema screen; the projector beam flickers on.", 0),
 ("You lose your mom to the Devil.",
  "QUICK CUT (1 s) · Mephisto with the soul-orb.", 0),
 ("You lose your dad to the snow.",
  "QUICK CUT (1 s) · Kid alone in the coat in the snow.", 0),
 ("You lose your face to your own ego.",
  "QUICK CUT (1 s) · White flash explosion in the lab.", 0),
 ("And you win... everything else.",
  "WIDE · Throne room; Doom on the throne; slowest push of the video; braziers flare.", 0.6),
 ("So, be honest. Would you still want to be Doctor Doom?",
  "WIDE · Cinema; screen pops **WOULD YOU?**; Doom stands small in front, arms crossed.", 0),
 ("Tell us in the comments. Doom will be reading them. Probably.",
  "CLOSE-UP · Doom mask; eyes dart to camera; card **DOOM IS WATCHING**. Hard cut to black.", 0.6),
])

# ---------------------------------------------------------------- build
def ts(t):
    m, s = divmod(t, 60); return f"{int(m)}:{s:04.1f}"

out, t, n, words_total = [], 0.0, 0, 0
out.append("# What If You Were Born as Doctor Doom? — Full Script (16:9)\n")
for title, rows in S:
    out.append(f"\n## {title}  ·  starts {ts(t)}\n")
    out.append("| # | Time | Narration (VO) | Visual — 16:9, 1920×1080 |")
    out.append("|---|---|---|---|")
    for vo, vis, hold in rows:
        n += 1; w = len(vo.split()); words_total += w
        d = w / (WPM / 60) + BREATH + hold
        out.append(f"| {n} | {ts(t)} | {vo} | {vis} |")
        t += d
runtime = t
header = f"""
**Runtime:** ≈ {ts(runtime)} at {WPM} wpm · **Narration:** {words_total} words · **Lines/shots:** {n} (≈ {runtime/n:.1f} s each; add 1–2 cut-ins per long line to hit the STYLE.md median of ~2.1 s → ≈ {int(runtime/2.2)} total cuts)
**Language/audience:** English, US viewers · **Format:** 16:9 · 1920×1080 · 30 fps · **Look:** STYLE.md (peg-doll characters, flat painted sets, push-in on every shot, hard cuts)

### Production notes
- **Voice:** one conversational US narrator, dry and slightly sarcastic, fast (~160 wpm). Keep the tiny pauses where `hold` is built in (the emotional beats in Acts 2, 3 and 6).
- **16:9 staging (STYLE.md §8):** a single character sits dead centre; two characters at ⅓ and ⅔; groups in a line-up across the width. Feet baseline at 85–92% of frame height on wides. Labels go top-left or top-right of the head.
- **On-screen text** is in English: lowercase hand labels with arrows (`you`, `dad`, `mom`, `mephisto`, `reed richards`…) and UPPERCASE condensed one-to-three-word cards. No subtitles.
- **Likeness rule:** all Marvel characters are original peg-doll caricatures identified by costume signifiers only. No logos, no film frames, and no real-actor likeness (Act 9 uses text cards only).
- **Fact-check before publishing:** Avengers: Doomsday is scheduled for Dec 18, 2026. If it is out by publish time, re-check the Act 9 MCU lines against the film. Comics beats follow the classic origin (Werner & Cynthia, the Mephisto pact, Empire State University, the Tibet mask, Triumph and Torment, Secret Wars 2015).
- **Rhythm:** hard cuts only; WHITE FLASH on the 3 big hits (the deal, the explosion, the mask); ~25 cuts/min.
"""
lines = out[:1] + [header] + out[1:]
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "what_if_doom_script.md")
open(path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("runtime", ts(runtime), "words", words_total, "lines", n)
