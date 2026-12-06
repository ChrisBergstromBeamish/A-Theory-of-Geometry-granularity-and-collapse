"""DERIVE-JOIN: fixed-string check of every quotation of the author in DERIVE-JOIN.md.

Each quotation is looked for, character for character (runs of white space taken as one space),
in its archive file, and in DERIVE-JOIN.md itself. Run: python -I -B -X utf8 quote_check.py
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, '..', 'DERIVE-JOIN.md')
ARC = r'RULES\PHYSICS_SPRINT_ONE_v0.1\wp10_gr\chris_words_2026-11-12'
CW = r'GR\chris_words'


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def load(folder, prefix):
    files = glob.glob(os.path.join(folder, prefix + '*'))
    assert len(files) == 1, (prefix, files)
    with open(files[0], encoding='utf-8') as fh:
        return norm(fh.read())


Q = [
    (ARC, 'msg_43_', '1. yes'),
    (ARC, 'msg_43_', '2. yes'),
    (ARC, 'msg_43_', '3. Add the records based cosmology.'),
    (ARC, 'msg_43_', '4. Add a section that is "Open physics questions we can explain.'),
    (ARC, 'msg_43_', '5. Add sections about the constrain based system to choose geometry.'),
    (ARC, 'msg_43_', '6. Add sections about how to create a list of anchors, and the anchors can be in an appendix'),
    (ARC, 'msg_43_', '7. Add a section about how to fully numerically fix the geometry using the anchors.'),
    (ARC, 'msg_43_', "8. Add the full geometry to an appendix and make sure we're also included it in the relevant section in the manuscript."),
    (ARC, 'msg_43_', "Make sure we have a section on black holes. I really like the distinction between observable universe and the event horizon, and that it's the observable universe that nothing can pass between (except that the observable universe changes, and the change in the observable universe is how things enter and/or leave it."),
    (ARC, 'msg_43_', "I'm also interested in including the fact that the frame of reference of a photon leaving the black hole keeps changing. So it looks like it would actually escape, but this escape could not be witnessed by an observer on the surface of the black hole (because it couldn't observe it passing thru the edge of it's observable universe). On the special case of a point mass black hole, the observable universe and event horizone of the black hole share the same boundary, but this is the only case."),
    (ARC, 'msg_43_', 'For the early universe and cosmology, you might need a handoff doc from me.'),
    (ARC, 'msg_179_', "Good. This is a very important point, and I wonder how we can explain it. I'd like to add this to our axioms."),
    (ARC, 'msg_179_', '1. An observer CANNOT and DOES NOT obserer anything passing thru the thru the causal boundary. The causal boundary.causal boundary is the event horizon, or edge of the observable universe.'),
    (ARC, 'msg_179_', '2. The causal boundary is dependend of the frame of reference.'),
    (ARC, 'msg_179_', '3. The frame of reference changes during motion.'),
    (ARC, 'msg_179_', "4. When the frae of reference changes, it's possible that items will exist, or no longer exist in the frame of reference of the observer. This isn't because things passe thru the causal boundary of a frame of reference. It's because a particle moved, and now has a new frame of reference."),
    (ARC, 'msg_179_', 'How would you explain this idea as an axiom we\'re testing. I think we need to explain it i two ways.'),
    (ARC, 'msg_179_', '1. In very formal physics for a physics paper. Use math and make the math load bearing.'),
    (ARC, 'msg_179_', '2. As an explanation that could be given to university physics students and is similar to my voice above.'),
    (ARC, 'msg_310_', 'Let\'s also add this concept as a key point. We\'ll explain the difference between the "undirectly observable universe" and the "directly observable universe". The directly observable universe is the same thing as the event horizon or casual boundary. In this paper, we will just call it "the observable universe". The "indirectly observable universe" is the universe where information can be relayed in to an observer using intermidate observers in different frames of reference with different event horizons. Thru a transitory argument and the fact "that frames of reference that can share information directly don\'t necessarily have a shared event horizon", we have show that the indirectly observable universe is the entire universe and everything that exists.'),
    (ARC, 'msg_310_', "This point needs to be visible in the file the AI's read because they keep getting tripped up on the difference (and they don't realize there is a difference)."),
    (CW, 'msg_1240_', 'registration_edge_of_every_observer'),
    (CW, 'msg_1240_', "There's a chance it's not defined at the casual boundary. That's fine. The definition of the causual boundary is where the math breaks down. So, this result is expected"),
    (CW, 'msg_1243_', 'Which surface is "where the math breaks down'),
    (CW, 'msg_1243_', "The causal boudary of the frame of reference we're doing the calculations in."),
    (CW, 'msg_1243_', 'They just are. Time symmetry I suppose. My gut feeling is that our definition of conservation laws it too narrow and needs to include this case.'),
    (CW, 'msg_1407_', 'yes to both questions above'),
    (CW, 'msg_1407_', "what is zero at each observer's causal boundary is the clock rate (A's time reaches infinity there)"),
    (CW, 'msg_1407_', 'the same condition in each observer\'s own units; not that every observer gets the same distance (that would be the merge)'),
    (CW, 'msg_1406_', 'Our goal is for the causal boundary to be invariant, and there are two ways to get there.'),
    (CW, 'msg_1119_', 'They do.'),
    (CW, 'msg_1119_', 'The general rule is that if a net force is required to move from one frame of reference to another, then they have different event horizons.'),
    (CW, 'msg_1247_', 'I think we can just define Mmax (maximum mass) and show that the formulas work as long as Mmax is not infinite.'),
    (ARC, 'msg_04_', 'Let\'s show that nothing can cross through the edge of the observable universe, but things can pass thru the event horizon (unless the event horizon and observable universe and the same as the case of an observer at the center of a point mass black hole and no other matter in the observable universe).'),
    (ARC, 'msg_04_', 'An observer at the origin of a black hole is a specific case where the event horizon of a black hole = "observable universe". But, this is a red herring.'),
]

with open(MD, encoding='utf-8') as fh:
    md = norm(fh.read())

ok_all = True
for folder, prefix, q in Q:
    src = load(folder, prefix)
    in_src = norm(q) in src
    in_md = norm(q) in md
    ok = in_src and in_md
    ok_all &= ok
    print(f'{prefix:10s} archive={in_src} file={in_md} :: {q[:60]}')
print('SUMMARY:', 'all found' if ok_all else 'NOT all found', f'({len(Q)} quotations)')
