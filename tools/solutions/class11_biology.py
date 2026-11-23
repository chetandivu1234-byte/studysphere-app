"""Class 11 Biology (English): illustrated solution cards.

Every answer is grounded in the official NCERT pages (kebo1 series, Reprint
2026-27) that were downloaded and read. The end-of-chapter EXERCISES and the
chapter text are the source of truth. Questions that ask the student to draw a
diagram, run an activity, hold a discussion or "find out" on their own are
marked own(...) instead of inventing a specific answer.
"""
from solution_kit import *  # noqa: F401,F403


# ---------------------------------------------------------------- Chapter 1 --
def ch1():
    s = []
    s.append(card(1, "Classifying the living world", "1 to 9",
        do("\U0001F9EC", "Answers about why and how we classify life."),
        answers((("Q1. Why are living organisms classified?", "the number of kinds is " + key("so vast") + " that study is impossible without order; classification groups them for " + key("easy study, identification and comparison")),
                 ("Q2. Why do classification systems keep changing?", "new organisms are discovered and new tools (" + key("molecular and genetic data") + ") reveal truer relationships, so schemes are " + key("revised") + " to reflect them"),
                 ("Q4. What do we learn from identifying individuals and populations?", "it helps us know the " + key("diversity and distribution") + " of organisms and build a reliable, shared system of " + key("naming and grouping")),
                 ("Q5. Which is the correctly written scientific name of mango?", key("Mangifera indica") + " — the genus starts with a capital, the species is lower-case, and the name is printed in italics"))),
        tip("Binomial nomenclature:", "Carolus Linnaeus gave each species a two-word Latin name (genus + species); it is italicised, with the genus capitalised and the species in small letters.")))
    s.append(card(2, "Taxa and the taxonomic hierarchy", "3 to 8",
        do("\U0001F5C2", "Answers about taxon, species and the hierarchy."),
        answers((("Q6. Define a taxon, with examples at different levels.", "a " + key("taxon") + " is a unit (group) of classification at any rank — e.g. " + key("Mammalia") + " (class), " + key("insects") + " (order level group), " + key("Solanum") + " (genus), " + key("Homo sapiens") + " (species)"),
                 ("Q7. Which is the correct sequence of taxonomic categories?", key("(c) Species, Genus, Order, Phylum") + " — it goes from the lowest rank upward (though Family lies between Genus and Order)"),
                 ("Q9. Define Phylum, Class, Family, Order and Genus.", key("Phylum/Division") + ": related classes; " + key("Class") + ": related orders; " + key("Order") + ": related families; " + key("Family") + ": related genera; " + key("Genus") + ": related species"),
                 ("Q3. What criteria would you use to classify people you meet?", own("you choose your own criteria — such as where they live, their language, age group, work or how you know them. Any sensible, consistent basis is acceptable; explain why you picked it.")))),
        tip("Hierarchy order:", "Kingdom > Phylum/Division > Class > Order > Family > Genus > Species — as you go down, the number of common features increases and the number of organisms decreases.")))
    s.append(card(3, "Species, taxonomy and do-it-yourself tasks", "4 to 9",
        do("\U0001F9EA", "Answers to the open and illustration tasks."),
        answers((("Q10. Illustrate the taxonomic hierarchy for a plant and an animal.", own("draw the ladder for each, e.g. wheat — Plantae, Angiosperms, Monocotyledonae, Poales, Poaceae, Triticum, Triticum aestivum; human — Animalia, Chordata, Mammalia, Primata, Hominidae, Homo, Homo sapiens.")),
                 ("Q8. Collect the accepted meanings of 'species'.", own("discuss with your teacher: in higher plants and animals a species is a group of interbreeding natural populations; for bacteria, which reproduce asexually, 'species' is defined more by shared genetic and biochemical features.")))),
        tip("Why names matter:", "a scientific name is universal, so the same organism is understood the same way by biologists everywhere, avoiding the confusion of local common names.")))
    return s


# ---------------------------------------------------------------- Chapter 2 --
def ch2():
    s = []
    s.append(card(1, "The five kingdoms and the Monera", "19 to 24",
        do("\U0001F9A0", "Answers about classification and bacteria."),
        answers((("Q1. How have classification systems changed over time?", "from a simple " + key("two-kingdom") + " (plant/animal) system to Whittaker's " + key("five-kingdom") + " system (Monera, Protista, Fungi, Plantae, Animalia), using cell structure, body organisation and mode of nutrition"),
                 ("Q2. Two economic uses of (a) heterotrophic bacteria, (b) archaebacteria.", "(a) heterotrophic bacteria " + key("set curd, make antibiotics and fix nitrogen") + "; (b) archaebacteria (methanogens) " + key("produce biogas / methane") + " in gut of ruminants and in sewage treatment"),
                 ("Q5. How are viroids different from viruses?", "a viroid is " + key("free RNA only, without a protein coat") + ", and has a very low molecular weight; a virus has a " + key("nucleic acid core and a protein coat")),
                 ("Q11. Describe viruses; name four viral diseases.", "a virus is a " + key("nucleoprotein") + " — nucleic acid (DNA or RNA) inside a protein coat (capsid of capsomeres); it is an obligate parasite. Diseases: " + key("mumps, smallpox, influenza and AIDS")))),
        tip("Living or non-living?", "viruses are inert crystals outside a host but reproduce inside a living cell, so they sit on the boundary between living and non-living.")))
    s.append(card(2, "Protista, Fungi and lichens", "20 to 26",
        do("\U0001F344", "Answers about Protista and Fungi."),
        answers((("Q3. What is the nature of cell walls in diatoms?", "diatoms have a hard, " + key("silica") + " cell wall forming two overlapping halves (like a soap-box); the indestructible walls pile up as " + key("diatomaceous earth")),
                 ("Q6. Describe the four groups of Protozoa.", key("Amoeboid") + " (Amoeba, move by pseudopodia), " + key("Flagellated") + " (Trypanosoma, have flagella), " + key("Ciliated") + " (Paramoecium, have cilia), and " + key("Sporozoans") + " (Plasmodium, have an infectious spore stage)"),
                 ("Q9. Compare the classes of Fungi by nutrition and reproduction.", "all fungi are " + key("heterotrophic (saprophytic or parasitic)") + "; they reproduce " + key("asexually by spores") + " (conidia, sporangiospores) and " + key("sexually") + " by oospores, ascospores or basidiospores"),
                 ("Q8. What do phycobiont and mycobiont signify?", "in a " + key("lichen") + ", the " + key("phycobiont") + " is the algal partner (makes food) and the " + key("mycobiont") + " is the fungal partner (gives shelter and absorbs water)"),
                 ("Q10. Characteristic features of Euglenoids.", "mostly freshwater; no cell wall but a flexible " + key("pellicle") + "; two flagella; " + key("photosynthetic in light, heterotrophic in the dark") + " (e.g. Euglena)"))),
        tip("Red-tides and algal bloom:", "a rapid bloom of planktonic algae colours the water; certain dinoflagellates (e.g. Gonyaulax) make the sea red and release toxins that can kill fish — a 'red-tide'.")))
    s.append(card(3, "Open-ended tasks", "24 to 26",
        do("\U0001F4DA", "Answers to the find-out and discussion items."),
        answers((("Q4. Find out what 'algal bloom' and 'red-tides' mean.", "an " + key("algal bloom") + " is a sudden huge growth of algae in a water body (often from nutrient pollution); a " + key("red-tide") + " is a bloom of red dinoflagellates that discolours and poisons the sea"),
                 ("Q7. Are any plants partially heterotrophic?", "yes — " + key("insectivorous plants") + " like Venus flytrap, pitcher plant and Drosera trap insects for nitrogen, and " + key("parasites") + " like Cuscuta draw food from a host, though they also photosynthesise"),
                 ("Q12. Discussion — are viruses living or non-living?", own("hold the class discussion: argue both sides — living (they reproduce and mutate inside a host) and non-living (they are crystallisable and inert outside a host) — then form your own reasoned view.")))),
        tip("Mycorrhiza:", "a symbiosis between a fungus and the roots of higher plants; the fungus absorbs minerals and water for the plant and gets sugars in return.")))
    return s


# ---------------------------------------------------------------- Chapter 3 --
def ch3():
    s = []
    s.append(card(1, "Algae and the plant life cycle", "27 to 36",
        do("\U0001F33F", "Answers about algae and alternation of generations."),
        answers((("Q1. What is the basis of classification of algae?", "the type of " + key("photosynthetic pigments") + ", the stored food, and the " + key("cell-wall and flagella") + " — giving Chlorophyceae (green), Phaeophyceae (brown) and Rhodophyceae (red)"),
                 ("Q2. When and where does reduction (meiosis) occur in each life cycle?", "liverwort, moss and fern: meiosis in the " + key("spore mother cells of the sporophyte") + "; gymnosperm and angiosperm: meiosis forms the " + key("spores (pollen and megaspore)") + " inside the flower/cone"),
                 ("Q4. Give the ploidy of each cell.", key("Haploid (n)") + ": moss protonema and leaf cell, fern prothallus, Marchantia gemma, liverwort ovum; " + key("Diploid (2n)") + ": monocot meristem, fern zygote; " + key("Triploid (3n)") + ": primary endosperm nucleus of a dicot"),
                 ("Q5. Economic importance of algae and gymnosperms.", "algae give " + key("food, agar, algin and carrageen") + " and release much of Earth's oxygen; gymnosperms give " + key("timber, resin, turpentine and edible seeds") + " (e.g. Pinus, Cycas)"))),
        tip("Alternation of generations:", "plants alternate a haploid gametophyte and a diploid sporophyte; mosses are gametophyte-dominant, ferns and seed plants are sporophyte-dominant.")))
    s.append(card(2, "Bryophytes, pteridophytes and seed plants", "30 to 38",
        do("\U0001F332", "Answers comparing the plant groups."),
        answers((("Q3. Name three groups that bear archegonia; describe one life cycle.", key("Bryophytes, pteridophytes and gymnosperms") + " bear archegonia. In a moss, the gametophyte bears sex organs; fertilisation needs water; the zygote grows into a " + key("sporophyte") + " that makes spores, which germinate into new gametophytes"),
                 ("Q6. Both bear seeds, so why are gymnosperms and angiosperms separate?", "in " + key("gymnosperms the ovules are naked") + " (not enclosed) and there is no fruit; in " + key("angiosperms the ovules are enclosed in an ovary") + " that ripens into a fruit, with double fertilisation"),
                 ("Q7. What is heterospory? Significance? Two examples.", "producing " + key("two kinds of spores") + " — small microspores and large megaspores; it is the " + key("first step toward the seed habit") + ". Examples: " + key("Selaginella and Salvinia")),
                 ("Q11. Important characteristics of gymnosperms.", key("naked ovules/seeds") + ", mostly woody trees, " + key("no water needed for fertilisation") + " (pollination by wind), well-developed vascular tissue but " + key("xylem lacks vessels and phloem lacks companion cells")))),
        tip("Red vs brown algae:", "red algae (Rhodophyceae) store floridean starch and have chlorophyll a, d and r-phycoerythrin; brown algae (Phaeophyceae) store laminarin/mannitol and have chlorophyll a, c and fucoxanthin.")))
    s.append(card(3, "Terms, matching and diagrams", "33 to 38",
        do("\U0001F4DD", "Answers to the term, match and drawing items."),
        answers((("Q8. Explain the terms (protonema, antheridium, archegonium, diplontic, sporophyll, isogamy).", key("protonema") + ": creeping first stage of a moss gametophyte; " + key("antheridium") + ": male sex organ; " + key("archegonium") + ": flask-shaped female sex organ; " + key("diplontic") + ": sporophyte is the only free-living, dominant phase; " + key("sporophyll") + ": a leaf bearing sporangia; " + key("isogamy") + ": fusion of two similar-looking gametes"),
                 ("Q10. Match Column I with Column II.", key("Chlamydomonas – Algae") + "; " + key("Cycas – Gymnosperm") + "; " + key("Selaginella – Pteridophyte") + "; " + key("Sphagnum – Moss")),
                 ("Q9. Differentiate the given pairs.", "red vs brown algae (pigments and stored food, above); " + key("liverworts") + " have a flat thallus, " + key("mosses") + " have stem-like, leaf-like parts; homosporous ferns make one kind of spore, heterosporous ones make two"),
                 ("Q5(diagram). Draw the labelled diagrams.", own("draw and label the life cycles as shown in your book — the sporophyte and gametophyte stages of a moss and a fern.")))),
        tip("Diplontic vs haplontic:", "seed plants are diplontic (dominant diploid sporophyte); most algae are haplontic (dominant haploid); bryophytes and pteridophytes show a clear alternation between the two.")))
    return s


# ---------------------------------------------------------------- Chapter 4 --
def ch4():
    s = []
    s.append(card(1, "Basis of animal classification", "39 to 54",
        do("\U0001F9ED", "Answers about the features used to classify animals."),
        answers((("Q1. Difficulties if common fundamental features are ignored?", "without shared features we could not form " + key("natural groups") + "; classification would be arbitrary, and comparing, naming and studying the millions of animals would be " + key("impossible")),
                 ("Q3. How useful is body cavity (coelom) in classification?", "very — animals are grouped as " + key("coelomate") + " (true body cavity lined by mesoderm), " + key("pseudocoelomate") + ", or " + key("acoelomate") + " (no cavity); this is a major dividing feature"),
                 ("Q4. Distinguish intracellular and extracellular digestion.", key("intracellular") + ": food is digested inside the cell (e.g. Porifera); " + key("extracellular") + ": food is digested in a cavity/gut outside the cells (higher animals)"),
                 ("Q5. Difference between direct and indirect development.", key("direct") + ": the young resemble the adult, no larva; " + key("indirect") + ": a " + key("larval stage") + " unlike the adult develops and then metamorphoses"))),
        tip("Levels compared:", "animals also differ in symmetry (radial/bilateral), germ layers (diploblastic/triploblastic) and body plan (cell, tissue, organ, organ-system) — all used in classification.")))
    s.append(card(2, "The invertebrate and vertebrate groups", "42 to 53",
        do("\U0001F41A", "Answers about the phyla and chordates."),
        answers((("Q6. Peculiar features of parasitic Platyhelminthes?", "a " + key("flattened body, hooks and suckers") + " to cling to the host, a " + key("thick tegument") + " that resists the host's enzymes, and great reproductive power (e.g. Taenia, Fasciola)"),
                 ("Q7. Why are arthropods the largest animal group?", "a tough " + key("chitin exoskeleton") + ", " + key("jointed legs") + ", wings for flight, varied mouthparts and great adaptability let them live almost everywhere"),
                 ("Q8. Water vascular system is characteristic of which group?", key("(c) Echinodermata")),
                 ("Q9. 'All vertebrates are chordates but not all chordates are vertebrates.' Justify.", "all chordates have a " + key("notochord, dorsal nerve cord and gill slits") + "; only vertebrates replace the notochord with a " + key("backbone (vertebral column)") + ", so protochordates are chordates without being vertebrates"),
                 ("Q13. Segmentation is first observed in?", key("(c) Annelida")))),
        tip("Air bladder in fishes:", "the gas-filled swim bladder lets bony fish adjust buoyancy and stay at a depth without sinking or constantly swimming — cartilaginous fishes lack it and must keep swimming.")))
    s.append(card(3, "Fliers, matching and lists", "48 to 54",
        do("\U0001F426", "Answers to the remaining exercise items."),
        answers((("Q11. Modifications in birds that help them fly.", key("streamlined body") + ", forelimbs modified into " + key("wings") + ", " + key("feathers") + ", " + key("hollow (pneumatic) bones") + ", strong flight muscles, air sacs and a four-chambered heart for high energy"),
                 ("Q12. Can oviparous and viviparous mothers make equal numbers of young?", "usually " + key("no") + " — " + key("oviparous") + " animals lay many eggs (high loss outside), while " + key("viviparous") + " ones bear few, better-protected young, so survival is higher per offspring"),
                 ("Q14. Match the following.", key("Operculum – Osteichthyes") + "; " + key("Parapodia – Annelida") + "; " + key("Scales – Reptilia") + "; " + key("Comb plates – Ctenophora") + "; " + key("Radula – Mollusca") + "; " + key("Hairs – Mammalia") + "; " + key("Choanocytes – Porifera") + "; " + key("Gill slits – Cyclostomata and Chondrichthyes")),
                 ("Q10. How important is the air bladder in Pisces?", "it controls " + key("buoyancy") + " so bony fish float at a chosen depth and save energy (see tip)"),
                 ("Q2 & Q15. Steps to classify a specimen / parasites on humans.", own("Q2: note its symmetry, body cavity, segmentation, notochord and other features, then place it in the hierarchy. Q15: list parasites you know, e.g. roundworm, tapeworm, Plasmodium, hookworm, lice.")))),
        tip("Choanocytes and comb plates:", "collar cells (choanocytes) line the canals of sponges to drive water currents; comb plates (ctenes) are rows of fused cilia that row ctenophores through the water.")))
    return s


# ---------------------------------------------------------------- Chapter 5 --
def ch5():
    s = []
    s.append(card(1, "Root, leaf and inflorescence", "55 to 70",
        do("\U0001F33B", "Answers about the parts of a flowering plant."),
        answers((("Q1. Pinnately vs palmately compound leaf?", "in a " + key("pinnately") + " compound leaf many leaflets lie along a common axis (rachis), as in neem; in a " + key("palmately") + " compound leaf the leaflets spread from a single point at the petiole tip, as in silk cotton"),
                 ("Q2. Types of phyllotaxy, with examples.", key("alternate") + " (one leaf per node — China rose), " + key("opposite") + " (two leaves per node — Calotropis), and " + key("whorled") + " (three or more per node — Alstonia)"),
                 ("Q4. Racemose vs cymose inflorescence; apocarpous vs syncarpous ovary.", key("racemose") + ": main axis keeps growing, flowers open from below upward; " + key("cymose") + ": main axis ends in a flower, growth is limited. " + key("apocarpous") + ": carpels free (lotus); " + key("syncarpous") + ": carpels fused (mustard)"),
                 ("Q9. Define inflorescence and the basis of its types.", "an " + key("inflorescence") + " is the arrangement of flowers on the floral axis; the basis is whether the " + key("main axis continues to grow (racemose)") + " or " + key("ends in a flower (cymose)")))),
        tip("Modified roots:", "roots change shape for extra jobs — storage (carrot, sweet potato), support (prop roots of banyan, stilt roots of maize) and breathing (pneumatophores of mangroves).")))
    s.append(card(2, "The flower and its parts", "63 to 70",
        do("\U0001F338", "Answers about flower structure and terms."),
        answers((("Q8. What is a flower? Describe the parts of a typical flower.", "a flower is the " + key("reproductive shoot") + " of an angiosperm with four whorls on the thalamus: " + key("calyx (sepals)") + ", " + key("corolla (petals)") + ", " + key("androecium (stamens)") + " and " + key("gynoecium (carpels)")),
                 ("Q3. Define the terms.", key("aestivation") + ": arrangement of sepals/petals in a bud; " + key("placentation") + ": arrangement of ovules in the ovary; " + key("actinomorphic") + ": radially symmetric flower; " + key("zygomorphic") + ": bilaterally symmetric; " + key("superior ovary") + ": ovary above other parts (hypogynous); " + key("perigynous") + ": parts on the rim around the ovary; " + key("epipetalous") + ": stamens fused to petals"),
                 ("Q7. Types of placentation in flowering plants.", key("marginal") + " (pea), " + key("axile") + " (China rose, tomato), " + key("parietal") + " (mustard), " + key("free central") + " (Dianthus) and " + key("basal") + " (sunflower)"),
                 ("Q10. Arrangement of floral parts by insertion on the thalamus.", key("hypogynous") + " (ovary superior — mustard), " + key("perigynous") + " (ovary half-inferior — rose), and " + key("epigynous") + " (ovary inferior — guava, cucumber)"))),
        tip("Floral formula:", "a flower can be summed up in a floral formula and diagram showing symmetry, the number of parts in each whorl, fusion and the position of the ovary.")))
    s.append(card(3, "Semi-technical description and diagrams", "66 to 70",
        do("\U0001F9EA", "Answers to the drawing and description tasks."),
        answers((("Q6. Semi-technical description and floral diagram of a Solanaceae flower.", own("take a brinjal/petunia flower: it is bisexual, actinomorphic; calyx 5 (fused), corolla 5 (fused), androecium 5 (epipetalous), gynoecium bicarpellary, syncarpous, superior ovary, axile placentation. Draw its floral diagram as in your book.")),
                 ("Q5. Draw labelled diagrams of a gram seed and a V.S. of maize seed.", own("draw a gram (dicot) seed showing seed coat, two cotyledons, plumule and radicle; and a maize (monocot) seed in V.S. showing seed coat, endosperm, aleurone layer, scutellum, plumule and radicle.")))),
        tip("Monocot vs dicot seed:", "a dicot seed (gram) has two cotyledons and usually no endosperm; a monocot seed (maize) has one cotyledon (scutellum) and a large endosperm that stores food.")))
    return s


# ---------------------------------------------------------------- Chapter 6 --
def ch6():
    s = []
    s.append(card(1, "Tissue systems and tissues", "71 to 78",
        do("\U0001F52C", "Answers about plant tissue systems."),
        answers((("Q5. Name the three tissue systems and their tissues.", key("Epidermal") + " (epidermis, stomata, trichomes), " + key("Ground") + " (parenchyma, collenchyma, sclerenchyma) and " + key("Vascular") + " (xylem and phloem)"),
                 ("Q4. What is the stomatal apparatus? Structure of stomata.", "the " + key("stomatal apparatus") + " is a stoma with its " + key("two guard cells") + " and nearby subsidiary cells; the bean-shaped guard cells open and close the " + key("pore") + " to control gas exchange and transpiration"),
                 ("Q3. Identify the material: scattered conjoint vascular bundles with sclerenchymatous sheaths and no phloem parenchyma.", "it is a " + key("monocot stem") + " (e.g. maize) — these are its diagnostic anatomical features"),
                 ("Q6. How is plant anatomy useful to us?", "it helps " + key("identify plants") + ", tells monocot from dicot and root from stem, aids the study of " + key("wood/timber") + " and of water and food conduction, and is used in forensic and trade checks"))),
        tip("Monocot vs dicot root:", "a dicot root has few (2-6) xylem bundles (tetrarch etc.) and can grow in thickness; a monocot root is polyarch (many bundles) with a large pith and does not thicken.")))
    s.append(card(2, "Anatomy diagrams and the dicot stem", "72 to 78",
        do("\U0001F333", "Answers to the diagram-based items."),
        answers((("Q1. Anatomical difference between monocot and dicot root, and monocot and dicot stem.", own("draw and label: dicot stem — vascular bundles in a ring, open (with cambium); monocot stem — scattered closed bundles. Dicot root — few xylem arms, pith small; monocot root — many xylem arms, large pith, as in your book.")),
                 ("Q7. Internal structure of a dorsiventral (dicot) leaf.", own("draw the T.S.: upper epidermis with cuticle, then palisade parenchyma, spongy parenchyma (with air spaces), vascular bundles in the veins, and a lower epidermis bearing most of the stomata.")),
                 ("Q2. How do you tell a young stem is monocot or dicot under the microscope?", "cut a T.S.: a " + key("ring of open vascular bundles with cambium") + " means a " + key("dicot stem") + "; " + key("scattered closed bundles") + " (no cambium) mean a " + key("monocot stem")))),
        tip("Secondary growth:", "dicot stems and roots have a vascular cambium, so they add new xylem and phloem each year and grow thicker; most monocots cannot, as they lack this cambium.")))
    return s


# ---------------------------------------------------------------- Chapter 7 --
def ch7():
    s = []
    s.append(card(1, "Organisation of the frog's body", "79 to 84",
        do("\U0001F438", "Answers about the frog (Rana tigrina)."),
        answers((("Q2. Mention the function of the ureters in the frog.", "in the male the ureter is a " + key("urinogenital duct") + " that carries both " + key("urine and sperms") + " from the kidney/testis to the cloaca; in the female it carries only urine"),
                 ("What are the levels of organisation in animal tissues?", "cells group into four tissue types — " + key("epithelial, connective, muscular and neural") + " — which build the organs and organ systems of the frog and other animals"),
                 ("Name the digestive glands of the frog.", "the " + key("liver") + " (secretes bile, stored in the gall bladder) and the " + key("pancreas") + " (secretes pancreatic juice); both pour into the small intestine to aid digestion"))),
        tip("Why study the frog?", "the frog is a typical vertebrate whose organ systems (digestive, circulatory, excretory, nervous, reproductive) show the basic plan of vertebrate structural organisation.")))
    s.append(card(2, "Diagram task", "79 to 84",
        do("\U0001F58D", "Answer to the drawing item."),
        answers((("Q1. Draw a neat diagram of the digestive system of the frog.", own("draw and label: mouth, buccal cavity, oesophagus, stomach, small intestine (duodenum, ileum), large intestine, rectum, cloaca, and the liver, gall bladder and pancreas — as in your textbook figure.")),)),
        tip("Frog's digestive tract:", "food passes mouth, oesophagus, stomach, small intestine (where most digestion and absorption occur) and large intestine, ending at the cloaca; liver and pancreas add digestive juices.")))
    return s


# ---------------------------------------------------------------- Chapter 8 --
def ch8():
    s = []
    s.append(card(1, "Cell theory and the prokaryotic cell", "85 to 103",
        do("\U0001F9A0", "Answers about cell theory and prokaryotes."),
        answers((("Q1. Which statement is not correct?", key("(a) Robert Brown discovered the cell") + " is wrong — " + key("Robert Hooke") + " discovered the cell; Robert Brown discovered the nucleus"),
                 ("Q2. New cells generate from...", key("(c) pre-existing cells") + " (Rudolf Virchow)"),
                 ("Q4. Which is correct?", key("(c) In prokaryotes, there are no membrane-bound organelles")),
                 ("Q8. Characteristics of prokaryotic cells.", "no " + key("true (membrane-bound) nucleus") + " — DNA lies free as a nucleoid; " + key("no membrane-bound organelles") + "; a " + key("cell wall, 70S ribosomes") + ", and often a mesosome and extra plasmids"),
                 ("Q5. What is a mesosome? Its functions.", "an " + key("infolding of the plasma membrane") + " in a prokaryote; it helps in " + key("cell-wall formation, DNA replication and distribution, respiration and secretion")))),
        tip("Cell theory:", "Schleiden and Schwann proposed that all living things are made of cells and products of cells; Virchow added that every cell arises from a pre-existing cell.")))
    s.append(card(2, "Membrane, organelles and nucleus", "88 to 101",
        do("\U0001F9EB", "Answers about the eukaryotic cell."),
        answers((("Q3. Match Column I and II.", key("Cristae – infoldings in mitochondria") + "; " + key("Cisternae – disc-shaped sacs in Golgi apparatus") + "; " + key("Thylakoids – flat membranous sacs in stroma")),
                 ("Q6. How do neutral solutes cross the plasma membrane? And polar ones?", "small " + key("neutral/non-polar solutes move by simple diffusion") + " down a gradient; " + key("polar molecules cannot") + " pass the lipid easily, so they cross through " + key("carrier/transport proteins") + " (and active transport uses ATP)"),
                 ("Q7. Two double-membrane organelles; their features and functions.", key("Mitochondria") + " (cristae, matrix) — site of aerobic respiration, 'power house' making ATP; " + key("Chloroplast") + " (thylakoids, stroma) — site of photosynthesis. Draw both labelled (own the diagram)"),
                 ("Q11. What are nuclear pores? Their function.", "tiny channels in the " + key("nuclear envelope") + " that let " + key("RNA and proteins move") + " between the nucleus and the cytoplasm"),
                 ("Q12. Lysosomes vs vacuoles.", "both are membrane sacs, but " + key("lysosomes") + " are full of " + key("digestive enzymes") + " (break down waste), while a " + key("vacuole") + " stores " + key("water, food, sap or waste") + " and keeps cell turgidity"))),
        tip("Centromere and chromosomes:", "the centromere is the constricted point holding sister chromatids; its position (terminal, acrocentric, sub-metacentric, metacentric) classifies the chromosome shape.")))
    s.append(card(3, "Short answers and diagrams", "95 to 103",
        do("\U0001F4DD", "Answers to the remaining items."),
        answers((("Q9. Why do multicellular organisms show division of labour?", "different cells and organs are " + key("specialised for different jobs") + " (nerve cells signal, muscle cells move, etc.), so the body works more efficiently than a single cell could"),
                 ("Q10. 'Cell is the basic unit of life.' Discuss.", "every organism is made of one or more cells; a cell carries out all " + key("life activities") + " (nutrition, respiration, growth, reproduction), and nothing smaller is independently alive"),
                 ("Q14. What is a centromere? How does its position classify chromosomes?", "see tip — the centromere's position gives " + key("metacentric, sub-metacentric, acrocentric and telocentric") + " chromosomes (own the diagram)"),
                 ("Q13. Draw labelled diagrams of the nucleus and the centrosome.", own("draw the nucleus (nuclear envelope with pores, nucleoplasm, chromatin, nucleolus) and the centrosome (two centrioles at right angles, each made of nine triplet microtubules) as in your book.")))),
        tip("Endomembrane system:", "the ER, Golgi apparatus, lysosomes and vacuoles work together to make, package and transport materials in the cell.")))
    return s


# ---------------------------------------------------------------- Chapter 9 --
def ch9():
    s = []
    s.append(card(1, "Macromolecules, proteins and lipids", "104 to 120",
        do("\U0001F9EC", "Answers about biomolecules."),
        answers((("Q1. What are macromolecules? Give examples.", "large molecules of high molecular weight (polymers) found in the " + key("acid-insoluble fraction") + " — e.g. " + key("proteins, nucleic acids and polysaccharides") + " (and large lipids in membranes)"),
                 ("Q2. What is the tertiary structure of a protein?", "the " + key("three-dimensional folding") + " of the whole polypeptide chain into a compact shape (often globular) — essential for the protein's " + key("biological activity")),
                 ("Q5. Explain the composition of a triglyceride.", "one molecule of " + key("glycerol") + " joined (by ester bonds) to " + key("three fatty acids") + "; it is a neutral fat"),
                 ("Q11. Important properties of enzymes.", "enzymes are " + key("protein catalysts") + " that are " + key("specific") + " to a substrate, speed reactions by lowering " + key("activation energy") + ", work best at an " + key("optimum temperature and pH") + ", and are unchanged after the reaction"))),
        tip("Amino acids:", "proteins are built from 20 amino acids; each has an amino group, a carboxyl group, a hydrogen and an R-group on the same carbon, joined by peptide bonds.")))
    s.append(card(2, "Enzyme action and structures", "112 to 120",
        do("\U0001F527", "Answers about enzymes and molecular structures."),
        answers((("Q7. Draw the structure of the amino acid alanine.", own("draw alanine: a central carbon bearing an amino group (-NH2), a carboxyl group (-COOH), a hydrogen, and a methyl (-CH3) R-group, as shown in your book.")),
                 ("Q8. What are gums made of? Is Fevicol different?", "natural " + key("gums are polysaccharides") + " (carbohydrate polymers) exuded by plants; " + key("Fevicol is different") + " — it is a synthetic adhesive (a man-made polymer), not a plant gum"),
                 ("Q3, Q4, Q6, Q9, Q10. Find-out and model-building tasks.", own("these are investigative: list small biomolecules and their makers (Q3); list protein-based medicines and cosmetics (Q4); build ball-and-stick models (Q6); do the qualitative tests for protein, fat, amino acids on juice/saliva (Q9); and estimate cellulose vs paper use (Q10). Record your own findings.")))),
        tip("Enzyme active site:", "the substrate fits the enzyme's active site like a key in a lock; this is why each enzyme acts only on its own substrate and is highly specific.")))
    return s


# --------------------------------------------------------------- Chapter 10 --
def ch10():
    s = []
    s.append(card(1, "The cell cycle and interphase", "121 to 130",
        do("\U0001F501", "Answers about the cell cycle."),
        answers((("Q1. Average cell-cycle span for a mammalian cell?", "about " + key("24 hours")),
                 ("Q3. Events during interphase.", "the longest phase; " + key("G1") + " (cell grows, makes RNA/protein), " + key("S") + " (DNA replicates, each chromosome becomes two chromatids), and " + key("G2") + " (further growth, prepares for division)"),
                 ("Q4. What is the G0 (quiescent) phase?", "a resting stage where a cell " + key("leaves the cycle") + " and stops dividing but stays " + key("metabolically active") + " (e.g. mature nerve cells)"),
                 ("Q2. Distinguish cytokinesis from karyokinesis.", key("karyokinesis") + " is division of the " + key("nucleus") + "; " + key("cytokinesis") + " is division of the " + key("cytoplasm") + ", which completes cell division"))),
        tip("Interphase is not resting:", "though no division is visible, the cell is very busy in interphase — growing and copying its DNA so that division can follow.")))
    s.append(card(2, "Mitosis, meiosis and their events", "124 to 130",
        do("\U0001F9EC", "Answers comparing mitosis and meiosis."),
        answers((("Q5. Why is mitosis called equational division?", "the two daughter cells get the " + key("same number of chromosomes") + " as the parent cell (2n -> 2n), so the chromosome number is kept equal"),
                 ("Q6. Name the stage where each event occurs.", "(i) chromosomes at the spindle equator — " + key("metaphase") + "; (ii) centromeres split, chromatids separate — " + key("anaphase") + "; (iii) homologous pairing — " + key("zygotene (prophase I)") + "; (iv) crossing over — " + key("pachytene (prophase I)")),
                 ("Q8. How does cytokinesis differ in plant and animal cells?", "animal cells divide by a " + key("furrow / constriction") + " of the membrane; plant cells build a new " + key("cell plate") + " from the centre outward (because of the rigid cell wall)"),
                 ("Q10. Anaphase of mitosis vs anaphase I of meiosis.", "in " + key("mitotic anaphase, sister chromatids separate") + "; in " + key("anaphase I, whole homologous chromosomes separate") + " (chromatids stay joined)"),
                 ("Q12. Significance of meiosis.", "it " + key("halves the chromosome number") + " to form gametes (so fertilisation restores it) and creates " + key("variation") + " through crossing over and independent assortment"))),
        tip("Synapsis, bivalent, chiasmata:", "synapsis is the pairing of homologous chromosomes; the paired pair is a bivalent; a chiasma is the point where crossing over has joined the chromatids.")))
    s.append(card(3, "Reasoning and N/C changes", "126 to 130",
        do("\U0001F4DD", "Answers to the reasoning items."),
        answers((("Q11. Main differences between mitosis and meiosis.", key("mitosis") + ": one division, 2 diploid daughter cells, no crossing over, for growth/repair; " + key("meiosis") + ": two divisions, 4 haploid cells, crossing over, for gamete formation"),
                 ("Q14. Can there be mitosis without DNA replication (S phase)?", key("No") + " — without the S phase the DNA is not copied, so daughter cells would not get a full set; replication must precede division"),
                 ("Q15. Can there be DNA replication without cell division?", key("Yes") + " — in some cells DNA doubles without division, giving " + key("polyploid or polytene") + " cells (endoreduplication)"),
                 ("Q16. How do chromosome number (N) and DNA (C) change through the cycle?", "N stays " + key("2N") + " through G1, S, G2 and mitosis; DNA (C) rises from " + key("2C to 4C in S phase") + " and returns to 2C after division. In meiosis both finally halve to " + key("N and C")),
                 ("Q7, Q9, Q13. Draw/discuss items.", own("Q7: draw synapsis, a bivalent and chiasmata. Q9: find cases of equal vs unequal meiotic products (e.g. four equal spores vs one egg + polar bodies). Q13: discuss haploid insects and plant cells with your teacher.")))),
        tip("Meiosis keeps number constant:", "gametes are haploid; when two gametes fuse at fertilisation the diploid number is restored, keeping the species' chromosome number steady across generations.")))
    return s


# --------------------------------------------------------------- Chapter 11 --
def ch11():
    s = []
    s.append(card(1, "C3, C4 plants and leaf anatomy", "131 to 152",
        do("\U0001F33F", "Answers about photosynthetic pathways."),
        answers((("Q1. Can you tell a C3 from a C4 plant by looking externally? Why?", key("No") + " — both look alike outside; the difference is " + key("internal (anatomy and biochemistry)") + ", not in external form"),
                 ("Q2. Which internal structure tells a C4 plant apart?", "the " + key("Kranz anatomy") + " — a ring of large " + key("bundle-sheath cells") + " (with chloroplasts) around the vascular bundles, seen only in C4 plants"),
                 ("Q3. Why are C4 plants highly productive despite few Calvin-cycle cells?", "the bundle-sheath cells keep a " + key("high CO2 concentration") + " around RuBisCO, so there is " + key("almost no photorespiration") + " and carbon fixation is very efficient"),
                 ("Q4. Why does RuBisCO do more carboxylation in C4 plants?", "the C4 pathway pumps CO2 into the bundle sheath, giving a " + key("high CO2 : O2 ratio") + ", so RuBisCO acts as a carboxylase (not an oxygenase)"))),
        tip("Photorespiration:", "in C3 plants RuBisCO also binds O2 and wastes energy (photorespiration); C4 plants avoid this by concentrating CO2, which is why they do better in hot, bright conditions.")))
    s.append(card(2, "Pigments, light and the graph", "133 to 152",
        do("\U0001F31E", "Answers about pigments and limiting factors."),
        answers((("Q5. Would a plant with only chlorophyll b (no a) photosynthesise? Why have accessory pigments?", key("No") + " — only " + key("chlorophyll a is the reaction-centre pigment") + "; accessory pigments (chl b, carotenoids) " + key("absorb extra wavelengths and pass energy") + " to chl a, and protect it from photo-oxidation"),
                 ("Q6. Why does a leaf kept in the dark turn yellow? Which pigment is more stable?", "the green " + key("chlorophyll breaks down") + " in the dark, revealing the yellow " + key("carotenoids") + ", which are more stable"),
                 ("Q7. Shady-side vs sunny-side leaves — which are darker green? Why?", "the " + key("shade leaves") + " are darker — they make " + key("more chlorophyll") + " to trap the little light available"),
                 ("Q8. From the light graph: limiting factors.", "(a) light is limiting where the curve " + key("rises (region A, the early part)") + "; (b) in region A the limiting factor is " + key("light intensity") + "; (c) at C and D the curve plateaus, so " + key("CO2 or temperature") + " (not light) has become the limiting factor"))),
        tip("Law of limiting factors:", "Blackman's law — when several factors affect a process, its rate is set by the factor in shortest supply (the limiting factor) at that moment.")))
    s.append(card(3, "Comparisons", "140 to 152",
        do("\U0001F4DD", "Answer to the comparison item."),
        answers((("Q9. Compare C3 and C4 pathways; cyclic and non-cyclic photophosphorylation; C3 and C4 leaf anatomy.", key("C3 vs C4") + ": first product is a 3-carbon acid (PGA) vs a 4-carbon acid (OAA); CO2 acceptor RuBP vs PEP; C4 has no photorespiration. " + key("Cyclic") + " uses only PS I and makes only ATP; " + key("non-cyclic") + " uses PS I and PS II and makes ATP, NADPH and O2. " + key("Anatomy") + ": C3 lacks Kranz anatomy, C4 has it with chloroplast-rich bundle sheaths"),)),
        tip("Where it happens:", "the light reactions occur on the thylakoid membranes (making ATP and NADPH); the Calvin cycle (dark reaction) occurs in the stroma, using that ATP and NADPH to fix CO2 into sugar.")))
    return s


# --------------------------------------------------------------- Chapter 12 --
def ch12():
    s = []
    s.append(card(1, "Glycolysis, fermentation and aerobic respiration", "153 to 165",
        do("\U0001F343", "Answers about respiratory pathways."),
        answers((("Q1. Differentiate the pairs.", key("Respiration vs combustion") + ": respiration is a slow, stepwise, enzyme-controlled release of energy; combustion is fast and uncontrolled. " + key("Glycolysis vs Krebs' cycle") + ": glycolysis in the cytoplasm (glucose -> pyruvate); Krebs' in the mitochondrial matrix. " + key("Aerobic vs fermentation") + ": aerobic fully oxidises glucose with O2; fermentation is partial and needs no O2"),
                 ("Q2. What are respiratory substrates? Name the most common.", "molecules " + key("oxidised to release energy") + " in respiration; the most common is " + key("glucose") + " (carbohydrate)"),
                 ("Q4. Main steps of aerobic respiration and where they occur.", key("glycolysis") + " (cytoplasm), the " + key("Krebs' cycle") + " (mitochondrial matrix), and the " + key("electron transport system / oxidative phosphorylation") + " (inner mitochondrial membrane)"),
                 ("Q6. Explain ETS.", "the " + key("electron transport system") + " on the inner mitochondrial membrane passes electrons (from NADH and FADH2) through carriers to " + key("O2 (forming water)") + ", and the energy released drives ATP synthase to make " + key("ATP")))),
        tip("Net ATP:", "complete aerobic oxidation of one glucose yields about 36-38 ATP; fermentation yields only 2 ATP, releasing less than seven per cent of glucose's energy.")))
    s.append(card(2, "RQ, amphibolic pathway and ATP", "158 to 165",
        do("\U0001F504", "Answers about respiration concepts."),
        answers((("Q10. Define RQ. Its value for fats?", key("Respiratory quotient (RQ)") + " = volume of CO2 released / volume of O2 used; for fats it is " + key("about 0.7") + " (less than 1)"),
                 ("Q9. Why is the respiratory pathway amphibolic?", "it both " + key("breaks down (catabolism)") + " substrates for energy and provides " + key("intermediates for building (anabolism)") + " fats, amino acids etc., so it works in both directions"),
                 ("Q11. What is oxidative phosphorylation?", "the making of " + key("ATP") + " using energy released as electrons pass down the ETS to O2 — ATP synthase phosphorylates ADP as protons flow back through it"),
                 ("Q8. Assumptions in calculating net ATP gain.", "a " + key("sequential, orderly pathway") + " with all substrate going one way, NADH/FADH2 oxidised at once, glucose the only substrate, and " + key("nothing else using the intermediates") + " — true only approximately in a living cell"),
                 ("Q12. Significance of step-wise energy release.", "energy is freed in " + key("small manageable amounts") + ", stored efficiently as ATP, and not lost as a damaging burst of heat"))),
        tip("Krebs' cycle output:", "each turn of the citric acid cycle releases CO2 and reduces NAD+ and FAD; these carriers then feed the ETS, where most of the cell's ATP is actually made.")))
    s.append(card(3, "Schematic diagrams", "156 to 165",
        do("\U0001F4DD", "Answers to the diagram items."),
        answers((("Q3 & Q5. Schematic of glycolysis and overall Krebs' cycle.", own("draw the schemes: glycolysis — glucose -> glucose-6-phosphate -> ... -> 2 pyruvate (net 2 ATP, 2 NADH). Krebs' cycle — acetyl CoA + oxaloacetate -> citrate -> ... -> oxaloacetate, releasing CO2, NADH, FADH2 and GTP, as in your book.")),
                 ("Q7. Distinguish the pairs.", key("Aerobic vs anaerobic") + ": with vs without O2, full vs partial oxidation, many vs few ATP. " + key("Glycolysis vs fermentation") + ": fermentation is glycolysis plus conversion of pyruvate to alcohol/lactic acid. " + key("Glycolysis vs citric acid cycle") + ": cytoplasm vs matrix, no CO2 vs CO2 released")),),
        tip("Fermentation products:", "in yeast, pyruvate becomes ethanol and CO2; in our muscles during hard exercise it becomes lactic acid — both regenerate NAD+ so glycolysis can continue.")))
    return s


# --------------------------------------------------------------- Chapter 13 --
def ch13():
    s = []
    s.append(card(1, "Growth, differentiation and development", "166 to 180",
        do("\U0001F331", "Answers about plant growth."),
        answers((("Q1. Define the key terms.", key("growth") + ": irreversible increase in size/mass; " + key("differentiation") + ": cells maturing for special jobs; " + key("development") + ": all changes through a plant's life; " + key("dedifferentiation") + ": mature cells regaining division power; " + key("redifferentiation") + ": those cells maturing again; " + key("determinate growth") + ": limited growth; " + key("meristem") + ": dividing tissue; " + key("growth rate") + ": increase per unit time"),
                 ("Q3. Describe arithmetic, geometric and sigmoid growth, and growth rates.", key("arithmetic") + ": only one daughter cell keeps dividing (linear); " + key("geometric") + ": both daughter cells divide (exponential); the " + key("sigmoid (S-shaped) curve") + " has a lag, a log and a steady phase; " + key("absolute") + " growth rate is total growth per time, " + key("relative") + " is growth per unit starting size"),
                 ("Q2. Why is no single parameter enough to show growth?", "a plant grows in " + key("many ways") + " (length, area, volume, cell number, fresh/dry weight); each organ grows differently, so " + key("one measure cannot capture") + " growth of the whole plant through life"),
                 ("Q6. 'Growth and differentiation in higher plants are open.' Comment.", key("Open") + " means they can form new cells and organs throughout life from " + key("meristems") + ", so growth is not fixed or final"))),
        tip("Meristems:", "apical meristems add length at root and shoot tips; lateral meristems (cambia) add girth; growth is therefore indeterminate and 'open' in higher plants.")))
    s.append(card(2, "Plant growth regulators", "171 to 180",
        do("\U0001F9EA", "Answers about plant hormones."),
        answers((("Q4. Five main natural plant growth regulators; a note on one.", key("auxins, gibberellins, cytokinins, ethylene and abscisic acid") + ". e.g. " + key("Auxin") + " (first from tips, promotes cell elongation, apical dominance and rooting; used to prevent fruit drop and in weedkillers)"),
                 ("Q5. Why is abscisic acid called the stress hormone?", "it helps the plant withstand " + key("stress") + " — it closes " + key("stomata") + " in drought, promotes " + key("dormancy") + " of seeds and buds, and increases tolerance to various stresses"),
                 ("Q8. Which regulator would you use to...", "(a) root a twig — " + key("auxin") + "; (b) ripen fruit fast — " + key("ethylene") + "; (c) delay leaf senescence — " + key("cytokinin") + "; (d) grow axillary buds — " + key("cytokinin") + "; (e) bolt a rosette plant — " + key("gibberellin") + "; (f) close stomata at once — " + key("abscisic acid")),
                 ("Q10. What would happen if...", "(a) GA3 on rice seedlings — they grow " + key("tall/elongated") + "; (b) dividing cells stop differentiating — " + key("no mature tissues form") + "; (c) a rotten fruit among unripe ones — the " + key("ethylene ripens") + " the others; (d) no cytokinin in culture — " + key("no shoot/cell division") + ", poor growth"))),
        tip("Hormone balance:", "a plant's response is set by the balance and ratio of hormones, not one alone — e.g. the auxin-to-cytokinin ratio decides whether a tissue culture forms roots or shoots.")))
    s.append(card(3, "Photoperiodism and flowering", "175 to 180",
        do("\U0001F4DD", "Answers about photoperiod and vernalisation."),
        answers((("Q7. 'A short-day and a long-day plant can flower together in a place.' Explain.", key("Yes") + " — flowering depends on each plant's " + key("critical photoperiod") + ", so at a day-length that is below the SDP's limit and above the LDP's limit, both can flower at the same place and time"),
                 ("Q9. Would a defoliated plant respond to photoperiod? Why?", key("No") + " — the " + key("leaves perceive the photoperiod") + " (through phytochrome) and make the flowering signal; without leaves the plant cannot sense day length"))),
        tip("Vernalisation:", "some plants flower only after a spell of cold (vernalisation), e.g. winter wheat; this prevents flowering before winter and ensures it happens in the right season.")))
    return s


# --------------------------------------------------------------- Chapter 14 --
def ch14():
    s = []
    s.append(card(1, "Lung volumes and capacities", "181 to 192",
        do("\U0001FAC1", "Answers about respiratory volumes."),
        answers((("Q1. Define vital capacity and its significance.", "the " + key("maximum air breathed out after a maximum breath in") + " (ERV + TV + IRV); a high vital capacity means more air can be exchanged, which is useful for athletes and in health checks"),
                 ("Q2. Volume of air remaining after a normal breath out.", "the " + key("Functional Residual Capacity (FRC)") + " = ERV + RV (the air left in the lungs after a normal expiration)"),
                 ("Q13. Distinguish the capacities.", key("IRV vs ERV") + ": extra air inhaled vs extra air exhaled beyond normal; " + key("inspiratory vs expiratory capacity") + ": TV+IRV vs TV+ERV; " + key("vital vs total lung capacity") + ": VC is max usable air, TLC = VC + residual volume"),
                 ("Q14. What is tidal volume? Its value per hour.", key("Tidal volume") + " is the air breathed in or out in a normal breath, about " + key("500 mL") + "; in an hour a healthy person breathes roughly " + key("6000-8000 mL per minute") + ", i.e. 500 mL times about 12-16 breaths a minute"))),
        tip("Residual volume matters:", "even after the strongest breath out, about 1100-1200 mL of air stays in the lungs (residual volume); it keeps the alveoli open and gas exchange going between breaths.")))
    s.append(card(2, "Gas exchange and transport", "184 to 192",
        do("\U0001FA78", "Answers about exchange and transport of gases."),
        answers((("Q3. Why does diffusion of gases occur only in the alveolar region?", "the alveoli have a " + key("huge, thin, moist surface") + " with a rich blood supply and the right " + key("partial-pressure gradients") + "; other parts (trachea, bronchi) are only air passages with thick walls"),
                 ("Q4. Major transport mechanisms for CO2.", "about 70 per cent as " + key("bicarbonate (HCO3-)") + " in plasma, about 20-25 per cent as " + key("carbamino-haemoglobin") + ", and about 7 per cent " + key("dissolved in plasma")),
                 ("Q5. Compare pO2 and pCO2 of atmospheric vs alveolar air.", key("(ii) pO2 higher, pCO2 lesser") + " in atmospheric air than in alveolar air"),
                 ("Q8. Effect of pCO2 on oxygen transport.", "a " + key("high pCO2 (and low pH)") + " makes haemoglobin " + key("release more O2") + " to the tissues (the Bohr effect); in the lungs low pCO2 favours O2 loading"),
                 ("Q11. Define the oxygen dissociation curve; why is it sigmoid?", "a graph of " + key("percent saturation of haemoglobin against pO2") + "; it is " + key("sigmoid (S-shaped)") + " because binding of one O2 makes haemoglobin bind the next more easily (co-operative binding)"))),
        tip("Bohr effect:", "in active tissues the high CO2, high temperature and low pH shift the curve right, so haemoglobin unloads more oxygen exactly where the body needs it most.")))
    s.append(card(3, "Regulation and altitude", "186 to 192",
        do("\U0001F3D4", "Answers about control of breathing."),
        answers((("Q6. Explain inspiration under normal conditions.", "the " + key("diaphragm contracts (flattens)") + " and the " + key("external intercostals raise the ribs") + ", enlarging the chest; lung volume rises and pressure falls below atmospheric, so " + key("air rushes in")),
                 ("Q7. How is respiration regulated?", "the " + key("respiratory centre in the medulla") + " (with a pneumotaxic centre in the pons) sets the rhythm; " + key("chemosensitive areas respond to CO2 and H+") + " and adjust the rate"),
                 ("Q9. What happens to breathing going up a hill?", "the air is " + key("thinner (low pO2)") + ", so breathing becomes " + key("faster and deeper") + " and the heart beats faster; over days the body makes more RBCs to cope (acclimatisation)"),
                 ("Q10. Site of gaseous exchange in an insect.", "the " + key("tracheal system") + " — a network of air tubes opening at spiracles that carry air directly to the tissues"),
                 ("Q12. Hypoxia.", own("find out and discuss: hypoxia is a shortage of oxygen reaching the tissues (as at high altitude or in lung disease); note its causes and effects in your own words.")))),
        tip("Medulla sets the rhythm:", "the medullary respiratory centre fixes breathing rhythm; a rise in blood CO2 is the main trigger that speeds up breathing to blow off the extra CO2.")))
    return s


# --------------------------------------------------------------- Chapter 15 --
def ch15():
    s = []
    s.append(card(1, "Blood, plasma and lymph", "193 to 204",
        do("\U0001FA78", "Answers about body fluids."),
        answers((("Q1. Name the formed elements and one function of each.", key("RBCs (erythrocytes)") + " — carry O2/CO2; " + key("WBCs (leucocytes)") + " — defend against infection; " + key("platelets (thrombocytes)") + " — help blood clotting"),
                 ("Q2. Importance of plasma proteins.", key("albumin") + " keeps osmotic (colloidal) balance; " + key("globulins") + " give immunity (antibodies); " + key("fibrinogen") + " is needed for blood clotting"),
                 ("Q4. Why is blood a connective tissue?", "it has a " + key("fluid matrix (plasma)") + " with " + key("cells suspended in it") + " and arises from mesoderm — the defining features of connective tissue"),
                 ("Q5. Difference between lymph and blood.", key("blood") + " has RBCs, WBCs, platelets and plasma proteins; " + key("lymph") + " is colourless, lacks RBCs and most proteins, and carries mainly " + key("WBCs (lymphocytes)")),
                 ("Q3. Match Column I and II.", key("Eosinophils – Resist infections") + "; " + key("RBC – Gas transport") + "; " + key("AB Group – Universal recipient") + "; " + key("Platelets – Coagulation") + "; " + key("Systole – Contraction of heart")))),
        tip("Blood groups:", "the ABO and Rh groups matter in transfusion; O-negative is the universal donor and AB-positive the universal recipient, because of the antigens on the red cells.")))
    s.append(card(2, "The heart and double circulation", "196 to 204",
        do("\U0001FAC0", "Answers about the heart."),
        answers((("Q6. What is double circulation and its significance?", "blood passes through the heart " + key("twice") + " in one cycle — a " + key("pulmonary circuit") + " (heart-lungs) and a " + key("systemic circuit") + " (heart-body); it keeps " + key("oxygenated and deoxygenated blood separate") + " for efficient supply"),
                 ("Q9. Why is our heart called myogenic?", "its beat starts in the " + key("heart muscle itself") + " (from the SA node), not from a nerve — so it is myogenic (unlike a neurogenic heart)"),
                 ("Q10. Why is the SA node the pacemaker?", "it has the " + key("fastest rate of self-excitation") + ", so it sets the rhythm; the whole heart follows the impulses it generates"),
                 ("Q11. Significance of the AV node and AV bundle.", "the " + key("AV node") + " picks up the impulse and the " + key("AV bundle (bundle of His) and Purkinje fibres") + " carry it to the ventricles, so they contract after the atria in proper order"),
                 ("Q12. Define cardiac cycle and cardiac output.", "the " + key("cardiac cycle") + " is one complete heartbeat (atrial and ventricular systole and diastole); " + key("cardiac output") + " = stroke volume times heart rate (about 5 litres per minute)"))),
        tip("Heart as a double pump:", "the right side pumps deoxygenated blood to the lungs, the left side pumps oxygenated blood to the body; the muscular left ventricle is the thickest chamber.")))
    s.append(card(3, "ECG, sounds and comparisons", "199 to 204",
        do("\U0001F4DD", "Answers about ECG and differences."),
        answers((("Q13. Explain the heart sounds.", "two sounds — " + key("'lubb'") + " (first, when the AV valves close at the start of ventricular systole) and " + key("'dupp'") + " (second, when the semilunar valves close at the end of systole)"),
                 ("Q7. Write the differences.", key("Blood vs lymph") + " (above); " + key("open vs closed circulation") + ": blood bathes tissues in open sinuses vs flows only in vessels; " + key("systole vs diastole") + ": contraction vs relaxation of heart; " + key("P-wave vs T-wave") + ": atrial depolarisation vs ventricular repolarisation"),
                 ("Q8. Evolutionary change in the vertebrate heart.", "fishes have a " + key("two-chambered") + " heart; amphibians and most reptiles a " + key("three-chambered") + " heart; birds and mammals a fully " + key("four-chambered") + " heart (complete separation of oxygenated and deoxygenated blood)"),
                 ("Q14. Draw a standard ECG and explain its segments.", own("draw the ECG and label: P wave (atrial depolarisation), QRS complex (ventricular depolarisation / contraction), and T wave (ventricular repolarisation), as in your book.")))),
        tip("Reading an ECG:", "the P-QRS-T pattern lets doctors judge the heart's health; a change in the shape or spacing of these waves can reveal disease of the heart muscle or its conduction.")))
    return s


# --------------------------------------------------------------- Chapter 16 --
def ch16():
    s = []
    s.append(card(1, "Excretion and modes of nitrogen removal", "205 to 216",
        do("\U0001F9EB", "Answers about excretory products."),
        answers((("Q9. Why are terrestrial animals ureotelic or uricotelic, not ammonotelic?", "ammonia is very " + key("toxic and needs much water") + " to remove; land animals must " + key("save water") + ", so they convert it to the less-toxic, water-saving " + key("urea or uric acid")),
                 ("Q8. What is osmoregulation?", "the control of the body's " + key("water and salt (ionic) balance") + " and the osmotic concentration of body fluids"),
                 ("Q5. Role of liver, lungs and skin in excretion.", key("lungs") + " remove CO2 (and some water vapour); " + key("liver") + " removes bile pigments, cholesterol and breaks down drugs; " + key("skin") + " removes water, salts and urea through sweat"),
                 ("Q11. Name the following.", "(a) chordate with flame cells — " + key("Amphioxus") + "; (b) cortical parts between the medullary pyramids — " + key("Columns of Bertini (renal columns)") + "; (c) capillary parallel to Henle's loop — " + key("vasa recta")))),
        tip("Which waste, which animal:", "aquatic animals are usually ammonotelic (ammonia); mammals and adult amphibians are ureotelic (urea); birds, reptiles and insects are uricotelic (uric acid, a near-solid paste).")))
    s.append(card(2, "The nephron, GFR and the counter-current", "208 to 216",
        do("\U0001FA7A", "Answers about kidney function."),
        answers((("Q1. Define Glomerular Filtration Rate (GFR).", "the " + key("amount of filtrate formed by both kidneys per minute") + " — about " + key("125 mL per minute") + " (around 180 litres a day)"),
                 ("Q2. Autoregulation of GFR.", "the " + key("juxtaglomerular apparatus (JGA)") + " keeps GFR steady; a fall in GFR makes the JGA release " + key("renin") + ", which (via angiotensin) raises blood pressure and restores filtration"),
                 ("Q4. Brief account of the counter-current mechanism.", "the " + key("Henle's loop and vasa recta") + " run as counter-current; they set up and keep an increasing " + key("osmotic gradient from cortex to inner medulla") + ", which lets the kidney reabsorb water and make " + key("concentrated urine")),
                 ("Q10. Significance of the JGA.", "the JGA regulates " + key("GFR and blood pressure") + " by releasing renin, activating the renin-angiotensin mechanism and aldosterone"),
                 ("Q3. True or false.", "(a) micturition is a reflex — " + key("True") + "; (b) ADH makes urine hypotonic — " + key("False") + " (it conserves water, making urine concentrated); (c) protein-free fluid is filtered into Bowman's capsule — " + key("True") + "; (d) Henle's loop concentrates urine — " + key("True") + "; (e) glucose is actively reabsorbed in the PCT — " + key("True")))),
        tip("Three steps of urine formation:", "filtration at the glomerulus, selective reabsorption (of glucose, ions and most water) in the tubule, and tubular secretion of extra H+, K+ and ammonia keep the blood balanced.")))
    s.append(card(3, "Micturition, matching and blanks", "210 to 216",
        do("\U0001F4DD", "Answers to the remaining items."),
        answers((("Q6. Explain micturition.", "the release of urine; a full bladder stretches, sending signals that trigger a " + key("reflex") + " relaxing the sphincters and contracting the bladder wall so urine is passed through the " + key("urethra")),
                 ("Q7. Match Column I and II.", key("Ammonotelism – Bony fish") + "; " + key("Bowman's capsule – Renal tubule") + "; " + key("Micturition – Urinary bladder") + "; " + key("Uricotelism – Birds") + "; " + key("ADH – Water reabsorption")),
                 ("Q12. Fill in the gaps.", "(a) ascending limb is " + key("impermeable") + " to water, descending limb is " + key("permeable") + "; (b) hormone " + key("ADH (vasopressin)") + "; (c) dialysis fluid has all plasma constituents except the " + key("nitrogenous wastes (urea)") + "; (d) a healthy adult excretes about " + key("25-30 gm") + " of urea a day"),
                 ("Q2 & diagram tasks.", own("Q2's autoregulation is answered above; where a labelled diagram of the nephron or kidney is asked, draw and label it as in your book.")))),
        tip("ADH and water:", "antidiuretic hormone makes the collecting duct reabsorb more water, so the urine is concentrated; without it (diabetes insipidus) the body loses large amounts of dilute urine.")))
    return s


# --------------------------------------------------------------- Chapter 17 --
def ch17():
    s = []
    s.append(card(1, "Muscle and the sliding-filament theory", "217 to 229",
        do("\U0001F4AA", "Answers about muscle contraction."),
        answers((("Q2. Define the sliding filament theory.", "muscle contracts when the " + key("thin (actin) filaments slide over the thick (myosin) filaments") + ", pulling the Z-lines closer and shortening the sarcomere; the filaments themselves do not shorten"),
                 ("Q3. Important steps in muscle contraction.", "a nerve signal releases " + key("Ca2+") + " from the sarcoplasmic reticulum; Ca2+ exposes the " + key("binding sites on actin") + "; myosin heads form " + key("cross-bridges") + ", pull the actin (power stroke using ATP), then detach and repeat until Ca2+ is withdrawn"),
                 ("Q4. True or false.", "(a) actin is in the thin filament — " + key("True") + "; (b) the H-zone has both filaments — " + key("False") + " (only thick filaments); (c) the human skeleton has 206 bones — " + key("True") + "; (d) there are 11 pairs of ribs — " + key("False") + " (12 pairs); (e) the sternum is on the ventral side — " + key("True")),
                 ("Q8. Distinguish a skeletal from a cardiac muscle.", key("skeletal") + ": striated, voluntary, attached to bones, tires; " + key("cardiac") + ": striated but " + key("involuntary, in the heart, never tires") + " and has branched fibres with intercalated discs"))),
        tip("The sarcomere:", "the functional unit of a muscle fibre lies between two Z-lines; the A-band (dark) holds myosin, the I-band (light) holds only actin, and the H-zone is the central myosin-only region.")))
    s.append(card(2, "Skeleton, joints and movements", "221 to 229",
        do("\U0001F9B4", "Answers about the skeletal system."),
        answers((("Q5. Differences.", key("Actin vs myosin") + ": thin vs thick filament; " + key("red vs white muscle") + ": red has much myoglobin and many mitochondria (aerobic, tires late), white has less (anaerobic, tires soon); " + key("pectoral vs pelvic girdle") + ": shoulder (holds forelimb) vs hip (holds hindlimb)"),
                 ("Q6. Match Column I and II.", key("Smooth muscle – Involuntary") + "; " + key("Tropomyosin – Thin filament") + "; " + key("Red muscle – Myoglobin") + "; " + key("Skull – Sutures")),
                 ("Q7. Types of movements of human cells.", key("amoeboid") + " (WBCs, using pseudopodia), " + key("ciliary") + " (lining of trachea, oviduct) and " + key("muscular") + " (limbs, tongue, heart)"),
                 ("Q9. Name the type of joint.", "(a) atlas/axis — " + key("pivot") + "; (b) carpal/metacarpal of thumb — " + key("saddle") + "; (c) between phalanges — " + key("hinge") + "; (d) femur/acetabulum — " + key("ball and socket") + "; (e) between cranial bones — " + key("fibrous (sutures)") + "; (f) between pubic bones — " + key("cartilaginous")),
                 ("Q10. Fill in the blanks.", "(a) all mammals (except a few) have " + key("seven (7)") + " cervical vertebrae; (b) phalanges per limb — " + key("14") + "; (c) thin filament proteins — " + key("troponin and tropomyosin") + "; (d) Ca2+ is stored in the " + key("sarcoplasmic reticulum") + "; (e) the " + key("11th and 12th") + " pairs of ribs are floating ribs; (f) the human cranium has " + key("8 bones")))),
        tip("Axial and appendicular:", "the 206 bones split into the axial skeleton (skull, vertebral column, ribs, sternum) and the appendicular skeleton (limb bones and the pectoral and pelvic girdles).")))
    s.append(card(3, "Diagram task", "217 to 229",
        do("\U0001F58D", "Answer to the drawing item."),
        answers((("Q1. Draw a sarcomere of skeletal muscle showing its regions.", own("draw the sarcomere between two Z-lines and label the A-band (dark), I-band (light), H-zone, M-line and Z-line, with thick (myosin) and thin (actin) filaments, as in your book.")),)),
        tip("How the bands change:", "during contraction the I-bands and H-zone shorten while the A-band stays the same length - exactly what the sliding filament theory predicts.")))
    return s


# --------------------------------------------------------------- Chapter 18 --
def ch18():
    s = []
    s.append(card(1, "The neuron and the nerve impulse", "230 to 238",
        do("\U0001F9E0", "Answers about neural signalling."),
        answers((("Q3. Explain polarisation, depolarisation and synaptic transmission.", key("polarisation (resting potential)") + ": the membrane is positive outside, negative inside (more Na+ out, K+ in); " + key("depolarisation") + ": a stimulus opens Na+ gates, Na+ rushes in and reverses the charge (action potential); " + key("across a chemical synapse") + ": the impulse releases a " + key("neurotransmitter") + " that crosses the gap and excites the next neuron"),
                 ("Q7. Role of Na+ in the action potential.", "when a site is stimulated, " + key("Na+ channels open and Na+ enters") + ", making the inside positive — this is the rising (depolarisation) phase of the action potential"),
                 ("Q2. Compare CNS vs PNS, and resting vs action potential.", key("CNS") + " (brain and spinal cord) processes and controls; " + key("PNS") + " is the nerves carrying signals to and from it. " + key("resting potential") + ": membrane polarised, no impulse; " + key("action potential") + ": a travelling reversal of charge during an impulse"),
                 ("Q10. Distinguish the pairs.", key("afferent vs efferent neurons") + ": carry impulses to the CNS vs away from it; " + key("myelinated vs unmyelinated conduction") + ": fast, jumping (saltatory) vs slow, continuous; " + key("cranial vs spinal nerves") + ": arise from the brain vs the spinal cord"))),
        tip("Saltatory conduction:", "in myelinated fibres the impulse leaps from one node of Ranvier to the next, so it travels much faster than along a bare (unmyelinated) fibre.")))
    s.append(card(2, "The brain and synapse", "233 to 238",
        do("\U0001F5BC", "Answers about the brain's parts."),
        answers((("Q1. Briefly describe the structure of the brain.", "three parts — the " + key("forebrain") + " (cerebrum, thalamus, hypothalamus), the " + key("midbrain") + ", and the " + key("hindbrain") + " (cerebellum, pons, medulla); it is protected by the skull and meninges and bathed in cerebrospinal fluid"),
                 ("Q6. Mechanism of synaptic transmission.", "the impulse reaches the axon end, Ca2+ enters, " + key("synaptic vesicles release a neurotransmitter") + " into the cleft; it binds receptors on the next neuron and opens ion channels, starting a new impulse"),
                 ("Q8. Differentiate the pairs.", key("myelinated vs non-myelinated axons") + ": with vs without a myelin sheath; " + key("dendrites vs axon") + ": bring signals to the cell body vs carry them away; " + key("thalamus vs hypothalamus") + ": relay centre vs control of hunger, thirst, temperature; " + key("cerebrum vs cerebellum") + ": thinking/senses vs balance and coordination"),
                 ("Q9. Answer briefly.", "(a) the most developed part of the human brain is the " + key("cerebrum") + "; (b) the 'master clock' of the central neural system is the " + key("hypothalamus (suprachiasmatic region)")))),
        tip("The cerebrum rules:", "the cerebrum, the largest part, controls thought, memory, the senses and voluntary actions; its outer grey cortex is folded to pack in a huge surface area.")))
    s.append(card(3, "Diagrams and short notes", "230 to 238",
        do("\U0001F4DD", "Answers to the drawing and note items."),
        answers((("Q4 & Q5. Draw a neuron and the brain; write short notes.", own("draw and label a neuron (cell body, dendrites, axon, myelin sheath, nodes of Ranvier, synaptic knobs) and the brain (cerebrum, cerebellum, medulla). Short notes: neural coordination, forebrain, midbrain, hindbrain and synapse, using the chapter text in your own words.")),)),
        tip("Reflex arc:", "a quick, automatic response (like pulling your hand from a hot object) travels receptor -> sensory neuron -> spinal cord -> motor neuron -> muscle, without waiting for the brain.")))
    return s


# --------------------------------------------------------------- Chapter 19 --
def ch19():
    s = []
    s.append(card(1, "Glands and the endocrine system", "239 to 253",
        do("\U0001FA78", "Answers about glands and hormones."),
        answers((("Q1. Define exocrine gland, endocrine gland and hormone.", key("exocrine gland") + ": pours its secretion through a duct (e.g. salivary); " + key("endocrine gland") + ": ductless, pours hormones into the blood; " + key("hormone") + ": a chemical messenger that acts on a distant target organ"),
                 ("Q5. Functions of the given hormones.", key("PTH") + ": raises blood calcium; " + key("thyroid hormones (T3, T4)") + ": control metabolism, growth; " + key("thymosins") + ": develop immunity (T-cells); " + key("androgens") + ": male features and sperm; " + key("estrogens") + ": female features; " + key("insulin and glucagon") + ": lower and raise blood glucose"),
                 ("Q6. Give examples of...", "(a) hyperglycemic — " + key("glucagon") + "; hypoglycemic — " + key("insulin") + "; (b) hypercalcemic — " + key("parathyroid hormone") + "; (c) gonadotrophic — " + key("LH and FSH") + "; (d) progestational — " + key("progesterone") + "; (e) blood-pressure-lowering — " + key("ANF (atrial natriuretic factor)") + "; (f) androgens — " + key("testosterone") + ", estrogens — " + key("estradiol")),
                 ("Q7. Deficiency responsible for...", "(a) diabetes mellitus — " + key("insulin") + "; (b) goitre — " + key("thyroxine (iodine/thyroid)") + "; (c) cretinism — " + key("thyroid hormone") + " in childhood"))),
        tip("Feedback control:", "hormone levels are kept steady by feedback — a high level of a hormone switches off the gland (and its controlling pituitary/hypothalamic hormones), keeping the body in balance.")))
    s.append(card(2, "Hormone sources and targets", "242 to 253",
        do("\U0001F9EA", "Answers about which gland makes what."),
        answers((("Q3. List the hormones of each gland.", key("Hypothalamus") + ": releasing/inhibiting hormones; " + key("Pituitary") + ": GH, TSH, ACTH, LH, FSH, prolactin, MSH, ADH, oxytocin; " + key("Thyroid") + ": T3, T4, calcitonin; " + key("Parathyroid") + ": PTH; " + key("Adrenal") + ": adrenaline, noradrenaline, cortisol, aldosterone; " + key("Pancreas") + ": insulin, glucagon; " + key("Testis") + ": androgens; " + key("Ovary") + ": estrogen, progesterone; " + key("Thymus") + ": thymosins; " + key("Atrium") + ": ANF; " + key("Kidney") + ": erythropoietin, renin; " + key("G-I tract") + ": gastrin, secretin, etc."),
                 ("Q4. Fill in the target gland.", "(a) hypothalamic hormones -> " + key("pituitary (anterior)") + "; (b) TSH -> " + key("thyroid") + "; (c) ACTH -> " + key("adrenal cortex") + "; (d) gonadotrophins (LH, FSH) -> " + key("gonads (testis/ovary)") + "; (e) MSH -> " + key("melanocytes")),
                 ("Q8. Mechanism of action of FSH.", "FSH is a protein hormone, so it binds a " + key("receptor on the target cell surface") + " and works through a " + key("second messenger (cyclic AMP)") + " to trigger the cell's response, without entering the cell"),
                 ("Q9. Match Column I and II.", key("T4 – Thyroid") + "; " + key("PTH – Parathyroid") + "; " + key("GnRH – Hypothalamus") + "; " + key("LH – Pituitary")))),
        tip("Two kinds of hormones:", "protein/peptide hormones act via surface receptors and second messengers; steroid and thyroid hormones enter the cell and act on genes directly.")))
    s.append(card(3, "Diagram task", "239 to 253",
        do("\U0001F5BC", "Answer to the drawing item."),
        answers((("Q2. Diagrammatically show the location of the endocrine glands.", own("draw the human body outline and mark the glands in place: hypothalamus and pituitary (brain), pineal, thyroid and parathyroid (neck), thymus (chest), adrenals and pancreas (abdomen), and the testes or ovaries, as in your book.")),)),
        tip("The master gland:", "the pituitary, controlled by the hypothalamus, directs many other glands (thyroid, adrenal, gonads), which is why it is called the master endocrine gland.")))
    return s


CHAPTERS = [
    dict(number=1, file="01 - The Living World.pdf",
         title="The Living World",
         unit="Biology &middot; Diversity in the Living World", build=ch1),
    dict(number=2, file="02 - Biological Classification.pdf",
         title="Biological Classification",
         unit="Biology &middot; Diversity in the Living World", build=ch2),
    dict(number=3, file="03 - Plant Kingdom.pdf",
         title="Plant Kingdom",
         unit="Biology &middot; Diversity in the Living World", build=ch3),
    dict(number=4, file="04 - Animal Kingdom.pdf",
         title="Animal Kingdom",
         unit="Biology &middot; Diversity in the Living World", build=ch4),
    dict(number=5, file="05 - Morphology of Flowering Plants.pdf",
         title="Morphology of Flowering Plants",
         unit="Biology &middot; Structural Organisation in Plants and Animals", build=ch5),
    dict(number=6, file="06 - Anatomy of Flowering Plants.pdf",
         title="Anatomy of Flowering Plants",
         unit="Biology &middot; Structural Organisation in Plants and Animals", build=ch6),
    dict(number=7, file="07 - Structural Organisation in Animals.pdf",
         title="Structural Organisation in Animals",
         unit="Biology &middot; Structural Organisation in Plants and Animals", build=ch7),
    dict(number=8, file="08 - Cell - The Unit of Life.pdf",
         title="Cell: The Unit of Life",
         unit="Biology &middot; Cell: Structure and Functions", build=ch8),
    dict(number=9, file="09 - Biomolecules.pdf",
         title="Biomolecules",
         unit="Biology &middot; Cell: Structure and Functions", build=ch9),
    dict(number=10, file="10 - Cell Cycle and Cell Division.pdf",
         title="Cell Cycle and Cell Division",
         unit="Biology &middot; Cell: Structure and Functions", build=ch10),
    dict(number=11, file="11 - Photosynthesis in Higher Plants.pdf",
         title="Photosynthesis in Higher Plants",
         unit="Biology &middot; Plant Physiology", build=ch11),
    dict(number=12, file="12 - Respiration in Plants.pdf",
         title="Respiration in Plants",
         unit="Biology &middot; Plant Physiology", build=ch12),
    dict(number=13, file="13 - Plant Growth and Development.pdf",
         title="Plant Growth and Development",
         unit="Biology &middot; Plant Physiology", build=ch13),
    dict(number=14, file="14 - Breathing and Exchange of Gases.pdf",
         title="Breathing and Exchange of Gases",
         unit="Biology &middot; Human Physiology", build=ch14),
    dict(number=15, file="15 - Body Fluids and Circulation.pdf",
         title="Body Fluids and Circulation",
         unit="Biology &middot; Human Physiology", build=ch15),
    dict(number=16, file="16 - Excretory Products and their Elimination.pdf",
         title="Excretory Products and their Elimination",
         unit="Biology &middot; Human Physiology", build=ch16),
    dict(number=17, file="17 - Locomotion and Movement.pdf",
         title="Locomotion and Movement",
         unit="Biology &middot; Human Physiology", build=ch17),
    dict(number=18, file="18 - Neural Control and Coordination.pdf",
         title="Neural Control and Coordination",
         unit="Biology &middot; Human Physiology", build=ch18),
    dict(number=19, file="19 - Chemical Coordination and Integration.pdf",
         title="Chemical Coordination and Integration",
         unit="Biology &middot; Human Physiology", build=ch19),
]

SOLUTIONS = CHAPTERS
